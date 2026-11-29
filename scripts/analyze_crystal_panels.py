from PIL import Image
import numpy as np

im = Image.open('assets/products/crystal-studded-luxe-case-orange/showcase/04_feature.webp').convert('RGB')
w, h = im.size # 1254 x 1254
print(f"Image size: {w}x{h}")

# The right side has panels. Let's find where the white gutter between left and right is:
arr = np.array(im)
# Check columns around x = 700 to 850
print("Sample column luminance around x = 750:")
for x in range(700, 850, 20):
    col_mean = arr[:, x, :].mean()
    print(f"x={x}: {col_mean:.1f}")
