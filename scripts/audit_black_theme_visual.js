const puppeteer = require('puppeteer-core');
const fs = require('fs');

const CHROME_EXE = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';

async function main() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_EXE,
    headless: false,
    userDataDir: 'C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\AutomationData',
    defaultViewport: { width: 1440, height: 900 },
    args: ['--no-first-run', '--no-default-browser-check', '--disable-session-crashed-bubble']
  });

  const page = await browser.newPage();

  try {
    // 1. Homepage top + mid + trust
    await page.goto('http://127.0.0.1:8080/index.html', { waitUntil: 'domcontentloaded', timeout: 30000 });
    await new Promise(r => setTimeout(r, 2500));
    await page.screenshot({ path: 'scripts/audit_home_top.png' });

    await page.evaluate(() => window.scrollTo({ top: 1500, behavior: 'smooth' }));
    await new Promise(r => setTimeout(r, 900));
    await page.screenshot({ path: 'scripts/audit_home_mid.png' });

    await page.evaluate(() => window.scrollTo({ top: document.body.scrollHeight - 1600, behavior: 'smooth' }));
    await new Promise(r => setTimeout(r, 900));
    await page.screenshot({ path: 'scripts/audit_home_trust.png' });

    // 2. Collections
    await page.goto('http://127.0.0.1:8080/collections.html', { waitUntil: 'domcontentloaded', timeout: 30000 });
    await new Promise(r => setTimeout(r, 2000));
    await page.screenshot({ path: 'scripts/audit_collections.png' });

    // 3. PDP + Urgency Stock + Trust + Cart Drawer
    await page.goto('http://127.0.0.1:8080/product.html?handle=crystal-studded-luxe-case-orange', { waitUntil: 'domcontentloaded', timeout: 30000 });
    await new Promise(r => setTimeout(r, 2000));
    await page.screenshot({ path: 'scripts/audit_pdp.png' });

    // Click Add to Cart or Open Cart Drawer to verify bundle progress bar & cart UI
    await page.evaluate(() => {
      const btn = document.querySelector('#pdpAddCartBtn, .pdp-atc-btn, #headerCartBtn, .cart-icon-btn');
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 1200));
    await page.screenshot({ path: 'scripts/audit_cart.png' });

    // 4. Combo page
    await page.goto('http://127.0.0.1:8080/combo.html', { waitUntil: 'domcontentloaded', timeout: 30000 });
    await new Promise(r => setTimeout(r, 2000));
    await page.screenshot({ path: 'scripts/audit_combo.png' });

    console.log('Visual audit screenshots captured cleanly!');
  } finally {
    await browser.close();
  }
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
