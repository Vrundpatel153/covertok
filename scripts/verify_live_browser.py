import os
from playwright.sync_api import sync_playwright

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={'width': 1280, 'height': 800})
        page = context.new_page()
        
        # 1. Verify Catalog Cards
        print("Navigating to live catalog...")
        page.goto('https://covertok.vercel.app/catalog.html?cat=all&v=20261127_v41_swatch_fix', wait_until='networkidle')
        page.wait_for_timeout(2000)
        
        # Scroll to find Bowknot card
        bowknot_card = page.locator(".catalog-card:has-text('Premium Bowknot')").first
        if bowknot_card.count() > 0:
            bowknot_card.scroll_into_view_if_needed()
            page.wait_for_timeout(500)
            active_dot = bowknot_card.locator('.color-dot.active').first
            dot_title = active_dot.get_attribute('title')
            print(f"Bowknot Card Active Swatch: {dot_title}")
            page.screenshot(path='C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_catalog_bowknot.png')
            
        # Scroll to find Plush Bear card
        bear_card = page.locator(".catalog-card:has-text('Cute Plush Bear')").first
        if bear_card.count() > 0:
            bear_card.scroll_into_view_if_needed()
            page.wait_for_timeout(500)
            active_dot = bear_card.locator('.color-dot.active').first
            dot_title = active_dot.get_attribute('title')
            print(f"Plush Bear Card Active Swatch: {dot_title}")
            page.screenshot(path='C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_catalog_plush_bear.png')
            
        # Scroll to find Steel Blue card
        steel_card = page.locator(".catalog-card:has-text('Steel Blue Heart')").first
        if steel_card.count() > 0:
            steel_card.scroll_into_view_if_needed()
            page.wait_for_timeout(500)
            dots = steel_card.locator('.color-dot')
            print(f"Steel Blue Card Dots Count: {dots.count()}")
            page.screenshot(path='C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_catalog_steel_blue.png')

        # 2. Verify Bowknot PDP
        print("\nNavigating to Bowknot PDP...")
        page.goto('https://covertok.vercel.app/product.html?handle=premium-bowknot-phone-case-with-detachable-pearl-bracelet&v=20261127_v41_swatch_fix', wait_until='networkidle')
        page.wait_for_timeout(2000)
        label = page.locator('#selectedColorLabel').inner_text()
        print(f"Bowknot PDP Initial Selected Color: '{label}'")
        page.screenshot(path='C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_pdp_bowknot_initial.png')
        
        # Click Black swatch
        black_btn = page.locator(".pdp-color-swatch[data-color='Black']").first
        if black_btn.count() > 0:
            black_btn.click()
            page.wait_for_timeout(1000)
            label_after = page.locator('#selectedColorLabel').inner_text()
            print(f"Bowknot PDP After Clicking Black: '{label_after}'")
            page.screenshot(path='C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_pdp_bowknot_black.png')

        # 3. Verify Plush Bear PDP
        print("\nNavigating to Plush Bear PDP...")
        page.goto('https://covertok.vercel.app/product.html?handle=luxury-quilted-crossbody-wallet-phone-case-copy-1&v=20261127_v41_swatch_fix', wait_until='networkidle')
        page.wait_for_timeout(2000)
        label_bear = page.locator('#selectedColorLabel').inner_text()
        print(f"Plush Bear PDP Initial Selected Color: '{label_bear}'")
        page.screenshot(path='C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_pdp_bear_initial.png')

        # Click Black swatch
        black_bear = page.locator(".pdp-color-swatch[data-color='Black']").first
        if black_bear.count() > 0:
            black_bear.click()
            page.wait_for_timeout(1000)
            label_bear_after = page.locator('#selectedColorLabel').inner_text()
            print(f"Plush Bear PDP After Clicking Black: '{label_bear_after}'")
            page.screenshot(path='C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/live_pdp_bear_black.png')
            
        browser.close()
        print("\nAll browser verifications finished!")

if __name__ == '__main__':
    verify()
