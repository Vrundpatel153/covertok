const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  let browser;
  // Connect over CDP to live visible Chrome
  const ports = [9222, 27610];
  for (const port of ports) {
    try {
      browser = await chromium.connectOverCDP(`http://127.0.0.1:${port}`);
      console.log(`Connected to visible Chrome on port ${port}`);
      break;
    } catch (e) {
      // try next
    }
  }

  if (!browser) {
    console.log('Spawning visible Chrome on WinSta0\\Default...');
    browser = await chromium.launch({
      headless: false,
      args: ['--remote-debugging-port=9222']
    });
  }

  const context = browser.contexts()[0] || await browser.newContext();
  const page = await context.newPage();
  await page.setViewportSize({ width: 1440, height: 900 });

  console.log('1. Verifying Transparent Magnetic Wireless Charging Case...');
  await page.goto('https://covertok.vercel.app/product.html?handle=transparent-magnetic-wireless-charging-phone-case', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1000);
  await page.screenshot({ path: 'scripts/live_verify_transparent_magnetic.png' });

  console.log('2. Verifying Cute Plush Bear Black Swatch...');
  await page.goto('https://covertok.vercel.app/product.html?handle=luxury-quilted-crossbody-wallet-phone-case-copy-1', { waitUntil: 'networkidle' });
  await page.waitForTimeout(800);
  // Click Black swatch
  const bearBlackSwatch = await page.$('.pdp-color-swatch[data-color*="Black" i]');
  if (bearBlackSwatch) {
    await bearBlackSwatch.click();
    await page.waitForTimeout(600);
  }
  await page.screenshot({ path: 'scripts/live_verify_bear_black.png' });

  console.log('3. Verifying Premium Bowknot Black Swatch...');
  await page.goto('https://covertok.vercel.app/product.html?handle=premium-bowknot-phone-case-with-detachable-pearl-bracelet', { waitUntil: 'networkidle' });
  await page.waitForTimeout(800);
  // Click Black swatch
  const bowknotBlackSwatch = await page.$('.pdp-color-swatch[data-color*="Black" i]');
  if (bowknotBlackSwatch) {
    await bowknotBlackSwatch.click();
    await page.waitForTimeout(600);
  }
  await page.screenshot({ path: 'scripts/live_verify_bowknot_black.png' });

  console.log('4. Verifying Crystal Butterfly Beaded Charm Gallery Thumbnails...');
  await page.goto('https://covertok.vercel.app/product.html?handle=crystal-butterfly-beaded-phone-charm', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1000);
  const thumbsCount = await page.$$eval('.pdp-vthumb', el => el.length);
  console.log(`Crystal Butterfly PDP thumbnails count: ${thumbsCount}`);
  await page.screenshot({ path: 'scripts/live_verify_butterfly_charm.png' });

  console.log('5. Verifying Glow In The Dark Sand AirPods Cases Chain...');
  await page.goto('https://covertok.vercel.app/product.html?handle=glow-sand-airpods-cases-playful-luminous', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1000);
  await page.screenshot({ path: 'scripts/live_verify_glow_airpods.png' });

  console.log('6. Verifying Single-Color Swatches on Catalog Cards...');
  await page.goto('https://covertok.vercel.app/catalog.html?cat=iphone-cases', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1200);
  const singleColorPalettes = await page.$$eval('.catalog-card .product-color-palette', el => el.length);
  console.log(`Total color palettes rendered on catalog cards: ${singleColorPalettes}`);
  await page.screenshot({ path: 'scripts/live_verify_catalog_swatches.png' });

  console.log('All live verifications completed successfully!');
  process.exit(0);
})();
