from PIL import Image

im4 = Image.open('assets/products/bumper-case/extra/04_extra.png')
print("04_extra size:", im4.size)
# In 04_extra, 4 phones are lined up side by side:
# 1. Natural Titanium (left)
# 2. Dark Blue (second)
# 3. Space Black (third)
# 4. Desert Titanium (fourth)

# Let's crop the second one (Dark Blue):
w, h = im4.size
dark_blue_crop = im4.crop((int(w * 0.22), 0, int(w * 0.52), h))
dark_blue_crop.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/bumper_dark_blue_crop.jpg')
print("Saved bumper_dark_blue_crop.jpg")
