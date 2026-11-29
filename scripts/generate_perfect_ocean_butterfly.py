import numpy as np
from PIL import Image

im = Image.open('assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.webp')
arr = np.array(im)
h, w, c = arr.shape # 1536, 1536, 3

# Real content starts at x=256 and ends at x=1279
content = arr[:, 256:1280, :].copy() # 1536 x 1024 x 3

res_arr = np.zeros((1536, 1536, 3), dtype=np.uint8)
# Put content in middle:
res_arr[:, 256:1280, :] = content

# Left 256px: mirror the left 256px of content
res_arr[:, :256, :] = content[:, :256, :][:, ::-1, :]

# Right 256px: mirror the right 256px of content
res_arr[:, 1280:, :] = content[:, -256:, :][:, ::-1, :]

# Verify no white artifacts along boundaries
print("x=254..258 mean RGB:")
for x in range(254, 259):
    print(x, res_arr[:, x, :].mean(axis=0))

print("x=1278..1282 mean RGB:")
for x in range(1278, 1283):
    print(x, res_arr[:, x, :].mean(axis=0))

final_im = Image.fromarray(res_arr)

# Save to ocean-butterfly/02_lifestyle.webp and .png
p_webp = 'assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.webp'
p_png = 'assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.png'

final_im.save(p_png)
final_im.save(p_webp, quality=92, method=6)
print(f"Successfully saved {p_webp} and {p_png}")
