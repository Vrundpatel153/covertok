from PIL import Image

im23 = Image.open('scripts/magsafe_clear_23.jpg')
im26 = Image.open('scripts/magsafe_compatible_26.jpg')

# Camera module crop
w, h = im23.size
cam23 = im23.crop((int(w*0.28), int(h*0.13), int(w*0.48), int(h*0.33)))
cam23.save('scripts/cam_23_crop.jpg')

cam26 = im26.crop((int(w*0.28), int(h*0.13), int(w*0.48), int(h*0.33)))
cam26.save('scripts/cam_26_crop.jpg')

print("Saved cam_23_crop.jpg and cam_26_crop.jpg")
