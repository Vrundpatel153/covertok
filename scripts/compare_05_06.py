from PIL import Image

im5 = Image.open('assets/products/ultra-clear-sideless-anti-yellow-back-case/extra/05_extra.png')
im6 = Image.open('assets/products/ultra-clear-sideless-anti-yellow-back-case/extra/06_extra.png')

print("05_extra size:", im5.size)
print("06_extra size:", im6.size)

# Create side by side
comp = Image.new('RGB', (1200, 600), (255, 255, 255))
im5_thumb = im5.copy()
im5_thumb.thumbnail((580, 580))
im6_thumb = im6.copy()
im6_thumb.thumbnail((580, 580))

comp.paste(im5_thumb, (10, 10))
comp.paste(im6_thumb, (610, 10))
comp.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/ultraclear_05_vs_06.jpg')
print("Saved ultraclear_05_vs_06.jpg")
