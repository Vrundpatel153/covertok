import os
import numpy as np
from PIL import Image

paths = [
    'assets/products/pearl-charm-bow-airpods-cases/classic-white/01_packshot.webp',
    'assets/products/pearl-charm-bow-airpods-cases/sweet-pink/01_packshot.webp'
]

for p in paths:
    im = Image.open(p).convert('RGBA')
    arr = np.array(im)
    h, w, c = arr.shape
    
    # Bounding box of product
    rgb = arr[:, :, :3]
    alpha = arr[:, :, 3]
    is_prod = (alpha > 10) & ((rgb[:, :, 0] < 248) | (rgb[:, :, 1] < 248) | (rgb[:, :, 2] < 248))
    coords = np.argwhere(is_prod)
    y0, x0 = coords.min(axis=0)
    y1, x1 = coords.max(axis=0) + 1
    
    prod_crop = im.crop((x0, y0, x1, y1))
    pw, ph = prod_crop.size
    
    # Target height with 50px padding top and bottom:
    target_max_dim = 1024 - 100 # 924
    scale = min(target_max_dim / pw, target_max_dim / ph)
    new_w = int(pw * scale)
    new_h = int(ph * scale)
    
    prod_scaled = prod_crop.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # New centered 1024x1024 canvas
    new_canvas = Image.new('RGBA', (1024, 1024), (255, 255, 255, 255))
    paste_x = (1024 - new_w) // 2
    paste_y = (1024 - new_h) // 2
    new_canvas.paste(prod_scaled, (paste_x, paste_y), prod_scaled)
    
    res = new_canvas.convert('RGB')
    res.save(p.replace('.webp', '.png'))
    res.save(p, quality=92, method=6)
    print(f"Fixed {p}: centered with {paste_x}px X and {paste_y}px Y padding!")
