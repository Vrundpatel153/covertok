from PIL import Image
import numpy as np

empty_im = Image.open('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp').convert('RGB')
phone_im = Image.open('scripts/magsafe_clear_23.jpg').convert('RGB')

def get_bbox(im, thresh=245):
    arr = np.array(im)
    non_white = (arr[:,:,0] < thresh) | (arr[:,:,1] < thresh) | (arr[:,:,2] < thresh)
    y, x = np.where(non_white)
    if len(y) == 0: return (0, 0, 0, 0)
    return (x.min(), y.min(), x.max(), y.max())

print("Empty case bbox:", get_bbox(empty_im))
print("Phone bbox:", get_bbox(phone_im))
