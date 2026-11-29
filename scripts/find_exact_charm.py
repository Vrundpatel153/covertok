import os
from PIL import Image

# Search all products for the image in media_1795871341264_48b7ff1c.png
for root, dirs, files in os.walk("assets/products"):
    for f in files:
        if f.endswith(('.webp', '.png', '.jpg')):
            p = os.path.join(root, f)
            # check pastel-beaded-phone-charm or crystal-beaded-phone-charm
            if "pastel" in root or "beaded" in root or "charm" in root:
                print(p)
