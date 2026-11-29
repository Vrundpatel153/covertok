from PIL import Image
import numpy as np

im = Image.open('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp').convert('RGB')
arr = np.array(im)
w, h = im.size

is_orange = (arr[:,:,0] > 170) & (arr[:,:,1] > 60) & (arr[:,:,1] < 160) & (arr[:,:,2] < 70)
y_all, x_all = np.where(is_orange)

print(f"Overall case orange bounds: x=[{x_all.min()}, {x_all.max()}], y=[{y_all.min()}, {y_all.max()}]")

# Top left camera cutout mask
cam_mask = np.zeros_like(is_orange)
cam_mask[100:350, 290:490] = True
cam_y, cam_x = np.where(is_orange & cam_mask)
if len(cam_x) > 0:
    print(f"Camera cutout orange border: x=[{cam_x.min()}, {cam_x.max()}], y=[{cam_y.min()}, {cam_y.max()}]")
    print(f"Cutout inner center: x={(cam_x.min()+cam_x.max())//2}, y={(cam_y.min()+cam_y.max())//2}")

# MagSafe ring mask
ring_mask = np.zeros_like(is_orange)
ring_mask[300:650, 350:650] = True
ring_y, ring_x = np.where(is_orange & ring_mask)
if len(ring_x) > 0:
    print(f"MagSafe ring center: x={(ring_x.min()+ring_x.max())//2}, y={(ring_y.min()+ring_y.max())//2}")
    print(f"MagSafe ring diameter: {ring_x.max()-ring_x.min()}")
