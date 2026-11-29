const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const PORT_FILE = 'C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort';

(async () => {
  const lines = fs.readFileSync(PORT_FILE, 'utf-8').split(/\r?\n/).filter(Boolean);
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;
  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });
  console.log('Navigating to live product page on Vercel...');
  await page.goto('https://covertok.vercel.app/product.html?handle=transparent-magnetic-wireless-charging-phone-case&v=20261127_v40_packshot_fix', {
    waitUntil: 'networkidle2',
    timeout: 30000
  });

  await new Promise(r => setTimeout(r, 2000));

  const outPath = path.resolve('scripts/live_pdp_verified.png');
  await page.screenshot({ path: outPath, fullPage: false });
  console.log('Saved PDP verification screenshot:', outPath);

  // Also navigate to home page and screenshot the product card
  await page.goto('https://covertok.vercel.app/?v=20261127_v40_packshot_fix', {
    waitUntil: 'networkidle2',
    timeout: 30000
  });
  await new Promise(r => setTimeout(r, 2000));

  const homePath = path.resolve('scripts/live_home_verified.png');
  await page.screenshot({ path: homePath, fullPage: false });
  console.log('Saved Home verification screenshot:', homePath);

  await page.close();
  browser.disconnect();
})();
