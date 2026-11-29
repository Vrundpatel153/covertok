import cv2
import numpy as np
from PIL import Image

# In 02_angle.webp (1254x1254):
# The case is lying on pure white at an angle.
# Let's find 4 corners of the tube in 02_angle:
# Top crimp left, top crimp right, bottom rounded tip left, bottom rounded tip right
# Let's inspect coordinates of tube in 02_angle by scanning
im = cv2.imread('assets/products/phone-cover-with-built-in-lip-balm-holder-copy-copy-6/showcase/02_angle.webp')

# Let's save a crop with a grid drawn so we can read the exact pixel coordinates
debug_im = im.copy()
for x in range(0, 1254, 100):
    cv2.line(debug_im, (x, 0), (x, 1254), (200, 200, 200), 1)
    cv2.putText(debug_im, str(x), (x + 5, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
for y in range(0, 1254, 100):
    cv2.line(debug_im, (0, y), (1254, y), (200, 200, 200), 1)
    cv2.putText(debug_im, str(y), (10, y + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

cv2.imwrite(r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\angle_grid.jpg', debug_im)
print('Grid saved')
