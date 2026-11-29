const http = require('http');

const req = http.request('http://127.0.0.1:9333/action', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' }
}, res => {
  let data = '';
  res.on('data', chunk => data += chunk);
  res.on('end', () => console.log('Buttons:', JSON.parse(data).result));
});

const code = `() => {
  const form = document.querySelector('form');
  if (!form) return 'No form found';
  const buttons = Array.from(form.querySelectorAll('button')).map(b => ({
    label: b.getAttribute('aria-label'),
    testId: b.getAttribute('data-testid'),
    text: b.innerText,
    disabled: b.disabled || b.getAttribute('aria-disabled'),
    classes: b.className
  }));
  return buttons;
}`;

req.write(JSON.stringify({ action: 'eval', fn: code }));
req.end();
