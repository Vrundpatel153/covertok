from PIL import Image
import numpy as np

cam = Image.open('scripts/phone_16pm_cam.jpg').convert('RGB')
cam_arr = np.array(cam)

# In cam_arr, the lenses are very dark (R,G,B < 50):
is_lens = (cam_arr[:, :, 0] < 50) & (cam_arr[:, :, 1] < 50) & (cam_arr[:, :, 2] < 50)
y_indices, x_indices = np.where(is_lens)

print(f"Lenses span x: {x_indices.min()} to {x_indices.max()}, y: {y_indices.min()} to {y_indices.max()}")
print(f"Cam image size: {cam.size}")

# Let's crop just the camera plateau
cam_plateau = cam.crop((x_indices.min() - 25, y_indices.min() - 25, x_indices.max() + 25, y_indices.max() + 25))
cam_plateau.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/cam_plateau_clean.jpg')
print("Saved cam_plateau_clean.jpg, size:", cam_plateau.size)
