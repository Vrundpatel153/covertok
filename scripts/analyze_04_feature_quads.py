from PIL import Image
import numpy as np

im = Image.open('assets/products/crystal-studded-luxe-case-orange/showcase/04_feature.webp').convert('RGB')
w, h = im.size
arr = np.array(im)

# Let's inspect 4 quadrants:
print("Top-Left 400x200 mean:", arr[:200, :400].mean(axis=(0,1)).round(1))
print("Top-Right 400x200 mean:", arr[:200, -400:].mean(axis=(0,1)).round(1))
print("Bottom-Left 400x200 mean:", arr[-200:, :400].mean(axis=(0,1)).round(1))
print("Bottom-Right 400x200 mean:", arr[-200:, -400:].mean(axis=(0,1)).round(1))
