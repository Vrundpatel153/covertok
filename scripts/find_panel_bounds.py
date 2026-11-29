from PIL import Image
import numpy as np

im = Image.open('assets/products/crystal-studded-luxe-case-orange/showcase/04_feature.webp').convert('RGB')
arr = np.array(im)

# Look at rows for the right column (x: 800 to 1230)
right_col = arr[:, 800:1230, :].mean(axis=(1, 2))

# Find white gutters (luminance > 250)
print("Scanning vertical gutters in right column:")
gutters = []
in_gutter = False
start = 0
for y in range(len(right_col)):
    if right_col[y] > 250:
        if not in_gutter:
            in_gutter = True
            start = y
    else:
        if in_gutter:
            in_gutter = False
            gutters.append((start, y))

print("Gutters found:", gutters)
