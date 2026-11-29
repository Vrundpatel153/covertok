const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function run() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (chatPage) {
    console.log('Current URL:', chatPage.url());
    console.log('Current Title:', await chatPage.title());
    await chatPage.screenshot({ path: 'scripts/chatgpt_after_reload.png' });
    console.log('Saved screenshot to scripts/chatgpt_after_reload.png');

    const state = await chatPage.evaluate(() => {
      const promptEl = document.querySelector('#prompt-textarea');
      const editables = document.querySelectorAll('[contenteditable="true"]');
      const textareas = document.querySelectorAll('textarea');
      const buttons = Array.from(document.querySelectorAll('button')).map(b => b.innerText || b.getAttribute('aria-label') || b.getAttribute('data-testid'));
      return {
        hasPromptEl: !!promptEl,
        editablesCount: editables.length,
        textareasCount: textareas.length,
        buttons: buttons.filter(Boolean).slice(0, 20)
      };
    });
    console.log('Page state:', JSON.stringify(state, null, 2));
  } else {
    console.log('No chatgpt page found');
  }

  await browser.disconnect();
}

run().catch(console.error);
