from PIL import Image
import numpy as np

for name in ['brand_iphone16_pro.jpg', 'brand_iphone16_promax.jpg', 'brand_iphone15_pro.jpg']:
    p = 'assets/' + name
    im = Image.open(p).convert('RGB')
    print(f"=== {name} ===")
    print("Size:", im.size)
    # Check top-left, center, bottom-right
    arr = np.array(im)
    print("Center 100x100 mean:", arr[462:562, 462:562].mean(axis=(0,1)).round(1))
