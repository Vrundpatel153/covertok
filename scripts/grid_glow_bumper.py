from PIL import Image

def make_grid(file_list, cols, cell_size, out_path):
    rows = (len(file_list) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * cell_size, rows * cell_size), (255, 255, 255))
    for i, f in enumerate(file_list):
        im = Image.open(f).convert('RGB')
        im.thumbnail((cell_size - 10, cell_size - 10))
        r = i // cols
        c = i % cols
        ox = c * cell_size + (cell_size - im.width) // 2
        oy = r * cell_size + (cell_size - im.height) // 2
        sheet.paste(im, (ox, oy))
    sheet.save(out_path)
    print("Saved", out_path)

glow_webp = [
    'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp',
    'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-green/01_packshot.webp',
    'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-lime/01_packshot.webp',
    'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-orange/01_packshot.webp',
    'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-pink/01_packshot.webp',
]

bumper_webp = [
    'assets/products/bumper-case/black/01_packshot.webp',
    'assets/products/bumper-case/cosmic-orange/01_packshot.webp',
    'assets/products/bumper-case/dark-blue/01_packshot.webp',
    'assets/products/bumper-case/dark-red/01_packshot.webp',
    'assets/products/bumper-case/desert-titanium/01_packshot.webp',
    'assets/products/bumper-case/natural-titanium/01_packshot.webp',
    'assets/products/bumper-case/sierra-blue/01_packshot.webp',
]

make_grid(glow_webp, 5, 250, 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/glow_variants_test.jpg')
make_grid(bumper_webp, 4, 250, 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/bumper_variants_test.jpg')
