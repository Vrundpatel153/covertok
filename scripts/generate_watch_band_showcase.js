const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const MANIFEST_PATH = path.join(__dirname, 'watch_bands_prompts.json');

async function checkSession() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222' });
  const pages = await browser.pages();
  const page = pages[0];
  
  const state = await page.evaluate(() => {
    const prompt = document.querySelector('#prompt-textarea') || document.querySelector('div[contenteditable="true"]');
    const sendBtn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
    const fileInput = document.querySelector('input[type="file"]');
    const loginBtn = document.querySelector('button[data-testid="login-button"], a[href*="login"]');
    return {
      url: window.location.href,
      title: document.title,
      hasPrompt: !!prompt,
      hasFileInput: !!fileInput,
      hasLogin: !!loginBtn
    };
  });
  
  await browser.disconnect();
  return state;
}

async function runSingleImage(page, product, key, promptText, outputDir) {
  console.log(`\n=== Generating ${product.title} - ${key} ===`);
  
  // 1. Upload packshot file if first image or if file input empty
  const packshotPath = path.resolve(product.packshot);
  const fileInput = await page.$('input[type="file"]');
  if (fileInput) {
    await fileInput.uploadFile(packshotPath);
    console.log(`Uploaded packshot: ${packshotPath}`);
    await new Promise(r => setTimeout(r, 2000));
  }

  // 2. Type prompt into textarea
  const promptEl = await page.$('#prompt-textarea');
  if (promptEl) {
    await page.evaluate((text) => {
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
    console.log(`Entered prompt for ${key}`);
    await new Promise(r => setTimeout(r, 800));
  }

  // 3. Click Send
  const sendClicked = await page.evaluate(() => {
    const btn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
    if (btn && !btn.disabled) {
      btn.click();
      return true;
    }
    return false;
  });
  console.log(`Send button clicked: ${sendClicked}`);
  if (!sendClicked) {
    throw new Error('Send button could not be clicked (disabled or not found)');
  }

  // 4. Wait for generation to finish (wait for stop-button to disappear and new image to appear)
  console.log('Waiting for DALL-E generation...');
  let completed = false;
  const start = Date.now();
  const timeoutMs = 120000; // 2 minutes max per image

  while (Date.now() - start < timeoutMs) {
    await new Promise(r => setTimeout(r, 3000));
    const status = await page.evaluate(() => {
      const stopBtn = document.querySelector('button[data-testid="stop-button"]');
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => i.src.startsWith('blob:') && i.naturalWidth > 0);
      return {
        generating: !!stopBtn,
        imageCount: imgs.length
      };
    });

    if (!status.generating && status.imageCount > 0) {
      completed = true;
      break;
    }
  }

  if (!completed) {
    throw new Error(`Generation timed out for ${key}`);
  }

  // 5. Extract image as base64
  console.log('Generation complete. Extracting image data...');
  const imgData = await page.evaluate(() => {
    const imgs = Array.from(document.querySelectorAll('img')).filter(i => i.src.startsWith('blob:') && i.naturalWidth > 0 && i.complete);
    const targetImg = imgs[imgs.length - 1];
    if (!targetImg) return null;

    const canvas = document.createElement('canvas');
    canvas.width = targetImg.naturalWidth;
    canvas.height = targetImg.naturalHeight;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(targetImg, 0, 0);
    return {
      dataUrl: canvas.toDataURL('image/png'),
      width: targetImg.naturalWidth,
      height: targetImg.naturalHeight
    };
  });

  if (!imgData || !imgData.dataUrl) {
    throw new Error(`Failed to extract generated image for ${key}`);
  }

  // 6. Save PNG and convert to WebP at native 1254x1254
  const targetBase = path.join(outputDir, key);
  const targetPng = targetBase + '.png';
  const targetWebp = targetBase + '.webp';

  const base64Data = imgData.dataUrl.replace(/^data:image\/\w+;base64,/, '');
  fs.writeFileSync(targetPng, Buffer.from(base64Data, 'base64'));
  console.log(`Saved PNG: ${targetPng} (${imgData.width}x${imgData.height})`);

  execSync(`python scripts/convert_to_webp.py "${targetPng}" "${targetWebp}"`);
  console.log(`Saved WebP: ${targetWebp}`);

  return targetWebp;
}

async function generateProductShowcase(productNum) {
  const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, 'utf8'));
  const product = manifest.find(p => p.number === Number(productNum));
  if (!product) {
    throw new Error(`Product number ${productNum} not found in manifest.`);
  }

  const outputDir = path.resolve(product.folder, 'showcase');
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }

  console.log(`\n======================================================`);
  console.log(`Starting Watch Band #${product.number}: ${product.title}`);
  console.log(`Output Directory: ${outputDir}`);
  console.log(`======================================================`);

  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222' });
  const pages = await browser.pages();
  const page = pages[0];

  const keys = ['01_model', '02_angle', '03_quality', '04_feature', '05_marketing'];
  const generatedWebps = [];

  for (const k of keys) {
    const promptText = product.prompts[k];
    const webp = await runSingleImage(page, product, k, promptText, outputDir);
    generatedWebps.push(webp);
    // 3 second breath between prompts
    await new Promise(r => setTimeout(r, 3000));
  }

  await browser.disconnect();

  console.log(`\nAll 5 images complete for ${product.title}!`);
  return generatedWebps;
}

if (require.main === module) {
  const arg = process.argv[2];
  if (arg === 'check') {
    checkSession().then(console.log).catch(console.error);
  } else if (arg) {
    generateProductShowcase(arg).then(console.log).catch(console.error);
  } else {
    checkSession().then(console.log).catch(console.error);
  }
}

module.exports = { checkSession, generateProductShowcase };
