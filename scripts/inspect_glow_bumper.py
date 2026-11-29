import os
from PIL import Image

def inspect_all_variants(handle):
    base_dir = os.path.join('assets', 'products', handle)
    images = []
    for root, dirs, files in os.walk(base_dir):
        if 'showcase' in root or 'extra' in root:
            continue
        for f in files:
            if f.endswith(('01_packshot.webp', '01_packshot.png', '02_packshot_bare.webp')):
                images.append(os.path.join(root, f))
    return sorted(images)

glow_imgs = inspect_all_variants('glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone')
bumper_imgs = inspect_all_variants('bumper-case')

print("Glow imgs:", glow_imgs)
print("Bumper imgs:", bumper_imgs)
