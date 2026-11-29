import os, json
from PIL import Image
import numpy as np

def detect_padded_photo(path):
    if not os.path.exists(path):
        return None
    try:
        im = Image.open(path).convert('RGB')
        arr = np.array(im)
        h, w, _ = arr.shape
        
        non_white = (arr < 248).any(axis=2)
        col_nw_count = non_white.sum(axis=0)
        row_nw_count = non_white.sum(axis=1)
        
        active_cols = np.where(col_nw_count > h * 0.05)[0]
        active_rows = np.where(row_nw_count > w * 0.05)[0]
        
        if len(active_cols) == 0 or len(active_rows) == 0:
            return None
            
        x_min, x_max = active_cols[0], active_cols[-1]
        y_min, y_max = active_rows[0], active_rows[-1]
        
        content_w = x_max - x_min + 1
        content_h = y_max - y_min + 1
        
        left_pad = x_min
        right_pad = w - 1 - x_max
        top_pad = y_min
        bot_pad = h - 1 - y_max
        
        # Check boundary fill
        test_col_left = non_white[max(0, y_min+10):min(h, y_max-10), min(w-1, x_min+10)].mean() if content_h > 20 and content_w > 20 else 0
        test_col_right = non_white[max(0, y_min+10):min(h, y_max-10), max(0, x_max-10)].mean() if content_h > 20 and content_w > 20 else 0
        test_row_top = non_white[min(h-1, y_min+10), max(0, x_min+10):min(w, x_max-10)].mean() if content_h > 20 and content_w > 20 else 0
        test_row_bot = non_white[max(0, y_max-10), max(0, x_min+10):min(w, x_max-10)].mean() if content_h > 20 and content_w > 20 else 0
        
        is_pillarbox = (left_pad > 20 or right_pad > 20) and (test_col_left > 0.4 or test_col_right > 0.4)
        is_letterbox = (top_pad > 20 or bot_pad > 20) and (test_row_top > 0.4 or test_row_bot > 0.4)
        
        # Also check if it's an image padded uniformly on all 4 sides like [72, 72, 72, 72]
        is_framed_photo = (left_pad > 20 and right_pad > 20 and top_pad > 20 and bot_pad > 20) and \
                          (test_col_left > 0.4 or test_col_right > 0.4 or test_row_top > 0.4 or test_row_bot > 0.4)
        
        if is_pillarbox or is_letterbox or is_framed_photo:
            # Distinguish from packshot: packshots have low fill at boundaries because subject touches only at a curved point
            if (test_col_left > 0.4 or test_col_right > 0.4 or test_row_top > 0.4 or test_row_bot > 0.4):
                return {
                    'path': path,
                    'type': 'PILLARBOX' if (left_pad > 30 and left_pad > top_pad + 20) else ('LETTERBOX' if (top_pad > 30 and top_pad > left_pad + 20) else 'FRAMED'),
                    'size': [w, h],
                    'bbox': [int(x_min), int(y_min), int(x_max), int(y_max)],
                    'pads': [int(left_pad), int(top_pad), int(right_pad), int(bot_pad)],
                    'content_size': [int(content_w), int(content_h)],
                    'col_fill': [float(test_col_left), float(test_col_right)],
                    'row_fill': [float(test_row_top), float(test_row_bot)]
                }
        return None
    except Exception as e:
        return None

with open('assets/products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

found = []
checked = set()

def check(p, handle):
    if not p or not isinstance(p, str): return
    clean = p.split('?')[0].lstrip('/')
    if clean in checked: return
    checked.add(clean)
    res = detect_padded_photo(clean)
    if res:
        res['product'] = handle
        found.append(res)
        print(f"[{res['type']}] {handle}: {clean} pads={res['pads']} bbox={res['bbox']}")

for prod in products:
    h = prod.get('handle', '')
    for img in prod.get('images', []): check(img, h)
    for img in prod.get('showcase', []): check(img, h)
    for img in prod.get('extra', []): check(img, h)
    for c in prod.get('colors', []): check(c.get('image', ''), h)

with open('scripts/all_padded_photos.json', 'w', encoding='utf-8') as f:
    json.dump(found, f, indent=2)

print(f"\nTotal checked: {len(checked)}. Found {len(found)} padded photos across store.")
