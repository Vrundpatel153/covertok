from PIL import Image
import numpy as np

im = Image.open('assets/products/crystal-studded-luxe-case-orange/showcase/04_feature.webp').convert('RGB')
arr = np.array(im)
w, h = im.size
print("Size:", w, h)
print("Top 100px mean color:", arr[:100, :].mean(axis=(0,1)).round(1))
print("Bottom 100px mean color:", arr[-100:, :].mean(axis=(0,1)).round(1))
