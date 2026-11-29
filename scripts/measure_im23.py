from PIL import Image
import numpy as np

im23 = Image.open('scripts/magsafe_clear_23.jpg').convert('RGB')
arr = np.array(im23)

# Find phone bounds in im23 (non-white < 240)
non_white = (arr[:,:,0] < 240) | (arr[:,:,1] < 240) | (arr[:,:,2] < 240)
y_all, x_all = np.where(non_white)
print(f"im23 phone bounds: x=[{x_all.min()}, {x_all.max()}], y=[{y_all.min()}, {y_all.max()}]")
print(f"im23 phone center: x={(x_all.min()+x_all.max())//2}, y={(y_all.min()+y_all.max())//2}")
print(f"im23 phone width={x_all.max()-x_all.min()}, height={y_all.max()-y_all.min()}")
