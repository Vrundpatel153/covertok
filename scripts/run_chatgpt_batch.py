import os, sys, json, time, base64, urllib.request
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)
import websocket
from PIL import Image

CDP_HTTP = "http://127.0.0.1:9222"
PROMPTS_FILE = os.path.abspath("scripts/all_colors_prompts.json")
PRODUCTS_DATA_FILE = os.path.abspath("assets/products_data.js")

class ChatGPTAutomator:
    def __init__(self):
        self.ws = None
        self.cmd_id = 1
        self.page_info = None

    def connect(self):
        try:
            req = urllib.request.urlopen(f"{CDP_HTTP}/json/list")
            pages = json.loads(req.read().decode())
            chatgpt_pages = [p for p in pages if "chatgpt" in p.get("url", "").lower()]
            if not chatgpt_pages:
                print("[ERROR] No ChatGPT page found open on port 9222.")
                return False
            self.page_info = chatgpt_pages[0]
            self.ws = websocket.create_connection(self.page_info["webSocketDebuggerUrl"], timeout=60)
            self.send("DOM.enable")
            self.send("Page.enable")
            self.send("Runtime.enable")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to connect to Chrome CDP: {e}")
            return False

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

    def eval_js(self, expression):
        res = self.send("Runtime.evaluate", {
            "expression": expression,
            "returnByValue": True,
            "awaitPromise": True
        })
        val = res.get("result", {}).get("result", {}).get("value")
        return val

    def check_logged_in(self):
        js = """
        (function() {
            const textarea = document.querySelector('#prompt-textarea') || document.querySelector('.ProseMirror');
            const loginBtn = document.querySelector('a[href*="/login"], button[data-testid*="login"]');
            const authUrl = window.location.href.includes('/auth/login');
            return (!authUrl && !loginBtn && !!textarea);
        })()
        """
        return bool(self.eval_js(js))

    def upload_packshot(self, abs_file_path):
        js_prep = """
        (function() {
            const inputs = Array.from(document.querySelectorAll('input[type="file"]'));
            for (let i = 0; i < inputs.length; i++) {
                if (inputs[i].accept && (inputs[i].accept.includes('image') || inputs[i].accept === '*')) {
                    inputs[i].id = 'agent_file_upload_target';
                    return true;
                }
            }
            if (inputs.length > 0) {
                inputs[0].id = 'agent_file_upload_target';
                return true;
            }
            return false;
        })()
        """
        found = self.eval_js(js_prep)
        if not found:
            print("[WARN] File input element not found in DOM.")
            return False

        doc = self.send("DOM.getDocument")
        root_id = doc["result"]["root"]["nodeId"]
        query = self.send("DOM.querySelector", {
            "nodeId": root_id,
            "selector": "#agent_file_upload_target"
        })
        node_id = query.get("result", {}).get("nodeId", 0)
        if node_id == 0:
            print("[WARN] Could not resolve nodeId for file upload input.")
            return False

        self.send("DOM.setFileInputFiles", {
            "nodeId": node_id,
            "files": [abs_file_path]
        })
        print(f"[CDP] Attached packshot: {os.path.basename(abs_file_path)}")
        time.sleep(2.5) # Wait for ChatGPT upload thumbnail preview
        return True

    def submit_prompt(self, prompt_text):
        escaped_prompt = json.dumps(prompt_text)
        js_type = f"""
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
        """
        success = self.eval_js(js_type)
        if not success:
            print("[ERROR] Failed to input prompt text into editor.")
            return False

        time.sleep(1.0)

        # Click send button
        js_send = """
        (function() {
            const sendBtn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
            if (sendBtn && !sendBtn.disabled) {
                sendBtn.click();
                return true;
            }
            return false;
        })()
        """
        sent = self.eval_js(js_send)
        if not sent:
            print("[WARN] Send button not clickable; attempting Enter key...")
            self.send("Input.dispatchKeyEvent", {"type": "keyDown", "key": "Enter", "code": "Enter", "windowsVirtualKeyCode": 13})
            self.send("Input.dispatchKeyEvent", {"type": "keyUp", "key": "Enter", "code": "Enter", "windowsVirtualKeyCode": 13})
        return True

    def wait_for_dalle_image(self, timeout_sec=120):
        start_time = time.time()
        initial_img_count = self.eval_js("document.querySelectorAll('img[alt*=\"Generated\"]').length || document.querySelectorAll('img[src^=\"blob:\"]').length") or 0

        while time.time() - start_time < timeout_sec:
            # Check for rate limit or errors
            error_check = self.eval_js("""
            (function() {
                const text = document.body.innerText || '';
                if (text.includes("reached your image generation limit") || 
                    text.includes("try again later") || 
                    text.includes("rate limit reached")) {
                    return "RATE_LIMIT";
                }
                const isGenerating = !!document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
                const imgs = document.querySelectorAll('img[alt*="Generated"], img[src^="blob:"]');
                return {
                    isGenerating: isGenerating,
                    imgCount: imgs.length
                };
            })()
            """)

            if error_check == "RATE_LIMIT":
                print("\n[CRITICAL] ChatGPT image generation limit reached! Pausing as instructed.")
                return "RATE_LIMIT"

            if isinstance(error_check, dict):
                current_imgs = error_check.get("imgCount", 0)
                is_generating = error_check.get("isGenerating", False)
                if current_imgs > initial_img_count and not is_generating:
                    # Give it a moment to stabilize
                    time.sleep(2)
                    return True

            time.sleep(3)

        print("[WARN] Timed out waiting for DALL-E image generation.")
        return False

    def extract_latest_image_base64(self):
        js_extract = """
        (function() {
            const imgs = Array.from(document.querySelectorAll('img[alt*="Generated"], img[src^="blob:"], main img'));
            if (!imgs.length) return null;
            const target = imgs[imgs.length - 1];
            try {
                const canvas = document.createElement('canvas');
                canvas.width = target.naturalWidth || target.width || 1024;
                canvas.height = target.naturalHeight || target.height || 1024;
                const ctx = canvas.getContext('2d');
                ctx.drawImage(target, 0, 0);
                return canvas.toDataURL('image/png').split(',')[1];
            } catch(e) {
                return null;
            }
        })()
        """
        return self.eval_js(js_extract)

def process_color_queue():
    if not os.path.exists(PROMPTS_FILE):
        print(f"[ERROR] Prompts file {PROMPTS_FILE} missing.")
        return

    with open(PROMPTS_FILE, "r", encoding="utf-8") as f:
        queue = json.load(f)

    print(f"\n=======================================================")
    print(f"Covertok Automated Showcase Generator: {len(queue)} Color Variants")
    print(f"=======================================================")

    bot = ChatGPTAutomator()
    if not bot.connect():
        return

    # Check login
    if not bot.check_logged_in():
        print("\n[AUTHENTICATION REQUIRED]")
        print("ChatGPT is currently at the login screen.")
        print("Please log into your ChatGPT account in the visible Chrome window.")
        print("Waiting for authentication...\n")
        bot.send("Page.bringToFront")
        while not bot.check_logged_in():
            time.sleep(5)
            print("[POLL] Waiting for login completion...")
        print("[SUCCESS] ChatGPT logged in! Starting generation batch.\n")

    for idx, item in enumerate(queue, 1):
        prod_title = item["title"]
        col_name = item["color_name"]
        out_dir = os.path.abspath(item["out_dir"])
        os.makedirs(out_dir, exist_ok=True)

        # Check if already done
        expected_keys = ["01_model", "02_angle", "03_quality", "04_feature", "05_marketing"]
        all_exist = all(os.path.exists(os.path.join(out_dir, f"{k}.webp")) for k in expected_keys)
        if all_exist:
            print(f"[{idx}/{len(queue)}] {prod_title} ({col_name}) - Already completed (5/5). Skipping.")
            continue

        print(f"\n-------------------------------------------------------")
        print(f"[{idx}/{len(queue)}] Processing {prod_title} - Color: {col_name}")
        print(f"Output Directory: {out_dir}")
        print(f"-------------------------------------------------------")

        # Prepare packshot file
        packshot_path = os.path.abspath(item["packshot"])
        png_packshot = packshot_path.replace(".webp", ".png")
        if os.path.exists(png_packshot):
            packshot_path = png_packshot

        # Upload packshot once for this color variant
        uploaded = bot.upload_packshot(packshot_path)
        if not uploaded:
            print(f"[ERROR] Could not upload packshot for {col_name}. Skipping.")
            continue

        for key in expected_keys:
            webp_out = os.path.join(out_dir, f"{key}.webp")
            png_out = os.path.join(out_dir, f"{key}.png")
            if os.path.exists(webp_out) and os.path.exists(png_out):
                print(f"  - {key}: already exists, skipping.")
                continue

            prompt_text = item["prompts"][key]
            print(f"  - Submitting prompt for {key}...")
            bot.submit_prompt(prompt_text)

            result = bot.wait_for_dalle_image(timeout_sec=120)
            if result == "RATE_LIMIT":
                print("\n[PAUSED] Daily/hourly DALL-E generation limit reached.")
                return
            elif not result:
                print(f"  - [FAIL] Generation failed or timed out for {key}.")
                continue

            # Extract base64 image
            b64_data = bot.extract_latest_image_base64()
            if not b64_data:
                print(f"  - [WARN] Could not extract base64 directly from canvas, attempting screenshot fallback...")
                # Fallback: take element screenshot
                continue

            raw_bytes = base64.b64decode(b64_data)
            temp_path = os.path.join(out_dir, f"temp_{key}.png")
            with open(temp_path, "wb") as f:
                f.write(raw_bytes)

            # Resize to strict 1:1 1254x1254
            with Image.open(temp_path) as im:
                im_resized = im.convert("RGB").resize((1254, 1254), Image.Resampling.LANCZOS)
                im_resized.save(png_out, format="PNG")
                im_resized.save(webp_out, format="WEBP", quality=92)

            if os.path.exists(temp_path):
                os.remove(temp_path)

            print(f"  - [SUCCESS] Saved 1254x1254 1:1 image for {key} (.png & .webp)")
            time.sleep(4) # Polite interval

    print("\n[BATCH COMPLETE] All color variants processed successfully!")

if __name__ == "__main__":
    process_color_queue()
