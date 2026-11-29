const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function checkButtons() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  await chatPage.focus('div.ProseMirror');
  await chatPage.keyboard.type('Test prompt text here');
  await new Promise(r => setTimeout(r, 1000));

  await chatPage.screenshot({ path: 'scripts/composer_with_text.png' });

  const btnList = await chatPage.evaluate(() => {
    // Look in the bottom container / footer / composer container
    const composer = document.querySelector('div.ProseMirror').closest('div:has(button)') || document.querySelector('form') || document.body;
    const buttons = Array.from(document.querySelectorAll('button')).map(b => ({
      text: b.innerText,
      ariaLabel: b.getAttribute('aria-label'),
      testId: b.getAttribute('data-testid'),
      title: b.getAttribute('title'),
      classes: b.className,
      rect: b.getBoundingClientRect()
    })).filter(b => b.rect.bottom > window.innerHeight - 200 && b.rect.width > 0);

    return buttons;
  });

  console.log('Buttons near bottom of screen:\n', JSON.stringify(btnList, null, 2));

  // Clear text
  await chatPage.keyboard.down('Control');
  await chatPage.keyboard.press('KeyA');
  await chatPage.keyboard.up('Control');
  await chatPage.keyboard.press('Backspace');

  await browser.disconnect();
}

checkButtons().catch(console.error);
