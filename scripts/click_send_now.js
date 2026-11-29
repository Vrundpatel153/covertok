const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function main() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;
  console.log('Connecting to:', wsUrl);

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (!chatPage) {
    console.error('No ChatGPT page found!');
    await browser.disconnect();
    return;
  }

  console.log('Found ChatGPT page:', chatPage.url());
  await chatPage.bringToFront();

  // Focus textarea and press Enter
  console.log('Focusing textarea and pressing Enter...');
  const textarea = await chatPage.$('#prompt-textarea, div[contenteditable="true"]');
  if (textarea) {
    await textarea.focus();
    await chatPage.keyboard.press('Enter');
    console.log('Pressed Enter via keyboard!');
  }

  // Also trigger mousedown/mouseup/click on orange send button
  await chatPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    for (const b of btns) {
      const label = (b.getAttribute('aria-label') || '').toLowerCase();
      const testid = (b.getAttribute('data-testid') || '').toLowerCase();
      if (label.includes('send') || testid.includes('send') || b.className.includes('bg-white') || b.className.includes('bg-token')) {
        if (!b.disabled && b.getAttribute('aria-disabled') !== 'true') {
          console.log('Triggering button click on:', b);
          b.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }));
          b.dispatchEvent(new MouseEvent('mousedown', { bubbles: true }));
          b.dispatchEvent(new MouseEvent('mouseup', { bubbles: true }));
          b.click();
        }
      }
    }
  });

  await new Promise(r => setTimeout(r, 4000));
  await chatPage.screenshot({ path: 'scripts/latest_after_send.png' });
  console.log('Saved screenshot to scripts/latest_after_send.png');

  await browser.disconnect();
}

main().catch(console.error);

