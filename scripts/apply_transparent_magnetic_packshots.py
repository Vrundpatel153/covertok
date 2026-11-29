import os
import numpy as np
from PIL import Image

def process_variant(variant_name, hex_color):
    folder = f'assets/products/transparent-magnetic-wireless-charging-phone-case/{variant_name}'
    empty_packshot = f'{folder}/01_packshot.webp'
    
    # Check if empty packshot or source exists
    # If 9989730304298 has the original clean packshots:
    orig_white = 'assets/products/9989730304298/white_0.png' if variant_name == 'cosmic-orange' else 'assets/products/9989730304298/white_4.png'
    
    # We also have the modern phone base: scripts/magsafe_clear_23.jpg
    phone_src = Image.open('scripts/magsafe_clear_23.jpg').convert('RGBA')
    empty_case = Image.open(orig_white).convert('RGBA')
    
    w, h = 1024, 1024
    empty_case = empty_case.resize((w, h), Image.Resampling.LANCZOS)
    
    # Scale and align phone source
    scale = 0.952
    new_w = int(w * scale)
    new_h = int(h * scale)
    phone_scaled = phone_src.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    phone_cx = int(515 * scale)
    phone_cy = int(500 * scale)
    offset_x = 511 - phone_cx
    offset_y = 510 - phone_cy
    
    phone_aligned = Image.new('RGBA', (w, h), (255, 255, 255, 255))
    phone_aligned.paste(phone_scaled, (offset_x, offset_y))
    
    empty_arr = np.array(empty_case)
    phone_arr = np.array(phone_aligned)
    
    # Detect colored elements of the case
    if variant_name == 'cosmic-orange':
        is_case_color = (empty_arr[:,:,0] > 140) & (empty_arr[:,:,1] > 35) & (empty_arr[:,:,1] < 185) & (empty_arr[:,:,2] < 95)
    else: # dark-blue
        is_case_color = (empty_arr[:,:,2] > 100) & (empty_arr[:,:,0] < 80) & (empty_arr[:,:,1] < 100)
        
    # The clear TPU back and sides
    is_not_bg = (empty_arr[:,:,0] < 245) | (empty_arr[:,:,1] < 245) | (empty_arr[:,:,2] < 245)
    
    composite_arr = phone_arr.copy()
    
    # Overlay the colored bumper & MagSafe ring
    composite_arr[is_case_color] = empty_arr[is_case_color]
    
    # Preserve contact shadow at bottom
    shadow_mask = (np.arange(h)[:, None] > 910) & (~is_case_color) & (empty_arr[:,:,0] < 240)
    composite_arr[shadow_mask] = empty_arr[shadow_mask]
    
    # Ensure solid white background outside the phone case
    border_mask = (composite_arr[:,:,0] > 250) & (composite_arr[:,:,1] > 250) & (composite_arr[:,:,2] > 250)
    composite_arr[border_mask] = [255, 255, 255, 255]
    
    res = Image.fromarray(composite_arr).convert('RGB')
    
    # Save to product folder
    p_png = f'{folder}/01_packshot.png'
    p_webp = f'{folder}/01_packshot.webp'
    res.save(p_png)
    res.save(p_webp, quality=92, method=6)
    print(f"Successfully generated clean packshot for {variant_name}!")

process_variant('cosmic-orange', '#FF6A3D')
process_variant('dark-blue', '#1E3A8A')
