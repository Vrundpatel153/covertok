import os
from PIL import Image, ImageChops
import numpy as np

master_p = r'Covertok_Product_Images/Glow In The Dark Sand AirPods Cases - Playful and Luminous/Glow In The Dark Sand AirPods Cases - Playful and Luminous.webp'
master = Image.open(master_p).convert('RGBA')

# In the master image, extract the chain with an alpha mask
# Chain location: x from 755 to 865, y from 420 to 780
w, h = master.size
chain_box = (750, 415, 870, 785)
master_chain_crop = master.crop(chain_box)

# Mask the white background of the master chain crop to transparent
arr_chain = np.array(master_chain_crop)
# Chain pixels are metallic (gray/dark), background is white/near-white (> 245)
r, g, b, a = arr_chain[:,:,0], arr_chain[:,:,1], arr_chain[:,:,2], arr_chain[:,:,3]
# Compute distance from pure white (255, 255, 255)
dist_from_white = 255 - np.minimum(np.minimum(r, g), b)
# Alpha: 0 where white, 255 where dark
chain_alpha = np.clip(dist_from_white * 3.5, 0, 255).astype(np.uint8)
# Zero out the left side of the crop if it overlaps the case
arr_chain[:, :, 3] = chain_alpha
clean_chain = Image.fromarray(arr_chain)

base_dir = 'assets/products/glow-sand-airpods-cases-playful-luminous'
colors = ['aqua-blue', 'classic-white', 'hot-pink', 'lime-green', 'neon-orange', 'neon-pink']

for c in colors:
    p = os.path.join(base_dir, c, '01_packshot.webp')
    if not os.path.exists(p):
        continue
    im = Image.open(p).convert('RGBA')
    arr = np.array(im)
    
    # 1. Clear out the right side where the old bad chain / ghost smudge was
    # Between x=755 and 875, y=415 and 785
    # Replace background with pure white (255, 255, 255, 255)
    clean_canvas = Image.new('RGBA', (1024, 1024), (255, 255, 255, 255))
    
    # If the case body had a white gap before the chain, let's ensure the case body extends smoothly to x=768
    # Paste clean case
    clean_canvas.paste(im, (0, 0), im)
    
    # Overwrite the chain region with pure white first to eliminate ghost smudges
    white_patch = Image.new('RGBA', (120, 370), (255, 255, 255, 255))
    clean_canvas.paste(white_patch, (750, 415))
    
    # Now paste the clean case body's edge if it was cut, or sample case color
    # Let's inspect the case loop: loop connects at (765, 435)
    # Paste master chain on top
    clean_canvas.paste(clean_chain, (750, 415), clean_chain)
    
    # Convert to RGB with pure white background
    final_rgb = Image.new('RGB', (1024, 1024), (255, 255, 255))
    final_rgb.paste(clean_canvas, (0, 0), clean_canvas)
    
    # Save webp and png
    final_rgb.save(p, 'WEBP', quality=95, method=6)
    png_p = p.replace('.webp', '.png')
    final_rgb.save(png_p, 'PNG')
    print(f'Fixed {c}: {p}')

print('All 6 glow sand airpods packshots fixed with clean master chain and white background!')
