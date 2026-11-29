from PIL import Image
import numpy as np

p = 'assets/products/silicone-suction-phone-grip-pad/black/01_packshot.webp'
im = Image.open(p).convert('RGB')
arr = np.array(im, dtype=float)

# Mask the object: non-white background
mask = (arr[:, :, 0] < 240) | (arr[:, :, 1] < 240) | (arr[:, :, 2] < 240)

# Convert colored object to grayscale and scale down brightness to rich matte black
gray = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
min_g = np.min(gray[mask])
max_g = np.max(gray[mask])

# Map to black luminance range [25, 75]
black_lum = 25.0 + ((gray - min_g) / (max_g - min_g + 1e-5)) * 50.0

new_arr = arr.copy()
for c in range(3):
    new_arr[:, :, c] = np.where(mask, black_lum, arr[:, :, c])

out_im = Image.fromarray(np.clip(new_arr, 0, 255).astype(np.uint8))
out_im.save(p, 'WEBP', quality=92)
out_im.save(p.replace('.webp', '.png'), 'PNG')
print("Recolored silicone suction pad black packshot to genuine matte black!")
