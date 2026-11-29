from PIL import Image

fp_life = 'assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.webp'
im_life = Image.open(fp_life)

# Let's see the bounding box of non-white content
# White is near 255
import numpy as np
arr = np.array(im_life)
mask = np.any(arr < 250, axis=2)
coords = np.argwhere(mask)
y0, x0 = coords.min(axis=0)
y1, x1 = coords.max(axis=0) + 1
print(f"Content bbox in 02_lifestyle.webp: x={x0}..{x1}, y={y0}..{y1} (width={x1-x0}, height={y1-y0})")

# Let's check aspect ratio of the content:
w = x1 - x0
h = y1 - y0
print(f"Aspect ratio: {w}/{h} = {w/h:.3f}")
