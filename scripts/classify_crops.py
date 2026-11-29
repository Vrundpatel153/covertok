import os
from PIL import Image

for f in sorted(os.listdir('scripts/audit_crops')):
    if f.endswith('.jpg'):
        path = os.path.join('scripts/audit_crops', f)
        im = Image.open(path).convert('RGB')
        # Analyze corners vs center of camera box
        w, h = im.size
        # Center of camera box
        center = im.crop((w*0.2, h*0.2, w*0.8, h*0.8))
        import numpy as np
        arr = np.array(center)
        # Count black/dark circles (camera lenses)
        dark = np.sum((arr[:,:,0] < 50) & (arr[:,:,1] < 50) & (arr[:,:,2] < 50))
        # Count white/empty (cutout shows white background)
        pure_white = np.sum((arr[:,:,0] > 245) & (arr[:,:,1] > 245) & (arr[:,:,2] > 245))
        total = arr.shape[0] * arr.shape[1]
        
        status = 'PHONE_FITTED'
        if pure_white / total > 0.35:
            status = 'EMPTY_HOLLOW_CASE'
        elif dark / total < 0.03:
            status = 'UNCERTAIN_CHECK'
            
        print(f"{f[:32]:32s} | dark%: {dark/total*100:4.1f}% | white%: {pure_white/total*100:4.1f}% | status: {status}")
