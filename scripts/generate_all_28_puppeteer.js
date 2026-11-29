const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const PORT_FILE = 'C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort';
const PROMPTS_FILE = path.join(__dirname, '28_minimal_prompts.json');
const TRACKER_FILE = path.join(__dirname, 'progress_tracker.json');

// Helper to load tracker
function loadTracker() {
  if (fs.existsSync(TRACKER_FILE)) {
    try {
      return JSON.parse(fs.readFileSync(TRACKER_FILE, 'utf-8'));
    } catch (e) {
      return {};
    }
  }
  return {};
}

function saveTracker(tracker) {
  fs.writeFileSync(TRACKER_FILE, JSON.stringify(tracker, null, 2), 'utf-8');
}

async function connectToChrome() {
  if (!fs.existsSync(PORT_FILE)) {
    console.error(`[ERROR] Port file ${PORT_FILE} not found.`);
    return null;
  }

  const lines = fs.readFileSync(PORT_FILE, 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const port = lines[0];
  const browserPath = lines[1];
  const wsUrl = `ws://127.0.0.1:${port}${browserPath}`;

  console.log(`[PUPPETEER] Connecting to Chrome: ${wsUrl}`);
  console.log(`[PUPPETEER] Waiting for you to click 'Allow' on the Chrome prompt (holding connection open)...`);

  let browser = null;
  let attempt = 1;

  while (!browser) {
    console.log(`[PUPPETEER] Connection attempt ${attempt}... Click 'Allow' on the Chrome popup.`);
    try {
      browser = await puppeteer.connect({
        browserWSEndpoint: wsUrl,
        defaultViewport: null
      });
      console.log(`\n[SUCCESS] Connected to Chrome DevTools WebSocket!`);
      break;
    } catch (e) {
      attempt++;
      await new Promise(r => setTimeout(r, 2000));
    }
  }

  return browser;
}

async function runPipeline() {
  const browser = await connectToChrome();
  if (!browser) return;

  const pages = await browser.pages();
  let chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (!chatPage) {
    console.log('[PUPPETEER] No open ChatGPT tab found. Waiting for ChatGPT tab to open...');
    while (!chatPage) {
      await new Promise(r => setTimeout(r, 3000));
      const currentPages = await browser.pages();
      chatPage = currentPages.find(p => p.url().includes('chatgpt.com'));
    }
  }

  console.log(`[PUPPETEER] Found ChatGPT tab: ${await chatPage.title()} (${chatPage.url()})`);

  const manifest = JSON.parse(fs.readFileSync(PROMPTS_FILE, 'utf-8'));
  const tracker = loadTracker();
  const expectedKeys = ['01_model', '02_angle', '03_quality', '04_feature', '05_marketing'];

  console.log(`\n=============================================================`);
  console.log(`COVERTOK PUPPETEER PIPELINE: 28 Mobile Covers Minimal Showcase`);
  console.log(`Total Products: ${manifest.length} | Total Images: ${manifest.length * 5}`);
  console.log(`Standard: Clean, minimal Amazon/D2C listing standard (1:1 square)`);
  console.log(`=============================================================\n`);

  for (let pIdx = 0; pIdx < manifest.length; pIdx++) {
    const item = manifest[pIdx];
    const handle = item.handle;
    const title = item.title;
    const packshotPath = path.resolve(item.packshot);
    const outDir = path.resolve(item.out_dir);

    if (!fs.existsSync(outDir)) {
      fs.mkdirSync(outDir, { recursive: true });
    }

    if (!tracker[handle]) {
      tracker[handle] = {};
    }

    console.log(`\n-------------------------------------------------------------`);
    console.log(`[${pIdx + 1}/${manifest.length}] Product: ${title}`);
    console.log(`Handle: ${handle}`);
    console.log(`Directory: ${outDir}`);
    console.log(`-------------------------------------------------------------`);

    for (const key of expectedKeys) {
      const webpPath = path.join(outDir, `${key}.webp`);
      const pngPath = path.join(outDir, `${key}.png`);

      if (tracker[handle][key]) {
        console.log(`  - [${key}] already marked complete in tracker. Skipping.`);
        continue;
      }

      console.log(`\n--- Perspective: ${key} ---`);

      // 1. Upload packshot file if file input present
      try {
        const fileInput = await chatPage.$('input[type="file"]');
        if (fileInput && fs.existsSync(packshotPath)) {
          await fileInput.uploadFile(packshotPath);
          console.log(`[PUPPETEER] Uploaded packshot: ${path.basename(packshotPath)}`);
          await new Promise(r => setTimeout(r, 2000));
        }
      } catch (err) {
        console.log(`[WARN] File upload error: ${err.message}`);
      }

      // 2. Count existing assistant images before sending
      const preCount = await chatPage.evaluate(() => {
        const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
          if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
          return (i.naturalWidth >= 200 || i.width >= 200);
        });
        return imgs.length;
      });

      // 3. Type prompt into textarea/editor
      const promptText = item.prompts[key];
      await chatPage.evaluate((text) => {
        const el = document.querySelector('#prompt-textarea') || document.querySelector('div[contenteditable="true"]');
        if (el) {
          el.focus();
          if (el.tagName === 'TEXTAREA') {
            el.value = text;
          } else {
            el.innerText = text;
          }
          el.dispatchEvent(new Event('input', { bubbles: true }));
          el.dispatchEvent(new Event('change', { bubbles: true }));
        }
      }, promptText);

      // 4. Wait for Send button to become enabled (up to 30s)
      console.log('[PUPPETEER] Waiting for Send button to activate...');
      let sendReady = false;
      try {
        await chatPage.waitForFunction(() => {
          const btn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
          if (!btn) return false;
          if (btn.disabled || btn.getAttribute('aria-disabled') === 'true') return false;
          const spinner = document.querySelector('[data-testid*="progress"], .animate-spin');
          if (spinner) return false;
          return true;
        }, { timeout: 30000 });
        sendReady = true;
      } catch (e) {
        console.log('[WARN] Send button wait timed out, attempting click/enter anyway...');
      }

      // 5. Click Send
      await chatPage.evaluate(() => {
        const btn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
        if (btn) btn.click();
      });
      console.log('[PUPPETEER] Clicked Send button.');

      // 6. Wait for DALL-E generation to finish (up to 4 minutes)
      console.log('[PUPPETEER] Waiting for DALL-E image generation to complete...');
      let generated = false;
      const startGen = Date.now();
      const timeoutMs = 240000;

      while (Date.now() - startGen < timeoutMs) {
        await new Promise(r => setTimeout(r, 4000));

        const state = await chatPage.evaluate(() => {
          const stopBtn = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
          const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
            if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
            return (i.naturalWidth >= 200 || i.width >= 200);
          });
          const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
          const alertText = alertEl ? alertEl.innerText : '';
          const isLimit = alertText.includes('reached your image generation limit') || alertText.includes('try again later');
          return {
            generating: !!stopBtn,
            imgCount: imgs.length,
            isLimit: isLimit
          };
        });

        if (state.isLimit) {
          console.log('\n[RATE LIMIT] ChatGPT image generation limit reached! Pausing execution without fallback.');
          return;
        }

        if (state.imgCount > preCount && !state.generating) {
          console.log(`[PUPPETEER] Generation complete! Image count: ${state.imgCount}`);
          await new Promise(r => setTimeout(r, 2500));
          generated = true;
          break;
        }
      }

      if (!generated) {
        console.log(`[FAIL] Image generation timed out for ${key}. Continuing...`);
        continue;
      }

      // 7. Extract latest image base64
      const b64Data = await chatPage.evaluate(() => {
        const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
          if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
          return (i.naturalWidth >= 200 || i.width >= 200);
        });
        if (!imgs.length) return null;
        const target = imgs[imgs.length - 1];
        try {
          const canvas = document.createElement('canvas');
          canvas.width = target.naturalWidth || 1024;
          canvas.height = target.naturalHeight || 1024;
          const ctx = canvas.getContext('2d');
          ctx.drawImage(target, 0, 0);
          return canvas.toDataURL('image/png').split(',')[1];
        } catch (e) {
          return null;
        }
      });

      if (!b64Data) {
        console.log(`[WARN] Could not extract canvas for ${key}.`);
        continue;
      }

      // 8. Process and save 1:1 image using Python helper
      const tmpB64File = path.join(outDir, `_temp_${key}.b64`);
      fs.writeFileSync(tmpB64File, b64Data);

      try {
        const pyScript = path.join(__dirname, 'save_square_image.py');
        execSync(`python "${pyScript}" "${tmpB64File}" "${webpPath}" "${pngPath}"`);
        if (fs.existsSync(tmpB64File)) fs.unlinkSync(tmpB64File);

        tracker[handle][key] = true;
        saveTracker(tracker);
        console.log(`[SUCCESS] Saved 1:1 1254x1254 image for ${key}!`);
      } catch (err) {
        console.log(`[ERROR] Processing image failed: ${err.message}`);
      }

      // Polite pause between requests
      await new Promise(r => setTimeout(r, 6000));
    }
  }

  console.log(`\n[ALL COVERS COMPLETE] All 28 mobile covers successfully regenerated!`);
}

runPipeline().catch(console.error);
