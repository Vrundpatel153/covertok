from PIL import Image
import numpy as np
import os

base_dir = 'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone'
phone = Image.open('assets/products/ultra-clear-sideless-anti-yellow-back-case/extra/05_extra.png').convert('RGBA')

variants = ['neon-blue', 'neon-green', 'neon-lime', 'neon-orange', 'neon-pink']

for v in variants:
    v_dir = os.path.join(base_dir, v)
    src_webp = os.path.join(v_dir, '01_packshot.webp')
    bare_webp = os.path.join(v_dir, '02_packshot_bare.webp')
    
    # Preserve bare case as 02_packshot_bare if not present
    if not os.path.exists(bare_webp) and os.path.exists(src_webp):
        Image.open(src_webp).save(bare_webp, 'WEBP', quality=95)
    
    glow = Image.open(src_webp).convert('RGBA')
    phone_resized = phone.resize(glow.size, Image.Resampling.LANCZOS)
    
    glow_arr = np.array(glow)
    phone_arr = np.array(phone_resized)
    
    r = glow_arr[:, :, 0].astype(float)
    g = glow_arr[:, :, 1].astype(float)
    b = glow_arr[:, :, 2].astype(float)
    
    # Calculate saturation / color difference from neutral white/gray
    # A colored pixel has max(r,g,b) - min(r,g,b) > threshold
    max_c = np.maximum(np.maximum(r, g), b)
    min_c = np.minimum(np.minimum(r, g), b)
    chroma = max_c - min_c
    
    # The colored bumper and camera rim has chroma > 20 and is not pure white background
    is_colored_rim = (chroma > 22) & (min_c < 240)
    
    # For neon-lime, the whole back glows slightly green, let's keep the rim:
    if v == 'neon-lime':
        # only keep outer rim and camera rim
        is_colored_rim = (chroma > 35) & (min_c < 220)
    
    # Base: Phone on white
    composite = phone_arr.copy()
    
    # Overlay the colored rim on top
    composite[is_colored_rim] = glow_arr[is_colored_rim]
    
    # Outer background should be pure white
    is_outer_bg = (glow_arr[:, :, 0] > 250) & (glow_arr[:, :, 1] > 250) & (glow_arr[:, :, 2] > 250) & (phone_arr[:, :, 0] > 250) & (phone_arr[:, :, 1] > 250) & (phone_arr[:, :, 2] > 250)
    composite[is_outer_bg] = [255, 255, 255, 255]
    
    out_img = Image.fromarray(composite).convert('RGB')
    
    # Save to 01_packshot.webp and 01_packshot.png
    dest_webp = os.path.join(v_dir, '01_packshot.webp')
    dest_png = os.path.join(v_dir, '01_packshot.png')
    out_img.save(dest_webp, 'WEBP', quality=95)
    out_img.save(dest_png, 'PNG')
    print(f"Successfully generated phone-fitted packshot for glow-edge {v}")

print("All 5 glow-edge variants updated!")
