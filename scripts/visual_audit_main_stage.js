const puppeteer = require('puppeteer-core');

async function run() {
  const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
  
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: false,
    defaultViewport: { width: 1440, height: 900 },
    args: ['--start-maximized', '--no-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });

  const url = 'https://covertok.vercel.app/product.html?handle=crystal-studded-luxe-case-orange';
  console.log(`Navigating to ${url}...`);
  await page.goto(url, { waitUntil: 'networkidle2', timeout: 30000 });

  // Scroll to showcase and click the 4th card
  console.log('Finding and clicking 4th showcase card (Perspective 04)...');
  await page.evaluate(() => {
    const items = document.querySelectorAll('.pdp-showcase-item');
    if (items.length >= 4) {
      items[3].click();
    }
  });

  // Scroll smoothly back up to main gallery
  await page.evaluate(() => {
    window.scrollTo({ top: 100, behavior: 'smooth' });
  });

  await new Promise(r => setTimeout(r, 2000));

  const screenshotPath = 'scripts/live_pdp_crystal_main_stage.png';
  await page.screenshot({ path: screenshotPath, fullPage: false });
  console.log(`Main stage screenshot saved to ${screenshotPath}`);

  // Get active main image src
  const activeMainSrc = await page.evaluate(() => {
    const mainImg = document.getElementById('pdp-main-img');
    return mainImg ? mainImg.src : null;
  });
  console.log('Active Main Image SRC:', activeMainSrc);

  await browser.close();
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
