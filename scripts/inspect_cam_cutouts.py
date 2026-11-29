from PIL import Image
import numpy as np

for i in range(8):
    im = Image.open(f'assets/products/9989730304298/white_{i}.png')
    # Check camera module area (top left, around x=200..500, y=100..400)
    w, h = im.size
    cam_crop = im.crop((int(w*0.25), int(h*0.1), int(w*0.5), int(h*0.35)))
    cam_crop.save(f'scripts/cam_w_{i}.jpg')
    print(f"Saved scripts/cam_w_{i}.jpg")
