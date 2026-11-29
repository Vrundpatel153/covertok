from PIL import Image
import numpy as np

# Load flawless blue composite
blue_comp = Image.open('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/glow_neon_blue_phone_fitted.jpg').convert('RGBA')
blue_arr = np.array(blue_comp)

# Load original neon-orange and neon-lime to get their target RGB values
glow_orange = np.array(Image.open('assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-orange/02_packshot_bare.webp'))
glow_lime = np.array(Image.open('assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-lime/02_packshot_bare.webp'))

# Orange bumper sample:
# Let's sample orange bumper around (500, 305):
print("Orange sample:", glow_orange[500, 305])
print("Lime sample:", glow_lime[500, 305])

# In blue_arr, find the cyan bumper:
r = blue_arr[:, :, 0].astype(float)
g = blue_arr[:, :, 1].astype(float)
b = blue_arr[:, :, 2].astype(float)
is_cyan_rim = (b > r + 25) & (g > r + 15)

print(f"Cyan rim pixels: {np.sum(is_cyan_rim)}")

# For orange: map cyan (R:0-50, G:180-220, B:200-240) to neon-orange (R:255, G:100-140, B:0-30)
# Luminance: L = 0.299*r + 0.587*g + 0.114*b
orange_arr = blue_arr.copy()
# In cyan rim, replace with orange:
target_orange = np.array([255, 110, 10], dtype=float)
target_lime = np.array([120, 255, 0], dtype=float)

# Modulate target color by normalized luminance of the cyan rim:
lum = (0.299 * r[is_cyan_rim] + 0.587 * g[is_cyan_rim] + 0.114 * b[is_cyan_rim]) / 200.0
lum = np.clip(lum, 0.5, 1.2)[:, None]

orange_colors = np.clip(target_orange * lum, 0, 255).astype(np.uint8)
lime_colors = np.clip(target_lime * lum, 0, 255).astype(np.uint8)

orange_arr[is_cyan_rim, :3] = orange_colors

lime_arr = blue_arr.copy()
lime_arr[is_cyan_rim, :3] = lime_colors

# Save and compare
comp = Image.new('RGB', (600, 300), (255, 255, 255))
comp.paste(Image.fromarray(orange_arr).resize((280, 280)), (10, 10))
comp.paste(Image.fromarray(lime_arr).resize((280, 280)), (310, 10))
comp.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/orange_lime_perfect.jpg')
print("Saved orange_lime_perfect.jpg")
