from PIL import Image
import os

charm_dirs = [
    "assets/products/pink-beaded-heart-phone-charm",
    "assets/products/pastel-beaded-phone-charm",
    "assets/products/crystal-beaded-phone-charm",
    "assets/products/crystal-butterfly-beaded-phone-charm/blush-butterfly"
]

for cd in charm_dirs:
    if os.path.exists(cd):
        print(f"=== {cd} ===")
        for f in os.listdir(cd):
            if f.endswith(('.webp', '.png', '.jpg')):
                p = os.path.join(cd, f)
                im = Image.open(p)
                print(f"  {f}: {im.size} {im.mode}")
