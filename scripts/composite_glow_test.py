from PIL import Image
import numpy as np

glow = Image.open('assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp').convert('RGBA')
phone = Image.open('assets/products/cute-bear-phone-case-with-plush-keychain-copy-1/sunshine-yellow/01_packshot.webp').convert('RGBA')

w, h = glow.size

# Let's align the camera modules
# In phone, crop the camera island: (x1, y1, x2, y2)
# Let's find coordinates of the lenses in phone:
phone_cam_crop = phone.crop((345, 80, 560, 290))

# Also in phone, the frosted glass back and apple logo:
phone_back_crop = phone.crop((320, 280, 680, 850))

# Let's overlay phone_cam_crop directly inside glow's camera holes!
# Glow camera cutout area: 345, 80
glow_arr = np.array(glow)
phone_arr = np.array(phone)

# Create a composite
composite = phone.copy()

# The glow case has the colored bumper edges and camera plateau borders.
# Let's find where the glow case has color (the cyan edges/bumper):
# Cyan color has high blue/green and lower red, or strong saturation:
r = glow_arr[:, :, 0].astype(float)
g = glow_arr[:, :, 1].astype(float)
b = glow_arr[:, :, 2].astype(float)

# Glow case border / features: anything that is not pure white background (255, 255, 255)
# Let's see: in glow, background is > 250, 250, 250
is_case = (r < 248) | (g < 248) | (b < 248)

# Now in glow, the camera cutout area has white holes where the lenses should be:
# Let's composite the phone underneath the glow case:
# Start with phone, then place the glow case over it, but preserve the lenses!
comp_arr = phone_arr.copy()

# For the back of the phone, let's keep the phone's glass back and apple logo:
# In cute-bear case, the yellow frame borders need to be replaced by the glow case.
# Where is cute-bear's yellow frame? Yellow has high R and G, low B:
is_yellow_frame = (phone_arr[:, :, 0] > 200) & (phone_arr[:, :, 1] > 180) & (phone_arr[:, :, 2] < 120)

# In those areas, and anywhere glow has its vibrant cyan frame, use glow!
is_cyan_glow = (b > r + 30) & (g > r + 20)

comp_arr[is_cyan_glow] = glow_arr[is_cyan_glow]
comp_arr[is_yellow_frame] = glow_arr[is_yellow_frame]

# Also outer background should be pure white:
is_bg = (glow_arr[:, :, 0] > 250) & (glow_arr[:, :, 1] > 250) & (glow_arr[:, :, 2] > 250) & ~((phone_arr[:, :, 0] < 240) & ~is_yellow_frame)
# Let's make sure the background outside the phone is pure white:
# The phone bbox is roughly x: 310 to 710, y: 70 to 930
comp_arr[:, :300] = [255, 255, 255, 255]
comp_arr[:, 720:] = [255, 255, 255, 255]
comp_arr[:60, :] = [255, 255, 255, 255]
comp_arr[940:, :] = [255, 255, 255, 255]

res = Image.fromarray(comp_arr).convert('RGB')
res.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/test_glow_neon_blue_composite.jpg')
print("Saved test_glow_neon_blue_composite.jpg")
