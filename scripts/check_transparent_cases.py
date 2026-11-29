from PIL import Image
import numpy as np

items = [
    (6, 'aluminium-frame-transparent-case', 'assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.webp'),
    (23, 'magsafe-clear-case', 'assets/products/magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover/clear-armor/01_packshot.webp'),
    (24, 'glow-edge', 'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp'),
    (26, 'magsafe-compatible', 'assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/black/01_packshot.webp'),
]

for idx, handle, path in items:
    im = Image.open(path).convert('RGB')
    w, h = im.size
    print(f"\n--- #{idx} {handle} ---")
    cam = np.array(im.crop((int(w*0.3), int(h*0.17), int(w*0.45), int(h*0.3))))
    print("Camera cutout mean color:", cam.mean(axis=(0,1)).round(1))
    body = np.array(im.crop((int(w*0.4), int(h*0.45), int(w*0.6), int(h*0.65))))
    print("Body center mean color:", body.mean(axis=(0,1)).round(1))
