from PIL import Image, ImageDraw
import numpy as np

# Load camera
cam = Image.open('scripts/phone_16pm_cam.jpg').convert('RGBA')

# Crop just the camera island plateau (excluding the left chassis edge):
# In phone_16pm_cam: width=376, height=341
# The camera plateau is from x: 135 to 365, y: 35 to 270
plateau = cam.crop((135, 35, 365, 270))

# Resize plateau to fit glow's camera module exactly (width=200, height=205)
plateau_resized = plateau.resize((200, 205), Image.Resampling.LANCZOS)

# Create a rounded corner mask for the camera plateau
mask = Image.new('L', (200, 205), 0)
mask_draw = ImageDraw.Draw(mask)
mask_draw.rounded_rectangle([0, 0, 199, 204], radius=45, fill=255)

# Also load Apple logo from magsafe_clear_23
base_phone = Image.open('scripts/magsafe_clear_23.jpg').convert('RGBA')
# In magsafe_clear_23, find the apple logo in the center (around x: 470-550, y: 440-540)
# Let's crop the apple logo:
logo_crop = base_phone.crop((475, 435, 545, 525))

glow = Image.open('assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp').convert('RGBA')

# Create a composite phone back inside glow
comp = glow.copy()

# Paste camera plateau at (335, 95) with mask
comp.paste(plateau_resized, (335, 95), mask)

# Paste apple logo at (475, 435) with subtle opacity
logo_arr = np.array(logo_crop)
# Keep only the apple silhouette
comp.paste(logo_crop, (475, 435))

comp.convert('RGB').save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/glow_calibrated_composite.jpg')
print("Saved glow_calibrated_composite.jpg")
