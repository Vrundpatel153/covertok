import json, os, re

MANIFEST_PATH = "scripts/all_colors_manifest.json"
OUTPUT_PATH = "scripts/all_colors_prompts.json"

with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
    manifest = json.load(f)

print(f"Loaded {len(manifest)} items from manifest.")

prompts_data = []

for item in manifest:
    prod_num = item["prod_num"]
    total_prods = item["total_prods"]
    title = item["title"]
    handle = item["handle"]
    color_name = item["color_name"]
    color_slug = item["color_slug"]
    packshot = item["packshot"]
    out_dir = item["out_dir"]
    
    # Specific descriptors based on case type
    lower_title = title.lower()
    
    if "lip balm" in lower_title:
        mat_desc = f"soft matte silicone case in authentic {color_name} shade featuring the signature contoured center groove with matching peptide lip balm tube securely docked inside"
        edc_accents = "matching lip balm, designer sunglasses, luxury gold jewelry, and minimalist leather cardholder"
    elif "crossbody wallet" in lower_title or "quilted" in lower_title:
        mat_desc = f"luxurious quilted leather wallet phone case in authentic {color_name} shade with turn-lock metal clasp closure and elegant woven gold chain crossbody strap"
        edc_accents = "gold designer perfume bottle, luxury sunglasses, fine gold jewelry rings, and car key fob"
    elif "bow" in lower_title or "pearl" in lower_title:
        mat_desc = f"chic luxury aesthetic phone case in authentic {color_name} finish featuring an exquisite 3D bow accent and detachable high-luster pearl wristlet bracelet"
        edc_accents = "pearl hair accessories, luxury floral perfume bottle, gold rings, and chic compact mirror"
    elif "heart" in lower_title:
        mat_desc = f"sculpted 3D chrome love heart phone case in authentic {color_name} finish with liquid metallic reflections and protective perimeter bumper"
        edc_accents = "sculptural metallic jewelry, designer cardholder, wireless earbuds, and minimalist espresso cup"
    elif "leather" in lower_title:
        mat_desc = f"premium textured pebble-grain vegan leather case in authentic {color_name} tone with electroplated aluminum metal camera protection ring and precision button caps"
        edc_accents = "mechanical wristwatch, luxury fountain pen, titanium keychain, and minimalist leather wallet"
    elif "frameless" in lower_title or "sideless" in lower_title or "ultra-thin" in lower_title or "bumper" in lower_title:
        mat_desc = f"ultra-thin minimalist frameless case in authentic {color_name} finish featuring reinforced matte shockproof corner bumpers and exposed sleek side profile"
        edc_accents = "titanium carabiner, mechanical skeleton watch, precision metal stylus, and dark brushed-slate surface"
    elif "magsafe" in lower_title or "magnetic" in lower_title:
        mat_desc = f"ultra-clear shockproof case in authentic {color_name} finish with high-strength embedded magnetic MagSafe ring and raised camera bezel"
        edc_accents = "magnetic wireless power bank, titanium mechanical pen, wireless earbuds case, and minimalist sunglasses"
    elif "bear" in lower_title or "graphic" in lower_title:
        mat_desc = f"playful premium protective case in authentic {color_name} shade with crisp designer graphics and tactile shock-absorbing silicone frame"
        edc_accents = "matching plush accessory, designer keychain, wireless earbuds, and pastel notebook"
    else:
        mat_desc = f"premium precision-engineered shockproof case in authentic {color_name} finish with tactile grip perimeter and raised optical camera shield"
        edc_accents = "luxury sunglasses, minimalist cardholder, wireless earbuds, and sleek metal pen"

    prompts = {
        "01_model": (
            f"Product {prod_num}/{total_prods} · Image 1 of 5 (Exact Product held by Human Model) - STRICTLY 1:1 SQUARE (1024x1024):\n"
            f"High-end luxury commercial lifestyle photograph in STRICT 1:1 SQUARE aspect ratio (1024x1024) featuring the EXACT same {title} ({color_name}) from the attached reference photo:\n"
            f"- Exact Product Fidelity: The phone case must be 100% IDENTICAL to the uploaded reference photo, reproducing the exact {color_name} hue, shape, camera cutouts, and texture ({mat_desc}).\n"
            f"- Model & Styling: An elegant chic model naturally and comfortably holding the phone in hand in a sunlit modern interior or chic urban setting. The phone case is razor sharp, prominently featured as the central hero element.\n"
            f"- Format: STRICT 1:1 SQUARE (1024x1024), centered composition, luxury commercial advertising quality."
        ),
        "02_angle": (
            f"Product {prod_num}/{total_prods} · Image 2 of 5 (Dynamic 45-degree Angle Profile) - STRICTLY 1:1 SQUARE (1024x1024):\n"
            f"High-end studio product photograph in STRICT 1:1 SQUARE aspect ratio (1024x1024) featuring the EXACT same {title} ({color_name}) from the attached reference photo:\n"
            f"- Perspective & Angle: Dynamic 45-degree angled floating profile view resting gracefully above a minimalist stone or plaster plinth.\n"
            f"- Details: Showcasing the side profile of the case, raised protective camera ring, precision tactile button cutouts, and sculpted perimeter contouring in {color_name}.\n"
            f"- Lighting: Crisp luxury commercial studio lighting with soft diffused shadows on a clean neutral background.\n"
            f"- Format: STRICT 1:1 SQUARE (1024x1024), perfectly centered, flagship catalog grade."
        ),
        "03_quality": (
            f"Product {prod_num}/{total_prods} · Image 3 of 5 (Macro Craftsmanship & Material Texture) - STRICTLY 1:1 SQUARE (1024x1024):\n"
            f"Ultra-high-definition macro commercial product photograph in STRICT 1:1 SQUARE aspect ratio (1024x1024) focusing tightly on the craftsmanship of the EXACT same {title} ({color_name}) from the attached reference photo:\n"
            f"- Extreme Close-up: Focused tightly on the authentic craftsmanship details: {mat_desc}.\n"
            f"- Fidelity & Texture: Tack-sharp textural detail capturing authentic material density, smooth micro-chamfers, and high-end manufacturing precision.\n"
            f"- Format: STRICT 1:1 SQUARE (1024x1024), tack sharp, ultra-luxury artisan presentation."
        ),
        "04_feature": (
            f"Product {prod_num}/{total_prods} · Image 4 of 5 (Protection & Design Defense) - STRICTLY 1:1 SQUARE (1024x1024):\n"
            f"Commercial feature demonstration photograph in STRICT 1:1 SQUARE aspect ratio (1024x1024) highlighting the protection and trust of the EXACT same {title} ({color_name}) from the attached reference photo:\n"
            f"- Features in Focus: Clearly illustrating the shock-absorbing corner bumpers, raised screen and camera bezels protecting glass from drops, and ergonomic secure grip in {color_name}.\n"
            f"- Atmosphere: Crisp high-trust commercial lighting, balanced studio backlighting, and subtle technical precision aesthetics.\n"
            f"- Format: STRICT 1:1 SQUARE (1024x1024), centered and balanced, high-conversion commercial presentation."
        ),
        "05_marketing": (
            f"Product {prod_num}/{total_prods} · Image 5 of 5 (Commercial Marketing Hero Flatlay) - STRICTLY 1:1 SQUARE (1024x1024):\n"
            f"Editorial e-commerce hero flatlay photograph in STRICT 1:1 SQUARE aspect ratio (1024x1024) showcasing the EXACT same {title} ({color_name}) from the attached reference photo:\n"
            f"- Flatlay Styling: Top-down / 90-degree flatlay perspective on a clean travertine marble or textured surface with warm natural daylight.\n"
            f"- Accents: Arranged neatly alongside luxury everyday carry essentials: {edc_accents}.\n"
            f"- Format: STRICT 1:1 SQUARE (1024x1024), perfectly centered, ultra-clean commercial look."
        )
    }

    prompts_data.append({
        "prod_num": prod_num,
        "total_prods": total_prods,
        "handle": handle,
        "title": title,
        "color_name": color_name,
        "color_slug": color_slug,
        "packshot": packshot,
        "out_dir": out_dir,
        "prompts": prompts
    })

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(prompts_data, f, indent=2)

print(f"Successfully generated prompts for all {len(prompts_data)} color variants into {OUTPUT_PATH}!")
