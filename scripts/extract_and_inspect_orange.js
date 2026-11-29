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
  // Extract base64 of the last generated image
  console.log('Extracting canvas of the last generated image...');
  const res = await sendAction('eval', {
    fn: `() => {
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
        return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1024 && i.naturalHeight >= 1024);
      });
      if (!imgs.length) return null;
      const target = imgs[imgs.length - 1];
      const canvas = document.createElement('canvas');
      canvas.width = target.naturalWidth;
      canvas.height = target.naturalHeight;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(target, 0, 0);
      return canvas.toDataURL('image/png').split(',')[1];
    }`
  });

  if (!res.result) {
    console.error('Failed to extract image!');
    return;
  }

  const tmpB64 = path.resolve('scripts/extracted_orange.b64');
  fs.writeFileSync(tmpB64, res.result);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp');
  const png = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.png');
  const bareWebp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.webp');
  const barePng = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);
  execSync(`python "${pyScript}" "${tmpB64}" "${bareWebp}" "${barePng}"`);

  console.log('Saved cosmic orange packshots successfully!');
})();
