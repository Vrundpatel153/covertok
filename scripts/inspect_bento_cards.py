import os
from PIL import Image

folder = 'assets/collections'
cards = [f'card_{i:02d}' for i in range(1, 8)]

for c in sorted(os.listdir(folder)):
    if c.startswith('card_') and c.endswith('.webp'):
        fp = os.path.join(folder, c)
        im = Image.open(fp)
        print(f"{c}: size={im.size}, mode={im.mode}")
        im.resize((300, 300)).save(f'scripts/prev_{c}.jpg')
