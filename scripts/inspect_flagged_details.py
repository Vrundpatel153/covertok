import json
from PIL import Image
import numpy as np

flagged = [
    'wavy-edge-transparent-shockproof-pastel-cover',
    'premium-silicone-watch-bands-available-in-18-colors-copy-1',
    'premium-bowknot-phone-case-with-detachable-pearl-bracelet',
    'premium-tempered-glass-screen-protector-with-easy-installation-kit',
    'luxury-quilted-crossbody-wallet-phone-case-copy-1',
    'silicone-suction-phone-grip-pad',
    'magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring',
    'foldable-magnetic-phone-holder-strong-magnet-suction-mount-for-desk-wall-car-dashboard-windshield-360-adjustable-rotation-vacuum-adsorption-stand'
]

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

for handle in flagged:
    p = next((x for x in products if x.get('handle') == handle), None)
    if not p:
        continue
    print(f"\n==================================================")
    print(f"Product: {handle}")
    print(f"Title: {p.get('title')}")
    print(f"Primary image: {p.get('primary_image')}")
    for i, c in enumerate(p.get('colors', [])):
        img_path = c.get('image', '')
        try:
            im = Image.open(img_path).convert('RGB')
            arr = np.array(im)
            mask = ~((arr[:, :, 0] > 235) & (arr[:, :, 1] > 235) & (arr[:, :, 2] > 235))
            fg = arr[mask]
            mean_rgb = np.mean(fg, axis=0) if np.sum(mask) > 0 else [255, 255, 255]
            mean_b = np.mean(mean_rgb)
            center = arr[500, 500]
            print(f"  Color [{i}]: '{c.get('name')}', hex={c.get('hex')}, center={center}, mean={mean_rgb.astype(int)}, b={mean_b:.1f}, path={img_path}")
        except Exception as e:
            print(f"  Color [{i}]: '{c.get('name')}', ERROR: {e}")
