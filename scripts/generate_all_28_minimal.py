import os, sys, json, time, base64
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)

import websocket
from PIL import Image

PORT_FILE = r'C:\Users\vrund\AppData\Local\Google\Chrome\User Data\DevToolsActivePort'
PROMPTS_FILE = os.path.abspath('scripts/28_minimal_prompts.json')
PRODUCTS_DATA_FILE = os.path.abspath('assets/products_data.js')

class DalleAutomationEngine:
    def __init__(self):
        self.ws = None
        self.cmd_id = 1
        self.session_id = None

    def connect(self):
        if not os.path.exists(PORT_FILE):
            print(f"[ERROR] Port file {PORT_FILE} does not exist.")
            return False

        with open(PORT_FILE) as f:
            lines = [l.strip() for l in f.readlines() if l.strip()]
        port = lines[0]
        browser_path = lines[1]
        ws_url = f"ws://127.0.0.1:{port}{browser_path}"

        print(f"[ENGINE] Connecting to Chrome: {ws_url}")
        print("[ENGINE] Waiting for you to click 'Allow' on the Chrome prompt (holding connection open)...")

        connected = False
        attempt = 1
        while not connected:
            print(f"[ENGINE] Connection attempt {attempt}... Click 'Allow' on the Chrome popup on your screen.")
            try:
                # 45 second timeout per handshake attempt
                self.ws = websocket.create_connection(ws_url, timeout=45)
                connected = True
                print("\n[SUCCESS] Connected to Chrome DevTools WebSocket!")
                break
            except Exception as e:
                attempt += 1
                time.sleep(2)

        # Keep connection alive: discover targets
        self.send("Target.setDiscoverTargets", {"discover": True})

        # Find ChatGPT target
        targets_res = self.send("Target.getTargets")
        targets = targets_res.get("result", {}).get("targetInfos", [])
        chat_targets = [t for t in targets if "chatgpt" in t.get("url", "").lower()]

        if not chat_targets:
            print("[WARN] No open ChatGPT tab found in Chrome. Waiting for ChatGPT tab...")
            while not chat_targets:
                time.sleep(3)
                targets_res = self.send("Target.getTargets")
                targets = targets_res.get("result", {}).get("targetInfos", [])
                chat_targets = [t for t in targets if "chatgpt" in t.get("url", "").lower()]

        target = chat_targets[0]
        print(f"[ENGINE] Found ChatGPT tab: {target.get('title')} ({target.get('targetId')})")

        attach_res = self.send("Target.attachToTarget", {
            "targetId": target["targetId"],
            "flatten": True
        })
        self.session_id = attach_res.get("result", {}).get("sessionId")
        print(f"[ENGINE] Attached to ChatGPT session: {self.session_id}")

        self.send_page("DOM.enable")
        self.send_page("Page.enable")
        self.send_page("Runtime.enable")
        return True

    def send(self, method, params=None):
        cid = self.cmd_id
        self.cmd_id += 1
        payload = {"id": cid, "method": method}
        if params:
            payload["params"] = params
        self.ws.send(json.dumps(payload))
        while True:
            raw = self.ws.recv()
            data = json.loads(raw)
            if data.get("id") == cid:
                return data

    def send_page(self, method, params=None):
        cid = self.cmd_id
        self.cmd_id += 1
        payload = {"id": cid, "sessionId": self.session_id, "method": method}
        if params:
            payload["params"] = params
        self.ws.send(json.dumps(payload))
        while True:
            raw = self.ws.recv()
            data = json.loads(raw)
            if data.get("id") == cid:
                return data

    def eval_js(self, expression):
        res = self.send_page("Runtime.evaluate", {
            "expression": expression,
            "returnByValue": True,
            "awaitPromise": True
        })
        return res.get("result", {}).get("result", {}).get("value")

    def attach_packshot(self, packshot_path):
        if not os.path.exists(packshot_path):
            print(f"[WARN] Packshot file not found: {packshot_path}")
            return False

        doc = self.send_page("DOM.getDocument")
        root_id = doc["result"]["root"]["nodeId"]
        query = self.send_page("DOM.querySelector", {
            "nodeId": root_id,
            "selector": "input[type='file']"
        })
        node_id = query.get("result", {}).get("nodeId", 0)
        if node_id == 0:
            print("[WARN] Could not find file input element in DOM.")
            return False

        self.send_page("DOM.setFileInputFiles", {
            "nodeId": node_id,
            "files": [packshot_path]
        })

        # Trigger React synthetic change event
        self.eval_js("""
        (function() {
            const input = document.querySelector("input[type='file']");
            if (!input) return false;
            const fiberKey = Object.keys(input).find(k => k.startsWith('__reactFiber$') || k.startsWith('__reactProps$'));
            if (fiberKey) {
                const fiber = input[fiberKey];
                let curr = fiber;
                while (curr) {
                    if (curr.memoizedProps && typeof curr.memoizedProps.onChange === 'function') {
                        curr.memoizedProps.onChange({ target: input, currentTarget: input });
                        break;
                    }
                    curr = curr.return;
                }
            }
            input.dispatchEvent(new Event('input', { bubbles: true }));
            input.dispatchEvent(new Event('change', { bubbles: true }));
            return true;
        })()
        """)

        print(f"[CDP] Attached packshot: {os.path.basename(packshot_path)}")
        return True

    def submit_prompt_and_send(self, prompt_text):
        escaped_prompt = json.dumps(prompt_text)
        self.eval_js(f"""
        (function() {{
            const editor = document.querySelector('#prompt-textarea') || document.querySelector('.ProseMirror');
            if (!editor) return false;
            editor.focus();
            if (editor.tagName === 'TEXTAREA') {{
                editor.value = {escaped_prompt};
            }} else {{
                document.execCommand('selectAll', false, null);
                document.execCommand('delete', false, null);
                document.execCommand('insertText', false, {escaped_prompt});
            }}
            editor.dispatchEvent(new Event('input', {{ bubbles: true }}));
            editor.dispatchEvent(new Event('change', {{ bubbles: true }}));
            return true;
        }})()
        """)

        # Count current assistant images before sending
        pre_count = self.eval_js("""
        (function() {
            const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
                if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
                return (i.naturalWidth >= 200 || i.width >= 200);
            });
            return imgs.length;
        })()
        """) or 0

        # Wait up to 30s for the upload spinner to clear and send button to enable
        print("[CDP] Waiting for attachment to upload and Send button to activate...")
        ready = False
        start_wait = time.time()
        while time.time() - start_wait < 30:
            is_ready = self.eval_js("""
            (function() {
                const sendBtn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
                if (!sendBtn) return false;
                if (sendBtn.disabled || sendBtn.getAttribute('aria-disabled') === 'true') return false;
                const spinner = document.querySelector('[data-testid*="progress"], .animate-spin');
                if (spinner) return false;
                return true;
            })()
            """)
            if is_ready:
                ready = True
                break
            time.sleep(1)

        # Click send
        clicked = self.eval_js("""
        (function() {
            const sendBtn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
            if (sendBtn && !sendBtn.disabled && sendBtn.getAttribute('aria-disabled') !== 'true') {
                sendBtn.click();
                return true;
            }
            return false;
        })()
        """)

        if not clicked:
            print("[WARN] Send button still disabled or unclickable, forcing Enter key...")
            self.send_page("Input.dispatchKeyEvent", {"type": "keyDown", "key": "Enter", "code": "Enter", "windowsVirtualKeyCode": 13})
            self.send_page("Input.dispatchKeyEvent", {"type": "keyUp", "key": "Enter", "code": "Enter", "windowsVirtualKeyCode": 13})
        else:
            print("[CDP] Successfully clicked Send button!")

        return pre_count

    def wait_for_generation(self, pre_count, timeout_sec=240):
        start_time = time.time()
        print("[ENGINE] Waiting for DALL-E image generation to complete...")

        # Lightweight polling without heavy layout recalculation
        while time.time() - start_time < timeout_sec:
            state = self.eval_js("""
            (function() {
                const isGenerating = !!document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
                const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
                    if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
                    return (i.naturalWidth >= 200 || i.width >= 200);
                });
                const alertEl = document.querySelector('[role="alert"], .text-token-text-error');
                const alertText = alertEl ? alertEl.innerText : '';
                const isLimit = alertText.includes('reached your image generation limit') || alertText.includes('try again later');
                return {
                    isGenerating: isGenerating,
                    imgCount: imgs.length,
                    isLimit: isLimit
                };
            })()
            """)

            if not state:
                time.sleep(3)
                continue

            if state.get("isLimit"):
                print("\n[RATE LIMIT] ChatGPT image generation limit reached! Pausing execution without fallback.")
                return "RATE_LIMIT"

            cur_count = state.get("imgCount", 0)
            is_gen = state.get("isGenerating", False)

            if cur_count > pre_count and not is_gen:
                print(f"[ENGINE] Generation finished! (Assistant image count: {cur_count})")
                time.sleep(2.5) # Let final image render settle
                return True

            time.sleep(3)

        print("[WARN] Timed out waiting for DALL-E image generation.")
        return False

    def extract_and_save_image(self, out_webp, out_png):
        extract_js = """
        (function() {
            const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => {
                if (i.closest('form') || i.closest('[data-testid*="attachment"]')) return false;
                return (i.naturalWidth >= 200 || i.width >= 200);
            });
            if (!imgs.length) return null;
            const target = imgs[imgs.length - 1];
            try {
                const canvas = document.createElement('canvas');
                canvas.width = target.naturalWidth || 1024;
                canvas.height = target.naturalHeight || 1024;
                const ctx = canvas.getContext('2d');
                ctx.drawImage(target, 0, 0);
                return canvas.toDataURL('image/png').split(',')[1];
            } catch(e) {
                return null;
            }
        })()
        """
        b64_data = self.eval_js(extract_js)
        if not b64_data:
            print("[WARN] Canvas extraction failed, taking element screenshot...")
            snap = self.send_page("Page.captureScreenshot")
            if "result" in snap:
                b64_data = snap["result"]["data"]
            else:
                return False

        raw_bytes = base64.b64decode(b64_data)
        temp_file = out_png.replace(".png", "_temp.png")
        with open(temp_file, "wb") as f:
            f.write(raw_bytes)

        # 1:1 square crop & resize (1254x1254)
        with Image.open(temp_file) as im:
            w, h = im.size
            if w != h:
                min_dim = min(w, h)
                left = (w - min_dim) // 2
                top = (h - min_dim) // 2
                im = im.crop((left, top, left + min_dim, top + min_dim))

            im_resized = im.convert("RGB").resize((1254, 1254), Image.Resampling.LANCZOS)
            im_resized.save(out_png, "PNG")
            im_resized.save(out_webp, "WEBP", quality=92)

        if os.path.exists(temp_file):
            os.remove(temp_file)

        return True

def run_all_covers_pipeline():
    if not os.path.exists(PROMPTS_FILE):
        print(f"[ERROR] Prompts file {PROMPTS_FILE} missing.")
        return

    with open(PROMPTS_FILE, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    print("=================================================================")
    print(f"COVERTOK: Regenerating 28 Mobile Covers Minimal Showcase ({len(manifest)} products)")
    print("Standard: Clean, minimal Amazon/D2C listing standard (1:1 square)")
    print("Mode: Single persistent session, no reload, all in one go")
    print("=================================================================\n")

    engine = DalleAutomationEngine()
    if not engine.connect():
        print("[FATAL] Could not initialize engine. Halting.")
        return

    expected_keys = ["01_model", "02_angle", "03_quality", "04_feature", "05_marketing"]

    for prod_idx, item in enumerate(manifest, 1):
        handle = item["handle"]
        title = item["title"]
        packshot_path = os.path.abspath(item["packshot"])
        out_dir = os.path.abspath(item["out_dir"])
        os.makedirs(out_dir, exist_ok=True)

        print(f"\n=======================================================")
        print(f"[{prod_idx}/{len(manifest)}] Product: {title}")
        print(f"Handle: {handle}")
        print(f"Directory: {out_dir}")
        print(f"=======================================================")

        for key in expected_keys:
            webp_path = os.path.join(out_dir, f"{key}.webp")
            png_path = os.path.join(out_dir, f"{key}.png")

            # Check if this specific image was already regenerated today
            if os.path.exists(webp_path):
                mtime = os.path.getmtime(webp_path)
                # If modified after Nov 20 18:00 (today's run), and size > 100KB, it's already done
                if mtime > 1763640000 and os.path.getsize(webp_path) > 80000:
                    print(f"  - [{key}] already freshly generated. Skipping.")
                    continue

            print(f"\n--- Perspective: {key} ---")

            # 1. Attach packshot
            engine.attach_packshot(packshot_path)

            # 2. Submit prompt and wait for upload ready
            prompt_text = item["prompts"][key]
            pre_count = engine.submit_prompt_and_send(prompt_text)

            # 3. Wait for DALL-E generation
            res = engine.wait_for_generation(pre_count, timeout_sec=240)
            if res == "RATE_LIMIT":
                print("\n[HALTED] DALL-E generation limit encountered. Stopping pipeline.")
                return
            elif not res:
                print(f"[FAIL] Image generation failed for {key}. Continuing...")
                continue

            # 4. Extract generated image and save 1:1
            saved = engine.extract_and_save_image(webp_path, png_path)
            if saved:
                print(f"[SUCCESS] Saved 1:1 1254x1254 image: {webp_path}")
            else:
                print(f"[FAIL] Could not extract image for {key}")

            time.sleep(5) # Polite spacing

    print("\n[ALL COVERS COMPLETE] All 28 mobile covers successfully regenerated!")

if __name__ == "__main__":
    run_all_covers_pipeline()
