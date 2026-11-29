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

const PROMPT_BLUE = `Now create the exact same commercial studio packshot of this iPhone 16 Pro fitted inside this transparent MagSafe case, but with all the metallic orange accents replaced with rich metallic dark navy blue:
- Metallic dark navy blue perimeter bumper running continuously around all four edges and corners with symmetrical corner air-cushions.
- Straight, uniform horizontal dark blue bumper rail across the entire top edge.
- Raised metallic dark navy blue squircle camera protection bezel around the camera cutout at top-left.
- 100% crystal-clear transparent polycarbonate backplate showing the Apple iPhone matte rear glass and centered Apple logo.
- Symmetrical, centered metallic dark navy blue circular MagSafe magnetic ring with thin silver accent ring and magnetic vertical alignment dash below.
- Pure solid studio white background (#FFFFFF) with subtle soft contact shadow underneath the bottom edge.
- Keep the exact same 100% symmetrical, precision-molded commercial packshot layout.`;

(async () => {
  console.log('[PROMPT] Typing Dark Blue prompt...');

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
    args: [PROMPT_BLUE]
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
      console.log('Dark Blue Image ready!');
      done = true;
      break;
    }
  }

  if (!done) {
    console.error('Timed out waiting for dark blue image!');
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

  const tmpB64 = path.resolve('scripts/brand_new_blue.b64');
  fs.writeFileSync(tmpB64, resImg.result);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp');
  const png = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.png');
  const bareWebp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/02_packshot_bare.webp');
  const barePng = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/02_packshot_bare.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);
  execSync(`python "${pyScript}" "${tmpB64}" "${bareWebp}" "${barePng}"`);

  console.log('SUCCESS! Dark Blue packshots updated!');
})();
