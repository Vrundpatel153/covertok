from PIL import Image
import os, numpy as np

for handle in [
    'transparent-magnetic-wireless-charging-phone-case',
    'crystal-studded-luxe-case-orange',
    'ultra-clear-sideless-anti-yellow-back-case',
    'bumper-case'
]:
    showcase_dir = os.path.join('assets', 'products', handle, 'showcase')
    print(f"\n=== {handle} ===")
    for f in sorted(os.listdir(showcase_dir)):
        if f.endswith('.webp'):
            path = os.path.join(showcase_dir, f)
            im = Image.open(path)
            arr = np.array(im.convert('RGB'))
            # Check if background is mostly white (>240)
            white_bg = np.sum((arr[:,:,0]>240) & (arr[:,:,1]>240) & (arr[:,:,2]>240)) / (im.size[0]*im.size[1])
            print(f"  {f:18s} | size: {im.size} | white_bg%: {white_bg*100:4.1f}% | mean: {arr.mean(axis=(0,1)).round(1)}")
