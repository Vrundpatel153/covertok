import os
from PIL import Image

airpod_dirs = [
    "assets/products/glow-sand-airpods-cases-playful-luminous",
    "assets/products/labubu-airpods-case--",
    "assets/products/silicone-airpods-cases-with-rope-strap-copy",
    "assets/products/title-butterfly-charm-airpods-case--copy",
    "assets/products/pearl-charm-bow-airpods-cases",
    "assets/products/pearl-charm-bow-airpods-cases--copy"
]

for ad in airpod_dirs:
    if os.path.exists(ad):
        print(f"\n=================== {ad} ===================")
        for root, dirs, files in os.walk(ad):
            for f in files:
                if f.endswith(('.webp', '.png', '.jpg')):
                    p = os.path.join(root, f)
                    rel = os.path.relpath(p, ad)
                    im = Image.open(p)
                    print(f"  {rel}: {im.size} {im.mode}")
