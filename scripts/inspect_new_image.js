const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function inspectNewImage() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  await chatPage.screenshot({ path: 'scripts/latest_generation_result.png' });
  console.log('Saved latest_generation_result.png');

  const imgData = await chatPage.evaluate(() => {
    // Find all images on the page
    const allImgs = Array.from(document.querySelectorAll('img')).map(img => {
      const rect = img.getBoundingClientRect();
      const parent = img.parentElement;
      return {
        src: img.src.slice(0, 80),
        naturalWidth: img.naturalWidth,
        naturalHeight: img.naturalHeight,
        width: rect.width,
        height: rect.height,
        alt: img.alt,
        classes: img.className,
        parentTag: parent ? parent.tagName : null,
        parentClasses: parent ? parent.className : null,
        closestArticle: !!img.closest('article'),
        closestAssistantRole: !!img.closest('[data-message-author-role="assistant"]')
      };
    }).filter(i => i.naturalWidth >= 200 || i.width >= 200);

    return allImgs;
  });

  console.log('Large images found on page:\n', JSON.stringify(imgData, null, 2));

  await browser.disconnect();
}

inspectNewImage().catch(console.error);
