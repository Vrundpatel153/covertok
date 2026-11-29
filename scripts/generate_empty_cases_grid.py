from PIL import Image, ImageDraw, ImageFont
import os

items = [
    (1, 'transparent-magnetic', 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp'),
    (3, 'crystal-studded-orange', 'assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.webp'),
    (4, 'ultra-clear-sideless', 'assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear/01_packshot.webp'),
    (8, 'luxury-steel-blue', 'assets/products/luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain/steel-blue/01_packshot.webp'),
    (18, 'silver-3d-heart-copy', 'assets/products/silver-3d-love-heart-phone-case-copy/espresso-brown/01_packshot.webp'),
    (28, 'bumper-case', 'assets/products/bumper-case/black/01_packshot.webp')
]

# Create a 3x2 grid of 400x400
grid = Image.new('RGB', (1200, 800), (255, 255, 255))
draw = ImageDraw.Draw(grid)

for i, (idx, name, path) in enumerate(items):
    col = i % 3
    row = i // 3
    x = col * 400
    y = row * 400
    im = Image.open(path).convert('RGB').resize((380, 380))
    grid.paste(im, (x + 10, y + 10))
    draw.rectangle([x+10, y+10, x+390, y+40], fill=(0,0,0,180))
    draw.text((x + 20, y + 15), f"#{idx} {name}", fill=(255,255,0))

grid.save('scripts/empty_cases_grid.jpg', quality=90)
print('Saved scripts/empty_cases_grid.jpg')
