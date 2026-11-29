from PIL import Image

f1 = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/.user_uploaded/media_1795871639145_cf0527bd.jpg'
f2 = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/.user_uploaded/media_1795871647540_9a5ba741.png'

im1 = Image.open(f1)
im2 = Image.open(f2)

print("f1 size:", im1.size)
print("f2 size:", im2.size)

im1.save('scripts/user_card_1.jpg')
im2.convert('RGB').save('scripts/user_card_2.jpg')
print("Saved scripts/user_card_1.jpg and scripts/user_card_2.jpg")
