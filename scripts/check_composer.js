const http = require('http');

const req = http.request('http://127.0.0.1:9333/action', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' }
}, res => {
  let data = '';
  res.on('data', chunk => data += chunk);
  res.on('end', () => console.log('Composer check:', JSON.parse(data).result));
});

const code = `() => {
  const box = document.querySelector("#prompt-textarea") || document.querySelector("div[contenteditable='true']");
  const btn = document.querySelector("button[data-testid='send-button'], button[aria-label='Send prompt']");
  const attachments = Array.from(document.querySelectorAll("[data-testid*='attachment'], [class*='attachment']")).length;
  return {
    boxText: box ? (box.innerText || box.value) : null,
    btnDisabled: btn ? (btn.disabled || btn.getAttribute('aria-disabled') === 'true') : null,
    hasBtn: !!btn,
    attachments
  };
}`;

req.write(JSON.stringify({ action: 'eval', fn: code }));
req.end();
