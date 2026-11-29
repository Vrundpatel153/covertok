import numpy as np
from PIL import Image, ImageFilter

im = Image.open('assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.webp')
arr = np.array(im)
h, w, c = arr.shape # 1536, 1536, 3

# The content is x in 255..1280
content = arr[:, 255:1280, :] # 1536 tall, 1025 wide

# Option 1: Seamless texture extrapolation on the right (1280..1536) and left (0..255)
# On the right, x=1250..1280 has the table texture.
right_strip = content[:, -40:, :] # 1536 x 40 x 3
# Flip and blend right_strip to fill 1280..1536
seamless_arr = arr.copy()

# Fill right side (1280..1536 = 256px)
# We can mirror the right 256px of content:
right_source = content[:, -256:, :][:, ::-1, :]
# Add subtle noise/blend
seamless_arr[:, 1280:, :] = right_source

# Fill left side (0..255) if it has stark white
left_source = content[:, :255, :][:, ::-1, :]
seamless_arr[:, :255, :] = left_source

res_ext = Image.fromarray(seamless_arr)
# Apply a smooth blend at boundaries x=255 and x=1280 to eliminate any seams
res_ext.save('scripts/test_ocean_ext.jpg', quality=95)

# Option 2: Center crop on the ceramic dish and charm
# The dish center is around y=768, x=512 in content
crop_sq = Image.fromarray(content).resize((1024, 1536)).crop((0, 256, 1024, 1280))
crop_sq.save('scripts/test_ocean_crop.jpg', quality=95)

print("Saved test_ocean_ext.jpg and test_ocean_crop.jpg")
