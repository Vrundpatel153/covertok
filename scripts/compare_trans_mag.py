from PIL import Image

im1 = Image.open('assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.png')
im2 = Image.open('assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.png')
im3 = Image.open('assets/products/transparent-magnetic-wireless-charging-phone-case/extra/02_extra.png')

comp = Image.new('RGB', (900, 300), (255, 255, 255))
for i, im in enumerate([im1, im2, im3]):
    t = im.copy()
    t.thumbnail((280, 280))
    comp.paste(t, (i * 300 + 10, 10))

comp.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/trans_mag_compare.jpg')
print("Saved trans_mag_compare.jpg")
