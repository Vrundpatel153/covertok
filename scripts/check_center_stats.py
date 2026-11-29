import os
from PIL import Image
import numpy as np

files_to_check = [
    ('bumper-case/black', 'assets/products/bumper-case/black/01_packshot.webp'),
    ('bumper-case/cosmic-orange', 'assets/products/bumper-case/cosmic-orange/01_packshot.webp'),
    ('luxury-steel-blue', 'assets/products/luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain/steel-blue/01_packshot.webp'),
    ('silver-3d-love-heart-copy', 'assets/products/silver-3d-love-heart-phone-case-copy/espresso-brown/01_packshot.webp'),
    ('glow-edge/neon-blue', 'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp'),
    ('magsafe-clear', 'assets/products/magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover/clear-armor/01_packshot.webp'),
    ('magsafe-compatible', 'assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/black/01_packshot.webp'),
    ('aluminium-frame', 'assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.webp')
]

for label, path in files_to_check:
    im = Image.open(path).convert('RGB')
    w, h = im.size
    # Center 20%
    c = im.crop((w*0.4, h*0.4, w*0.6, h*0.6))
    arr = np.array(c)
    mean_val = arr.mean(axis=(0,1))
    std_val = arr.std(axis=(0,1))
    print(f"{label:26s} | Size: {im.size} | Center mean: {mean_val.round(1)} | std: {std_val.round(1)}")
