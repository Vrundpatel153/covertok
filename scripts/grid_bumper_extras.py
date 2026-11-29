import os
from PIL import Image, ImageDraw, ImageFont

base_dir = 'assets/products/bumper-case/extra'
files = [f for f in os.listdir(base_dir) if f.endswith('.png')]

sheet = Image.new('RGB', (1600, 1600), (255, 255, 255))
draw = ImageDraw.Draw(sheet)
font = ImageFont.load_default()

for i, f in enumerate(files):
    im = Image.open(os.path.join(base_dir, f)).convert('RGB')
    im.thumbnail((360, 360))
    r = i // 4
    c = i % 4
    ox = c * 400 + (400 - im.width) // 2
    oy = r * 400 + (360 - im.height) // 2
    sheet.paste(im, (ox, oy))
    draw.text((c * 400 + 10, r * 400 + 370), f, fill=(0, 0, 0), font=font)

sheet.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/bumper_all_extras.jpg')
print("Saved bumper_all_extras.jpg")
