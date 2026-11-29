import json
import os
from PIL import Image
import numpy as np

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    if len(hex_str) == 3:
        hex_str = ''.join(c*2 for c in hex_str)
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def get_image_color(path):
    if not os.path.exists(path):
        return None, 0, 'FILE_NOT_FOUND'
    try:
        im = Image.open(path).convert('RGB')
        arr = np.array(im)
        mask = ~((arr[:, :, 0] > 235) & (arr[:, :, 1] > 235) & (arr[:, :, 2] > 235))
        if np.sum(mask) == 0:
            return (255, 255, 255), 255, 'ALL_WHITE'
        fg = arr[mask]
        mean_rgb = np.mean(fg, axis=0)
        brightness = np.mean(mean_rgb)
        return mean_rgb, brightness, 'OK'
    except Exception as e:
        return None, 0, str(e)

print(f"Deep catalog audit of {len(products)} products...")

report = []

for p in products:
    handle = p.get('handle', '')
    title = p.get('title', '')
    primary = p.get('primary_image', '')
    colors = p.get('colors', [])
    
    if not colors:
        continue
        
    c0 = colors[0]
    c0_img = c0.get('image', '')
    c0_name = c0.get('name', '')
    c0_hex = c0.get('hex', '')
    
    # Check 1: Does primary_image match colors[0].image?
    primary_c0_mismatch = (primary != c0_img)
    matched_color_idx = None
    for idx, c in enumerate(colors):
        if c.get('image') == primary:
            matched_color_idx = idx
            break
            
    # Check 2: Color swatches brightness mismatch
    mismatches = []
    for idx, c in enumerate(colors):
        c_name = c.get('name', '')
        c_hex = c.get('hex', '')
        c_img = c.get('image', '')
        if not c_img or not os.path.exists(c_img):
            mismatches.append(f"Color [{idx}] {c_name} missing image: {c_img}")
            continue
        hex_rgb = hex_to_rgb(c_hex)
        hex_b = sum(hex_rgb) / 3.0
        img_rgb, img_b, status = get_image_color(c_img)
        if status != 'OK':
            continue
            
        # If hex is dark (Black / Dark Blue / etc., b < 60) but image is bright white/cream (b > 150)
        if hex_b < 60 and img_b > 150:
            mismatches.append(f"Color [{idx}] '{c_name}' (hex {c_hex}, b={hex_b:.0f}) has BRIGHT image (b={img_b:.0f}): {c_img}")
        # If hex is white/light (b > 210) but image is dark (b < 80)
        elif hex_b > 210 and img_b < 80:
            mismatches.append(f"Color [{idx}] '{c_name}' (hex {c_hex}, b={hex_b:.0f}) has DARK image (b={img_b:.0f}): {c_img}")

    if primary_c0_mismatch or mismatches:
        report.append({
            'handle': handle,
            'title': title,
            'primary': primary,
            'c0_name': c0_name,
            'c0_hex': c0_hex,
            'c0_img': c0_img,
            'primary_c0_mismatch': primary_c0_mismatch,
            'matched_color_idx': matched_color_idx,
            'mismatches': mismatches
        })

print(f"\nFound {len(report)} products with primary/color mismatches:\n")
for r in report:
    print(f"=== {r['handle']} ({r['title']}) ===")
    if r['primary_c0_mismatch']:
        print(f"  PRIMARY MISMATCH: primary_image is {r['primary']}, but colors[0] is {r['c0_name']} ({r['c0_img']}). Primary matches color [{r['matched_color_idx']}]")
    for m in r['mismatches']:
        print(f"  COLOR MISMATCH: {m}")
    print()
