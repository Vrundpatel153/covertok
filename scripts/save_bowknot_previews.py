import os
from PIL import Image

folder = 'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet'
for f in ['extra/01_extra.webp', 'extra/02_extra.webp', 'natural-titanium/02_lifestyle.webp']:
    fp = os.path.join(folder, f)
    im = Image.open(fp)
    out_name = 'scripts/preview_' + f.replace('/', '_').replace('\\', '_') + '.jpg'
    im.resize((300, 300)).save(out_name)
    print(f"Saved {out_name}")
