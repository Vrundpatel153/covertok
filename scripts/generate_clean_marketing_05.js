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

const PROMPT_MARKETING = `Now create an overhead editorial lifestyle flatlay photograph of this exact same iPhone 16 Pro in the transparent magnetic cosmic orange case:
- Curated luxury desk flatlay with warm morning window sunlight and soft architectural shadows.
- Elegant minimal props: Apple Watch with matching orange loop band, sleek aluminum ballpoint pen, open textured notebook edge.
- The phone is the hero product, resting flat, showing the clean rectangular orange bumper, MagSafe ring, and clear backplate.
- Absolutely clean commercial lifestyle photography, zero text overlays, zero graphics.`;

(async () => {
  console.log('[PROMPT] Typing Marketing 05 prompt...');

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
    args: [PROMPT_MARKETING]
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
      console.log('Marketing Image ready!');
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

  const tmpB64 = path.resolve('scripts/brand_new_marketing_05.b64');
  fs.writeFileSync(tmpB64, resImg.result);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/05_marketing.webp');
  const png = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/05_marketing.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);
  console.log('SUCCESS! Showcase 05_marketing updated!');
})();
