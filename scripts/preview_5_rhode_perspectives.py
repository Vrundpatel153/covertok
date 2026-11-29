from PIL import Image
import os, sys

# 1. Perspective 01: In Hand with clean seamless branding
im_01 = Image.open(r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\test_model_01_branded_clean.jpg').convert('RGB')

# 2. Perspective 02: Side Angle - real photo from raspberry/02_lifestyle.jpg
im_02 = Image.open('assets/products/phone-cover-with-built-in-lip-balm-holder-copy-copy-6/raspberry/02_lifestyle.jpg').convert('RGB')
im_02_1254 = im_02.resize((1254, 1254), Image.Resampling.LANCZOS)

# 3. Perspective 03: Craft & Texture - real macro from extra/03_extra.webp
im_03 = Image.open('assets/products/phone-cover-with-built-in-lip-balm-holder-copy-copy-6/extra/03_extra.webp').convert('RGB')
im_03_1254 = im_03.resize((1254, 1254), Image.Resampling.LANCZOS)

# 4. Perspective 04: Protection Infographic - branded packshot with Amazon A+ overlay
im_04 = Image.open(r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\test_rhode_04_branded.jpg').convert('RGB')

# 5. Perspective 05: Everyday Carry - vanity table
im_05 = Image.open('assets/products/phone-cover-with-built-in-lip-balm-holder-copy-copy-6/showcase/05_marketing.webp').convert('RGB')

# Create a contact sheet of all 5
thumb_w = 400
thumb_h = 400
sheet = Image.new('RGB', (thumb_w * 5, thumb_h), (255, 255, 255))

sheet.paste(im_01.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS), (0 * thumb_w, 0))
sheet.paste(im_02_1254.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS), (1 * thumb_w, 0))
sheet.paste(im_03_1254.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS), (2 * thumb_w, 0))
sheet.paste(im_04.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS), (3 * thumb_w, 0))
sheet.paste(im_05.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS), (4 * thumb_w, 0))

out_sheet = r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\rhode_5_perspectives_branded_preview.jpg'
sheet.save(out_sheet, quality=88)
print('Saved 5-perspective preview to:', out_sheet)
