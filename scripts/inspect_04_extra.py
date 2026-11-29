from PIL import Image
import numpy as np

# Empty case: row 1, col 1 in extras -> 01_extra.png (1024x1024 or 1536x1536)
empty_case = Image.open('assets/products/ultra-clear-sideless-anti-yellow-back-case/extra/01_extra.png').convert('RGBA')
w, h = 1024, 1024
empty_case = empty_case.resize((w, h), Image.Resampling.LANCZOS)

# Base phone with 3 lenses and no magsafe ring:
# Look at row 2 col 2 of ultraclear extras: 04_extra.png
phone_shot = Image.open('assets/products/ultra-clear-sideless-anti-yellow-back-case/extra/04_extra.png').convert('RGBA')
print("04_extra size:", phone_shot.size)
# In 04_extra, the phone on the left is upright!
# Let's inspect 04_extra by cropping the upright phone
