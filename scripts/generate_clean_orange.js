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
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          reject(new Error(`Failed to parse response: ${data}`));
        }
      });
    });
    req.on('error', reject);
    req.write(JSON.stringify({ action, ...payload }));
    req.end();
  });
}

async function evalScript(fnCode, args = []) {
  const resp = await sendAction('eval', { fn: fnCode, args });
  return resp.result;
}

const PROMPT_ORANGE = `Commercial studio packshot of an iPhone 16 Pro fitted inside a premium shockproof transparent MagSafe case with metallic cosmic orange accents:
- View: Straight-on vertical rear packshot view, perfectly centered, 1:1 square composition.
- Outer Bumper: Precision metallic vibrant cosmic orange TPU bumper running continuously around all 4 sides and rounded corners of the phone. Symmetrical air-cushion corner bumpers on all four corners. Straight, uniform horizontal orange bumper rail across the entire top edge.
- Camera Cutout: Clean top-left rounded square (squircle) camera cutout with a raised metallic cosmic orange camera protection bezel around the iPhone 3 camera lenses. Symmetrical and flush.
- Backplate: 100% crystal-clear transparent polycarbonate backplate showing the natural iPhone matte rear glass and centered Apple logo.
- MagSafe Ring: Symmetrical, centered metallic cosmic orange circular MagSafe magnetic ring with thin silver accent ring and a small magnetic vertical alignment dash below the ring.
- Background: Pure solid studio white background (#FFFFFF) with subtle soft contact shadow underneath the bottom edge.
- Flawless commercial catalog product photography, ultra-sharp precision finish, 100% symmetrical, zero deformities, zero glitches.`;

async function main() {
  console.log('[PROMPT] Clearing composer and typing new Cosmic Orange prompt...');

  // 1. Remove any existing attachment by clicking the remove button if present
  await evalScript(`() => {
    const removeBtn = document.querySelector('button[aria-label*="Remove"]');
    if (removeBtn) removeBtn.click();
  }`);

  await new Promise(r => setTimeout(r, 1000));

  // 2. Count existing generated images
  const preCount = await evalScript(`() => {
    const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
      return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1024 && i.naturalHeight >= 1024);
    });
    return imgs.length;
  }`);
  console.log(`[STATE] Existing generated images: ${preCount}`);

  // 3. Insert prompt text
  await evalScript(`(text) => {
    const box = document.querySelector("#prompt-textarea") || document.querySelector("div[contenteditable='true']");
    if (box) {
      box.focus();
      document.execCommand('selectAll', false, null);
      document.execCommand('delete', false, null);
      document.execCommand('insertText', false, text);
    }
  }`, [PROMPT_ORANGE]);

  await new Promise(r => setTimeout(r, 1500));

  // 4. Click Send button
  console.log('[SEND] Clicking Send button...');
  const clicked = await evalScript(`() => {
    const btn = document.querySelector('button[aria-label="Send"], button[data-testid="send-button"]');
    if (btn && !btn.disabled && btn.getAttribute('aria-disabled') !== 'true') {
      btn.click();
      return true;
    }
    return false;
  }`);
  console.log(`[SEND] Clicked: ${clicked}`);

  if (!clicked) {
    console.error('Could not click send button!');
    return;
  }

  // 5. Wait for generation to finish
  console.log('[WAIT] Waiting for generation...');
  const start = Date.now();
  let generated = false;

  while (Date.now() - start < 180000) {
    await new Promise(r => setTimeout(r, 4000));
    const status = await evalScript(`() => {
      const stop = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
      const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
        return (i.alt && i.alt.includes('Generated image')) || (i.naturalWidth >= 1024 && i.naturalHeight >= 1024);
      });
      const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
      const isLimit = alertEl && (alertEl.innerText.includes('limit') || alertEl.innerText.includes('try again'));
      return { generating: !!stop, count: imgs.length, isLimit };
    }`);

    if (!status) continue;
    if (status.isLimit) throw new Error('ChatGPT rate limit!');

    console.log(`       [${Math.round((Date.now() - start)/1000)}s] Generating: ${status.generating}, images: ${status.count}`);

    if (status.count > preCount && !status.generating) {
      console.log(`[SUCCESS] New image generated! Total: ${status.count}`);
      await new Promise(r => setTimeout(r, 3000));
      generated = true;
      break;
    }
  }

  if (!generated) {
    console.error('Generation timed out!');
    return;
  }

  // 6. Extract canvas
  console.log('[EXTRACT] Extracting canvas data...');
  const b64 = await evalScript(`() => {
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
  }`);

  if (!b64) {
    console.error('Failed to extract canvas base64!');
    return;
  }

  const tmpB64 = path.resolve('scripts/new_orange.b64');
  fs.writeFileSync(tmpB64, b64);

  const pyScript = path.resolve('scripts/save_square_image.py');
  const webp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp');
  const png = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.png');
  const bareWebp = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.webp');
  const barePng = path.resolve('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.png');

  execSync(`python "${pyScript}" "${tmpB64}" "${webp}" "${png}"`);
  execSync(`python "${pyScript}" "${tmpB64}" "${bareWebp}" "${barePng}"`);

  console.log('[DONE] Cosmic Orange packshot regenerated and saved!');
}

main().catch(console.error);
