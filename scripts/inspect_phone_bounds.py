from PIL import Image
import numpy as np

im = Image.open('assets/brand_iphone16_promax.jpg').convert('RGB')
arr = np.array(im)
w, h = im.size
print("Size:", w, h)
print("Top left corner (bg):", arr[10, 10])

# Find bounds of non-background (phone)
# Background in thumb_16pm
bg_color = arr[5, 5]
diff = np.abs(arr.astype(int) - bg_color.astype(int)).sum(axis=2)
mask = diff > 20
y_indices, x_indices = np.where(mask)
if len(y_indices) > 0:
    min_x, max_x = x_indices.min(), x_indices.max()
    min_y, max_y = y_indices.min(), y_indices.max()
    print(f"Phone bounding box: x=[{min_x}, {max_x}], y=[{min_y}, {max_y}] (width={max_x-min_x}, height={max_y-min_y})")
    
    # Crop phone
    phone_crop = im.crop((min_x, min_y, max_x, max_y))
    phone_crop.save('scripts/phone_isolated_16pm.jpg')
    print("Saved scripts/phone_isolated_16pm.jpg")
