import os
from PIL import Image
import numpy as np

for i in range(1, 7):
    p = f'assets/products/crystal-beaded-phone-charm/extra/0{i}_extra.webp'
    im = Image.open(p).convert('RGB')
    arr = np.array(im)
    h, w, _ = arr.shape
    
    # Non white bbox
    non_white = (arr < 248).any(axis=2)
    cols = np.where(non_white.sum(axis=0) > 5)[0]
    rows = np.where(non_white.sum(axis=1) > 5)[0]
    
    if len(cols) and len(rows):
        x1, x2 = cols[0], cols[-1]
        y1, y2 = rows[0], rows[-1]
        print(f"0{i}_extra: bbox=[{x1}, {y1}, {x2}, {y2}] size={w}x{h} pads=[L:{x1}, T:{y1}, R:{w-1-x2}, B:{h-1-y2}]")
        # Check colors at edges of content
        print(f"   content corners: TL={arr[y1+5, x1+5]}, TR={arr[y1+5, x2-5]}, BL={arr[y2-5, x1+5]}, BR={arr[y2-5, x2-5]}")
