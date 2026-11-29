const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function dump() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  console.log('Connecting to:', wsUrl);
  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (!chatPage) {
    console.log('No chatgpt page');
    await browser.disconnect();
    return;
  }

  await chatPage.screenshot({ path: 'scripts/chat_messages_dump.png' });
  console.log('Screenshot saved.');

  const result = await chatPage.evaluate(() => {
    const articles = Array.from(document.querySelectorAll('article, [data-message-author-role]'));
    return articles.slice(-6).map(a => {
      const role = a.getAttribute('data-message-author-role') || (a.querySelector('[data-message-author-role]')?.getAttribute('data-message-author-role'));
      const text = a.innerText.slice(0, 300);
      const allImgs = Array.from(a.querySelectorAll('img')).map(i => ({
        src: i.src ? i.src.slice(0, 100) : null,
        w: i.naturalWidth,
        h: i.naturalHeight,
        className: i.className
      }));
      return { role, text, allImgs };
    });
  });

  console.log('Last messages in chat:\n', JSON.stringify(result, null, 2));
  await browser.disconnect();
}

dump().catch(console.error);
