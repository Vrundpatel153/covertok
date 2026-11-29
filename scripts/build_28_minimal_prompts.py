import json, os

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

products = json.loads(text[text.find('['):text.rfind(']')+1])
cases = [p for p in products if p.get('category') == 'iphone-cases']

print(f"Total iPhone cases to process: {len(cases)}")

output_manifest = []

for idx, p in enumerate(cases, 1):
    handle = p['handle']
    title = p['title']
    packshot = p.get('primary_image', '')
    
    # Check png vs webp
    png_packshot = packshot.replace('.webp', '.png')
    if os.path.exists(png_packshot):
        packshot_path = os.path.abspath(png_packshot)
    else:
        packshot_path = os.path.abspath(packshot)
        
    out_dir = os.path.abspath(f"assets/products/{handle}/showcase")
    
    # Specific material description for maximum fidelity
    t_lower = title.lower()
    h_lower = handle.lower()
    
    if "lip balm" in t_lower or "lip-balm" in h_lower:
        case_type = "soft matte silicone phone case with an integrated contoured center dock holding a matching peptide lip balm tube"
        feat_desc = "the snug, secure fit of the lip balm tube sitting perfectly inside the integrated silicone holder slot"
        edc_desc = "a tube of lip gloss and minimalist sunglasses"
    elif "crossbody wallet" in t_lower or "wallet" in t_lower or "card slot" in t_lower:
        case_type = "premium quilted leather wallet phone case with turn-lock metal clasp and detachable gold chain strap"
        feat_desc = "the functional wallet compartment opened slightly showing credit card slots and the secure turn-lock metal clasp"
        edc_desc = "a luxury car key fob and designer sunglasses"
    elif "pearl" in t_lower or "bowknot" in t_lower or "bow" in t_lower:
        case_type = "chic designer phone case featuring an elegant 3D bow accent and detachable lustrous pearl wristlet strap"
        feat_desc = "the precision attachment mechanism of the pearl bracelet and the raised camera bezel protection"
        edc_desc = "a small perfume bottle and gold jewelry rings"
    elif "heart" in t_lower:
        case_type = "sculpted 3D chrome love heart phone case with liquid metallic reflections and protective perimeter bumper"
        feat_desc = "the shock-absorbing raised perimeter bumper and tactile button responsiveness"
        edc_desc = "minimalist wireless earbuds and a metallic pen"
    elif "leather" in t_lower:
        case_type = "fine pebble-grain vegan leather case with an electroplated aluminum camera ring and metallic button covers"
        feat_desc = "the raised 1.5mm aluminum camera bezel shielding the lenses and the micro-textured non-slip grip"
        edc_desc = "a mechanical wristwatch and minimalist leather cardholder"
    elif "magsafe" in t_lower or "magnetic" in t_lower:
        case_type = "crystal-clear shockproof case with high-strength embedded magnetic MagSafe ring and optical clarity"
        feat_desc = "the built-in magnetic MagSafe ring alignment and four-corner air-cushion drop protection"
        edc_desc = "a magnetic slim wireless battery pack and wireless earbuds"
    elif "frameless" in t_lower or "bumper" in t_lower or "sideless" in t_lower:
        case_type = "minimalist ultra-thin frameless bumper case with reinforced matte corner guards and bare side design"
        feat_desc = "the four reinforced shock-absorbing corner bumpers and open heat-dissipation architecture"
        edc_desc = "a titanium carabiner and mechanical wristwatch"
    elif "bear" in t_lower or "plush" in t_lower:
        case_type = "designer protective phone case with a plush bear charm accent and soft-touch protective frame"
        feat_desc = "the tactile drop-resistant silicone edges and secure charm lanyard loop"
        edc_desc = "a matching keychain and wireless earbuds"
    else:
        case_type = "premium precision-molded protective phone case with raised camera shield and tactile grip contours"
        feat_desc = "the multi-layer shock absorption system and 360-degree raised bezels protecting screen and camera"
        edc_desc = "minimalist sunglasses and a sleek metal pen"

    prompts = {
        "01_model": (
            f"Minimal commercial product photograph in STRICT 1:1 SQUARE (1024x1024) featuring the EXACT SAME phone case shown in the attached reference photo ({title}):\n"
            f"- Product Fidelity: The phone case must be 100% IDENTICAL to the uploaded reference packshot, matching the exact color, design details, camera cutouts, and texture ({case_type}).\n"
            f"- Realistic In-Hand View: A real, authentic human hand holding the phone naturally in clean everyday daylight. Real, natural human skin texture with pores, natural grip, un-retouched everyday realism. Strictly NO artificial AI plastic skin, NO airbrushed model faces, NO hyper-glossy AI CGI look. The focus is 100% on the authentic phone case.\n"
            f"- Atmosphere: Clean, bright, minimalist studio or soft natural daylight setting against a plain neutral background.\n"
            f"- Style: Authentic Amazon / Apple flagship e-commerce listing quality. Clean, minimal, believable.\n"
            f"- CRITICAL REQUIREMENT: Do NOT generate any text, words, logos, or watermarks. Pure clean photography only."
        ),
        "02_angle": (
            f"Minimal commercial studio product photograph in STRICT 1:1 SQUARE (1024x1024) of the EXACT SAME phone case ({title}) from the attached reference photo:\n"
            f"- Perspective: Clean 45-degree angled view resting naturally on a solid, clean, pure white studio surface.\n"
            f"- Key Details: Showcasing the sleek side profile, raised protective optical camera ring, and precision tactile button cutouts.\n"
            f"- Lighting & Shadow: Crisp, soft, diffused commercial studio softbox lighting with a subtle, realistic soft contact drop shadow beneath the case. Clean white / light neutral background.\n"
            f"- Style: Minimalist flagship product catalog aesthetic (similar to high-end D2C tech brands).\n"
            f"- CRITICAL REQUIREMENT: Do NOT generate any text, letters, or graphic banners. Pure product photography only."
        ),
        "03_quality": (
            f"Macro commercial detail photograph in STRICT 1:1 SQUARE (1024x1024) highlighting the craftsmanship of the EXACT SAME phone case ({title}) from the attached reference photo:\n"
            f"- Extreme Close-Up: Tightly focused on the authentic surface texture and craftsmanship: {case_type}.\n"
            f"- Visual Texture: Tack-sharp focus revealing the genuine material density, smooth chamfered edges, and premium tactile finish.\n"
            f"- Background & Lighting: Minimalist soft grey/white studio background with soft directional light emphasizing material depth.\n"
            f"- Style: Authentic, unexaggerated, premium product photography.\n"
            f"- CRITICAL REQUIREMENT: Absolutely NO text, words, or watermarks anywhere in the image."
        ),
        "04_feature": (
            f"Informative commercial feature demonstration photograph in STRICT 1:1 SQUARE (1024x1024) for the EXACT SAME phone case ({title}) from the attached reference photo:\n"
            f"- Feature Focus: Demonstrating {feat_desc}.\n"
            f"- Composition: Clean, upright studio angle on a seamless pure white or light grey backdrop, clearly illustrating functional engineering and protection.\n"
            f"- Lighting: Bright, crisp, high-trust commercial lighting with clean contrast.\n"
            f"- Style: Minimal, informative e-commerce product feature photo (Amazon A+ content standard).\n"
            f"- CRITICAL REQUIREMENT: Do NOT generate any text, callout arrows, or labels. Pure clean photography."
        ),
        "05_marketing": (
            f"Minimalist commercial flatlay photograph in STRICT 1:1 SQUARE (1024x1024) showcasing the EXACT SAME phone case ({title}) from the attached reference photo:\n"
            f"- Layout: Clean top-down (90-degree) or gentle isometric view on a clean, light, textured surface (neutral stone or light bleached wood).\n"
            f"- Accents: Uncluttered, minimalist composition accompanied only by 1 or 2 subtle everyday essentials: {edc_desc}.\n"
            f"- Atmosphere: Bright, airy, soft natural morning window lighting with gentle soft shadows. High negative space.\n"
            f"- Style: Modern Scandinavian / minimal Japanese D2C lifestyle aesthetic.\n"
            f"- CRITICAL REQUIREMENT: Absolutely NO text, typography, or watermarks."
        )
    }

    output_manifest.append({
        "prod_index": idx,
        "total_prods": len(cases),
        "handle": handle,
        "title": title,
        "packshot": packshot_path,
        "out_dir": out_dir,
        "prompts": prompts
    })

with open("scripts/28_minimal_prompts.json", "w", encoding="utf-8") as f:
    json.dump(output_manifest, f, indent=2)

print(f"Successfully generated clean minimal prompts for all {len(output_manifest)} products into scripts/28_minimal_prompts.json")
