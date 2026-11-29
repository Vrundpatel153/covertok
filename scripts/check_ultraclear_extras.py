import os
from PIL import Image

base_dir = 'assets/products/ultra-clear-sideless-anti-yellow-back-case/extra'
files = [f for f in os.listdir(base_dir) if f.endswith(('.webp', '.png', '.jpg'))]
print("Ultra clear extra files:", files)

sheet = Image.new('RGB', (1000, 1000), (255, 255, 255))
for i, f in enumerate(files[:8]):
    p = os.path.join(base_dir, f)
    im = Image.open(p).convert('RGB')
    im.thumbnail((300, 300))
    r = i // 3
    c = i % 3
    sheet.paste(im, (c * 330 + 10, r * 330 + 10))

out_path = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/ultraclear_extras_sheet.jpg'
sheet.save(out_path)
print("Saved ultraclear_extras_sheet.jpg")
