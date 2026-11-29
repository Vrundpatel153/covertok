import glob, os
from PIL import Image

models = sorted(glob.glob('assets/products/*/showcase/01_model.webp'))

cols = 7
rows = 4
w, h = 300, 300
sheet = Image.new('RGB', (w * cols, h * rows), (255, 255, 255))

for idx, m in enumerate(models):
    im = Image.open(m).convert('RGB')
    thumb = im.resize((w, h), Image.Resampling.LANCZOS)
    col = idx % cols
    row = idx // cols
    sheet.paste(thumb, (col * w, row * h))

out_path = r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\all_28_model_sheet.jpg'
sheet.save(out_path, quality=85)
print('Saved all 28 model sheet to:', out_path)
