const puppeteer = require('puppeteer');

(async () => {
  const browser = await puppeteer.launch({
    headless: false,
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    defaultViewport: { width: 1280, height: 800 },
    args: ['--window-size=1280,850', '--no-sandbox']
  });

  const page = await browser.newPage();
  console.log("Navigating to live catalog iphone-cases...");
  await page.goto('https://covertok.vercel.app/catalog.html?cat=iphone-cases&v=20261127_v41_swatch_fix', { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 2000));

  const cardsInfo = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.catalog-card')).map(card => {
      const title = (card.querySelector('.card-product-title')?.innerText || '').trim();
      const activeDot = card.querySelector('.color-dot.active');
      const allDots = Array.from(card.querySelectorAll('.color-dot')).map(d => ({
        title: d.getAttribute('title'),
        bg: d.style.backgroundColor
      }));
      const img = card.querySelector('.card-main-img')?.src;
      return { title, activeDot: activeDot?.getAttribute('title'), activeBg: activeDot?.style.backgroundColor, allDots, img };
    }).filter(c => c.title.includes('Bowknot') || c.title.includes('Plush Bear') || c.title.includes('Steel Blue'));
  });

  console.log('Cards Info in iphone-cases:', JSON.stringify(cardsInfo, null, 2));
  await page.screenshot({ path: 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_catalog_cases_verified.png' });

  await browser.close();
})();
