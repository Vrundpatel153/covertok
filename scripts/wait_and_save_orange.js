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
  console.log('Waiting for image creation to complete...');
  const start = Date.now();
  let done = false;

  while (Date.now() - start < 180000) {
    await new Promise(r => setTimeout(r, 4000));
    const status = await sendAction('eval', {
      fn: `() => {
        const stop = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
        const creating = document.body.innerText.includes('Creating image');
        const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
          return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1000 && i.naturalHeight >= 1000);
        });
        return { generating: !!stop || creating, count: imgs.length };
      }`
    });

    console.log(`[${Math.round((Date.now() - start)/1000)}s] generating: ${status.result.generating}, count: ${status.result.count}`);

    if (status.result.count > 0 && !status.result.generating) {
      console.log('Image ready!');
      done = true;
      break;
    }
  }

  if (!done) {
    console.error('Timed out waiting for image!');
    return;
  }

  // Extract
  console.log('Extracting image canvas...');
  const res = await sendAction('eval', {
    fn: `() => {
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
        return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1000 && i.naturalHeight >= 1000);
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
    console.error('Failed to extract canvas base64!');
    return;
  }

  const tmpB64 = path.resolve('scripts/brand_new_orange.b64');
  fs.writeFileSync(tmpB64, res.result);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp');
  const png = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.png');
  const bareWebp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.webp');
  const barePng = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);
  execSync(`python "${pyScript}" "${tmpB64}" "${bareWebp}" "${barePng}"`);

  console.log('SUCCESS! Cosmic Orange packshots updated from clean new chat!');
})();
