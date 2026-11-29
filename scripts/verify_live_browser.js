const puppeteer = require('puppeteer');

(async () => {
  const browser = await puppeteer.launch({
    headless: false,
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    defaultViewport: { width: 1280, height: 800 },
    args: ['--window-size=1280,850', '--no-sandbox']
  });

  const page = await browser.newPage();

  // 1. Verify Catalog Cards
  console.log("Navigating to live catalog...");
  await page.goto('https://covertok.vercel.app/catalog.html?cat=all&v=20261127_v41_swatch_fix', { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 2000));

  const catalogResults = await page.evaluate(() => {
    const cards = Array.from(document.querySelectorAll('.catalog-card'));
    let bowknot = null;
    let bear = null;
    let steel = null;

    cards.forEach(card => {
      const title = (card.querySelector('.card-product-title')?.innerText || '').trim();
      const activeDot = card.querySelector('.color-dot.active');
      const allDots = Array.from(card.querySelectorAll('.color-dot')).map(d => ({
        title: d.getAttribute('title'),
        bg: d.style.backgroundColor
      }));
      const img = card.querySelector('.card-main-img')?.src;

      if (title.includes('Bowknot')) {
        bowknot = { title, activeColor: activeDot?.getAttribute('title'), activeBg: activeDot?.style.backgroundColor, allDots, img };
      }
      if (title.includes('Cute Plush Bear')) {
        bear = { title, activeColor: activeDot?.getAttribute('title'), activeBg: activeDot?.style.backgroundColor, allDots, img };
      }
      if (title.includes('Steel Blue Heart')) {
        steel = { title, activeColor: activeDot?.getAttribute('title'), activeBg: activeDot?.style.backgroundColor, allDots, img };
      }
    });

    return { bowknot, bear, steel };
  });

  console.log('Catalog Results:', JSON.stringify(catalogResults, null, 2));
  await page.screenshot({ path: 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_catalog_verified.png' });

  // 2. Verify Bowknot PDP
  console.log("\nNavigating to Bowknot PDP...");
  await page.goto('https://covertok.vercel.app/product.html?handle=premium-bowknot-phone-case-with-detachable-pearl-bracelet&v=20261127_v41_swatch_fix', { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 2000));

  const bowknotPDP = await page.evaluate(() => {
    const colorLabel = document.getElementById('selectedColorLabel')?.innerText;
    const activeSwatch = document.querySelector('.pdp-color-swatch.active');
    const activeColor = activeSwatch?.getAttribute('data-color');
    const mainImg = document.getElementById('pdpMainImg')?.src;
    return { colorLabel, activeColor, mainImg };
  });
  console.log('Bowknot PDP Initial:', JSON.stringify(bowknotPDP, null, 2));

  // Click Black swatch
  await page.evaluate(() => {
    const blackBtn = document.querySelector(".pdp-color-swatch[data-color='Black']");
    if (blackBtn) blackBtn.click();
  });
  await new Promise(r => setTimeout(r, 1000));

  const bowknotPDPBlack = await page.evaluate(() => {
    const colorLabel = document.getElementById('selectedColorLabel')?.innerText;
    const activeSwatch = document.querySelector('.pdp-color-swatch.active');
    const activeColor = activeSwatch?.getAttribute('data-color');
    const mainImg = document.getElementById('pdpMainImg')?.src;
    return { colorLabel, activeColor, mainImg };
  });
  console.log('Bowknot PDP After Clicking Black:', JSON.stringify(bowknotPDPBlack, null, 2));
  await page.screenshot({ path: 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_pdp_bowknot_black_verified.png' });

  // 3. Verify Plush Bear PDP
  console.log("\nNavigating to Plush Bear PDP...");
  await page.goto('https://covertok.vercel.app/product.html?handle=luxury-quilted-crossbody-wallet-phone-case-copy-1&v=20261127_v41_swatch_fix', { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 2000));

  const bearPDP = await page.evaluate(() => {
    const colorLabel = document.getElementById('selectedColorLabel')?.innerText;
    const activeSwatch = document.querySelector('.pdp-color-swatch.active');
    const activeColor = activeSwatch?.getAttribute('data-color');
    const mainImg = document.getElementById('pdpMainImg')?.src;
    return { colorLabel, activeColor, mainImg };
  });
  console.log('Plush Bear PDP Initial:', JSON.stringify(bearPDP, null, 2));

  // Click Black swatch
  await page.evaluate(() => {
    const blackBtn = document.querySelector(".pdp-color-swatch[data-color='Black']");
    if (blackBtn) blackBtn.click();
  });
  await new Promise(r => setTimeout(r, 1000));

  const bearPDPBlack = await page.evaluate(() => {
    const colorLabel = document.getElementById('selectedColorLabel')?.innerText;
    const activeSwatch = document.querySelector('.pdp-color-swatch.active');
    const activeColor = activeSwatch?.getAttribute('data-color');
    const mainImg = document.getElementById('pdpMainImg')?.src;
    return { colorLabel, activeColor, mainImg };
  });
  console.log('Plush Bear PDP After Clicking Black:', JSON.stringify(bearPDPBlack, null, 2));
  await page.screenshot({ path: 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_pdp_bear_black_verified.png' });

  await browser.close();
  console.log("\nAll live verifications successfully completed!");
})();
