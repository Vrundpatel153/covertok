const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function inspectChat() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222' });
  const pages = await browser.pages();
  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));

  if (!chatPage) {
    console.error('No ChatGPT page found!');
    await browser.disconnect();
    return;
  }

  console.log('Found ChatGPT page! URL:', chatPage.url());
  await chatPage.bringToFront();

  // Take screenshot of ChatGPT tab
  await chatPage.screenshot({ path: 'scripts/chatgpt_live_tab.png' });
  console.log('Saved screenshot to scripts/chatgpt_live_tab.png');

  // Check state of prompt textarea and send button
  const state = await chatPage.evaluate(() => {
    const textarea = document.querySelector('#prompt-textarea') || document.querySelector('div[contenteditable="true"]');
    const sendBtn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
    const fileInput = document.querySelector('input[type="file"]');
    return {
      title: document.title,
      url: window.location.href,
      hasTextarea: !!textarea,
      textareaTag: textarea ? textarea.tagName : null,
      hasSendBtn: !!sendBtn,
      sendDisabled: sendBtn ? sendBtn.disabled : null,
      hasFileInput: !!fileInput
    };
  });

  console.log('ChatGPT state:', JSON.stringify(state, null, 2));
  await browser.disconnect();
}

inspectChat().catch(err => console.error('Error:', err));
