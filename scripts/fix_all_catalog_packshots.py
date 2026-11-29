import os, json
from PIL import Image
import numpy as np

def clean_and_center_packshot(img_path):
    if not os.path.exists(img_path):
        return False
    try:
        im = Image.open(img_path).convert('RGB')
        arr = np.array(im)
        h, w, _ = arr.shape
        
        # Check corners
        tl = arr[:15, :15, :3].mean()
        tr = arr[:15, -15:, :3].mean()
        bl = arr[-15:, :15, :3].mean()
        br = arr[-15:, -15:, :3].mean()
        
        # Check border pixels
        left_edge_dark = np.sum(arr[:, 0, :3] < 240)
        right_edge_dark = np.sum(arr[:, -1, :3] < 240)
        top_edge_dark = np.sum(arr[0, :, :3] < 240)
        
        needs_fix = (
            any(c < 245 for c in [tl, tr, bl, br]) or
            left_edge_dark > 5 or right_edge_dark > 5 or top_edge_dark > 5
        )
        
        if not needs_fix:
            # Outermost 6 pixels should always be strictly 255
            if not np.all(arr[:6, :, :] == 255) or not np.all(arr[-6:, :, :] == 255) or not np.all(arr[:, :6, :] == 255) or not np.all(arr[:, -6:, :] == 255):
                arr[:6, :, :] = 255
                arr[-6:, :, :] = 255
                arr[:, :6, :] = 255
                arr[:, -6:, :] = 255
                fixed_im = Image.fromarray(arr)
                fixed_im.save(img_path, 'WEBP', quality=95)
                png_path = img_path.replace('.webp', '.png')
                if os.path.exists(png_path):
                    fixed_im.save(png_path, 'PNG')
            return False

        # If it needs fixing:
        # Find the bounding box of non-white content (< 245)
        non_white = np.where(np.any(arr < 245, axis=2))
        if len(non_white[0]) == 0:
            return False
            
        y_min, y_max = np.min(non_white[0]), np.max(non_white[0])
        x_min, x_max = np.min(non_white[1]), np.max(non_white[1])
        
        # Add 10px margin around subject
        y_min = max(0, y_min - 10)
        y_max = min(h, y_max + 10)
        x_min = max(0, x_min - 10)
        x_max = min(w, x_max + 10)
        
        cropped = im.crop((x_min, y_min, x_max, y_max))
        cw, ch = cropped.size
        
        # Target canvas 1024x1024 pure white
        # Scale cropped subject to fit comfortably within 880x880 (giving 72px padding around)
        max_dim = 880
        scale = min(max_dim / max(cw, 1), max_dim / max(ch, 1), 1.0)
        new_w = int(cw * scale)
        new_h = int(ch * scale)
        resized_sub = cropped.resize((new_w, new_h), Image.Resampling.LANCZOS)
        
        canvas = Image.new('RGB', (1024, 1024), (255, 255, 255))
        paste_x = (1024 - new_w) // 2
        paste_y = (1024 - new_h) // 2
        canvas.paste(resized_sub, (paste_x, paste_y))
        
        # Clean canvas margins
        c_arr = np.array(canvas)
        c_arr[:8, :, :] = 255
        c_arr[-8:, :, :] = 255
        c_arr[:, :8, :] = 255
        c_arr[:, -8:, :] = 255
        
        fixed_im = Image.fromarray(c_arr)
        fixed_im.save(img_path, 'WEBP', quality=95)
        png_path = img_path.replace('.webp', '.png')
        if os.path.exists(png_path) or True:
            fixed_im.save(png_path, 'PNG')
            
        print(f"Fixed & centered on pure white: {img_path}")
        return True
    except Exception as e:
        print(f"Error fixing {img_path}: {e}")
        return False

with open('assets/products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

fixed_count = 0
for p in products:
    # check all packshots and variant images
    imgs = set()
    if p.get('primary_image'): imgs.add(p.get('primary_image'))
    for img in p.get('images', []):
        if 'packshot' in img.lower() or 'extra' in img.lower():
            imgs.add(img)
    for c in p.get('colors', []):
        c_img = c.get('image') or c.get('img')
        if c_img: imgs.add(c_img)
        for ci in c.get('images', []):
            if 'packshot' in ci.lower(): imgs.add(ci)
            
    for img_path in sorted(imgs):
        if clean_and_center_packshot(img_path):
            fixed_count += 1

print(f"Total packshots fixed and centered: {fixed_count}")
