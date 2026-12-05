# Covertok — Luxury Mobile Covers & Tech Accessories Storefront

A pure **Vanilla HTML5, CSS3, Vanilla JavaScript (ES6+), and Three.js (WebGL)** e-commerce storefront designed for conversion and ready for **Shopify Liquid / Headless (Storefront API + Ajax Cart API)** backend integration.

---

## 1. Repository Structure

```text
covertok/
├── index.html                   # Homepage (Hero Slider, Releases, 3D Frameless Stage, Bento, Combo, Hardware, Story, FAQ)
├── collections.html             # Catalog & Collection Filter Page (/collections, ?category=...)
├── product.html                 # Dynamic Product Detail Page (PDP) (?handle=<product-handle>)
├── combo.html                   # Interactive 3-Piece Combo Builder (Any 3 eligible items for ₹1,199)
├── search.html                  # Instant Search & Category Shelves Page
├── about.html                   # Brand Story & Craftsmanship Page
├── contact.html                 # Customer Support & Contact Form Page
├── privacy-policy.html          # Privacy Policy
├── refund-policy.html           # 7-Day Exchange & Refund Policy
├── shipping-policy.html         # Express Dispatch & Shipping Policy
├── terms-of-service.html        # Terms of Service
├── 404.html / 500.html / offline.html  # Error & Offline fallback pages
├── dev_server.js                # Zero-Dependency Local Node Static Dev Server
├── vercel.json                  # Clean URL Rewrites & Static Asset Cache Headers
├── package.json                 # Local Dev Scripts (`npm start`)
│
├── css/                         # Clean Stylesheet Folder
│   ├── styles.css               # Global Design System, Header, Footer, Homepage Sections & Responsive Rules
│   ├── catalog.css              # Collection Grid, Filter Chips, Product Cards & Badges
│   ├── pdp.css                  # Product Page Gallery Stage, Swatches, Selectors, Bundle & Sticky Bar
│   ├── combo.css                # 3-Piece Combo Builder Dock & Slot Grid
│   ├── pages.css                # Search, Policy, About & Contact Pages
│   ├── microinteractions.css    # Hover, Modal, Drawer & Toast Micro-animations
│   └── trending_drops.css       # Curated Releases Carousel Styles
│
├── js/                          # All Runtime JavaScript & Three.js WebGL Modules
│   ├── app.js                   # Homepage UI Initialization, Hero Slider, Modals & Global Helpers
│   ├── three.min.js             # Three.js WebGL Runtime (powers `webgl_stage_ad.js`)
│   ├── webgl_stage_ad.js        # 3D Interactive Frameless Case WebGL Stage (Turntable & Exploded View)
│   ├── products_data.js         # Master Catalog JSON assigned to `window.CovertokProducts` (75 Products)
│   ├── store_core.js            # Cart State (`covertok_cart_items_v2`), 3-for-₹1,199 Offer Engine, Wishlist & Toasts
│   ├── store_modals.js          # Cart Drawer, Search, Account Auth, Track Order & Checkout UI Controllers
│   ├── store_flows.js           # Add-to-Cart, Quick Buy & Modal Event Wiring
│   ├── catalog.js               # Product Card Renderer, Swatch Switching & Filter Engine
│   ├── pdp_controller.js        # Dynamic PDP Loader (Gallery, Swatches, Model/Size Picker, Editorial Description, Combo Sync)
│   ├── combo_controller.js      # Homepage Combo Card Routing
│   ├── combo_page_controller.js # `combo.html` 3-Slot Bundle Builder Controller
│   ├── bestseller_controller.js / popular_choices_controller.js / trending_drops_controller.js
│   ├── story_controller.js / instagram_controller.js / community_reviews_controller.js
│   ├── hero_hand_slideshow.js / hero_window_fitter.js / home_products.js
│   └── infinite_row_controller.js / instant_navigation.js
│
├── snippets/                    # Reusable HTML Partials (Direct 1:1 map to Shopify `snippets/*.liquid`)
│   ├── announcement-bar.html    # Top Marquee Announcement Bar
│   ├── header.html              # Desktop + Mobile Sticky Header
│   ├── mobile-drawer.html       # Mobile Navigation Drawer
│   ├── footer.html              # Global Footer & Newsletter
│   └── store_drawers.html       # Cart Drawer, Search Modal, Account Modal, Track Order & Checkout Modals
│
└── assets/                      # Clean Connected Media, 3D Textures & Product Folders
    ├── black_phone_body.webp / black_protector_cover.webp   # 3D Stage Textures (Space Black)
    ├── blue_phone_body.webp  / blue_protector_cover.webp    # 3D Stage Textures (Sierra Blue)
    ├── purple_phone_body.webp / purple_protector_cover.webp # 3D Stage Textures (Deep Purple)
    ├── products_data.json       # Raw JSON mirror of the catalog (for API/import scripts)
    └── products/                # Organized Per-Product Asset Folders (74 folders keyed by handle)
        └── <product-handle>/
            ├── product.json             # Product Metadata Snapshot
            ├── <color-slug>/            # e.g., `black/`, `blue/`, `orange/`
            │   └── 01_packshot.webp     # Clean 1:1 Product Packshot (+ `.png` fallback)
            └── showcase/                # Shared Gallery Lifestyle & Feature Infographics
                ├── 01_model.webp        # Lifestyle / Hand-held Shot
                ├── 02_angle.webp        # Angled / Profile Shot
                ├── 03_quality.webp      # Material / Macro Detail
                ├── 04_feature.webp      # 1254×1254 Feature Callout Infographic
                └── 05_marketing.webp    # Editorial Marketing Shot
```

---

## 2. Design System & Global Consistency

All 11 pages share Google Fonts + `styles.css` CSS variables so colors, typography, spacing, and radii remain consistent everywhere:

- **Typography (`fonts.googleapis.com`)**:
  - **Display / Headings**: `Manrope` (700–900), `Outfit` (600–900), `Plus Jakarta Sans`, `Syne`
  - **Body / UI**: `Inter` (400–800)
- **Color Palette (`styles.css` `:root`)**:
  - Primary Accent / CTA: `#0A0A0C` / `#0A0A0A` (Monochrome Noir)
  - Light Canvas: `#FFFFFF` / `#FAF9F7` / `#FAFAFA`
  - Text Primary / Body / Muted: `#0A0A0A` / `#18181B` / `#71717A`
  - Borders: `#E4E4E7` / `1.5px solid #141416` (PDP product card frames)
  - Dark Editorial Sections: `#0E0F12` / `#0A0A0A`
  - Sale / Highlight Badge: `#E11D48` / `#0A0A0C`
- **Breakpoints**:
  - Desktop: `>= 1025px`
  - Tablet: `769px – 1024px`
  - Mobile: `<= 768px` (and compact mobile `<= 640px` / `<= 480px`)

---

## 3. How the 3D Cover Animation Works (`webgl_stage_ad.js`)

The **"GO ULTRA. GO FRAMELESS."** showcase on `index.html` renders a real-time **Three.js WebGL 3D stage** inside `#flStageMediaWrap` (`<canvas id="flStageCanvas">`):

- **Runtime**: `assets/three.min.js` + `webgl_stage_ad.js`.
- **3D Models & Textures**:
  - Three dual-layer phone + frameless cover assemblies (`Sierra Blue`, `Space Black`, `Deep Purple`), textured with `assets/*_phone_body.webp` and `assets/*_protector_cover.webp`.
- **Choreography Loop**:
  1. The active finish stands in the center podium.
  2. **Exploded View**: The frameless armor cover smoothly separates along the Z-axis from the iPhone body to highlight the precision bezel and corner guards.
  3. **360° Turntable Yaw & Dock**: Rotates to showcase side rails, then docks back flush onto the phone body.
  4. **Carousel Glide**: Slides to the side podium while the next color finish glides into center stage.
- **Interactive Controls**:
  - Clicking the floating finish pills (`Sierra Blue`, `Space Black`, `Deep Purple`) immediately brings that 3D finish to the center stage.
  - Mouse hover / touch movement drives smooth 3D parallax camera/group tilt.
  - Uses `IntersectionObserver` to automatically pause rendering when scrolled out of view for 0% idle GPU usage.

---

## 4. State & Business Logic (Vanilla Frontend)

| Feature | File | `localStorage` Key / Logic |
| --- | --- | --- |
| **Product Catalog** | `assets/products_data.js` | Exposes `window.CovertokProducts` (75 products, handles, variants, prices, colors, `raw_html`, `specs`). |
| **Cart & Offer Engine** | `assets/store_core.js` | Key: `covertok_cart_items_v2`. Automatically calculates **3-Piece Combo pricing** (any 3 items priced `<= ₹799` bundle at flat `₹1,199`). |
| **3-Piece Combo Builder** | `assets/combo_page_controller.js` & `assets/pdp_controller.js` | Syncs 3 selected combo slots across `combo.html` and individual `product.html` pages. |
| **Product Page (`product.html`)** | `assets/pdp_controller.js` | Reads `?handle=...` from URL, populates color swatches, device/size dropdown, 5-image gallery + zoom, formatted editorial description, specs, and combo eligibility. |

---

## 5. Shopify Integration Guide (For Backend Developer)

This repository is clean static HTML/CSS/JS designed to drop directly into a **Shopify Online Store 2.0 Theme** (or run headless against the **Shopify Storefront API**):

### Option A: Shopify Online Store 2.0 Theme Integration (Recommended)

1. **Map CSS & JS Assets -> Shopify `assets/`**:
   - Upload `styles.css`, `catalog.css`, `pdp.css`, `combo.css`, `pages.css`, `microinteractions.css`, `app.js`, `webgl_stage_ad.js`, and all files under `assets/` into the theme's `assets/` folder (replace `href="..."` with `{{ 'styles.css' | asset_url | stylesheet_tag }}` and `{{ 'app.js' | asset_url | script_tag }}`).
2. **Map `snippets/*.html` -> Shopify `snippets/*.liquid`**:
   - Convert `snippets/announcement-bar.html`, `header.html`, `mobile-drawer.html`, `footer.html`, and `store_drawers.html` into Liquid snippets rendered in `layout/theme.liquid`.
3. **Map Pages -> Shopify `templates/*.json` & `sections/*.liquid`**:
   - `index.html` -> `templates/index.json` (each `<section>` cleanly maps to a modular Shopify Section).
   - `collections.html` -> `templates/collection.json` (iterate `collection.products` or inject JSON into `window.CovertokProducts`).
   - `product.html` -> `templates/product.json` (populate variant IDs from `{{ product.variants | json }}` so Add-to-Cart passes real Shopify numeric `variant.id`).
   - `search.html` -> `templates/search.json` (or Shopify Predictive Search API `/search/suggest.json`).
   - `combo.html` -> `templates/page.combo.json` (custom page template).
4. **Wire Cart Actions to Shopify Ajax Cart API (`assets/store_core.js` & `assets/store_flows.js`)**:
   - Replace `localStorage` cart mutations with `fetch`:
     - **Add item**: `POST /cart/add.js` with `{ items: [{ id: variantId, quantity: qty, properties: { "Device Model": selectedModel } }] }`
     - **Update qty / Remove**: `POST /cart/change.js`
     - **Read Cart**: `GET /cart.js`
     - **Checkout**: Redirect to `/checkout` (or `/cart/<variantId1>:<qty1>,<variantId2>:<qty2>` permalink for instant Buy Now).
5. **Wire the 3-for-₹1,199 Combo Discount**:
   - Configure a **Shopify Automatic Discount / Shopify Function (Order or Product Discount)** targeting the eligible collection/tag (`price <= 799` in sets of 3 = flat `₹1,199`). The frontend `calculateCartOffer()` in `store_core.js` already previews the exact savings live in the cart drawer.
6. **Customer Accounts & Order Tracking**:
   - Map Account modal (`store_modals.js`) to `/account/login`, `/account/register`, and `/account` Liquid endpoints, and order tracking to Shopify Customer Orders / Order Status page.

---

## 6. Local Preview

```bash
npm install
npm start
# Opens local static server via dev_server.js
```
Or serve any static HTTP server from the root directory (e.g., `npx serve .`).
