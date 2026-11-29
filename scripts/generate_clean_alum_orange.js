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

const PROMPT_ALUM = `Now create a commercial studio packshot of an iPhone 16 Pro fitted inside the aluminium frame transparent case in vibrant metallic cosmic orange:
- View: Front-facing vertical straight-on rear packshot view (perfect 90-degree rear view, 1:1 square composition, centered).
- Outer Frame: CNC-machined metallic vibrant cosmic orange aircraft-grade aluminium perimeter bumper with subtle industrial screw accents and an orange aluminium camera island protective cover enclosing the lenses.
- Backplate: Pure frosted crystal-clear transparent glass backplate showing the iPhone body and centered Apple logo clearly visible through the transparent glass backplate.
- Background: Pure solid white studio background (#FFFFFF) with subtle soft contact shadow underneath the bottom edge.
- Flawless commercial product photography, ultra-sharp focus, symmetrical finish, zero defects.`;

(async () => {
  console.log('[PROMPT] Typing Aluminium Orange prompt...');

  // 1. Count existing generated images
  const preCheck = await sendAction('eval', {
    fn: `() => {
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
        return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1000 && i.naturalHeight >= 1000);
      });
      return imgs.length;
    }`
  });
  const preCount = preCheck.result;
  console.log(`[STATE] Current images: ${preCount}`);

  // 2. Insert prompt text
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
    args: [PROMPT_ALUM]
  });

  await new Promise(r => setTimeout(r, 1500));

  // 3. Click Send
  console.log('[SEND] Clicking Send...');
  const res = await sendAction('eval', {
    fn: `() => {
      const btn = document.querySelector('button[aria-label="Send"], button[data-testid="send-button"]');
      if (btn) {
        btn.click();
        return true;
      }
      return false;
    }`
  });
  console.log('Send clicked:', res.result);

  // 4. Wait for generation
  console.log('[WAIT] Waiting for DALL-E generation...');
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

    console.log(`       [${Math.round((Date.now() - start)/1000)}s] generating: ${status.result.generating}, count: ${status.result.count}`);

    if (status.result.count > preCount && !status.result.generating) {
      console.log('Aluminium Orange Image ready!');
      done = true;
      break;
    }
  }

  if (!done) {
    console.error('Timed out waiting for aluminium orange image!');
    return;
  }

  // 5. Extract canvas
  console.log('[EXTRACT] Extracting canvas data...');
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

  if (!resImg.result) {
    console.error('Failed to extract canvas base64!');
    return;
  }

  const tmpB64 = path.resolve('scripts/brand_new_alum_orange.b64');
  fs.writeFileSync(tmpB64, resImg.result);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.webp');
  const png = path.resolve('assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);

  console.log('SUCCESS! Aluminium Orange packshot updated!');
})();
