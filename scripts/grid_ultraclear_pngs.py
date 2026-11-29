import os
from PIL import Image, ImageDraw, ImageFont

base_dir = 'assets/products/ultra-clear-sideless-anti-yellow-back-case/extra'
files = [f for f in os.listdir(base_dir) if f.endswith('.png')]

sheet = Image.new('RGB', (1200, 800), (255, 255, 255))
draw = ImageDraw.Draw(sheet)
font = ImageFont.load_default()

for i, f in enumerate(files):
    im = Image.open(os.path.join(base_dir, f)).convert('RGB')
    im.thumbnail((280, 280))
    r = i // 4
    c = i % 4
    ox = c * 300 + (300 - im.width) // 2
    oy = r * 350 + (300 - im.height) // 2
    sheet.paste(im, (ox, oy))
    draw.text((c * 300 + 10, r * 350 + 310), f, fill=(0, 0, 0), font=font)

sheet.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/ultraclear_all_pngs.jpg')
print("Saved ultraclear_all_pngs.jpg")
