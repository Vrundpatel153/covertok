from PIL import Image

im6 = Image.open('assets/products/bumper-case/extra/06_extra.png')
print("06_extra size:", im6.size)

comp = Image.new('RGB', (800, 800), (255, 255, 255))
t = im6.resize((780, 780), Image.Resampling.LANCZOS)
comp.paste(t, (10, 10))
comp.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/bumper_black_real.jpg')
print("Saved bumper_black_real.jpg")
