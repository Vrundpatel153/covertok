import numpy as np
from PIL import Image

# Load classic-white and lime-green to inspect the chain
base = "assets/products/glow-sand-airpods-cases-playful-luminous"

cw = Image.open(f"{base}/classic-white/01_packshot.png").convert("RGBA")
lg = Image.open(f"{base}/lime-green/01_packshot.png").convert("RGBA")
no = Image.open(f"{base}/neon-orange/01_packshot.png").convert("RGBA")
ab = Image.open(f"{base}/aqua-blue/01_packshot.png").convert("RGBA")

print("classic-white size:", cw.size)
print("lime-green size:", lg.size)
print("neon-orange size:", no.size)
print("aqua-blue size:", ab.size)

# Find where the chain is located in classic-white
# Background is white (255, 255, 255)
arr_cw = np.array(cw)
mask_nonwhite = np.any(arr_cw[:, :, :3] < 248, axis=-1)

# Find bounding box of non-white pixels on the right side (x > 500)
y_indices, x_indices = np.where(mask_nonwhite)
x_min, x_max = x_indices.min(), x_indices.max()
y_min, y_max = y_indices.min(), y_indices.max()

print(f"Overall object bbox: x=[{x_min}, {x_max}], y=[{y_min}, {y_max}]")

# Specifically inspect the chain area: x from ~680 to 800
chain_crop = cw.crop((680, 350, 780, 750))
chain_crop.save("scripts/chain_crop_preview.png")
print("Saved scripts/chain_crop_preview.png")
