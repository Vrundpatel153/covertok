const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const PORT_FILE = 'C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort';
const PROMPTS_FILE = path.join(__dirname, '28_minimal_prompts.json');

const COMPLETED = new Set([
  'aluminium-frame-transparent-case',
  'crystal-studded-luxe-case-orange',
  'luxury-crossbody-wallet-phone-case',
  'luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain',
  'pastel-heart-print-soft-silicone-phone-case',
  'phone-cover-with-built-in-lip-balm-holder-copy-copy-6',
  'premium-bowknot-phone-case-with-detachable-pearl-bracelet',
  'premium-leather-finish-slim-case-with-metal-camera-ring',
  'silver-3d-love-heart-phone-case-copy',
  'transparent-magnetic-wireless-charging-phone-case',
  'ultra-clear-sideless-anti-yellow-back-case',
  'wavy-edge-transparent-shockproof-pastel-cover'
]);

async function connectToChrome() {
  console.log('[WATCHER] Waiting for Chrome remote debugging connection...');
  let browser = null;
  let attempt = 0;

  while (!browser) {
    attempt++;
    if (!fs.existsSync(PORT_FILE)) {
      await new Promise(r => setTimeout(r, 2000));
      continue;
    }

    try {
      const lines = fs.readFileSync(PORT_FILE, 'utf-8').split(/\r?\n/).filter(l => l.trim());
      const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

      if (attempt % 5 === 1) {
        console.log(`[ATTEMPT ${attempt}] Connecting to Chrome DevTools: ${wsUrl}`);
        console.log(`>>> PLEASE CLICK 'ALLOW' ON THE CHROME POPUP IF PROMPTED <<<`);
      }

      browser = await Promise.race([
        puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null }),
        new Promise((_, reject) => setTimeout(() => reject(new Error('Handshake timeout')), 5000))
      ]);

      console.log(`\n=============================================================`);
      console.log(`[SUCCESS] Connected to Chrome DevTools! Starting 16-model pipeline...`);
      console.log(`=============================================================\n`);
      break;
    } catch (e) {
      await new Promise(r => setTimeout(r, 2000));
    }
  }

  return browser;
}

async function extractLatestImage(chatPage, outDir) {
  const b64Data = await chatPage.evaluate(() => {
    const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
      if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
      return (i.naturalWidth >= 200 || i.width >= 200);
    });
    if (!imgs.length) return null;
    const target = imgs[imgs.length - 1];
    const canvas = document.createElement('canvas');
    canvas.width = target.naturalWidth || 1024;
    canvas.height = target.naturalHeight || 1024;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(target, 0, 0);
    return canvas.toDataURL('image/png').split(',')[1];
  });

  if (b64Data) {
    const tmpFile = path.join(outDir, '_temp_model.b64');
    fs.writeFileSync(tmpFile, b64Data);

    const webpPath = path.join(outDir, '01_model.webp');
    const pngPath = path.join(outDir, '01_model.png');
    const pyScript = path.join(__dirname, 'save_square_image.py');
    execSync(`python "${pyScript}" "${tmpFile}" "${webpPath}" "${pngPath}"`);
    if (fs.existsSync(tmpFile)) fs.unlinkSync(tmpFile);

    console.log(`[SAVED] 1:1 1254x1254 model image: ${webpPath} (${fs.statSync(webpPath).size} bytes)`);
    return true;
  }
  return false;
}

async function run() {
  const browser = await connectToChrome();
  const pages = await browser.pages();
  let chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (!chatPage) {
    console.log('[PUPPETEER] Navigating to ChatGPT conversation...');
    chatPage = await browser.newPage();
    await chatPage.goto('https://chatgpt.com/c/6b03a0cf-bbc4-83ee-a119-794fc2326d1b', { waitUntil: 'networkidle2' });
  }

  console.log(`[PUPPETEER] Active Tab: ${await chatPage.title()} (${chatPage.url()})`);

  const manifest = JSON.parse(fs.readFileSync(PROMPTS_FILE, 'utf-8'));
  const remaining = manifest.filter(item => !COMPLETED.has(item.handle));

  console.log(`[PIPELINE] Remaining models to process: ${remaining.length}\n`);

  for (let idx = 0; idx < remaining.length; idx++) {
    const item = remaining[idx];
    const handle = item.handle;
    const title = item.title;
    const outDir = path.resolve(item.out_dir);
    const packshotPath = path.resolve(item.packshot);

    console.log(`\n=============================================================`);
    console.log(`[${idx + 1}/${remaining.length}] Processing: ${title}`);
    console.log(`Handle: ${handle}`);
    console.log(`=============================================================`);

    // For the first item, prompt was ALREADY submitted! Just check and wait for completion!
    let needSubmit = true;
    if (idx === 0) {
      console.log('[INFO] First item prompt was already submitted in previous step. Waiting for generation...');
      needSubmit = false;
    }

    if (needSubmit) {
      // 1. Upload packshot
      try {
        const fileInput = await chatPage.$('input[type="file"]');
        if (fileInput && fs.existsSync(packshotPath)) {
          await fileInput.uploadFile(packshotPath);
          console.log(`[PUPPETEER] Uploaded reference packshot: ${path.basename(packshotPath)}`);
          // Wait 6 seconds for attachment upload to complete in ChatGPT
          await new Promise(r => setTimeout(r, 6000));
        }
      } catch (err) {
        console.log(`[WARN] File upload warning: ${err.message}`);
      }

      // 2. Count existing assistant images
      const preCount = await chatPage.evaluate(() => {
        const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
          if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
          return (i.naturalWidth >= 200 || i.width >= 200);
        });
        return imgs.length;
      });

      // 3. Focus textarea and type prompt
      const promptText = item.prompts['01_model'];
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

      await new Promise(r => setTimeout(r, 2000));

      // 4. Press Enter to submit
      const textareaEl = await chatPage.$('#prompt-textarea, div[contenteditable="true"]');
      if (textareaEl) {
        await textareaEl.focus();
        await chatPage.keyboard.press('Enter');
        console.log('[PUPPETEER] Pressed Enter to submit prompt!');
      }

      // Also click orange send button if still present
      await chatPage.evaluate(() => {
        const btns = Array.from(document.querySelectorAll('button'));
        for (const b of btns) {
          const l = (b.getAttribute('aria-label') || '').toLowerCase();
          const t = (b.getAttribute('data-testid') || '').toLowerCase();
          if (l.includes('send') || t.includes('send') || b.className.includes('bg-white') || b.className.includes('bg-token')) {
            if (!b.disabled && b.getAttribute('aria-disabled') !== 'true') {
              b.click();
            }
          }
        }
      });
    }

    // 5. Wait for DALL-E generation to finish (up to 4 minutes)
    console.log('[PUPPETEER] Waiting for image generation to complete...');
    let generated = false;
    const startWait = Date.now();
    const timeoutMs = 240000;

    while (Date.now() - startWait < timeoutMs) {
      await new Promise(r => setTimeout(r, 5000));

      const state = await chatPage.evaluate(() => {
        const stopBtn = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
        const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
          if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
          return (i.naturalWidth >= 200 || i.width >= 200);
        });
        const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
        const isLimit = alertEl && (alertEl.innerText.includes('limit') || alertEl.innerText.includes('try again'));
        return { generating: !!stopBtn, imgCount: imgs.length, isLimit };
      });

      if (state.isLimit) {
        console.log('[RATE LIMIT] ChatGPT image generation limit encountered. Halting.');
        await browser.disconnect();
        return;
      }

      if (!state.generating && state.imgCount > 0) {
        console.log(`[PUPPETEER] Generation complete! Image count: ${state.imgCount}`);
        await new Promise(r => setTimeout(r, 3000));
        generated = true;
        break;
      }
    }

    if (!generated) {
      console.log(`[WARN] Generation timed out for ${handle}`);
      continue;
    }

    // 6. Extract image and save
    const saved = await extractLatestImage(chatPage, outDir);
    if (saved) {
      COMPLETED.add(handle);
      console.log(`[PROGRESS] Completed ${COMPLETED.size}/28 lifestyle models!`);
    }

    // Polite pause between requests to allow UI and RAM to breathe
    console.log('[PAUSE] Cooling down 8 seconds before next case...');
    await new Promise(r => setTimeout(r, 8000));
  }

  console.log(`\n=============================================================`);
  console.log(`[ALL DONE] All remaining models successfully generated and saved!`);
  console.log(`=============================================================\n`);
  await browser.disconnect();
}

run().catch(console.error);

