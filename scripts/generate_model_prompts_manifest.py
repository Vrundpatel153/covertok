import json

prompts = {
    "transparent-magnetic-wireless-charging-phone-case": {
        "handle": "transparent-magnetic-wireless-charging-phone-case",
        "title": "Transparent Magnetic Wireless Charging Phone Case",
        "role": "Transparent Magnetic Model Photographer",
        "prompt": "Commercial lifestyle fashion editorial photograph of a stylish young professional man in a relaxed light-grey cashmere sweater holding an iPhone. The man has an authentic, natural appearance with real skin texture, fine pores, subtle natural warmth, and a gentle relaxed expression, avoiding any airbrushed or plastic artificial look. He is captured waist-up in a sunlit modern minimalist loft, naturally holding the smartphone in one hand with the back of the case facing the camera. The phone case is a sleek transparent clear shockproof case featuring a striking metallic cosmic-orange electroplated edge and a clean circular magnetic charging ring. Soft natural morning window light, subtle architectural depth of field, shot on 50mm f/2.8 lens, organic editorial advertising photography."
    },
    "phone-cover-with-built-in-lip-balm-holder-copy-copy-6": {
        "handle": "phone-cover-with-built-in-lip-balm-holder-copy-copy-6",
        "title": "Soft Silicone Cover With-Lip Balm",
        "role": "Lip Balm Case Model Photographer",
        "prompt": "Commercial lifestyle beauty and fashion editorial photograph of an attractive young woman with glowing natural skin texture, delicate freckles, and effortlessly tousled brunette hair. She wears an oversized neutral oat-colored knit sweater. She holds an iPhone in a relaxed, candid pose in a bright minimalist aesthetic cafe. The phone is fitted with a soft silicone phone case in deep raspberry berry-red featuring a sculpted built-in lip balm slot holding a matching berry lip tint tube. Natural daylight from a large cafe window, soft organic shadows, zero plastic CGI effect, real human skin and hands, shot on 50mm lens f/2.4, high-end editorial campaign."
    },
    "ultra-clear-sideless-anti-yellow-back-case": {
        "handle": "ultra-clear-sideless-anti-yellow-back-case",
        "title": "Ultra Clear Sideless Anti-Yellow Back Case",
        "role": "Sideless Clear Case Model Photographer",
        "prompt": "Commercial lifestyle editorial photograph of a modern young woman in a minimal beige linen shirt holding a premium iPhone. She has completely natural skin texture with visible real pores, light natural makeup, and hair tied in a loose chic bun. Captured waist-up standing by a sunlit architectural stone balcony. She holds the iPhone showcasing an ultra-clear, frameless sideless transparent back case with pristine crystal clarity and reinforced corner bumpers, revealing the titanium phone finish beneath. Crisp natural daylight, shallow depth of field, authentic human feel, shot on 50mm f/2.8."
    },
    "premium-leather-finish-slim-case-with-metal-camera-ring": {
        "handle": "premium-leather-finish-slim-case-with-metal-camera-ring",
        "title": "Premium Leather-Finish Slim Case with Metal Camera Ring",
        "role": "Leather Case Model Photographer",
        "prompt": "Commercial editorial lifestyle portrait of a sophisticated modern man wearing a tailored navy-blue merino wool knit polo. He has authentic, realistic skin texture, natural grooming, and a calm confident expression. Captured in a warm, minimalist modern office with warm wooden accents and soft diffused daylight. He holds an iPhone in hand, showcasing a luxurious rich black textured-leather slim case with a brushed aluminum metal camera bezel ring. Clean composition, natural lighting, organic depth of field, shot on 50mm f/2.8, premium luxury product photography."
    },
    "aluminium-frame-transparent-case": {
        "handle": "aluminium-frame-transparent-case",
        "title": "Aluminium Frame Transparent Case",
        "role": "Aluminium Frame Model Photographer",
        "prompt": "Commercial lifestyle photograph of a creative young man wearing a crisp white cotton crewneck t-shirt holding an iPhone. Natural skin texture, subtle facial stubble, realistic lighting, and zero airbrushed smoothing. Captured in a bright modern design studio with glass partitions. He holds the phone displaying an anodized cosmic-orange aircraft-grade aluminum bumper frame case with an integrated metal camera plateau and crystal-clear transparent back panel. Clean, modern, vibrant yet realistic editorial aesthetic, shot on 50mm f/2.8."
    },
    "wavy-edge-transparent-shockproof-pastel-cover": {
        "handle": "wavy-edge-transparent-shockproof-pastel-cover",
        "title": "Wavy Edge Transparent Shockproof Pastel Cover",
        "role": "Wavy Edge Case Model Photographer",
        "prompt": "Commercial lifestyle portrait of a trendy young woman in a soft pastel pink cardigan over a white tank top. Natural, radiant skin with visible authentic pores, smiling warmly. She is holding an iPhone in both hands naturally. The phone case features playful sculptural wavy curvy edges in soft pastel pink with a clear transparent back showing the iPhone body. Bright, cheerful natural window light in a clean Scandinavian living room, authentic everyday photography, shot on 50mm f/2.5."
    },
    "luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain": {
        "handle": "luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain",
        "title": "Luxury Steel Blue Heart Sparkle Phone Case with Pearl Chain",
        "role": "Steel Blue Heart Model Photographer",
        "prompt": "Commercial fashion lifestyle photograph of an elegant young woman in a chic cream silk blouse holding an iPhone. Natural skin texture, authentic soft lighting, graceful posture. Draped over her wrist is a lustrous freshwater pearl chain strap attached to the phone case. The case is finished in matte steel-blue adorned with sparkling 3D crystal rhinestone heart charms. Warm soft interior ambient light, sophisticated boutique atmosphere, editorial fashion photography, shot on 50mm f/2.8."
    },
    "premium-bowknot-phone-case-with-detachable-pearl-bracelet": {
        "handle": "premium-bowknot-phone-case-with-detachable-pearl-bracelet",
        "title": "Premium Bowknot Phone Case with Detachable Pearl Bracelet",
        "role": "Bowknot Pearl Model Photographer",
        "prompt": "Commercial editorial fashion photograph of a stylish young woman wearing an ivory wool coat holding an iPhone. Natural skin texture, fine pores, authentic candid expression. On her wrist hangs a detachable pearl bead bracelet tethered to a sleek black phone case accented with an ivory bowknot ribbon detail. Elegant Parisian street backdrop softly blurred in the background, soft overcast natural daylight, premium editorial look, shot on 50mm f/2.8."
    },
    "pastel-heart-print-soft-silicone-phone-case": {
        "handle": "pastel-heart-print-soft-silicone-phone-case",
        "title": "Pastel Heart Print Soft Silicone Phone Case",
        "role": "Pastel Heart Model Photographer",
        "prompt": "Commercial lifestyle photograph of a cheerful young woman wearing a casual beige knitted sweater, holding an iPhone. Authentic human appearance with natural skin texture, real smile, and zero plastic AI smoothing. The phone is wrapped in a matte ivory soft-touch liquid silicone case adorned with a delicate repeating pattern of tiny embossed heart motifs. Warm sunbeams filtering through sheer curtains in a cozy modern apartment, shot on 50mm f/2.8."
    },
    "luxury-quilted-crossbody-wallet-phone-case-copy-1": {
        "handle": "luxury-quilted-crossbody-wallet-phone-case-copy-1",
        "title": "Cute Plush Bear leather Phone Case",
        "role": "Plush Bear Leather Model Photographer",
        "prompt": "Commercial lifestyle photograph of a playful, stylish young woman in a warm camel-colored trench coat holding an iPhone. Natural skin texture with authentic warmth and real features. The phone case is crafted in cream vegan leather with an integrated card pocket and an adorable micro plush teddy bear charm attached to a crossbody strap. Warm autumn park setting with soft golden hour light, shallow depth of field, authentic lifestyle editorial."
    },
    "silicone-world-map-travel-phone-case-copy": {
        "handle": "silicone-world-map-travel-phone-case-copy",
        "title": "Holographic Bow Glitter Case With Charm",
        "role": "Holographic Bow Model Photographer",
        "prompt": "Commercial fashion portrait of a fashionable young woman wearing a lilac cropped denim jacket holding an iPhone. Realistic skin texture, natural makeup, candid pose. The phone case features an ethereal holographic glitter swirl finish with a sculpted iridescent ribbon bow charm in the center. Modern boutique cafe terrace with soft diffused daylight, chic and vibrant styling, shot on 50mm f/2.8."
    },
    "ultra-thin-frosted-phone-cases-copy": {
        "handle": "ultra-thin-frosted-phone-cases-copy",
        "title": "Silicone World Map Travel Phone Case",
        "role": "World Map Travel Model Photographer",
        "prompt": "Commercial travel lifestyle photograph of an adventurous young man in an olive-green utility overshirt and white tee, holding an iPhone. Natural skin texture, subtle sun-kissed tone, calm authentic expression. The phone case is a matte earth-brown shockproof silicone case printed with a sleek vintage world map flight path illustration. Sunlit airport terminal lounge or travel cafe setting with wide windows, shot on 50mm f/2.8."
    },
    "trendy-graphic-phone-cases-copy": {
        "handle": "trendy-graphic-phone-cases-copy",
        "title": "Ultra-Thin Frosted Phone Cases",
        "role": "Ultra-Thin Frosted Model Photographer",
        "prompt": "Commercial editorial portrait of a young professional woman in a minimalist charcoal turtleneck sweater holding an iPhone. Clean, natural skin texture with real pores, confident minimal aesthetic. The phone case is an ultra-thin translucent matte frosted black case with a silky semi-transparent finish revealing the phone logo subtly. Architectural concrete and timber backdrop with soft directional window light, shot on 50mm f/2.8."
    },
    "vibrant-frame-style-iphone-cases-copy": {
        "handle": "vibrant-frame-style-iphone-cases-copy",
        "title": "Trendy Graphic Phone Cases",
        "role": "Trendy Graphic Model Photographer",
        "prompt": "Commercial lifestyle portrait of a trendy young woman in an oversized beige sweatshirt holding a cup of artisan iced coffee in one hand and an iPhone in the other. Authentic skin texture, natural relaxed smile. The phone case is matte cream-colored featuring a bold playful typography graphic reading 'NO COFFEE NO WORKEE' with a modern coffee cup illustration. Bright, airy coffee shop setting, soft natural daylight, shot on 50mm f/2.8."
    },
    "cute-bear-phone-case-with-plush-keychain-copy-1": {
        "handle": "cute-bear-phone-case-with-plush-keychain-copy-1",
        "title": "Vibrant Frame-Style iPhone Cases",
        "role": "Vibrant Frame Model Photographer",
        "prompt": "Commercial lifestyle photograph of a joyful young woman in a casual white linen button-down shirt holding an iPhone. Natural skin texture, radiant authentic smile. The phone case is a bold two-tone bumper frame in bright sunshine-yellow with an ergonomic frosted back panel and vibrant orange accent buttons. Sunny outdoor architectural steps with lush green foliage softly blurred in background, shot on 50mm f/2.8."
    },
    "luxury-quilted-crossbody-wallet-phone-case-copy": {
        "handle": "luxury-quilted-crossbody-wallet-phone-case-copy",
        "title": "Cute Bear Phone Case with Plush Keychain",
        "role": "Cute Bear Plush Model Photographer",
        "prompt": "Commercial lifestyle editorial of a young woman wearing a warm knit beige scarf and cream sweater holding an iPhone. Realistic skin texture, gentle authentic expression. The phone case is made of soft caramel silicone featuring a cute minimalist cartoon bear face illustration and a miniature fluffy plush bear keychain charm dangling from the side. Soft indoor afternoon daylight, warm cozy aesthetic, shot on 50mm f/2.8."
    },
    "silver-3d-love-heart-phone-case-copy": {
        "handle": "silver-3d-love-heart-phone-case-copy",
        "title": "Luxury Crossbody Wallet Phone Case",
        "role": "Crossbody Wallet Brown Model Photographer",
        "prompt": "Commercial editorial fashion photograph of a chic young woman wearing a beige cashmere trench coat holding an iPhone. Natural skin texture, real pores, sophisticated styling. The phone case is an espresso-brown quilted leather wallet case with an integrated gold-buckled flap pouch and an elegant woven leather-and-gold crossbody chain strap. Modern upscale city street background with soft natural lighting, shot on 50mm f/2.8."
    },
    "silver-3d-love-heart-phone-case": {
        "handle": "silver-3d-love-heart-phone-case",
        "title": "Silver 3D Love Heart Phone Case",
        "role": "Silver 3D Heart Model Photographer",
        "prompt": "Commercial lifestyle photograph of a stylish young woman in a soft blush-pink angora sweater holding an iPhone. Natural skin texture, authentic soft smile, delicate silver rings. The phone case is baby-pink silicone adorned with sparkling metallic chrome-silver 3D sculpted heart emblems. Warm daylight in a modern boutique apartment, clean and minimal framing, shot on 50mm f/2.8."
    },
    "luxury-crossbody-wallet-phone-case": {
        "handle": "luxury-crossbody-wallet-phone-case",
        "title": "Luxury Crossbody Wallet Phone Case",
        "role": "Crossbody Wallet Black Model Photographer",
        "prompt": "Commercial luxury fashion photograph of an elegant young woman wearing a black structured blazer and gold hoop earrings, holding an iPhone. Authentic human appearance with natural skin texture and real features. The phone case is crafted in premium black diamond-quilted leather with an integrated snap-button wallet card holder and a luxurious gold chain strap draped across her shoulder. Sophisticated city boutique ambiance, soft directional lighting, shot on 50mm f/2.8."
    },
    "leopard-print-chic-transparent-phone-case": {
        "handle": "leopard-print-chic-transparent-phone-case",
        "title": "Leopard Print Chic Transparent Phone Case",
        "role": "Leopard Print Model Photographer",
        "prompt": "Commercial fashion lifestyle portrait of a stylish young woman in a minimalist black turtleneck sweater holding an iPhone. Realistic, beautiful skin texture with natural pores, confident candid gaze. The phone case is a chic transparent case featuring a high-definition golden-amber leopard print pattern. Warm, clean architectural studio setting with soft natural window shadows, shot on 50mm f/2.8."
    },
    "luxury-bow-pearl-chain-phone-case": {
        "handle": "luxury-bow-pearl-chain-phone-case",
        "title": "Luxury Bow Pearl Chain Phone Case",
        "role": "Luxury Bow Pearl Model Photographer",
        "prompt": "Commercial fashion lifestyle photograph of an elegant young woman in an ivory tweed jacket holding an iPhone. Natural skin texture, delicate features, graceful posture. Attached to the bottom of the black phone case is a dramatic black silk grosgrain bow accented with a cascading freshwater pearl wrist lanyard. Clean boutique background with soft daylight, editorial fashion campaign aesthetic, shot on 50mm f/2.8."
    },
    "magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover": {
        "handle": "magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover",
        "title": "MagSafe Clear Case- Transparent Shockproof Cover",
        "role": "MagSafe Armor Clear Model Photographer",
        "prompt": "Commercial lifestyle photograph of a young professional man in a navy blue casual collared shirt holding an iPhone. Realistic skin texture, natural grooming, calm engaging expression. He holds the phone upright in a natural grip showing the pristine crystal-clear armor case with pure optical clarity, shockproof corner cushions, and a clean white MagSafe magnetic ring on the back. Sunlit modern architectural space, crisp natural lighting, shot on 50mm f/2.8."
    },
    "glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone": {
        "handle": "glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone",
        "title": "Glow In Dark Transparent – Shockproof Clear Cover",
        "role": "Glow Edge Case Model Photographer",
        "prompt": "Commercial lifestyle portrait of an energetic young man in a dark grey hoodie holding an iPhone. Authentic skin texture, realistic expression, natural hair. He holds the smartphone showcasing a clear transparent case with an eye-catching fluorescent neon-blue luminescent bumper edge and raised neon camera protection rim. Shot in twilight evening ambient light transition highlighting the subtle phosphorescent glow of the edges, modern urban aesthetic, shot on 50mm f/2.8."
    },
    "premium-magsafe-case-cover-with-metal-camera-ring-shockproof-stylish-with-magnetic-charging-support": {
        "handle": "premium-magsafe-case-cover-with-metal-camera-ring-shockproof-stylish-with-magnetic-charging-support",
        "title": "Premium MagSafe Case Cover with Metal Camera Ring",
        "role": "Premium Metal MagSafe Model Photographer",
        "prompt": "Commercial editorial portrait of a modern stylish man wearing a charcoal textured crewneck sweater holding an iPhone. Natural skin texture, real pores, calm confident posture. The phone is fitted in a matte black shockproof slim case featuring an integrated dark titanium MagSafe magnetic ring and a precision-machined raised metallic camera bezel. Clean contemporary architecture background with diffused natural light, shot on 50mm f/2.8."
    },
    "magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring": {
        "handle": "magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring",
        "title": "Anti-Yellow MagSafe Transparent iPhone Case(Lifetime Clarity Assurance)",
        "role": "Anti-Yellow MagSafe Model Photographer",
        "prompt": "Commercial lifestyle photograph of a stylish young woman in a crisp white linen shirt holding an iPhone. Completely natural skin texture, visible pores, subtle warmth, zero CGI airbrushing. She holds the iPhone showcasing an ultra-clear anti-yellowing transparent case with a sleek matte-black MagSafe magnetic ring on the back. Bright morning sunlight streaming through sheer curtains in a contemporary loft, shot on 50mm f/2.8."
    },
    "untitled-27jul_18-46": {
        "handle": "untitled-27jul_18-46",
        "title": "Premium Luxury Leather iPhone Case with Card Slot",
        "role": "Leather Card Slot Model Photographer",
        "prompt": "Commercial lifestyle editorial of a sophisticated young woman wearing a sky-blue cashmere cardigan holding an iPhone. Natural skin texture, real pores, graceful hands with neat manicured nails. The phone case is crafted in luxurious sky-blue pebbled grain leather with a stitched rear card pocket featuring a credit card neatly slotted inside. Chic modern cafe table setting with soft warm window light, shot on 50mm f/2.8."
    },
    "bumper-case": {
        "handle": "bumper-case",
        "title": "Ultra-Thin Frameless Case for iPhone",
        "role": "Frameless Bumper Model Photographer",
        "prompt": "Commercial lifestyle photograph of a stylish young creative man wearing a sand-beige linen shirt holding an iPhone. Real skin texture, natural stubble, calm authentic expression. He holds the smartphone showcasing an ultra-thin frameless bumper case in matte natural titanium, with corner shock cushions and an open back exposing the phone's natural matte glass. Minimalist architectural studio with soft warm daylight, shot on 50mm f/2.8."
    }
}

with open('scripts/model_prompts_manifest.json', 'w', encoding='utf-8') as f:
    json.dump(prompts, f, indent=2)

print(f"Generated manifest for {len(prompts)} covers.")
