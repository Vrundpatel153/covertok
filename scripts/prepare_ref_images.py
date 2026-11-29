import os
from PIL import Image

os.makedirs('scripts/refs', exist_ok=True)

# 1. Reference for transparent magnetic cosmic orange:
# We have showcase/02_angle.webp which has the clean physical design!
src_orange = 'assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/02_angle.webp'
if os.path.exists(src_orange):
    im = Image.open(src_orange).convert('RGB')
    im.thumbnail((768, 768), Image.Resampling.LANCZOS)
    im.save('scripts/refs/ref_trans_orange.jpg', quality=88)
    print("Created scripts/refs/ref_trans_orange.jpg")

# 2. Reference for transparent magnetic dark blue:
# We can take showcase/02_angle.webp and adjust hue to dark blue or use existing dark blue
src_blue = 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp'
if os.path.exists(src_blue):
    im = Image.open(src_blue).convert('RGB')
    im.thumbnail((768, 768), Image.Resampling.LANCZOS)
    im.save('scripts/refs/ref_trans_blue.jpg', quality=88)
    print("Created scripts/refs/ref_trans_blue.jpg")

# 3. Reference for aluminium frame deep blue (shows correct transparent back with apple logo)
src_alum = 'assets/products/aluminium-frame-transparent-case/deep-blue/01_packshot.webp'
if os.path.exists(src_alum):
    im = Image.open(src_alum).convert('RGB')
    im.thumbnail((768, 768), Image.Resampling.LANCZOS)
    im.save('scripts/refs/ref_alum_blue.jpg', quality=88)
    print("Created scripts/refs/ref_alum_blue.jpg")
