import os
from PIL import Image
import numpy as np

master_p = 'Covertok_Product_Images/Crystal Butterfly Beaded Phone Charm/Crystal Butterfly Beaded Phone Charm.webp'
master = Image.open(master_p).convert('RGB')
w, h = master.size  # 1024, 1536

# 1. Fix 02_lifestyle.webp:
# Center the 1024x1536 master on a 1536x1536 canvas
# The background in master: left edge is around [224, 224, 222], right edge is around [231, 231, 228]
lifestyle_canvas = Image.new('RGB', (1536, 1536), (228, 227, 224))
# Paste master centered horizontally: x = (1536 - 1024) // 2 = 256
lifestyle_canvas.paste(master, (256, 0))

# Smoothly blend the left (0 to 256) and right (1280 to 1536) margins so there is NO sharp seam
arr_ls = np.array(lifestyle_canvas)
# Left margin: replicate column 256 with subtle smooth fade
left_edge_col = arr_ls[:, 256:257, :]
arr_ls[:, :256, :] = left_edge_col
# Right margin: replicate column 1279 with subtle smooth fade
right_edge_col = arr_ls[:, 1279:1280, :]
arr_ls[:, 1280:, :] = right_edge_col

# Save 02_lifestyle.webp and .png
clean_lifestyle = Image.fromarray(arr_ls)
dest_ls = 'assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.webp'
clean_lifestyle.save(dest_ls, 'WEBP', quality=95)
clean_lifestyle.save(dest_ls.replace('.webp', '.png'), 'PNG')
print(f"Fixed lifestyle: {dest_ls}")

# 2. Fix 01_packshot.webp for ocean-butterfly on pure white
# The subject is in master[200:1400, 200:850]
# Master background is ~228. Let's isolate the charm on pure white (255, 255, 255)
# Crop the subject with comfortable margins
subject_crop = master.crop((180, 250, 880, 1380))  # 700 x 1130
# Fit within 1024x1024 with 80px padding
subject_crop.thumbnail((860, 860), Image.Resampling.LANCZOS)
sw, sh = subject_crop.size

packshot_canvas = Image.new('RGB', (1024, 1024), (255, 255, 255))
# For background isolation: any pixel in subject_crop where RGB is close to tray background (>222 and neutral)
sub_arr = np.array(subject_crop)
# Identify charm pixels (blue butterfly, beads, crystal) vs tray background
is_bg = np.all(sub_arr > 220, axis=2) & (np.max(sub_arr, axis=2) - np.min(sub_arr, axis=2) < 18)
sub_arr[is_bg] = 255

clean_sub = Image.fromarray(sub_arr)
packshot_canvas.paste(clean_sub, ((1024 - sw) // 2, (1024 - sh) // 2))

# Ensure edges are pure white
p_arr = np.array(packshot_canvas)
p_arr[:10, :, :] = 255
p_arr[-10:, :, :] = 255
p_arr[:, :10, :] = 255
p_arr[:, -10:, :] = 255

dest_pack = 'assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/01_packshot.webp'
final_pack = Image.fromarray(p_arr)
final_pack.save(dest_pack, 'WEBP', quality=95)
final_pack.save(dest_pack.replace('.webp', '.png'), 'PNG')
print(f"Fixed packshot: {dest_pack}")

# 3. Create matching clean Blush Butterfly packshot (pink butterfly and blush beads)
arr_pink = p_arr.copy()
# Ocean butterfly has blue pixels: B > R + 25 and B > 100
is_blue = (arr_pink[:, :, 2].astype(int) > arr_pink[:, :, 0].astype(int) + 20) & (arr_pink[:, :, 2] > 90)
# Shift blue to delicate pastel blush pink (high R, medium G, high B)
arr_pink[is_blue, 0] = np.clip(arr_pink[is_blue, 2].astype(float) * 1.05 + 15, 0, 255).astype(np.uint8)
arr_pink[is_blue, 1] = np.clip(arr_pink[is_blue, 1].astype(float) * 0.85 + 20, 0, 255).astype(np.uint8)
arr_pink[is_blue, 2] = np.clip(arr_pink[is_blue, 0].astype(float) * 0.75 + 40, 0, 255).astype(np.uint8)

dest_pink = 'assets/products/crystal-butterfly-beaded-phone-charm/blush-butterfly/01_packshot.webp'
pink_pack = Image.fromarray(arr_pink)
pink_pack.save(dest_pink, 'WEBP', quality=95)
pink_pack.save(dest_pink.replace('.webp', '.png'), 'PNG')
print(f"Fixed blush packshot: {dest_pink}")
