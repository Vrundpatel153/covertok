import os
import glob
from PIL import Image

dirs = [
    'assets/products/transparent-magnetic-wireless-charging-case',
    'assets/products/pearl-charm-bow-airpods-cases',
    'assets/products/glow-sand-airpods-cases-playful-luminous',
    'assets/products/crystal-beaded-phone-charm',
    'assets/products/crystal-butterfly-beaded-phone-charm'
]

for d in dirs:
    print(f"\n=== DIRECTORY: {d} ===")
    if not os.path.exists(d):
        print("  DOES NOT EXIST!")
        continue
    files = glob.glob(f"{d}/**/*.*", recursive=True)
    for f in sorted(files):
        if any(f.lower().endswith(ext) for ext in ['.webp', '.png', '.jpg', '.jpeg']):
            try:
                im = Image.open(f)
                print(f"  {f} | {im.size} | {im.mode}")
            except Exception as e:
                print(f"  {f} | ERROR: {e}")
