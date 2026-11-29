from PIL import Image
import numpy as np

empty_case = Image.open('assets/products/bumper-case/black/01_packshot.webp').convert('RGB')
arr = np.array(empty_case)
w, h = empty_case.size

non_white = (arr[:,:,0] < 240) | (arr[:,:,1] < 240) | (arr[:,:,2] < 240)
y_all, x_all = np.where(non_white)
print(f"Bumper black bounds: x=[{x_all.min()}, {x_all.max()}], y=[{y_all.min()}, {y_all.max()}]")
print(f"Bumper black center: x={(x_all.min()+x_all.max())//2}, y={(y_all.min()+y_all.max())//2}")
print(f"Bumper black width={x_all.max()-x_all.min()}, height={y_all.max()-y_all.min()}")
