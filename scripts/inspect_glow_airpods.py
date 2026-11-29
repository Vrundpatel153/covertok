import os
from PIL import Image

base = "assets/products/glow-sand-airpods-cases-playful-luminous"
for color in os.listdir(base):
    color_dir = os.path.join(base, color)
    if os.path.isdir(color_dir) and color != "extra":
        print(f"Color: {color}")
        for f in os.listdir(color_dir):
            if f.endswith(('.webp', '.png', '.jpg')):
                fp = os.path.join(color_dir, f)
                im = Image.open(fp)
                print(f"  {f}: size={im.size}, mode={im.mode}")
