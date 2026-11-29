import json, os
from PIL import Image
import numpy as np

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

cases = [p for p in products if p.get('category') == 'iphone-cases' or 'iphone-cases' in p.get('collections', [])]

def clean_feature(path):
    if not os.path.exists(path):
        return False
    try:
        im = Image.open(path).convert('RGB')
        arr = np.array(im)
        h, w, _ = arr.shape
        if h != 1254 or w != 1254:
            return False
            
        # Sample background color near top-left and top-right corners
        bg_tl = arr[15, 15]
        bg_tr = arr[15, w - 15]
        bg_color = np.mean([bg_tl, bg_tr], axis=0).astype(np.uint8)
        
        # Check if top region (y: 30 to 150) has non-background pixels (the header box)
        top_sample = arr[30:150, 50:w-50]
        diff_top = np.mean(np.abs(top_sample.astype(float) - bg_color.astype(float)))
        
        if diff_top > 5.0:
            print(f"Cleaning AI text banners from: {path}")
            cleaned = arr.copy()
            # Clear top header card
            cleaned[0:int(h * 0.175), :] = bg_color
            # Clear bottom footer pills
            cleaned[int(h * 0.855):h, :] = bg_color
            
            res = Image.fromarray(cleaned)
            res.save(path, 'WEBP', quality=92)
            png_path = path.replace('.webp', '.png')
            if os.path.exists(png_path) or True:
                res.save(png_path, 'PNG')
            return True
        return False
    except Exception as e:
        print(f"Error cleaning {path}: {e}")
        return False

cleaned_count = 0
for c in cases:
    h = c.get('handle')
    f_path = f'assets/products/{h}/showcase/04_feature.webp'
    if clean_feature(f_path):
        cleaned_count += 1

print(f"Finished! Cleaned {cleaned_count} feature images across 28 phone cases.")
