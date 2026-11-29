import os
from PIL import Image

folder = "assets/products/luxury-crossbody-wallet-phone-case/extra"
for f in sorted(os.listdir(folder)):
    p = os.path.join(folder, f)
    im = Image.open(p)
    # Check if there is an unclipped case
    print(f, im.size, im.mode)
