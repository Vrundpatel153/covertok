import os, json, sys
from PIL import Image
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

def analyze_image_borders(path):
    try:
        im = Image.open(path).convert('RGB')
        arr = np.array(im)
        h, w, _ = arr.shape
        
        # Check column brightness profile
        col_means = arr.mean(axis=(0, 2))
        
        # Count white columns on the left and right (brightness > 248)
        left_white_cols = 0
        while left_white_cols < w // 2 and col_means[left_white_cols] > 248:
            left_white_cols += 1
            
        right_white_cols = 0
        while right_white_cols < w // 2 and col_means[w - 1 - right_white_cols] > 248:
            right_white_cols += 1
            
        # Count white rows on top and bottom
        row_means = arr.mean(axis=(1, 2))
        top_white_rows = 0
        while top_white_rows < h // 2 and row_means[top_white_rows] > 248:
            top_white_rows += 1
            
        bot_white_rows = 0
        while bot_white_rows < h // 2 and row_means[h - 1 - bot_white_rows] > 248:
            bot_white_rows += 1

        # Check if the center is a non-white photo/subject (mean < 235)
        center_mean = arr[h//4:3*h//4, w//4:3*w//4, :].mean()
        
        # Pillarbox: substantial white margins on left AND right (> 30px)
        # while top/bottom have LESS white margins (or none at all, top_white_rows < 15 or bot_white_rows < 15)
        # and the image is not just a packshot on white
        if left_white_cols > 30 and right_white_cols > 30:
            if top_white_rows < 20 or bot_white_rows < 20 or center_mean < 200:
                return {
                    'type': 'PILLARBOX',
                    'path': path,
                    'left_margin': int(left_white_cols),
                    'right_margin': int(right_white_cols),
                    'top_margin': int(top_white_rows),
                    'bot_margin': int(bot_white_rows),
                    'center_mean': float(center_mean),
                    'size': [w, h]
                }
                
        if top_white_rows > 30 and bot_white_rows > 30:
            if left_white_cols < 20 or right_white_cols < 20:
                return {
                    'type': 'LETTERBOX',
                    'path': path,
                    'left_margin': int(left_white_cols),
                    'right_margin': int(right_white_cols),
                    'top_margin': int(top_white_rows),
                    'bot_margin': int(bot_white_rows),
                    'center_mean': float(center_mean),
                    'size': [w, h]
                }
                
        return None
    except Exception as e:
        return None

results = []
count = 0
for root, dirs, files in os.walk('assets/products'):
    for f in sorted(files):
        if f.endswith('.webp'):
            p = os.path.join(root, f).replace('\\', '/')
            count += 1
            res = analyze_image_borders(p)
            if res:
                results.append(res)
                print(f"[{res['type']}] L={res['left_margin']} R={res['right_margin']} T={res['top_margin']} B={res['bot_margin']} -> {p}")

with open('scripts/all_pillarboxed_images.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2)

print(f"\nScan complete! Scanned {count} images. Found {len(results)} with white remaining space around photo.")
