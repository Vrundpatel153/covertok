import os
from PIL import Image

folder = 'assets/products/9989730304298'
for f in sorted(os.listdir(folder)):
    if f.startswith('white_') and f.endswith('.png'):
        im = Image.open(f'{folder}/{f}')
        im.resize((200, 200)).save(f'scripts/prev_w_{f}.jpg')
        print(f"Saved scripts/prev_w_{f}.jpg")
