from PIL import Image
import numpy as np

for name, p in [
    ('luxury_steel_blue', 'assets/products/luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain/steel-blue/01_packshot.webp'),
    ('silver3d_copy', 'assets/products/silver-3d-love-heart-phone-case-copy/espresso-brown/01_packshot.webp')
]:
    im = Image.open(p).convert('RGB')
    arr = np.array(im)
    w, h = im.size
    print(f"=== {name} ===")
    # Find bounding box
    non_white = (arr[:,:,0] < 240) | (arr[:,:,1] < 240) | (arr[:,:,2] < 240)
    y, x = np.where(non_white)
    print(f"Bounds: x=[{x.min()}, {x.max()}], y=[{y.min()}, {y.max()}]")
