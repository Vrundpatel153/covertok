import os
from PIL import Image
import numpy as np

base_dir = 'assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring'
black_im = Image.open(os.path.join(base_dir, 'black', '01_packshot.webp')).convert('RGBA')
arr = np.array(black_im)

is_black_ring = (arr[:, :, 0] < 60) & (arr[:, :, 1] < 60) & (arr[:, :, 2] < 60) & (arr[:, :, 3] > 200)
ring_mask = is_black_ring & (np.arange(arr.shape[0])[:, None] > 350)

colors = {
    'neon-pink': [255, 59, 138],
    'neon-orange': [255, 107, 0],
    'brown': [139, 69, 19],
    'white': [245, 245, 247]
}

for var_name, rgb in colors.items():
    var_dir = os.path.join(base_dir, var_name)
    os.makedirs(var_dir, exist_ok=True)
    
    # Save old packshot as 02_packshot_bare if not already there
    old_webp = os.path.join(var_dir, '01_packshot.webp')
    bare_webp = os.path.join(var_dir, '02_packshot_bare.webp')
    if os.path.exists(old_webp) and not os.path.exists(bare_webp):
        Image.open(old_webp).save(bare_webp, 'WEBP', quality=95)
    
    # Recolor ring
    c_arr = arr.copy()
    for c in range(3):
        c_arr[ring_mask, c] = rgb[c]
    
    out_im = Image.fromarray(c_arr).convert('RGB')
    webp_path = os.path.join(var_dir, '01_packshot.webp')
    png_path = os.path.join(var_dir, '01_packshot.png')
    
    out_im.save(webp_path, 'WEBP', quality=95)
    out_im.save(png_path, 'PNG')
    print(f"Applied recolored packshot to {var_name}")

print("All 4 magsafe-compatible variants updated successfully!")
