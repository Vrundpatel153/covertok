const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function checkScreen() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (chatPage) {
    await chatPage.screenshot({ path: 'scripts/what_is_happening.png' });
    console.log('Saved screenshot to scripts/what_is_happening.png');

    const info = await chatPage.evaluate(() => {
      const msgs = Array.from(document.querySelectorAll('[data-message-author-role]')).map(m => ({
        role: m.getAttribute('data-message-author-role'),
        text: m.innerText.slice(0, 300),
        imgs: Array.from(m.querySelectorAll('img')).map(i => ({ src: i.src ? i.src.slice(0, 100) : null, w: i.naturalWidth, h: i.naturalHeight }))
      }));
      const composer = document.querySelector('div.ProseMirror');
      return {
        messageCount: msgs.length,
        last3Msgs: msgs.slice(-3),
        composerText: composer ? composer.innerText.slice(0, 100) : null
      };
    });

    console.log('Chat state:', JSON.stringify(info, null, 2));
  } else {
    console.log('No chat page found.');
  }

  await browser.disconnect();
}

checkScreen().catch(console.error);
