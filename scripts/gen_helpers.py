import requests
import json
import time
import os
import base64
from PIL import Image

DAEMON_URL = "http://127.0.0.1:9333"

def send_action(action, **kwargs):
    payload = {"action": action, **kwargs}
    resp = requests.post(f"{DAEMON_URL}/action", json=payload, timeout=60)
    return resp.json()

def eval_script(js_code):
    resp = send_action("eval", fn=js_code)
    return resp.get("result")

def get_current_img_count():
    code = """() => {
        const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
            if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
            return (i.naturalWidth >= 200 || i.width >= 200);
        });
        return imgs.length;
    }"""
    return eval_script(code) or 0

def wait_for_generation(pre_count, timeout_sec=180):
    print(f"[WAIT] Waiting for generation (preCount={pre_count})...")
    start = time.time()
    while time.time() - start < timeout_sec:
        time.sleep(4)
        status_code = """() => {
            const stopBtn = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
            const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
                if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
                return (i.naturalWidth >= 200 || i.width >= 200);
            });
            const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
            const isLimit = alertEl && (alertEl.innerText.includes('limit') || alertEl.innerText.includes('try again'));
            return { generating: !!stopBtn, count: imgs.length, isLimit };
        }"""
        state = eval_script(status_code)
        if not state:
            continue
        if state.get("isLimit"):
            raise Exception("OpenAI Rate Limit hit!")
        count = state.get("count", 0)
        generating = state.get("generating", False)
        print(f"       Generating: {generating}, count: {count} (elapsed {int(time.time()-start)}s)")
        if count > pre_count and not generating:
            time.sleep(3)
            return True
    return False

def extract_latest_image(out_png, out_webp):
    extract_code = """() => {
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
    }"""
    b64 = eval_script(extract_code)
    if not b64:
        raise Exception("Failed to extract image base64")
    
    raw = base64.b64decode(b64)
    tmp_path = out_png + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(raw)
        
    with Image.open(tmp_path) as im:
        w, h = im.size
        if w != h:
            min_d = min(w, h)
            left = (w - min_d) // 2
            top = (h - min_d) // 2
            im = im.crop((left, top, left + min_d, top + min_d))
        im_resized = im.convert("RGB").resize((1254, 1254), Image.Resampling.LANCZOS)
        os.makedirs(os.path.dirname(out_png), exist_ok=True)
        im_resized.save(out_png, "PNG")
        im_resized.save(out_webp, "WEBP", quality=92)
        
    if os.path.exists(tmp_path):
        os.remove(tmp_path)
    print(f"[SAVED] {out_webp} ({os.path.getsize(out_webp)} bytes) and {out_png}")

print("Helper functions ready.")
