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

const PROMPT_FEATURE = `Now create a dynamic 3/4 angled product shot of this exact same iPhone 16 Pro in the transparent magnetic cosmic orange case:
- Dynamic 3/4 perspective showing the sleek side profile and rear backplate.
- Symmetrical metallic vibrant cosmic orange TPU bumper perimeter with knurled tactile grip on side rails and corner shock cushions.
- Raised metallic orange squircle camera bezel around the 3 iPhone lenses.
- Symmetrical straight top bumper with no gaps.
- 100% crystal-clear transparent polycarbonate backplate showing the Apple logo.
- Metallic cosmic orange circular MagSafe magnetic ring with thin silver accent ring and vertical alignment dash.
- Pure solid studio white background (#FFFFFF) with natural soft contact shadow.
- Absolutely clean commercial product photography, zero text overlays, zero labels, zero deformities.`;

(async () => {
  console.log('[PROMPT] Typing Feature 04 prompt...');

  const preCheck = await sendAction('eval', {
    fn: `() => {
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
        return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1000 && i.naturalHeight >= 1000);
      });
      return imgs.length;
    }`
  });
  const preCount = preCheck.result;

  await sendAction('eval', {
    fn: `(text) => {
      const box = document.querySelector("#prompt-textarea") || document.querySelector("div[contenteditable='true']");
      if (box) {
        box.focus();
        document.execCommand('selectAll', false, null);
        document.execCommand('delete', false, null);
        document.execCommand('insertText', false, text);
      }
    }`,
    args: [PROMPT_FEATURE]
  });

  await new Promise(r => setTimeout(r, 1500));

  await sendAction('eval', {
    fn: `() => {
      const btn = document.querySelector('button[aria-label="Send"], button[data-testid="send-button"]');
      if (btn) btn.click();
    }`
  });
  console.log('[SEND] Sent prompt.');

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
        const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
        const isLimit = alertEl && (alertEl.innerText.includes('limit') || alertEl.innerText.includes('try again'));
        return { generating: !!stop || creating, count: imgs.length, isLimit };
      }`
    });

    if (!status || !status.result) continue;
    if (status.result.isLimit) throw new Error('ChatGPT rate limit!');

    if (status.result.count > preCount && !status.result.generating) {
      console.log('Feature Image ready!');
      done = true;
      break;
    }
  }

  if (!done) {
    console.error('Timed out!');
    return;
  }

  const resImg = await sendAction('eval', {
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

  const tmpB64 = path.resolve('scripts/brand_new_feature_04.b64');
  fs.writeFileSync(tmpB64, resImg.result);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/04_feature.webp');
  const png = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/04_feature.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);
  console.log('SUCCESS! Showcase 04_feature updated!');
})();
