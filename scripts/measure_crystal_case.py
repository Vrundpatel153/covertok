from PIL import Image
import numpy as np

im = Image.open('assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.webp').convert('RGB')
arr = np.array(im)
w, h = im.size

# The crystal case has orange rim and rhinestones/diamonds
# Detect orange/crystal elements
non_white = (arr[:,:,0] < 240) | (arr[:,:,1] < 240) | (arr[:,:,2] < 240)
y_all, x_all = np.where(non_white)
print(f"Crystal case bounds: x=[{x_all.min()}, {x_all.max()}], y=[{y_all.min()}, {y_all.max()}]")
print(f"Crystal case center: x={(x_all.min()+x_all.max())//2}, y={(y_all.min()+y_all.max())//2}")
print(f"Crystal case width={x_all.max()-x_all.min()}, height={y_all.max()-y_all.min()}")
