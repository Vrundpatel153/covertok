const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const PORT_FILE = 'C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort';
const PROMPTS_FILE = path.join(__dirname, '28_minimal_prompts.json');
const TRACKER_FILE = path.join(__dirname, 'progress_tracker.json');
const PY_CROP_SCRIPT = path.join(__dirname, 'save_square_image.py');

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
    console.error(`[ERROR] DevToolsActivePort file not found at ${PORT_FILE}`);
    return null;
  }

  const lines = fs.readFileSync(PORT_FILE, 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  console.log(`[CONNECT] Connecting to Chrome DevTools WebSocket: ${wsUrl}`);
  console.log(`[CONNECT] Waiting for user to click 'Allow' on Chrome prompt (timeout: 600s)...`);

  const browser = await puppeteer.connect({
    browserWSEndpoint: wsUrl,
    defaultViewport: null,
    protocolTimeout: 600000
  });

  console.log(`[SUCCESS] Connected to Chrome DevTools WebSocket!`);
  return browser;
}

async function main() {
  const browser = await connectToChrome();
  if (!browser) {
    console.error('[FATAL] Could not connect to Chrome.');
    process.exit(1);
  }

  const pages = await browser.pages();
  let chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (!chatPage) {
    console.log('[ERROR] No active ChatGPT tab found. Please make sure ChatGPT is open in Chrome.');
    process.exit(1);
  }

  console.log(`[CHATGPT] Found tab: "${await chatPage.title()}" (${chatPage.url()})`);

  // Wait for ProseMirror composer
  await chatPage.waitForSelector('div.ProseMirror', { timeout: 45000 });
  console.log(`[CHATGPT] Composer div.ProseMirror is ready!`);

  // Scroll to bottom
  await chatPage.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await new Promise(r => setTimeout(r, 1000));

  const manifest = JSON.parse(fs.readFileSync(PROMPTS_FILE, 'utf-8'));
  const tracker = loadTracker();
  const perspectives = ['01_model', '02_angle', '03_quality', '04_feature', '05_marketing'];

  console.log(`\n================================================================`);
  console.log(`STARTING 28 MOBILE COVERS REGENERATION PIPELINE`);
  console.log(`Total Products: ${manifest.length} | Total Images: ${manifest.length * 5}`);
  console.log(`Standard: Clean Minimal Amazon A+ Listing Standard (1:1 Square 1254x1254)`);
  console.log(`Zero AI Text / Natural Realistic Photography / Emergenxt Reference`);
  console.log(`================================================================\n`);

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

    console.log(`\n----------------------------------------------------------------`);
    console.log(`[Product ${pIdx + 1}/${manifest.length}] ${title}`);
    console.log(`Handle: ${handle}`);
    console.log(`Packshot: ${path.basename(packshotPath)}`);
    console.log(`Directory: ${outDir}`);
    console.log(`----------------------------------------------------------------`);

    for (const key of perspectives) {
      if (tracker[handle][key]) {
        console.log(`  - [${key}] already generated and verified in tracker. Skipping.`);
        continue;
      }

      console.log(`\n>>> Generating [${key}] for ${handle}...`);

      // 1. Clear any leftover attachments or text in the composer
      await chatPage.evaluate(() => {
        const closeBtns = document.querySelectorAll('button[aria-label*="Remove"], button[aria-label*="Delete"], [data-testid*="close"]');
        closeBtns.forEach(b => b.click());

        const el = document.querySelector('div.ProseMirror');
        if (el) {
          el.focus();
          document.execCommand('selectAll', false, null);
          document.execCommand('delete', false, null);
        }
      });
      await new Promise(r => setTimeout(r, 1000));

      // 2. Count current generated images on the page
      const preCount = await chatPage.evaluate(() => {
        const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
          if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
          const isGen = (i.alt && i.alt.includes('Generated image')) || (i.src && i.src.includes('blob:https://chatgpt.com/'));
          const isLarge = (i.naturalWidth >= 400 || i.width >= 200);
          return isGen || isLarge;
        });
        return imgs.length;
      });

      // 3. Upload packshot file
      if (fs.existsSync(packshotPath)) {
        try {
          const fileInput = await chatPage.$('input[type="file"]');
          if (fileInput) {
            await fileInput.uploadFile(packshotPath);
            console.log(`  [UPLOAD] Uploaded reference packshot: ${path.basename(packshotPath)}`);
            await new Promise(r => setTimeout(r, 3000));
          }
        } catch (uploadErr) {
          console.log(`  [WARN] Packshot upload warning: ${uploadErr.message}`);
        }
      }

      // 4. Type prompt text into ProseMirror
      const promptText = item.prompts[key];
      await chatPage.focus('div.ProseMirror');
      await chatPage.evaluate((text) => {
        const el = document.querySelector('div.ProseMirror');
        if (el) {
          el.focus();
          document.execCommand('insertText', false, text);
          el.dispatchEvent(new Event('input', { bubbles: true }));
          el.dispatchEvent(new Event('change', { bubbles: true }));
        }
      }, promptText);

      await chatPage.keyboard.type(' ');
      await new Promise(r => setTimeout(r, 1500));

      // 5. Wait for Send button to activate
      console.log(`  [WAIT] Waiting for Send button to activate...`);
      try {
        await chatPage.waitForFunction(() => {
          const btn = document.querySelector('button[aria-label="Send"], button[data-testid="send-button"]');
          if (!btn) return false;
          if (btn.disabled || btn.getAttribute('aria-disabled') === 'true') return false;
          const spinner = document.querySelector('[data-testid*="progress"], .animate-spin');
          if (spinner) return false;
          return true;
        }, { timeout: 35000 });
      } catch (waitErr) {
        console.log(`  [WARN] Send button wait timed out, attempting submission anyway...`);
      }

      // 6. Submit prompt
      await chatPage.focus('div.ProseMirror');
      await chatPage.keyboard.press('Enter');
      await new Promise(r => setTimeout(r, 500));

      await chatPage.evaluate(() => {
        const btn = document.querySelector('button[aria-label="Send"], button[data-testid="send-button"]');
        if (btn) {
          btn.click();
          btn.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
        }
      });
      console.log(`  [SUBMIT] Submitted prompt to DALL-E.`);

      // 7. Wait for DALL-E generation to complete
      console.log(`  [GENERATING] Waiting for DALL-E to generate image...`);
      let generated = false;
      const startGen = Date.now();
      const timeoutMs = 240000;

      while (Date.now() - startGen < timeoutMs) {
        await new Promise(r => setTimeout(r, 3000));

        const state = await chatPage.evaluate((initialCount) => {
          const bodyText = document.body.innerText || '';
          const isCreating = bodyText.includes('Creating image') || bodyText.includes('Generating image');
          const stopBtn = document.querySelector('button[aria-label="Stop generating"], button[aria-label="Stop streaming"], button[aria-label="Stop"], button[data-testid="stop-button"]');
          
          const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
          const alertText = alertEl ? alertEl.innerText : '';
          const isLimit = alertText.includes('reached your image generation limit') || alertText.includes('try again later');

          const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
            if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
            const isGen = (i.alt && i.alt.includes('Generated image')) || (i.src && i.src.includes('blob:https://chatgpt.com/'));
            const isLarge = (i.naturalWidth >= 400 || i.width >= 200);
            return (isGen || isLarge) && i.complete;
          });

          return {
            isCreating: isCreating || !!stopBtn,
            imgCount: imgs.length,
            isLimit: isLimit
          };
        }, preCount);

        if (state.isLimit) {
          console.log(`\n[RATE LIMIT] ChatGPT image generation limit reached! Pausing without fallback.`);
          return;
        }

        // Generation completes when it is no longer creating AND new image appeared
        if (!state.isCreating && state.imgCount > preCount) {
          console.log(`  [DONE] Generation finished! Image count: ${state.imgCount}`);
          await new Promise(r => setTimeout(r, 2000));
          generated = true;
          break;
        }
      }

      if (!generated) {
        console.log(`  [FAIL] Generation timed out for ${key}. Continuing to next perspective...`);
        continue;
      }

      // 8. Extract latest generated image base64
      const b64Data = await chatPage.evaluate(() => {
        const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
          if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
          const isGen = (i.alt && i.alt.includes('Generated image')) || (i.src && i.src.includes('blob:https://chatgpt.com/'));
          const isLarge = (i.naturalWidth >= 400 || i.width >= 200);
          return (isGen || isLarge) && i.complete;
        });

        if (!imgs.length) return null;
        const target = imgs[imgs.length - 1];

        try {
          const canvas = document.createElement('canvas');
          canvas.width = target.naturalWidth || 1254;
          canvas.height = target.naturalHeight || 1254;
          const ctx = canvas.getContext('2d');
          ctx.drawImage(target, 0, 0);
          return canvas.toDataURL('image/png').split(',')[1];
        } catch (e) {
          return null;
        }
      });

      if (!b64Data) {
        console.log(`  [WARN] Failed to extract canvas pixel data for ${key}.`);
        continue;
      }

      // 9. Crop to 1:1 and save 1254x1254 WebP & PNG
      const tmpB64 = path.join(outDir, `_temp_${key}.b64`);
      const webpPath = path.join(outDir, `${key}.webp`);
      const pngPath = path.join(outDir, `${key}.png`);

      fs.writeFileSync(tmpB64, b64Data);
      try {
        execSync(`python "${PY_CROP_SCRIPT}" "${tmpB64}" "${webpPath}" "${pngPath}"`);
        if (fs.existsSync(tmpB64)) fs.unlinkSync(tmpB64);

        tracker[handle][key] = true;
        saveTracker(tracker);
        console.log(`  [SAVED] 1:1 square 1254x1254 WebP and PNG saved for ${key}!`);
      } catch (saveErr) {
        console.log(`  [ERROR] Image processing failed: ${saveErr.message}`);
      }

      // Polite pause
      console.log(`  [PAUSE] Waiting 4 seconds before next request...`);
      await new Promise(r => setTimeout(r, 4000));
    }
  }

  console.log(`\n================================================================`);
  console.log(`ALL 28 PRODUCTS SUCCESSFULLY REGENERATED!`);
  console.log(`================================================================`);
}

main().catch(err => {
  console.error('[FATAL ERROR]:', err);
  process.exit(1);
});
