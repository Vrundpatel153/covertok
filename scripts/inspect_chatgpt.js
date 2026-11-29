const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function inspect() {
  const lines = fs.readFileSync('C:\\Users\\vrund\\AppData\\Local\\Google\\Chrome\\User Data\\DevToolsActivePort', 'utf-8').split(/\r?\n/).filter(l => l.trim());
  const wsUrl = `ws://127.0.0.1:${lines[0]}${lines[1]}`;

  console.log('Connecting to Chrome DevTools at:', wsUrl);
  console.log('Waiting up to 120 seconds if Allow prompt appears...');

  const browser = await puppeteer.connect({
    browserWSEndpoint: wsUrl,
    defaultViewport: null,
    protocolTimeout: 120000
  });

  console.log('Connected successfully!');
  const pages = await browser.pages();
  console.log(`Open pages count: ${pages.length}`);

  for (let i = 0; i < pages.length; i++) {
    const p = pages[i];
    console.log(`[Page ${i}] ${await p.title()} - ${p.url()}`);
  }

  const chatPage = pages.find(p => p.url().includes('chatgpt.com'));
  if (chatPage) {
    console.log('\nFound ChatGPT page!');
    console.log('URL:', chatPage.url());
    console.log('Title:', await chatPage.title());

    // Check last message or composer state
    const info = await chatPage.evaluate(() => {
      const msgs = document.querySelectorAll('[data-message-author-role]');
      const lastMsg = msgs[msgs.length - 1];
      const composer = document.querySelector('#prompt-textarea');
      const sendBtn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
      const stopBtn = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
      return {
        messageCount: msgs.length,
        lastRole: lastMsg ? lastMsg.getAttribute('data-message-author-role') : null,
        lastText: lastMsg ? lastMsg.innerText.slice(0, 200) : null,
        composerText: composer ? composer.innerText.slice(0, 200) : null,
        isGenerating: !!stopBtn,
        sendDisabled: sendBtn ? (sendBtn.disabled || sendBtn.getAttribute('aria-disabled') === 'true') : null
      };
    });

    console.log('ChatGPT state:', JSON.stringify(info, null, 2));

    await chatPage.screenshot({ path: 'scripts/chatgpt_current_state.png' });
    console.log('Saved screenshot to scripts/chatgpt_current_state.png');
  } else {
    console.log('No ChatGPT tab found among open pages.');
  }

  await browser.disconnect();
}

inspect().catch(err => {
  console.error('Inspect error:', err.message);
});
