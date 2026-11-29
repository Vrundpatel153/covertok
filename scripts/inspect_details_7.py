from PIL import Image
import numpy as np

check_list = [
    (1, 'transparent-magnetic-wireless-charging-phone-case', 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp'),
    (3, 'crystal-studded-luxe-case-orange', 'assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.webp'),
    (4, 'ultra-clear-sideless-anti-yellow-back-case', 'assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear/01_packshot.webp'),
    (8, 'luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain', 'assets/products/luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain/steel-blue/01_packshot.webp'),
    (18, 'silver-3d-love-heart-phone-case-copy', 'assets/products/silver-3d-love-heart-phone-case-copy/espresso-brown/01_packshot.webp'),
    (20, 'luxury-crossbody-wallet-phone-case', 'assets/products/luxury-crossbody-wallet-phone-case/black/01_packshot.webp'),
    (28, 'bumper-case', 'assets/products/bumper-case/black/01_packshot.webp')
]

# Let's inspect other colors of each too:
for idx, handle, path in check_list:
    im = Image.open(path).convert('RGB')
    w, h = im.size
    print(f"\n--- #{idx} {handle} ---")
    # Camera cutout center
    cam_sample = np.array(im.crop((int(w*0.3), int(h*0.17), int(w*0.45), int(h*0.3))))
    print("Camera cutout mean color:", cam_sample.mean(axis=(0,1)).round(1))
    
    # Body sample
    body_sample = np.array(im.crop((int(w*0.4), int(h*0.45), int(w*0.6), int(h*0.65))))
    print("Body center mean color:", body_sample.mean(axis=(0,1)).round(1))
