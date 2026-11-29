from PIL import Image

ref_path = r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\.user_uploaded\media_1795328652321_ef3b8cfe.jpg'
im = Image.open(ref_path)
print("Reference size:", im.size)
# The image has 6 cards laid out in 2 rows of 3
# Let's crop card 2 (top middle) and card 4 (bottom middle) to analyze typography
w, h = im.size
# Card 2 (top middle): x in [w*0.35, w*0.65], y in [h*0.35, h*0.53]
card2 = im.crop((int(w*0.35), int(h*0.39), int(w*0.65), int(h*0.52)))
card2.save('scripts/ref_card2.jpg')

# Card 4 (bottom middle)
card4 = im.crop((int(w*0.35), int(h*0.53), int(w*0.65), int(h*0.65)))
card4.save('scripts/ref_card4.jpg')
print("Saved scripts/ref_card2.jpg and scripts/ref_card4.jpg")
