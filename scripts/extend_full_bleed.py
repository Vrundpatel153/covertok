import numpy as np
from PIL import Image, ImageFilter
import cv2

def extend_photo_to_full_bleed(input_path, output_path):
    im = Image.open(input_path).convert('RGB')
    arr = np.array(im)
    h, w, _ = arr.shape
    
    # Detect the photo bounding box (non-white content)
    non_white = (arr < 248).any(axis=2)
    cols = np.where(non_white.sum(axis=0) > 5)[0]
    rows = np.where(non_white.sum(axis=1) > 5)[0]
    
    if len(cols) == 0 or len(rows) == 0:
        return False
        
    x1, x2 = cols[0], cols[-1]
    y1, y2 = rows[0], rows[-1]
    
    # Crop to the real photo
    # Add a 1-pixel margin inwards to avoid any white anti-aliased edge
    x1_safe = min(x1 + 2, x2)
    x2_safe = max(x2 - 2, x1_safe)
    y1_safe = min(y1 + 2, y2)
    y2_safe = max(y2 - 2, y1_safe)
    
    photo = im.crop((x1_safe, y1_safe, x2_safe, y2_safe))
    pw, ph = photo.size
    
    aspect = pw / ph
    
    # If the photo is already roughly square (aspect between 0.85 and 1.15)
    # Simply resize the cropped photo to full 1024x1024!
    if 0.85 <= aspect <= 1.15:
        full_bleed = photo.resize((1024, 1024), Image.Resampling.LANCZOS)
        full_bleed.save(output_path, quality=95)
        # Also save webp / png
        return True
        
    # If the photo is portrait (aspect < 0.85)
    # Target is 1:1 square canvas (1024 x 1024).
    # First, scale the photo so its height is 1024 (full vertical bleed)
    new_h = 1024
    new_w = int(pw * (new_h / ph))
    photo_scaled = photo.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Now place it centered on a 1024x1024 canvas
    canvas = np.zeros((1024, 1024, 3), dtype=np.uint8)
    offset_x = (1024 - new_w) // 2
    photo_arr = np.array(photo_scaled)
    canvas[:, offset_x : offset_x + new_w] = photo_arr
    
    # The remaining space is on the left (0 to offset_x) and right (offset_x + new_w to 1024).
    # We extend the background horizontally using the outer columns of the photo!
    # Left extension:
    left_sample_width = min(20, new_w)
    left_samples = photo_arr[:, :left_sample_width, :] # shape (1024, sample_width, 3)
    # We can replicate or mirror or stretch the studio background
    for x in range(offset_x):
        # Blend mirror and edge color
        dist = offset_x - x
        # Source column from left edge mirrored
        src_col = (dist % left_sample_width)
        canvas[:, x] = photo_arr[:, src_col]
        
    # Right extension:
    right_samples = photo_arr[:, -left_sample_width:, :]
    for x in range(offset_x + new_w, 1024):
        dist = x - (offset_x + new_w)
        src_col = new_w - 1 - (dist % left_sample_width)
        canvas[:, x] = photo_arr[:, src_col]
        
    # Apply a light horizontal gaussian blur to the extended wings to ensure perfectly smooth studio lighting
    # with zero seams
    canvas_im = Image.fromarray(canvas)
    
    # Smooth transition band around the boundary
    # Let's use cv2 seamlessClone or inpainting if available, or smooth alpha blending
    blend_width = 15
    mask = np.zeros((1024, 1024), dtype=np.float32)
    # 1.0 inside photo, 0.0 outside
    for c in range(1024):
        if c < offset_x:
            mask[:, c] = 0.0
        elif c < offset_x + blend_width:
            mask[:, c] = (c - offset_x) / blend_width
        elif c > offset_x + new_w - blend_width:
            mask[:, c] = max(0.0, (offset_x + new_w - c) / blend_width)
        elif c <= offset_x + new_w:
            mask[:, c] = 1.0
            
    # Blurred background canvas
    blurred_canvas = canvas_im.filter(ImageFilter.GaussianBlur(radius=8))
    blurred_arr = np.array(blurred_canvas)
    
    # Composite: where mask is 1, keep crisp photo. Where mask is 0, use smoothed background.
    final_arr = np.zeros_like(canvas)
    for ch in range(3):
        final_arr[:, :, ch] = (photo_arr_full[:, :, ch] * mask + blurred_arr[:, :, ch] * (1.0 - mask)).astype(np.uint8) if 'photo_arr_full' in locals() else \
                              (canvas[:, :, ch] * mask + blurred_arr[:, :, ch] * (1.0 - mask)).astype(np.uint8)
                              
    final_im = Image.fromarray(final_arr)
    final_im.save(output_path, quality=95)
    return True

print("Defined extension function.")
