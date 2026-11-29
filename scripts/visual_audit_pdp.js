const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

async function run() {
  const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
  
  console.log('Launching Chrome with headless: false...');
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: false,
    defaultViewport: { width: 1440, height: 900 },
    args: [
      '--start-maximized',
      '--no-sandbox',
      '--disable-setuid-sandbox'
    ]
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });

  const url = 'https://covertok.vercel.app/product.html?handle=crystal-studded-luxe-case-orange&v=20261124_test';
  console.log(`Navigating to ${url}...`);
  await page.goto(url, { waitUntil: 'networkidle2', timeout: 30000 });

  // Smooth scroll down to showcase section
  console.log('Scrolling down to showcase section...');
  await page.evaluate(async () => {
    const el = document.querySelector('.pdp-showcase-grid') || document.querySelector('.pdp-gallery-main');
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
  });

  await new Promise(r => setTimeout(r, 2000));

  // Take screenshot of showcase section
  const screenshotPath = 'scripts/live_pdp_crystal_showcase.png';
  await page.screenshot({ path: screenshotPath, fullPage: false });
  console.log(`Screenshot saved to ${screenshotPath}`);

  // Also check perspective 04 image element src
  const imgData = await page.evaluate(() => {
    const imgs = Array.from(document.querySelectorAll('.pdp-showcase-img, .pdp-gallery-thumb-img'));
    return imgs.map(i => ({ src: i.src, naturalWidth: i.naturalWidth, naturalHeight: i.naturalHeight }));
  });
  console.log('Found images on page:', imgData.length);
  const p4 = imgData.find(i => i.src.includes('04_feature'));
  console.log('Perspective 04 image on live PDP:', p4);

  await browser.close();
  console.log('Visual audit finished!');
}

run().catch(err => {
  console.error('Error running visual audit:', err);
  process.exit(1);
});
