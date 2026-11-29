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

  // Inspect composer elements
  const info = await chatPage.evaluate(() => {
    const textarea = document.querySelector('#prompt-textarea') || document.querySelector('div[contenteditable="true"]');
    const buttons = Array.from(document.querySelectorAll('button')).map(b => ({
      testId: b.getAttribute('data-testid'),
      ariaLabel: b.getAttribute('aria-label'),
      text: b.innerText,
      disabled: b.disabled || b.getAttribute('aria-disabled') === 'true',
      classes: b.className
    })).filter(b => b.testId || b.ariaLabel);

    return {
      hasTextarea: !!textarea,
      textareaValue: textarea ? (textarea.value || textarea.innerText) : null,
      buttons: buttons.slice(-10) // last 10 buttons near composer
    };
  });

  console.log('Composer info:\n', JSON.stringify(info, null, 2));

  // Try to submit: click send button or press Enter in textarea
  console.log('Attempting to press Enter in textarea...');
  const textareaEl = await chatPage.$('#prompt-textarea, div[contenteditable="true"]');
  if (textareaEl) {
    await textareaEl.focus();
    await chatPage.keyboard.press('Enter');
    console.log('Pressed Enter!');
  }

  // Also check if any send button can be clicked
  await chatPage.evaluate(() => {
    const btn = document.querySelector('button[data-testid="send-button"], button[data-testid="composer-send-button"], button[aria-label="Send prompt"], button[aria-label="Send message"]');
    if (btn && !btn.disabled) {
      btn.click();
      console.log('Clicked send button directly!');
    }
  });

  // Wait 3 seconds and take screenshot
  await new Promise(r => setTimeout(r, 3000));
  await chatPage.screenshot({ path: 'scripts/after_send_attempt.png' });
  console.log('Saved screenshot to scripts/after_send_attempt.png');

  await browser.disconnect();
}

main().catch(console.error);

