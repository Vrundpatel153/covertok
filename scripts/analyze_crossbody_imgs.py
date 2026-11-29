import os
from PIL import Image

def analyze_img(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    # sample corners and center
    tl = im.getpixel((5, 5))
    tr = im.getpixel((w - 6, 5))
    bl = im.getpixel((5, h - 6))
    br = im.getpixel((w - 6, h - 6))
    c = im.getpixel((w // 2, h // 2))
    return f"size: {w}x{h}, corners: {tl}, {tr}, {bl}, {br}, center: {c}"

base = "assets/products/luxury-crossbody-wallet-phone-case"
for color in ["beige", "black", "espresso-brown"]:
    p = os.path.join(base, color, "01_packshot.webp")
    if os.path.exists(p):
        print(f"{color}/01_packshot.webp -> {analyze_img(p)}")

for f in sorted(os.listdir(os.path.join(base, "extra"))):
    p = os.path.join(base, "extra", f)
    print(f"extra/{f} -> {analyze_img(p)}")
