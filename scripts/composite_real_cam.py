from PIL import Image
import numpy as np

glow = Image.open('assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp').convert('RGBA')
cam = Image.open('scripts/phone_16pm_cam.jpg').convert('RGBA')

w, h = glow.size
print("Glow size:", w, h)
print("Cam size:", cam.size)

# In glow, the camera island bounding box:
# top-left corner: around x=330, y=85
# bottom-right corner: around x=560, y=315
# Width of island is ~230px, height ~230px.

# In phone_16pm_cam.jpg, the camera plateau itself:
# Let's crop just the camera plateau with the 3 lenses:
# Size is 376x341.
# Let's inspect where the lenses are in cam:
# plateau is roughly x: 120 to 360, y: 30 to 280
cam_crop = cam.crop((125, 30, 365, 275))
print("Cam crop size:", cam_crop.size)

# Resize cam_crop to match glow's camera island (~235 x 240)
cam_resized = cam_crop.resize((230, 235), Image.Resampling.LANCZOS)

# Create an iPhone back base:
# Inside glow, the body of the phone is between x: 310 and 710, y: 70 to 930
phone_back = Image.new('RGBA', (w, h), (0, 0, 0, 0))

# Phone glass color from cam: around (228, 225, 218) (natural titanium)
glass_color = (235, 233, 228, 255)

# Fill the phone body region with matte glass gradient
# Paste cam_resized at (332, 90)
phone_back.paste(cam_resized, (332, 88))

# Save test preview
comp = glow.copy()
# Blend glow ON TOP of phone_back where glow is transparent:
glow_arr = np.array(glow)
phone_arr = np.array(phone_back)

# Where glow has empty camera holes (pure white inside the circles):
# In glow, the camera holes are (255, 255, 255)
# In phone_back, we have the lenses!
# Let's replace the white inside the camera cutout area with phone_back:
mask = (phone_arr[:, :, 3] > 0)
glow_arr[mask] = phone_arr[mask]

# Re-overlay the cyan raised rings on top so the case frames the lenses:
# The cyan rings have b > 180 and b > r + 40:
cyan_rings = (glow_arr[:, :, 2] > 160) & (glow_arr[:, :, 2] > glow_arr[:, :, 0] + 30)
# But we already modified glow_arr, let's load fresh glow:
fresh_glow = np.array(glow)
cyan_rings = (fresh_glow[:, :, 2] > 160) & (fresh_glow[:, :, 2] > fresh_glow[:, :, 0] + 30)

res_arr = fresh_glow.copy()
# Inside the camera holes, put the camera!
hole_mask = (fresh_glow[80:330, 330:570, 0] > 240) & (fresh_glow[80:330, 330:570, 1] > 240) & (fresh_glow[80:330, 330:570, 2] > 240)
# Create full hole mask
full_hole_mask = np.zeros((h, w), dtype=bool)
full_hole_mask[80:330, 330:570] = hole_mask

res_arr[full_hole_mask] = phone_arr[full_hole_mask]

# Put cyan rings firmly on top:
res_arr[cyan_rings] = fresh_glow[cyan_rings]

res_img = Image.fromarray(res_arr).convert('RGB')
res_img.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/glow_with_real_cam.jpg')
print("Saved glow_with_real_cam.jpg")
