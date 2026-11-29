import os
from PIL import Image
import numpy as np

master_p = 'Covertok_Product_Images/Glow In The Dark Sand AirPods Cases - Playful and Luminous/Glow In The Dark Sand AirPods Cases - Playful and Luminous.webp'
master = Image.open(master_p).convert('RGB')
m_arr = np.array(master)

# Chain patch from master: y: 420 to 630, x: 755 to 845
chain_y1, chain_y2 = 420, 630
chain_x1, chain_x2 = 755, 845
master_chain = m_arr[chain_y1:chain_y2, chain_x1:chain_x2].copy()

# The chain background in master is white. Any pixel with RGB > 248 can be considered pure white
chain_mask = np.mean(master_chain, axis=2) < 248  # True for chain pixels, False for background

colors = ['aqua-blue', 'classic-white', 'hot-pink', 'lime-green', 'neon-orange', 'neon-pink']

for color in colors:
    color_dir = f'assets/products/glow-sand-airpods-cases-playful-luminous/{color}'
    img_p = f'{color_dir}/01_packshot.webp'
    if not os.path.exists(img_p):
        print(f"File not found: {img_p}")
        continue
    
    im = Image.open(img_p).convert('RGB')
    arr = np.array(im)
    
    # 1. Clear the entire right background outside the case (x >= 760) to pure white (255, 255, 255)
    # The silicone loop at the right edge connects around y=440 to 480 at x=755:770
    # First, clear everything at x >= 760
    arr[:, 760:, :] = 255
    
    # Also clean the 4 corners and borders
    arr[:15, :, :] = 255
    arr[-15:, :, :] = 255
    arr[:, :15, :] = 255
    arr[:, -15:, :] = 255
    
    # 2. Seamlessly composite the master silver chain loop
    target_crop = arr[chain_y1:chain_y2, chain_x1:chain_x2]
    # For chain pixels, blend or copy master chain
    target_crop[chain_mask] = master_chain[chain_mask]
    arr[chain_y1:chain_y2, chain_x1:chain_x2] = target_crop
    
    # Save webp and png
    fixed_im = Image.fromarray(arr)
    fixed_im.save(img_p, 'WEBP', quality=95)
    png_p = img_p.replace('.webp', '.png')
    fixed_im.save(png_p, 'PNG')
    print(f"Fixed {color}: saved {img_p} and {png_p}")

print("All 6 AirPods cases fixed seamlessly!")
