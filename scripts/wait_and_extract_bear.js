const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

async function main() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;
  console.log('Connecting to:', wsUrl);

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (!chatPage) {
    console.error('No ChatGPT page found!');
    await browser.disconnect();
    return;
  }

  console.log('Connected to ChatGPT tab:', chatPage.url());
  await chatPage.bringToFront();

  // Wait for generation to finish (up to 3 minutes)
  console.log('Checking generation state...');
  const startWait = Date.now();
  let imgFound = false;

  while (Date.now() - startWait < 180000) {
    const state = await chatPage.evaluate(() => {
      const stopBtn = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
      const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
        if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
        return (i.naturalWidth >= 200 || i.width >= 200);
      });
      return {
        generating: !!stopBtn,
        count: imgs.length,
        lastSrc: imgs.length ? imgs[imgs.length - 1].src : null
      };
    });

    console.log(`[STATE] generating=${state.generating}, totalImages=${state.count}`);

    if (!state.generating && state.count > 0) {
      console.log('Generation completed! Extracting latest image...');
      imgFound = true;
      break;
    }

    await new Promise(r => setTimeout(r, 4000));
  }

  // Screenshot current state
  await chatPage.screenshot({ path: 'scripts/bear_state.png' });
  console.log('Saved state screenshot to scripts/bear_state.png');

  if (!imgFound) {
    console.log('Image not ready yet.');
    await browser.disconnect();
    return;
  }

  // Extract latest image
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
    const outDir = 'C:\\Users\\vrund\\OneDrive\\Desktop\\covertok\\covertok\\assets\\products\\luxury-quilted-crossbody-wallet-phone-case-copy-1\\showcase';
    const tmpFile = path.join(outDir, '_temp_model.b64');
    fs.writeFileSync(tmpFile, b64Data);

    const webpPath = path.join(outDir, '01_model.webp');
    const pngPath = path.join(outDir, '01_model.png');
    const pyScript = path.join(__dirname, 'save_square_image.py');
    execSync(`python "${pyScript}" "${tmpFile}" "${webpPath}" "${pngPath}"`);
    if (fs.existsSync(tmpFile)) fs.unlinkSync(tmpFile);

    console.log(`[SUCCESS] Saved 1:1 1254x1254 model image for luxury-quilted-crossbody-wallet-phone-case-copy-1!`);
    console.log(`WebP size: ${fs.statSync(webpPath).size} bytes`);
  } else {
    console.log('[WARN] Could not extract base64 data.');
  }

  await browser.disconnect();
}

main().catch(console.error);

