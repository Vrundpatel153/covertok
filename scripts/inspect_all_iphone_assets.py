from PIL import Image
import numpy as np

for name in ['assets/brand_iphone16.jpg', 'assets/brand_iphone15_pro.jpg', 'assets/collections/card_01_iphone_bg.png', 'assets/popular_choice/card1_iphone_covers_clean.png']:
    im = Image.open(name)
    print(f"=== {name} ===")
    print("Mode:", im.mode, "Size:", im.size)
