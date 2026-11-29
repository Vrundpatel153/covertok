const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function inspectLastImage() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  const imgInfo = await chatPage.evaluate(() => {
    const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
      // Exclude small icons, avatars, etc.
      return i.naturalWidth >= 200 || i.width >= 200;
    });

    return imgs.map(i => ({
      src: i.src ? i.src.slice(0, 100) : null,
      naturalWidth: i.naturalWidth,
      naturalHeight: i.naturalHeight,
      alt: i.alt,
      closestRole: i.closest('[data-message-author-role]') ? i.closest('[data-message-author-role]').getAttribute('data-message-author-role') : null,
      parentClass: i.parentElement ? i.parentElement.className : null
    }));
  });

  console.log('Image elements on page:\n', JSON.stringify(imgInfo, null, 2));
  await browser.disconnect();
}

inspectLastImage().catch(console.error);
