import re, glob

for html_file in glob.glob('*.html'):
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    # Check for hardcoded product cards
    prod_cards = re.findall(r'class="[^"]*(?:product-card|catalog-card|col-prod-card)[^"]*"', content)
    # Check for hardcoded swatches
    swatches = re.findall(r'class="[^"]*(?:swatch|color-dot|color-palette)[^"]*"', content)
    # Check for specific titles from user screenshots
    bear_match = 'Cute Bear Phone Case with Plush Keychain' in content
    bowknot_match = 'Premium Bowknot Phone Case' in content
    plush_bear_match = 'Cute Plush Bear leather Phone Case' in content
    
    print(f"{html_file}:")
    print(f"  Cards in HTML: {len(prod_cards)}")
    print(f"  Swatches in HTML: {len(swatches)}")
    if bear_match or bowknot_match or plush_bear_match:
        print(f"  Contains user titles: Bear={bear_match}, Bowknot={bowknot_match}, PlushBear={plush_bear_match}")
