import os
from PIL import Image, ImageDraw, ImageFont

base_dir = 'assets/products/transparent-magnetic-wireless-charging-phone-case/extra'
files = [f for f in os.listdir(base_dir) if f.endswith('.png')]
print("Files:", files)

sheet = Image.new('RGB', (1000, 700), (255, 255, 255))
draw = ImageDraw.Draw(sheet)
font = ImageFont.load_default()

for i, f in enumerate(files):
    im = Image.open(os.path.join(base_dir, f)).convert('RGB')
    im.thumbnail((280, 280))
    r = i // 3
    c = i % 3
    sheet.paste(im, (c * 330 + 10, r * 330 + 10))
    draw.text((c * 330 + 10, r * 330 + 300), f, fill=(0, 0, 0), font=font)

sheet.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/transparent_magnetic_extras_sheet.jpg')
print("Saved transparent_magnetic_extras_sheet.jpg")
