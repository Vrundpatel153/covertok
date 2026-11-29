import os
from PIL import Image

f1 = "assets/products/premium-tempered-glass-screen-protector-for-iphone/clear/01_packshot.webp"
f2 = "assets/products/premium-frosted-privacy-tempered-glass-screen-protector-for-iphone/privacy-black/01_packshot.webp"

print(f1, "exists:", os.path.exists(f1))
print(f2, "exists:", os.path.exists(f2))

# Search for screen protector folders
for root, dirs, files in os.walk("assets/products"):
    if "tempered" in root or "glass" in root or "screen" in root:
        print(root)
        for f in files:
            if f.endswith(('.webp', '.png')):
                print("  ", f)
