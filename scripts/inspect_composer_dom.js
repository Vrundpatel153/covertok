const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function inspectComposer() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  const details = await chatPage.evaluate(() => {
    // Find all buttons in or around the form
    const form = document.querySelector('form');
    const formButtons = form ? Array.from(form.querySelectorAll('button')).map(b => ({
      text: b.innerText,
      ariaLabel: b.getAttribute('aria-label'),
      testId: b.getAttribute('data-testid'),
      className: b.className
    })) : [];

    // Find all images or thumbnails in the composer
    const composerAttachments = form ? Array.from(form.querySelectorAll('img, [data-testid*="attachment"]')).map(el => ({
      tagName: el.tagName,
      src: el.src ? el.src.slice(0, 50) : null,
      parentHtml: el.parentElement ? el.parentElement.outerHTML.slice(0, 150) : null
    })) : [];

    // Check textarea/editor
    const editor = document.querySelector('#prompt-textarea');

    return {
      formButtons,
      attachmentCount: composerAttachments.length,
      composerAttachments: composerAttachments.slice(0, 5),
      editorText: editor ? editor.innerText.slice(0, 100) : null
    };
  });

  console.log('Composer inspection:', JSON.stringify(details, null, 2));
  await browser.disconnect();
}

inspectComposer().catch(console.error);
