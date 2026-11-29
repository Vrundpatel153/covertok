from PIL import Image
import numpy as np

# Load the black packshot which has the phone inside!
black_im = Image.open('assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/black/01_packshot.webp').convert('RGBA')
arr = np.array(black_im)

# Let's inspect the black ring pixels in black_im:
# The ring is in the lower half of the phone, roughly x: 400 to 650, y: 350 to 800
# The black ring pixels have very low RGB (e.g. R, G, B < 60)
# Let's check
is_black_ring = (arr[:, :, 0] < 60) & (arr[:, :, 1] < 60) & (arr[:, :, 2] < 60) & (arr[:, :, 3] > 200)

# But we only want the ring, not the camera lenses!
# Camera lenses are at y < 350
ring_mask = is_black_ring & (np.arange(arr.shape[0])[:, None] > 350)

print(f"Found {np.sum(ring_mask)} pixels in black ring.")

# Let's test recoloring to Neon Pink, Neon Orange, Brown, and White
colors = {
    'neon-pink': [255, 59, 138],
    'neon-orange': [255, 107, 0],
    'brown': [139, 69, 19],
    'white': [245, 245, 247]
}

comp = Image.new('RGB', (1200, 300), (255, 255, 255))
for i, (name, rgb) in enumerate(colors.items()):
    c_arr = arr.copy()
    # Smooth blend
    for c in range(3):
        c_arr[ring_mask, c] = rgb[c]
    
    # Save preview
    out_im = Image.fromarray(c_arr).convert('RGB')
    out_im.thumbnail((280, 280))
    comp.paste(out_im, (i * 300 + 10, 10))

comp.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/test_recolored_rings.jpg')
print("Saved test_recolored_rings.jpg")
