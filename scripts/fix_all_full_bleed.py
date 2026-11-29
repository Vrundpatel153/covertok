import os, json, sys
from PIL import Image, ImageFilter
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

def process_image_to_full_bleed(file_path):
    if not os.path.exists(file_path):
        return False, "File not found"
        
    try:
        im = Image.open(file_path).convert('RGB')
        arr = np.array(im)
        h, w, _ = arr.shape
        
        # Detect non-white content bounding box
        non_white = (arr < 248).any(axis=2)
        cols = np.where(non_white.sum(axis=0) > 5)[0]
        rows = np.where(non_white.sum(axis=1) > 5)[0]
        
        if len(cols) == 0 or len(rows) == 0:
            return False, "Empty or all-white image"
            
        x1, x2 = cols[0], cols[-1]
        y1, y2 = rows[0], rows[-1]
        
        left_pad = x1
        right_pad = w - 1 - x2
        top_pad = y1
        bot_pad = h - 1 - y2
        
        # If there are almost no white pads (< 6px on all sides), it's already full bleed!
        if left_pad < 6 and right_pad < 6 and top_pad < 6 and bot_pad < 6:
            return False, "Already full bleed"
            
        # Sample inside corners to verify it's a photo with background
        x1_safe = min(x1 + 3, x2)
        x2_safe = max(x2 - 3, x1_safe)
        y1_safe = min(y1 + 3, y2)
        y2_safe = max(y2 - 3, y1_safe)
        
        photo = im.crop((x1_safe, y1_safe, x2_safe, y2_safe))
        pw, ph = photo.size
        
        # Target square size
        target_size = 1536 if max(w, h) > 1200 else 1024
        aspect = pw / ph
        
        # CASE 1: Near-square photo (aspect between 0.88 and 1.14)
        if 0.88 <= aspect <= 1.14:
            result_im = photo.resize((target_size, target_size), Image.Resampling.LANCZOS)
            
        # CASE 2: Portrait photo (aspect < 0.88)
        elif aspect < 0.88:
            target_h = target_size
            target_w = int(pw * (target_h / ph))
            photo_scaled = photo.resize((target_w, target_h), Image.Resampling.LANCZOS)
            photo_arr = np.array(photo_scaled)
            
            canvas = np.zeros((target_size, target_size, 3), dtype=np.uint8)
            ox = (target_size - target_w) // 2
            canvas[:, ox : ox + target_w] = photo_arr
            
            # Sample width for wing reflection
            sw = min(35, target_w)
            left_sample = photo_arr[:, :sw, :]
            for x in range(ox):
                dx = ox - x
                canvas[:, x] = left_sample[:, dx % sw]
                
            right_sample = photo_arr[:, -sw:, :]
            for x in range(ox + target_w, target_size):
                dx = x - (ox + target_w)
                canvas[:, x] = right_sample[:, sw - 1 - (dx % sw)]
                
            # Smooth blur on wings
            canvas_im = Image.fromarray(canvas)
            blurred = canvas_im.filter(ImageFilter.GaussianBlur(radius=6))
            blurred_arr = np.array(blurred)
            
            blend = 25
            final_arr = np.copy(canvas)
            for x in range(target_size):
                if x < ox - blend:
                    final_arr[:, x] = blurred_arr[:, x]
                elif x < ox:
                    alpha = (ox - x) / blend
                    final_arr[:, x] = (blurred_arr[:, x] * alpha + canvas[:, x] * (1.0 - alpha)).astype(np.uint8)
                elif x > ox + target_w + blend:
                    final_arr[:, x] = blurred_arr[:, x]
                elif x > ox + target_w:
                    alpha = (x - (ox + target_w)) / blend
                    final_arr[:, x] = (blurred_arr[:, x] * alpha + canvas[:, x] * (1.0 - alpha)).astype(np.uint8)
                    
            result_im = Image.fromarray(final_arr)
            
        # CASE 3: Landscape photo (aspect > 1.14)
        else:
            target_w = target_size
            target_h = int(ph * (target_w / pw))
            photo_scaled = photo.resize((target_w, target_h), Image.Resampling.LANCZOS)
            photo_arr = np.array(photo_scaled)
            
            canvas = np.zeros((target_size, target_size, 3), dtype=np.uint8)
            oy = (target_size - target_h) // 2
            canvas[oy : oy + target_h, :] = photo_arr
            
            sh = min(35, target_h)
            top_sample = photo_arr[:sh, :, :]
            for y in range(oy):
                dy = oy - y
                canvas[y, :] = top_sample[dy % sh, :]
                
            bot_sample = photo_arr[-sh:, :, :]
            for y in range(oy + target_h, target_size):
                dy = y - (oy + target_h)
                canvas[y, :] = bot_sample[sh - 1 - (dy % sh), :]
                
            canvas_im = Image.fromarray(canvas)
            blurred = canvas_im.filter(ImageFilter.GaussianBlur(radius=6))
            blurred_arr = np.array(blurred)
            
            blend = 25
            final_arr = np.copy(canvas)
            for y in range(target_size):
                if y < oy - blend:
                    final_arr[y, :] = blurred_arr[y, :]
                elif y < oy:
                    alpha = (oy - y) / blend
                    final_arr[y, :] = (blurred_arr[y, :] * alpha + canvas[y, :] * (1.0 - alpha)).astype(np.uint8)
                elif y > oy + target_h + blend:
                    final_arr[y, :] = blurred_arr[y, :]
                elif y > oy + target_h:
                    alpha = (y - (oy + target_h)) / blend
                    final_arr[y, :] = (blurred_arr[y, :] * alpha + canvas[y, :] * (1.0 - alpha)).astype(np.uint8)
                    
            result_im = Image.fromarray(final_arr)
            
        # Save output in both .webp and .png / .jpg if they exist
        result_im.save(file_path, quality=95)
        
        # Also sync sibling extensions (.png or .jpg)
        base, ext = os.path.splitext(file_path)
        for sibling_ext in ['.png', '.webp', '.jpg']:
            sib_path = base + sibling_ext
            if os.path.exists(sib_path) and sib_path != file_path:
                result_im.save(sib_path, quality=95)
                
        return True, f"Fixed: pads=[{left_pad},{top_pad},{right_pad},{bot_pad}] aspect={aspect:.2f} -> {target_size}x{target_size}"
        
    except Exception as e:
        return False, str(e)

if __name__ == '__main__':
    with open('scripts/real_photo_issues.json', 'r', encoding='utf-8') as f:
        items = json.load(f)
        
    # Filter to photographs that have at least 2 non-white corners inside
    # and exclude 01_packshots that are isolated products
    targets = [x for x in items if x['nw_corners'] >= 2]
    
    # Also explicitly add crystal charm extra images
    for i in range(1, 7):
        p = f'assets/products/crystal-beaded-phone-charm/extra/0{i}_extra.webp'
        if not any(t['path'] == p for t in targets):
            targets.append({'path': p, 'product': 'crystal-beaded-phone-charm'})
            
    for i in range(1, 6):
        p = f'assets/products/crystal-butterfly-beaded-phone-charm/extra/0{i}_extra.webp'
        if not any(t['path'] == p for t in targets):
            targets.append({'path': p, 'product': 'crystal-butterfly-beaded-phone-charm'})
            
    print(f"Total photos to convert to full 1:1 bleed: {len(targets)}")
    
    fixed_count = 0
    for item in targets:
        p = item['path']
        ok, msg = process_image_to_full_bleed(p)
        if ok:
            fixed_count += 1
            print(f"[FIXED] {p}: {msg}")
        else:
            print(f"[SKIP] {p}: {msg}")
            
    print(f"\nProcessing complete! Successfully fixed and converted {fixed_count} photos to full 1:1 bleed.")
