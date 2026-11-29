from PIL import Image
import numpy as np

def composite_case_on_phone(empty_case_path, phone_src_path, out_webp, out_png, bare_copy_path=None):
    empty_im = Image.open(empty_case_path).convert('RGBA')
    phone_src = Image.open(phone_src_path).convert('RGBA')
    w, h = empty_im.size
    
    # Save bare copy first if requested
    if bare_copy_path:
        empty_im.convert('RGB').save(bare_copy_path, quality=95)
    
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
    
    # Scale phone to match case inner width/height
    scale_x = (case_w * 0.98) / phone_w
    scale_y = (case_h * 0.98) / phone_h
    scale = (scale_x + scale_y) / 2.0
    
    scaled_w = int(w * scale)
    scaled_h = int(h * scale)
    scaled_phone = phone_src.resize((scaled_w, scaled_h), Image.Resampling.LANCZOS)
    
    # Offset
    new_phone_cx = int(phone_cx * scale)
    new_phone_cy = int(phone_cy * scale)
    off_x = case_cx - new_phone_cx
    off_y = case_cy - new_phone_cy
    
    aligned_phone = Image.new('RGBA', (w, h), (255, 255, 255, 255))
    aligned_phone.paste(scaled_phone, (off_x, off_y))
    
    aligned_arr = np.array(aligned_phone)
    
    # Determine case colored/opaque features (non-white in empty case)
    is_case_feature = (empty_arr[:,:,0] < 235) | (empty_arr[:,:,1] < 235) | (empty_arr[:,:,2] < 235)
    
    # Composite: phone is underneath, case features (bumper, ring, rhinestones) on top
    comp_arr = aligned_arr.copy()
    comp_arr[is_case_feature] = empty_arr[is_case_feature]
    
    # Contact drop shadow at bottom
    shadow_mask = (np.arange(h)[:, None] > (y_all.max() - 40)) & (~is_case_feature) & (empty_arr[:,:,0] < 240)
    comp_arr[shadow_mask] = empty_arr[shadow_mask]
    
    # Solid pure white outside background
    bg_mask = (comp_arr[:,:,0] > 248) & (comp_arr[:,:,1] > 248) & (comp_arr[:,:,2] > 248)
    comp_arr[bg_mask] = [255, 255, 255, 255]
    
    final_im = Image.fromarray(comp_arr).convert('RGB')
    final_im.save(out_webp, quality=95)
    final_im.save(out_png)
    print(f"Generated: {out_webp} & {out_png}")

# Run test on cosmic-orange and dark-blue of transparent-magnetic
composite_case_on_phone(
    'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp',
    'scripts/magsafe_clear_23.jpg',
    'scripts/test_packshot_orange.webp',
    'scripts/test_packshot_orange.png',
    'scripts/test_bare_orange.webp'
)

composite_case_on_phone(
    'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp',
    'scripts/magsafe_clear_23.jpg',
    'scripts/test_packshot_blue.webp',
    'scripts/test_packshot_blue.png',
    'scripts/test_bare_blue.webp'
)
