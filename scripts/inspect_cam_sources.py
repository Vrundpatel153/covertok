from PIL import Image
import numpy as np

for name in ['magsafe_clear_23', 'magsafe_compatible_26', 'aluminium_frame_6', 'lip_balm_2', 'premium_magsafe_25']:
    f = f'scripts/cam_source_{name}.jpg'
    im = Image.open(f).convert('RGB')
    arr = np.array(im)
    dark_lenses = np.sum((arr[:,:,0] < 50) & (arr[:,:,1] < 50) & (arr[:,:,2] < 50))
    print(f"{name:22s} | Size: {im.size} | Mean: {arr.mean(axis=(0,1)).round(1)} | Dark pixels: {dark_lenses} ({dark_lenses/arr.size*100:.1f}%)")
