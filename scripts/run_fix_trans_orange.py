import sys
import time
from gen_helpers import send_action, eval_script, get_current_img_count, wait_for_generation, extract_latest_image

PROMPT = """Create a commercial e-commerce studio packshot of an iPhone 16 Pro fitted inside the phone case shown in the attached reference image.
- Perspective: Straight-on vertical rear view (perfect 90-degree front-facing rear packshot, centered, 1:1 square ratio).
- Bumper & Frame: Precision-molded metallic vibrant cosmic orange TPU bumper with chamfered edges, completely continuous and symmetrical around all four sides and rounded corners. Symmetrical corner shock-absorbing cushions on all 4 corners. Knurled tactile grip pattern along the middle lower side rails.
- Camera: Raised metallic cosmic orange camera bezel around the top-left camera cutout protecting the 3 iPhone camera lenses. Symmetrical and clean.
- Top Rail: Symmetrical, straight, uniform horizontal orange bumper across the top edge. STRICTLY NO diagonal bridges, NO asymmetrical holes, NO floating notches.
- Backplate: Pure 100% crystal-clear transparent polycarbonate backplate showing the authentic Apple iPhone rear matte glass and centered Apple logo.
- MagSafe Ring: Perfectly centered metallic cosmic orange circular MagSafe magnetic ring with thin silver accent ring, and a small vertical magnetic alignment dash below the ring.
- Background: Pure solid white studio background (#FFFFFF) with a soft, natural contact shadow directly beneath the bottom edge.
- Ultra-sharp commercial catalog product photography, high-end precision finish, zero defects."""

out_webp = "assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp"
out_png = "assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.png"

pre_count = get_current_img_count()
print(f"[START] Current assistant image count: {pre_count}")

# Reference image is already attached from the previous upload test!
# Type prompt and send
print("[PUPPETEER] Sending prompt to ChatGPT...")
res = send_action("type_and_send", text=PROMPT, submit=True)
print(f"[PUPPETEER] Send action response: {res}")

success = wait_for_generation(pre_count, timeout_sec=240)
if success:
    print("[SUCCESS] Generation finished! Extracting image...")
    extract_latest_image(out_png, out_webp)
    print("[DONE] Cosmic Orange packshot updated!")
else:
    print("[ERROR] Timed out waiting for generation.")
