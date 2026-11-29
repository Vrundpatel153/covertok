import os
from PIL import Image

base_dir = 'assets/products/bumper-case'

# Black
black_src = 'assets/products/bumper-case/extra/06_extra.png'
black_im = Image.open(black_src).convert('RGB')
black_im = black_im.resize((1024, 1024), Image.Resampling.LANCZOS)
black_im.save(os.path.join(base_dir, 'black', '01_packshot.webp'), 'WEBP', quality=95)
black_im.save(os.path.join(base_dir, 'black', '01_packshot.png'), 'PNG')
print("Applied real Black bumper packshot.")

# Dark Blue
navy_src = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/bumper_dark_blue_perfect.jpg'
navy_im = Image.open(navy_src).convert('RGB')
navy_im = navy_im.resize((1024, 1024), Image.Resampling.LANCZOS)
navy_im.save(os.path.join(base_dir, 'dark-blue', '01_packshot.webp'), 'WEBP', quality=95)
navy_im.save(os.path.join(base_dir, 'dark-blue', '01_packshot.png'), 'PNG')
print("Applied real Dark Blue bumper packshot.")
