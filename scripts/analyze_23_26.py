from PIL import Image
import numpy as np

for name in ['scripts/magsafe_clear_23.jpg', 'scripts/magsafe_compatible_26.jpg']:
    im = Image.open(name).convert('RGB')
    arr = np.array(im)
    w, h = im.size
    print(f"=== {name} ===")
    print("Size:", w, h)
    # Check camera plateau
    cam = arr[int(h*0.15):int(h*0.35), int(w*0.3):int(w*0.5)]
    print("Cam plateau mean:", cam.mean(axis=(0,1)).round(1))
    # Check phone back
    back = arr[int(h*0.4):int(h*0.6), int(w*0.35):int(w*0.65)]
    print("Phone back mean:", back.mean(axis=(0,1)).round(1))
