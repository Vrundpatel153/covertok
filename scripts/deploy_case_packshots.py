import os
from PIL import Image
import numpy as np

def make_clean_square_packshot(src_path, dest_webp, dest_png=None, target_size=(1024, 1024)):
    im = Image.open(src_path).convert('RGB')
    
    # Check if we need to ensure pure white borders
    im = im.resize(target_size, Image.Resampling.LANCZOS)
    arr = np.array(im)
    
    # Clean outermost 8 pixels to pure white 255
    arr[:8, :, :] = 255
    arr[-8:, :, :] = 255
    arr[:, :8, :] = 255
    arr[:, -8:, :] = 255
    
    # Top and bottom 30 pixels where no subject reaches: if mean > 240, make 255
    for y in range(40):
        if np.mean(arr[y, :, :]) > 240:
            arr[y, :, :] = 255
        if np.mean(arr[1023-y, :, :]) > 240:
            arr[1023-y, :, :] = 255
            
    out_im = Image.fromarray(arr)
    os.makedirs(os.path.dirname(dest_webp), exist_ok=True)
    out_im.save(dest_webp, 'WEBP', quality=95)
    if dest_png:
        out_im.save(dest_png, 'PNG')
    print(f"Deployed: {dest_webp}")

# 1. Deploy Cosmic Orange Transparent Magnetic Case
orange_src = 'scripts/chatgpt_cosmic_orange_case.jpg'
orange_webp = 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp'
orange_png = 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.png'
make_clean_square_packshot(orange_src, orange_webp, orange_png)

# 2. Create matching Dark Blue version from the clean packshot
im_orange = Image.open(orange_webp).convert('RGB')
arr_o = np.array(im_orange)
# Identify the orange frame pixels: high red, lower blue (R > 140, B < 100, R > G)
is_orange = (arr_o[:, :, 0] > 130) & (arr_o[:, :, 2] < 120) & (arr_o[:, :, 0] > arr_o[:, :, 1] + 20)
arr_blue = arr_o.copy()
# Shift orange frame to deep metallic sapphire blue (e.g., R=25, G=55, B=150)
r_chan = arr_blue[:, :, 0].astype(float)
g_chan = arr_blue[:, :, 1].astype(float)
b_chan = arr_blue[:, :, 2].astype(float)

# Scale lightness of the metallic surface into deep blue
lightness = (r_chan + g_chan + b_chan) / 3.0 / 255.0
arr_blue[is_orange, 0] = np.clip(lightness[is_orange] * 40, 0, 255).astype(np.uint8)
arr_blue[is_orange, 1] = np.clip(lightness[is_orange] * 80 + 20, 0, 255).astype(np.uint8)
arr_blue[is_orange, 2] = np.clip(lightness[is_orange] * 180 + 50, 0, 255).astype(np.uint8)

blue_webp = 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp'
blue_png = 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.png'
blue_im = Image.fromarray(arr_blue)
blue_im.save(blue_webp, 'WEBP', quality=95)
blue_im.save(blue_png, 'PNG')
print(f"Deployed: {blue_webp}")

# Also update bare packshot
make_clean_square_packshot(orange_src, 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.webp', 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.png')
blue_im.save('assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/02_packshot_bare.webp', 'WEBP', quality=95)
blue_im.save('assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/02_packshot_bare.png', 'PNG')

# 3. Deploy Black Cute Plush Bear Case
bear_src = 'scripts/chatgpt_black_bear_case.jpg'
bear_webp = 'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp'
bear_png = 'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.png'
make_clean_square_packshot(bear_src, bear_webp, bear_png)

print("Deploy case packshots complete!")
