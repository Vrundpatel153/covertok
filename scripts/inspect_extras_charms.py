from PIL import Image
import os

check_list = [
    "assets/products/pink-beaded-heart-phone-charm/extra/01_extra.webp",
    "assets/products/pink-beaded-heart-phone-charm/extra/02_extra.webp",
    "assets/products/pink-beaded-heart-phone-charm/extra/03_extra.webp",
    "assets/products/pastel-beaded-phone-charm/extra/01_extra.webp",
    "assets/products/pastel-beaded-phone-charm/extra/02_extra.webp",
    "assets/products/crystal-beaded-phone-charm/extra/01_extra.webp",
    "assets/products/crystal-butterfly-beaded-phone-charm/extra/01_extra.webp"
]

for p in check_list:
    if os.path.exists(p):
        im = Image.open(p)
        print(f"{p}: {im.size} {im.mode}")
    else:
        print(f"MISSING: {p}")
