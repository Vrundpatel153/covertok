from PIL import Image
import numpy as np
import os

base_dir = 'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone'
blue_comp = Image.open('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/glow_neon_blue_phone_fitted.jpg').convert('RGBA')
blue_arr = np.array(blue_comp)

r = blue_arr[:, :, 0].astype(float)
g = blue_arr[:, :, 1].astype(float)
b = blue_arr[:, :, 2].astype(float)
is_cyan_rim = (b > r + 25) & (g > r + 15)

lum = (0.299 * r[is_cyan_rim] + 0.587 * g[is_cyan_rim] + 0.114 * b[is_cyan_rim]) / 200.0
lum = np.clip(lum, 0.5, 1.2)[:, None]

# Orange
target_orange = np.array([255, 110, 10], dtype=float)
orange_colors = np.clip(target_orange * lum, 0, 255).astype(np.uint8)
orange_arr = blue_arr.copy()
orange_arr[is_cyan_rim, :3] = orange_colors
orange_im = Image.fromarray(orange_arr).convert('RGB')
orange_im.save(os.path.join(base_dir, 'neon-orange', '01_packshot.webp'), 'WEBP', quality=95)
orange_im.save(os.path.join(base_dir, 'neon-orange', '01_packshot.png'), 'PNG')

# Lime
target_lime = np.array([120, 255, 0], dtype=float)
lime_colors = np.clip(target_lime * lum, 0, 255).astype(np.uint8)
lime_arr = blue_arr.copy()
lime_arr[is_cyan_rim, :3] = lime_colors
lime_im = Image.fromarray(lime_arr).convert('RGB')
lime_im.save(os.path.join(base_dir, 'neon-lime', '01_packshot.webp'), 'WEBP', quality=95)
lime_im.save(os.path.join(base_dir, 'neon-lime', '01_packshot.png'), 'PNG')

print("Successfully saved perfect neon-orange and neon-lime packshots!")
