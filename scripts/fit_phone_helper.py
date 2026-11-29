import os
from PIL import Image
import numpy as np

PHONE_SRC_PATH = 'scripts/magsafe_clear_23.jpg'
TARGET_SIZE = (1254, 1254)

def fit_phone_to_case(empty_path, phone_src_path, out_webp, out_png, bare_webp, bare_png, scale_adj=0.98, dark_phone=False):
    empty_im = Image.open(empty_path).convert('RGBA')
    phone_src = Image.open(phone_src_path).convert('RGBA')
    w_orig, h_orig = empty_im.size
    
    # Save bare copy (upscaled/formatted to TARGET_SIZE if needed)
    bare_im = empty_im.resize(TARGET_SIZE, Image.Resampling.LANCZOS).convert('RGB')
    bare_im.save(bare_webp, quality=95)
    bare_im.save(bare_png)
    print(f"[BARE SAVED] {bare_webp}")
    
    # Measure empty case
    empty_arr = np.array(empty_im)
    non_white = (empty_arr[:,:,0] < 240) | (empty_arr[:,:,1] < 240) | (empty_arr[:,:,2] < 240)
    y_all, x_all = np.where(non_white)
    case_w = x_all.max() - x_all.min()
    case_h = y_all.max() - y_all.min()
    case_cx = (x_all.min() + x_all.max()) // 2
    case_cy = (y_all.min() + y_all.max()) // 2
    
    # Measure phone source
    phone_arr = np.array(phone_src)
    p_non_white = (phone_arr[:,:,0] < 240) | (phone_arr[:,:,1] < 240) | (phone_arr[:,:,2] < 240)
    py, px = np.where(p_non_white)
    phone_w = px.max() - px.min()
    phone_h = py.max() - py.min()
    phone_cx = (px.min() + px.max()) // 2
    phone_cy = (py.min() + py.max()) // 2
    
    # Scale phone to match case
    scale = ((case_w / phone_w) + (case_h / phone_h)) / 2.0 * scale_adj
    
    sw = int(w_orig * scale)
    sh = int(h_orig * scale)
    scaled_phone = phone_src.resize((sw, sh), Image.Resampling.LANCZOS)
    
    new_phone_cx = int(phone_cx * scale)
    new_phone_cy = int(phone_cy * scale)
    off_x = case_cx - new_phone_cx
    off_y = case_cy - new_phone_cy
    
    aligned_phone = Image.new('RGBA', (w_orig, h_orig), (255, 255, 255, 255))
    aligned_phone.paste(scaled_phone, (off_x, off_y))
    aligned_arr = np.array(aligned_phone)
    
    # Identify case features (colored edges, rings, crystals, clips, shadows)
    # The empty background and empty inner holes in empty_arr are pure/near white
    is_case_feature = (empty_arr[:,:,0] < 232) | (empty_arr[:,:,1] < 232) | (empty_arr[:,:,2] < 232)
    
    # Composite: start with aligned phone on white
    comp_arr = aligned_arr.copy()
    
    # Overlay the case features
    comp_arr[is_case_feature] = empty_arr[is_case_feature]
    
    # Preserve base contact drop shadow at bottom
    shadow_mask = (np.arange(h_orig)[:, None] > (y_all.max() - 40)) & (~is_case_feature) & (empty_arr[:,:,0] < 240)
    comp_arr[shadow_mask] = empty_arr[shadow_mask]
    
    # Pure white border background
    bg_mask = (comp_arr[:,:,0] > 248) & (comp_arr[:,:,1] > 248) & (comp_arr[:,:,2] > 248)
    comp_arr[bg_mask] = [255, 255, 255, 255]
    
    comp_im = Image.fromarray(comp_arr).convert('RGB')
    
    # Final resize to standard 1254x1254
    comp_final = comp_im.resize(TARGET_SIZE, Image.Resampling.LANCZOS)
    comp_final.save(out_webp, quality=95)
    comp_final.save(out_png)
    print(f"[PACKSHOT SAVED] {out_webp} & {out_png}")

print("Helper ready.")
