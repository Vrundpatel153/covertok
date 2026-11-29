from PIL import Image
import numpy as np

# In glow, the 3 camera rings:
# Let's inspect the bounding box of the camera island in glow:
glow = Image.open('assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp').convert('RGB')

# Let's crop x: 300 to 550, y: 80 to 330
crop = glow.crop((300, 80, 550, 330))
crop.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/glow_cam_area.jpg')
print("Crop saved, size:", crop.size)
