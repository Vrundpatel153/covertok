import numpy as np
from PIL import Image

base = "assets/products/glow-sand-airpods-cases-playful-luminous"

# 1. Load classic-white to extract chain
cw_im = Image.open(f"{base}/classic-white/01_packshot.png").convert("RGBA")
cw_arr = np.array(cw_im, dtype=np.float32)

# Isolate the chain area
# In classic-white, background is pure white [255, 255, 255]
# Let's extract the chain patch from x=760 to 890, y=410 to 780
chain_patch = cw_im.crop((760, 410, 890, 780))

# 2. Fix neon-orange
no_im = Image.open(f"{base}/neon-orange/01_packshot.png").convert("RGBA")
no_arr = np.array(no_im)

# Wipe ghost smudge on neon-orange: for x >= 760 and y >= 410, where background is near white (>220), reset to 255
for y in range(410, 780):
    for x in range(760, 890):
        # If it's outside the main case body
        no_arr[y, x] = [255, 255, 255, 255]

no_clean = Image.fromarray(no_arr)
# Composite the sharp chain patch
# Chain patch has white background, so we use min blending or mask where patch < 250
patch_arr = np.array(chain_patch)
no_clean_arr = np.array(no_clean)

mask = np.any(patch_arr[:, :, :3] < 252, axis=-1)
for py in range(patch_arr.shape[0]):
    for px in range(patch_arr.shape[1]):
        if mask[py, px]:
            # Blend with clean antialiasing
            alpha = (255.0 - np.mean(patch_arr[py, px, :3])) / 255.0
            alpha = min(1.0, alpha * 1.4)
            tgt_y = 410 + py
            tgt_x = 760 + px
            orig = no_clean_arr[tgt_y, tgt_x, :3].astype(float)
            src = patch_arr[py, px, :3].astype(float)
            res = orig * (1.0 - alpha) + src * alpha
            no_clean_arr[tgt_y, tgt_x, :3] = np.clip(res, 0, 255).astype(np.uint8)

fixed_no = Image.fromarray(no_clean_arr).convert("RGB")
fixed_no.save(f"{base}/neon-orange/01_packshot.png")
fixed_no.save(f"{base}/neon-orange/01_packshot.webp", quality=92)
print("Fixed neon-orange packshot!")

# 3. Fix aqua-blue
ab_im = Image.open(f"{base}/aqua-blue/01_packshot.png").convert("RGBA")
ab_arr = np.array(ab_im)

for y in range(410, 780):
    for x in range(760, 890):
        ab_arr[y, x] = [255, 255, 255, 255]

ab_clean = Image.fromarray(ab_arr)
ab_clean_arr = np.array(ab_clean)

for py in range(patch_arr.shape[0]):
    for px in range(patch_arr.shape[1]):
        if mask[py, px]:
            alpha = (255.0 - np.mean(patch_arr[py, px, :3])) / 255.0
            alpha = min(1.0, alpha * 1.4)
            tgt_y = 410 + py
            tgt_x = 760 + px
            orig = ab_clean_arr[tgt_y, tgt_x, :3].astype(float)
            src = patch_arr[py, px, :3].astype(float)
            res = orig * (1.0 - alpha) + src * alpha
            ab_clean_arr[tgt_y, tgt_x, :3] = np.clip(res, 0, 255).astype(np.uint8)

fixed_ab = Image.fromarray(ab_clean_arr).convert("RGB")
fixed_ab.save(f"{base}/aqua-blue/01_packshot.png")
fixed_ab.save(f"{base}/aqua-blue/01_packshot.webp", quality=92)
print("Fixed aqua-blue packshot!")

# 4. Fix hot-pink: create closed case packshot matching neon-pink but with Hot Pink #EC4899 color
np_im = Image.open(f"{base}/neon-pink/01_packshot.png").convert("RGB")
np_arr = np.array(np_im, dtype=np.float32)

# Adjust neon-pink hue toward hot-pink (rich magenta/fuchsia)
# Neon pink is high red/magenta, hot pink has slightly deeper magenta tone
# Preserve white background (>250) and chain (near neutral gray)
is_sand = (np_arr[:, :, 0] > 180) & (np_arr[:, :, 1] < 160) & (np_arr[:, :, 2] > 120) & (np_arr[:, :, 0] > np_arr[:, :, 1] + 30)
# Deepen the pink slightly to match #EC4899
hp_arr = np_arr.copy()
hp_arr[is_sand, 0] = np.clip(hp_arr[is_sand, 0] * 0.95, 0, 255)
hp_arr[is_sand, 1] = np.clip(hp_arr[is_sand, 1] * 0.75, 0, 255)
hp_arr[is_sand, 2] = np.clip(hp_arr[is_sand, 2] * 1.10, 0, 255)

fixed_hp = Image.fromarray(hp_arr.astype(np.uint8))
fixed_hp.save(f"{base}/hot-pink/01_packshot.png")
fixed_hp.save(f"{base}/hot-pink/01_packshot.webp", quality=92)
print("Fixed hot-pink packshot!")
