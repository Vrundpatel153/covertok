const http = require('http');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

async function sendAction(action, payload = {}) {
  return new Promise((resolve, reject) => {
    const req = http.request('http://127.0.0.1:9333/action', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' }
    }, res => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve(JSON.parse(data)));
    });
    req.on('error', reject);
    req.write(JSON.stringify({ action, ...payload }));
    req.end();
  });
}

(async () => {
  console.log('Extracting 4th generated image canvas (Marketing 05)...');
  const resImg = await sendAction('eval', {
    fn: `() => {
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
        return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1000 && i.naturalHeight >= 1000);
      });
      if (!imgs.length) return null;
      const target = imgs[imgs.length - 1]; // last image
      const canvas = document.createElement('canvas');
      canvas.width = target.naturalWidth;
      canvas.height = target.naturalHeight;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(target, 0, 0);
      return canvas.toDataURL('image/png').split(',')[1];
    }`
  });

  if (!resImg.result) {
    console.error('Failed to extract canvas base64!');
    return;
  }

  const tmpB64 = path.resolve('scripts/brand_new_marketing_05.b64');
  fs.writeFileSync(tmpB64, resImg.result);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/05_marketing.webp');
  const png = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/05_marketing.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);
  console.log('SUCCESS! Showcase 05_marketing updated!');
})();
