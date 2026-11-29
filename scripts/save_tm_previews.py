import os
from PIL import Image

folder = 'assets/products/transparent-magnetic-wireless-charging-phone-case'
for f in os.listdir(folder + '/extra'):
    if f.endswith('.webp'):
        im = Image.open(f'{folder}/extra/{f}')
        im.resize((300, 300)).save(f'scripts/prev_tm_{f}.jpg')
        print(f"Saved scripts/prev_tm_{f}.jpg")
