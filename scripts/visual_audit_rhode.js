const puppeteer = require('puppeteer-core');

async function run() {
  const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
  
  console.log('Launching Chrome for Rhode visual audit...');
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: false,
    defaultViewport: { width: 1440, height: 900 },
    args: ['--start-maximized', '--no-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });

  const url = 'https://covertok.vercel.app/product.html?handle=phone-cover-with-built-in-lip-balm-holder-copy-copy-6&v=20261124_rhode_v27';
  console.log(`Navigating to ${url}...`);
  await page.goto(url, { waitUntil: 'networkidle2', timeout: 30000 });

  await new Promise(r => setTimeout(r, 2000));

  // Take screenshot of main stage
  const mainStagePath = 'scripts/live_rhode_main_stage.png';
  await page.screenshot({ path: mainStagePath, fullPage: false });
  console.log(`Main stage screenshot saved to ${mainStagePath}`);

  // Scroll down smoothly to showcase section
  await page.evaluate(() => {
    const el = document.querySelector('.pdp-showcase-grid');
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });

  await new Promise(r => setTimeout(r, 2000));

  // Take screenshot of showcase section
  const showcasePath = 'scripts/live_rhode_showcase_section.png';
  await page.screenshot({ path: showcasePath, fullPage: false });
  console.log(`Showcase section screenshot saved to ${showcasePath}`);

  await browser.close();
  console.log('Audit complete!');
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
