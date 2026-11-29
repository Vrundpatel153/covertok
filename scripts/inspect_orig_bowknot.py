import os
from PIL import Image

folder = 'assets/products/9875994280234'
for f in sorted(os.listdir(folder)):
    if f.endswith('.webp') or f.endswith('.jpg'):
        fp = os.path.join(folder, f)
        im = Image.open(fp)
        print(f"{f}: size={im.size}, mode={im.mode}")
        # Save thumbnail preview
        im.resize((200, 200)).save(f'scripts/prev_orig_{f}.jpg')
