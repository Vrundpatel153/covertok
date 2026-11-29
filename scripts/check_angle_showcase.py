from PIL import Image
import numpy as np

files = [
    ('transparent-magnetic 02_angle', 'assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/02_angle.webp'),
    ('crystal-studded 02_angle', 'assets/products/crystal-studded-luxe-case-orange/showcase/02_angle.webp'),
    ('ultra-clear 02_angle', 'assets/products/ultra-clear-sideless-anti-yellow-back-case/showcase/02_angle.webp'),
    ('bumper-case 02_angle', 'assets/products/bumper-case/showcase/02_angle.webp')
]

for label, p in files:
    im = Image.open(p).convert('RGB')
    w, h = im.size
    print(f"=== {label} ===")
    # Sample top-center camera area
    cam = np.array(im.crop((int(w*0.3), int(h*0.2), int(w*0.5), int(h*0.4))))
    print("Cam area mean:", cam.mean(axis=(0,1)).round(1))
    dark = np.sum((cam[:,:,0]<50) & (cam[:,:,1]<50) & (cam[:,:,2]<50)) / cam.size
    print(f"Dark pixels (camera lenses): {dark*100:.1f}%")
