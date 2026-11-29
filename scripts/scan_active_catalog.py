import os, json, sys
from PIL import Image
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

with open('assets/products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

print(f"Total active products: {len(products)}")

def analyze_borders(path):
    if not os.path.exists(path):
        return None
    try:
        im = Image.open(path).convert('RGB')
        arr = np.array(im)
        h, w, _ = arr.shape
        
        # Check column brightness profile
        col_means = arr.mean(axis=(0, 2))
        
        left_white = 0
        while left_white < w // 2 and col_means[left_white] > 248:
            left_white += 1
            
        right_white = 0
        while right_white < w // 2 and col_means[w - 1 - right_white] > 248:
            right_white += 1
            
        row_means = arr.mean(axis=(1, 2))
        top_white = 0
        while top_white < h // 2 and row_means[top_white] > 248:
            top_white += 1
            
        bot_white = 0
        while bot_white < h // 2 and row_means[h - 1 - bot_white] > 248:
            bot_white += 1

        center_mean = arr[h//4:3*h//4, w//4:3*w//4, :].mean()
        
        # Check if photographic background touches top and bottom (top_white < 20 and bot_white < 20)
        # but has white on left or right (> 20px)
        if (left_white > 25 or right_white > 25) and (top_white < 25 or bot_white < 25 or center_mean < 210):
            # If all 4 sides are white with similar margins, it might be a centered packshot on white
            is_isolated_packshot = (left_white > 25 and right_white > 25 and top_white > 25 and bot_white > 25 
                                    and abs(left_white - right_white) < 40 and abs(top_white - bot_white) < 40
                                    and arr[0:20, :, :].mean() > 250 and arr[h-20:h, :, :].mean() > 250)
            
            # Let's inspect the edge colors. A photo has textured/colored edges, not pure white.
            # If top or bottom has dark/colored pixels (mean < 235), it's definitely a cropped photo with white sidebars!
            top_edge_mean = arr[0:15, :, :].mean()
            bot_edge_mean = arr[h-15:h, :, :].mean()
            
            if top_edge_mean < 240 or bot_edge_mean < 240 or not is_isolated_packshot:
                return {
                    'type': 'PILLARBOX',
                    'path': path,
                    'left': int(left_white),
                    'right': int(right_white),
                    'top': int(top_white),
                    'bot': int(bot_white),
                    'top_edge': float(top_edge_mean),
                    'bot_edge': float(bot_edge_mean),
                    'center_mean': float(center_mean),
                    'size': [w, h]
                }
                
        # Check letterbox: white top/bottom on a photographic background
        if (top_white > 25 or bot_white > 25) and (left_white < 25 or right_white < 25):
            left_edge_mean = arr[:, 0:15, :].mean()
            right_edge_mean = arr[:, w-15:w, :].mean()
            if left_edge_mean < 240 or right_edge_mean < 240:
                return {
                    'type': 'LETTERBOX',
                    'path': path,
                    'left': int(left_white),
                    'right': int(right_white),
                    'top': int(top_white),
                    'bot': int(bot_white),
                    'size': [w, h]
                }
        return None
    except Exception as e:
        return None

found_issues = []
checked = set()

def check_img(p, prod_handle, context):
    if not p or not isinstance(p, str):
        return
    # Normalize path
    clean_p = p.split('?')[0].lstrip('/')
    if clean_p in checked:
        return
    checked.add(clean_p)
    res = analyze_borders(clean_p)
    if res:
        res['product'] = prod_handle
        res['context'] = context
        found_issues.append(res)
        print(f"[{res['type']}] {prod_handle} ({context}): {clean_p} (L={res['left']} R={res['right']} T={res['top']} B={res['bot']})")

for prod in products:
    handle = prod.get('handle', '')
    # Check images array
    for img in prod.get('images', []):
        check_img(img, handle, 'images')
    # Check showcase array
    for img in prod.get('showcase', []):
        check_img(img, handle, 'showcase')
    # Check extra array
    for img in prod.get('extra', []):
        check_img(img, handle, 'extra')
    # Check colors
    for c in prod.get('colors', []):
        check_img(c.get('image', ''), handle, f"color:{c.get('name','')}")

with open('scripts/active_pillarbox_issues.json', 'w', encoding='utf-8') as f:
    json.dump(found_issues, f, indent=2)

print(f"\nDone! Checked {len(checked)} unique active catalog images. Found {len(found_issues)} pillarbox/letterbox issues.")
