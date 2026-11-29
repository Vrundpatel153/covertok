from PIL import Image
import numpy as np

# Load 01_extra (sierra blue bumper)
blue_im = Image.open('assets/products/bumper-case/extra/01_extra.png').convert('RGBA')
arr = np.array(blue_im)

# In 01_extra, the bumper parts are sierra blue (medium light blue):
# Let's inspect the blue color:
# High blue, medium green, lower red
r = arr[:, :, 0].astype(float)
g = arr[:, :, 1].astype(float)
b = arr[:, :, 2].astype(float)

is_sierra = (b > r + 30) & (b > g) & (b > 100) & (arr[:, :, 3] > 200)

print(f"Found {np.sum(is_sierra)} sierra blue pixels.")

# Let's shift sierra blue to deep metallic navy blue (Dark Blue):
# Deep navy has R: 25, G: 45, B: 85
navy_arr = arr.copy()
# Reduce brightness by 45% and increase dark blue saturation
navy_arr[is_sierra, 0] = (r[is_sierra] * 0.25).astype(np.uint8)
navy_arr[is_sierra, 1] = (g[is_sierra] * 0.35).astype(np.uint8)
navy_arr[is_sierra, 2] = (b[is_sierra] * 0.55).astype(np.uint8)

res = Image.fromarray(navy_arr).convert('RGB')
res.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/bumper_dark_blue_perfect.jpg')
print("Saved bumper_dark_blue_perfect.jpg")
