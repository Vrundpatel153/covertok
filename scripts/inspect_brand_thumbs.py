from PIL import Image

im16pm = Image.open('assets/brand_iphone16_promax.jpg')
print("brand_iphone16_promax:", im16pm.size)

im15p = Image.open('assets/brand_iphone15_pro.jpg')
print("brand_iphone15_pro:", im15p.size)

# Let's save thumbnails of them to check
im16pm.resize((300, 400)).save('scripts/thumb_16pm.jpg')
im15p.resize((300, 300)).save('scripts/thumb_15p.jpg')
print("Saved thumbnails to scripts/thumb_16pm.jpg and scripts/thumb_15p.jpg")
