import os, json
from PIL import Image
import numpy as np

with open('scripts/all_detected_defects.json', 'r', encoding='utf-8') as f:
    defects = json.load(f)

# Filter for defects in packshot images
target_defects = [
    d for d in defects 
    if ('packshot' in d['path'].lower() or '/black/' in d['path'] or '/white/' in d['path'] or '/orange/' in d['path'] or '/blue/' in d['path'])
    and d['type'] in ['DIRTY_CORNERS', 'CUTOFF_EDGE']
]

print(f"Targeting {len(target_defects)} packshot defects...")

fixed = 0
for d in target_defects:
    img_path = d['path']
    if not os.path.exists(img_path):
        continue
    try:
        im = Image.open(img_path).convert('RGB')
        arr = np.array(im)
        h, w, _ = arr.shape
        
        # Bounding box of content (< 240)
        non_white = np.where(np.any(arr < 240, axis=2))
        if len(non_white[0]) == 0:
            continue
            
        y_min, y_max = np.min(non_white[0]), np.max(non_white[0])
        x_min, x_max = np.min(non_white[1]), np.max(non_white[1])
        
        # Crop subject
        cropped = im.crop((x_min, y_min, x_max, y_max))
        cw, ch = cropped.size
        
        # Scale to fit 880x880 inside 1024x1024 pure white canvas
        max_dim = 880
        scale = min(max_dim / max(cw, 1), max_dim / max(ch, 1), 1.0)
        new_w = max(1, int(cw * scale))
        new_h = max(1, int(ch * scale))
        resized_sub = cropped.resize((new_w, new_h), Image.Resampling.LANCZOS)
        
        canvas = Image.new('RGB', (1024, 1024), (255, 255, 255))
        canvas.paste(resized_sub, ((1024 - new_w) // 2, (1024 - new_h) // 2))
        
        c_arr = np.array(canvas)
        c_arr[:8, :, :] = 255
        c_arr[-8:, :, :] = 255
        c_arr[:, :8, :] = 255
        c_arr[:, -8:, :] = 255
        
        clean_im = Image.fromarray(c_arr)
        clean_im.save(img_path, 'WEBP', quality=95)
        png_path = img_path.replace('.webp', '.png')
        clean_im.save(png_path, 'PNG', optimize=False)
        print(f"Cleaned and centered: {img_path}")
        fixed += 1
    except Exception as e:
        print(f"Error on {img_path}: {e}")

print(f"Fast targeted centering complete! Fixed {fixed} packshots.")
