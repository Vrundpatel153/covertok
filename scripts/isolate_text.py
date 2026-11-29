from PIL import Image
import numpy as np

crop = Image.open(r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\tube_only.png').convert('RGB')
arr = np.array(crop)

r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

# Text is white: high green and high blue
# Calculate alpha mask: smooth transition between 100 and 180 in G/B
val = np.minimum(g, b).astype(float)
alpha = np.clip((val - 90) / 70.0, 0, 1)

# Text RGBA
text_rgba = np.zeros((arr.shape[0], arr.shape[1], 4), dtype=np.uint8)
text_rgba[:, :, :3] = [255, 255, 255]
text_rgba[:, :, 3] = (alpha * 255).astype(np.uint8)

img_text = Image.fromarray(text_rgba, 'RGBA')
img_text.save(r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\isolated_white_text.png')
print('Isolated white text saved')
