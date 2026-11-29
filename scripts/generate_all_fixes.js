const http = require('http');
const path = require('path');
const fs = require('fs');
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

const TASKS = [
  {
    name: 'Cosmic Orange - Transparent Magnetic Case',
    ref: path.resolve('scripts/refs/ref_trans_orange.jpg'),
    prompt: `Commercial studio packshot of an iPhone 16 Pro fitted inside the transparent magnetic case shown in the reference image.
- Perspective: Straight-on vertical rear packshot view (perfect 90-degree rear view, 1:1 square composition, centered).
- Case details: Metallic vibrant cosmic orange TPU bumper perimeter, precision-molded with chamfered edges and symmetrical shock cushions on all four corners. Symmetrical, continuous horizontal orange bumper rail across the top edge. Symmetrical squircle camera cutout at top-left with raised metallic orange protective bezel.
- Backplate: 100% crystal-clear transparent polycarbonate backplate showing the authentic Apple iPhone matte rear glass and Apple logo.
- MagSafe: Symmetrical, centered circular metallic cosmic orange MagSafe magnetic ring with thin silver accent ring and magnetic vertical alignment dash below.
- Background: Pure solid studio white background (#FFFFFF) with subtle soft contact shadow underneath the bottom edge.
- Flawless commercial product photography, ultra-sharp precision details, zero deformities, zero glitches.`,
    targets: [
      {
        webp: 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp',
        png: 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.png'
      },
      {
        webp: 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.webp',
        png: 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.png'
      }
    ]
  },
  {
    name: 'Dark Blue - Transparent Magnetic Case',
    ref: path.resolve('scripts/refs/ref_trans_blue.jpg'),
    prompt: `Commercial studio packshot of an iPhone 16 Pro fitted inside the transparent magnetic case shown in the reference image, in rich metallic dark navy blue.
- Perspective: Straight-on vertical rear packshot view (perfect 90-degree rear view, 1:1 square composition, centered).
- Case details: Metallic dark navy blue TPU bumper perimeter, precision-molded with chamfered edges and symmetrical shock cushions on all four corners. Symmetrical, continuous horizontal dark blue bumper rail across the top edge. Symmetrical squircle camera cutout at top-left with raised metallic dark blue protective bezel.
- Backplate: 100% crystal-clear transparent polycarbonate backplate showing the authentic Apple iPhone matte rear glass and Apple logo.
- MagSafe: Symmetrical, centered circular metallic dark navy blue MagSafe magnetic ring with thin silver accent ring and magnetic vertical alignment dash below.
- Background: Pure solid studio white background (#FFFFFF) with subtle soft contact shadow underneath the bottom edge.
- Flawless commercial product photography, ultra-sharp precision details, zero deformities, zero glitches.`,
    targets: [
      {
        webp: 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp',
        png: 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.png'
      },
      {
        webp: 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/02_packshot_bare.webp',
        png: 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/02_packshot_bare.png'
      }
    ]
  },
  {
    name: 'Cosmic Orange - Aluminium Frame Transparent Case',
    ref: path.resolve('scripts/refs/ref_alum_blue.jpg'),
    prompt: `Commercial studio packshot of an iPhone 16 Pro fitted inside the aluminium frame transparent case shown in the reference, but with the aluminium frame and camera island in metallic vibrant cosmic orange.
- Perspective: Straight-on vertical rear packshot view (perfect 90-degree rear view, 1:1 square composition, centered).
- Case details: Metallic vibrant cosmic orange CNC-machined aluminium perimeter bumper frame with screw accents and raised metallic orange protective camera island cover around the camera lenses.
- Backplate: Pure frosted crystal-clear transparent glass/polycarbonate backplate showing the phone body and centered Apple logo through the clear backplate.
- Background: Pure solid studio white background (#FFFFFF) with subtle soft contact shadow underneath the bottom edge.
- Flawless commercial product photography, ultra-sharp precision finish, zero defects.`,
    targets: [
      {
        webp: 'assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.webp',
        png: 'assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.png'
      }
    ]
  }
];

async function runPipeline() {
  console.log(`Starting Generation Pipeline for ${TASKS.length} packshot fixes...`);

  for (let t = 0; t < TASKS.length; t++) {
    const task = TASKS[t];
    console.log(`\n=============================================================`);
    console.log(`[TASK ${t + 1}/${TASKS.length}] ${task.name}`);
    console.log(`=============================================================`);

    // 1. Get initial assistant image count
    const preCount = await evalScript(`() => {
      const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
        if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
        return (i.naturalWidth >= 200 || i.width >= 200);
      });
      return imgs.length;
    }`);
    console.log(`[STATE] Assistant image count before generation: ${preCount}`);

    // 2. Check if reference already attached; if not, upload
    const hasAttachment = await evalScript(`() => {
      const form = document.querySelector('form');
      return form ? Array.from(form.querySelectorAll('[data-testid*="attachment"], [aria-label*="Remove"]')).length > 0 : false;
    }`);

    if (!hasAttachment) {
      console.log(`[UPLOAD] Uploading reference: ${path.basename(task.ref)}`);
      await sendAction('upload', { filePath: task.ref });
      await new Promise(r => setTimeout(r, 2500));
    } else {
      console.log(`[UPLOAD] Reference already attached in composer.`);
    }

    // 3. Insert prompt text into composer
    console.log(`[PROMPT] Inserting prompt text...`);
    await evalScript(`(text) => {
      const box = document.querySelector("#prompt-textarea") || document.querySelector("div[contenteditable='true']");
      if (box) {
        box.focus();
        document.execCommand('selectAll', false, null);
        document.execCommand('delete', false, null);
        document.execCommand('insertText', false, text);
      }
    }`, [task.prompt]);

    await new Promise(r => setTimeout(r, 1500));

    // 4. Click Send button
    console.log(`[SEND] Clicking Send button...`);
    const clickResult = await evalScript(`() => {
      const btn = document.querySelector('button[aria-label="Send"], button[data-testid="send-button"]');
      if (btn && !btn.disabled && btn.getAttribute('aria-disabled') !== 'true') {
        btn.click();
        return true;
      }
      return false;
    }`);
    console.log(`[SEND] Clicked Send: ${clickResult}`);

    if (!clickResult) {
      console.log(`[WARN] Send button was not ready, retrying with click in 2s...`);
      await new Promise(r => setTimeout(r, 2000));
      await evalScript(`() => {
        const btn = document.querySelector('button[aria-label="Send"], button[data-testid="send-button"]');
        if (btn) btn.click();
      }`);
    }

    // 5. Wait for generation to complete
    console.log(`[WAIT] Waiting for DALL-E generation to finish...`);
    const startTime = Date.now();
    let generated = false;

    while (Date.now() - startTime < 240000) {
      await new Promise(r => setTimeout(r, 4000));
      const status = await evalScript(`() => {
        const stop = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
        const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
          if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
          return (i.naturalWidth >= 200 || i.width >= 200);
        });
        const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
        const isLimit = alertEl && (alertEl.innerText.includes('limit') || alertEl.innerText.includes('try again'));
        return { generating: !!stop, count: imgs.length, isLimit };
      }`);

      if (!status) continue;
      if (status.isLimit) {
        throw new Error('ChatGPT Rate Limit Encountered!');
      }

      console.log(`       [${Math.round((Date.now() - startTime) / 1000)}s] Generating: ${status.generating}, images: ${status.count}`);

      if (status.count > preCount && !status.generating) {
        console.log(`[SUCCESS] New image detected! Count: ${status.count}`);
        await new Promise(r => setTimeout(r, 3000));
        generated = true;
        break;
      }
    }

    if (!generated) {
      console.error(`[TIMEOUT] Generation timed out for ${task.name}`);
      continue;
    }

    // 6. Extract the generated image base64
    console.log(`[EXTRACT] Extracting image canvas data...`);
    const b64Data = await evalScript(`() => {
      const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
        if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
        return (i.naturalWidth >= 200 || i.width >= 200);
      });
      if (!imgs.length) return null;
      const target = imgs[imgs.length - 1];
      const canvas = document.createElement('canvas');
      canvas.width = target.naturalWidth || 1024;
      canvas.height = target.naturalHeight || 1024;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(target, 0, 0);
      return canvas.toDataURL('image/png').split(',')[1];
    }`);

    if (!b64Data) {
      console.error(`[ERROR] Failed to extract canvas base64`);
      continue;
    }

    // 7. Save to target paths
    const tmpB64 = path.resolve(`scripts/_tmp_gen_${t}.b64`);
    fs.writeFileSync(tmpB64, b64Data);

    const pyScript = path.resolve('scripts/save_square_image.py');
    for (const tgt of task.targets) {
      const absWebp = path.resolve(tgt.webp);
      const absPng = path.resolve(tgt.png);
      execSync(`python "${pyScript}" "${tmpB64}" "${absWebp}" "${absPng}"`);
      console.log(`[SAVED] -> ${tgt.webp}`);
    }

    if (fs.existsSync(tmpB64)) fs.unlinkSync(tmpB64);

    // 8. Polite cooling delay between items
    if (t < TASKS.length - 1) {
      console.log(`[COOLING] Waiting 18s before next task...`);
      await new Promise(r => setTimeout(r, 18000));
    }
  }

  console.log(`\n=============================================================`);
  console.log(`[PIPELINE COMPLETE] All requested packshot fixes finished!`);
  console.log(`=============================================================\n`);
}

runPipeline().catch(console.error);
