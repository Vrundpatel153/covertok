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

  // 1. Audit Catalog Grid on live Vercel
  const catalogUrl = 'https://covertok.vercel.app/catalog.html?v=20261124_v28_phone_fitted_and_models';
  console.log(`Navigating to ${catalogUrl}...`);
  await page.goto(catalogUrl, { waitUntil: 'networkidle2', timeout: 30000 });
  await new Promise(r => setTimeout(r, 2000));

  // Smooth scroll down through catalog cards
  await page.evaluate(() => {
    window.scrollTo({ top: 350, behavior: 'smooth' });
  });
  await new Promise(r => setTimeout(r, 1500));

  const catalogShot = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_v28_catalog_audit.jpg';
  await page.screenshot({ path: catalogShot, type: 'jpeg', quality: 90 });
  console.log(`Saved catalog audit to ${catalogShot}`);

  // 2. Audit Crystal Studded Luxe Case PDP (Model & Showcase)
  const crystalPdpUrl = 'https://covertok.vercel.app/product.html?handle=crystal-studded-luxe-case-orange';
  console.log(`Navigating to ${crystalPdpUrl}...`);
  await page.goto(crystalPdpUrl, { waitUntil: 'networkidle2', timeout: 30000 });
  await new Promise(r => setTimeout(r, 2000));

  // Scroll to showcase section
  await page.evaluate(() => {
    const sc = document.querySelector('.pdp-showcase-section');
    if (sc) sc.scrollIntoView({ behavior: 'smooth' });
  });
  await new Promise(r => setTimeout(r, 1500));

  const showcaseShot = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_v28_showcase_audit.jpg';
  await page.screenshot({ path: showcaseShot, type: 'jpeg', quality: 90 });
  console.log(`Saved showcase audit to ${showcaseShot}`);

  // 3. Click 1st showcase card (Perspective 01 - Realistic Model) to inspect on main stage
  console.log('Clicking 1st showcase card (Perspective 01 - Model)...');
  await page.evaluate(() => {
    const items = document.querySelectorAll('.pdp-showcase-item');
    if (items.length > 0) items[0].click();
  });
  await new Promise(r => setTimeout(r, 1000));

  // Scroll back to main gallery stage
  await page.evaluate(() => {
    window.scrollTo({ top: 120, behavior: 'smooth' });
  });
  await new Promise(r => setTimeout(r, 1500));

  const mainStageShot = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_v28_main_stage_model_audit.jpg';
  await page.screenshot({ path: mainStageShot, type: 'jpeg', quality: 90 });
  console.log(`Saved main stage model audit to ${mainStageShot}`);

  await browser.close();
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
