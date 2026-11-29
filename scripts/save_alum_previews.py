import os
from PIL import Image

folder = 'assets/products/aluminium-frame-transparent-case/extra'
for f in sorted(os.listdir(folder)):
    if f.endswith('.webp'):
        im = Image.open(f'{folder}/{f}')
        im.resize((200, 200)).save(f'scripts/prev_alum_{f}.jpg')
        print(f"Saved scripts/prev_alum_{f}.jpg")
