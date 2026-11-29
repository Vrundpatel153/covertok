const http = require('http');

const req = http.request('http://127.0.0.1:9333/action', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' }
}, res => {
  let data = '';
  res.on('data', chunk => data += chunk);
  res.on('end', () => console.log('Images:', JSON.parse(data).result));
});

const code = `() => {
  const imgs = Array.from(document.querySelectorAll('img')).map(i => ({
    src: i.src.substring(0, 80),
    alt: i.alt,
    w: i.naturalWidth,
    h: i.naturalHeight,
    parentClass: i.parentElement ? i.parentElement.className : '',
    article: !!i.closest('article'),
    authorRole: i.closest('[data-message-author-role]') ? i.closest('[data-message-author-role]').getAttribute('data-message-author-role') : null
  }));
  return imgs;
}`;

req.write(JSON.stringify({ action: 'eval', fn: code }));
req.end();
