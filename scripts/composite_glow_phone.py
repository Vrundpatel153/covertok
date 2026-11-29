from PIL import Image
import numpy as np

phone = Image.open('assets/products/ultra-clear-sideless-anti-yellow-back-case/extra/05_extra.png').convert('RGBA')
glow = Image.open('assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp').convert('RGBA')

# Both are 1:1 square
phone_resized = phone.resize(glow.size, Image.Resampling.LANCZOS)

# Let's inspect alignment
phone_arr = np.array(phone_resized)
glow_arr = np.array(glow)

# In glow, the outer background is white (>250).
# The fluorescent rim has vibrant color (high saturation):
# Cyan: high B and G, lower R.
r = glow_arr[:, :, 0].astype(float)
g = glow_arr[:, :, 1].astype(float)
b = glow_arr[:, :, 2].astype(float)

# Colored rim of glow case:
is_colored_rim = (b > r + 25) & (g > r + 15)

# The phone body is where phone_arr has contrast against white bg:
phone_r = phone_arr[:, :, 0].astype(float)
phone_g = phone_arr[:, :, 1].astype(float)
phone_b = phone_arr[:, :, 2].astype(float)

is_phone = (phone_r < 248) | (phone_g < 248) | (phone_b < 248)

# Base: Phone on white
composite = phone_arr.copy()

# Overlay the glow colored rim and camera lip on top:
composite[is_colored_rim] = glow_arr[is_colored_rim]

# Pure white background outside
is_outer_bg = (glow_arr[:, :, 0] > 250) & (glow_arr[:, :, 1] > 250) & (glow_arr[:, :, 2] > 250) & ~is_phone
composite[is_outer_bg] = [255, 255, 255, 255]

res = Image.fromarray(composite).convert('RGB')
res.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/glow_neon_blue_phone_fitted.jpg')
print("Saved glow_neon_blue_phone_fitted.jpg")
