/**
 * Covertok Catalog & Collections Controller
 * Handles filtering, category selection, live card color switching, sorting, and quick view modal.
 */
(function() {
  let allProducts = [];
  let currentCategory = 'all';
  let currentSearch = '';
  let currentSort = 'featured';

  let currentPriceBracket = 'all';
  let minCustomPrice = null;
  let maxCustomPrice = null;
  let inStockOnly = false;
  let currentModel = 'all';
  let currentBadge = 'all';
  let catalogCurrentPage = 1;
  const CATALOG_PAGE_SIZE = 12;
  let isCatalogInfiniteLoading = false;
  let catalogInfiniteObserver = null;
  let currentFilteredProducts = [];

  // Category display names & definitions with authentic preview thumbnails
  const CATEGORIES = [
    { id: 'all', title: 'All Products', thumb: 'assets/black_frameless_assembled.webp' },
    { id: 'iphone-cases', title: 'Phone Cases', thumb: 'assets/bundle_clear_case.webp' },
    { id: 'mens-cover', title: "Men's Covers", thumb: 'assets/phone_cream.webp' },
    { id: 'womens-cover', title: "Women's Covers", thumb: 'assets/phone_fire_blue.webp' },
    { id: 'watchbands', title: 'Watch Bands', thumb: 'assets/popular_choice/card2_watch_bands_clean.webp' },
    { id: 'airpod-covers', title: 'AirPods Covers', thumb: 'assets/cat_thumb_airpods.webp' },
    { id: 'charger-covers', title: 'Charger Cases', thumb: 'assets/cat_thumb_chargers.webp' },
    { id: 'charger-and-cables', title: 'Cables & Power', thumb: 'assets/cat_thumb_cables.webp' },
    { id: 'cover-charms', title: 'Cover Charms', thumb: 'assets/cat_thumb_charms.webp' },
    { id: 'other-accessories', title: 'Accessories', thumb: 'assets/cat_thumb_accessories.webp' },
    { id: 'buy-three', title: '3-Piece Combo', thumb: 'assets/bundle_clear_case.webp', isCombo: true }
  ];

  // Unified category metadata for all primary tabs and curated alias routes
  const CATEGORY_META = {
    'all': {
      title: 'All Products',
      label: 'CURATED ARCHIVE',
      heading: 'Luxury Tech Armor',
      desc: 'Aerospace titanium, hand-finished leather, and MagSafe precision engineering.',
      banner: { pc: 'assets/collections/banner_all_pc.webp', mob: 'assets/collections/banner_all_mob.webp', alt: 'Covertok Curated Hardware Collection' }
    },
    'iphone-cases': {
      title: 'Phone Cases',
      label: 'PRECISION ARMOR',
      heading: 'iPhone Precision Cases',
      desc: 'Engineered for impact defense, tactile ergonomic grip, and seamless MagSafe alignment.',
      banner: { pc: 'assets/collections/banner_cases_pc.webp', mob: 'assets/collections/banner_cases_mob.webp', alt: 'Covertok iPhone Precision Cases' }
    },
    'mens-cover': {
      title: "Men's Covers",
      label: "MEN’S COLLECTION",
      heading: "Men's Signature Cases",
      desc: 'Tactical aramid-inspired textures, rugged bumper edges, and refined metallic tones.',
      banner: { pc: 'assets/collections/banner_cases_pc.webp', mob: 'assets/collections/banner_cases_mob.webp', alt: "Covertok Men's Cases" }
    },
    'womens-cover': {
      title: "Women's Covers",
      label: "WOMEN’S COLLECTION",
      heading: "Women's Curated Cases",
      desc: 'Pastel finishes, pearled charm accents, glossy MagSafe frames, and soft-touch silicone.',
      banner: { pc: 'assets/collections/banner_cases_pc.webp', mob: 'assets/collections/banner_cases_mob.webp', alt: "Covertok Women's Cases" }
    },
    'covers': {
      title: 'All Cases & Bumpers',
      label: 'COMPLETE CASE LINEUP',
      heading: 'All iPhone Cases & Bumpers',
      desc: 'Every signature Covertok case and shockproof bumper across minimal, crystal, and leather styles.',
      banner: { pc: 'assets/collections/banner_cases_pc.webp', mob: 'assets/collections/banner_cases_mob.webp', alt: 'Covertok Cases & Bumpers' },
      tabId: 'iphone-cases'
    },
    'watchbands': {
      title: 'Watch Bands',
      label: 'APPLE WATCH BANDS',
      heading: 'Apple Watch Precision Bands',
      desc: 'Aerospace titanium link bracelets, fluoroelastomer sport loops, and rugged alpine weave straps.',
      banner: { pc: 'assets/collections/banner_watch_pc.webp', mob: 'assets/collections/banner_watch_mob.webp', alt: 'Covertok Apple Watch Bands' }
    },
    'airpod-covers': {
      title: 'AirPods Covers',
      label: 'AIRPODS SUITE',
      heading: 'AirPods Armor Cases',
      desc: 'Lightweight, scratch-resistant armor with high-grade aluminum carabiner hardware.',
      banner: { pc: 'assets/collections/banner_airpods_pc.webp', mob: 'assets/collections/banner_airpods_mob.webp', alt: 'Covertok AirPods Protective Cases' }
    },
    'charger-covers': {
      title: 'Charger Cases',
      label: 'POWER & HARDWARE',
      heading: 'MagSafe Charging Armor',
      desc: 'Precision silicone bumpers and custom designer covers tailored for Apple chargers and cables.',
      banner: { pc: 'assets/collections/banner_power_pc.webp', mob: 'assets/collections/banner_power_mob.webp', alt: 'Covertok Charger Cases' }
    },
    'charger-and-cables': {
      title: 'Cables & Power',
      label: 'CHARGING ESSENTIALS',
      heading: 'High-Speed Fast Charging',
      desc: 'Fast 100W GaN car chargers, 3-in-1 wireless hubs, and seamless MagSafe charging hardware.',
      banner: { pc: 'assets/collections/banner_power_pc.webp', mob: 'assets/collections/banner_power_mob.webp', alt: 'Covertok High-Speed Charging' }
    },
    'power-essentials': {
      title: 'Power Essentials',
      label: 'POWER & CHARGING',
      heading: 'Power Essentials',
      desc: 'MagSafe wireless power banks, 100W alloy fast car chargers, and 3-in-1 charging docks.',
      banner: { pc: 'assets/collections/banner_power_pc.webp', mob: 'assets/collections/banner_power_mob.webp', alt: 'Covertok Power Essentials' },
      tabId: 'charger-and-cables'
    },
    'cables-chargers': {
      title: 'Charger Cases & Cables',
      label: 'CHARGING COLLECTION',
      heading: 'Charger Cases & Fast Charging',
      desc: 'Designer charger protector sets paired with MagSafe wireless and rapid car chargers.',
      banner: { pc: 'assets/collections/banner_power_pc.webp', mob: 'assets/collections/banner_power_mob.webp', alt: 'Covertok Charger Cases & Cables' },
      tabId: 'charger-covers'
    },
    'power-accessories': {
      title: 'Accessories & Power',
      label: 'DAILY TECH & POWER',
      heading: 'Other Accessories & Power',
      desc: 'Wireless power banks, fast chargers, magnetic desk mounts, and tempered glass hardware.',
      banner: { pc: 'assets/collections/banner_accessories_pc.webp', mob: 'assets/collections/banner_accessories_mob.webp', alt: 'Covertok Accessories & Power' },
      tabId: 'other-accessories'
    },
    'charger-cases-charms': {
      title: 'Charger Cases & Charms',
      label: 'PERSONALIZED HARDWARE',
      heading: 'Charger Cases & Cover Charms',
      desc: 'Playful charger case sets, wrist lanyards, pearl bracelets, and tactile case charms.',
      banner: { pc: 'assets/collections/banner_accessories_pc.webp', mob: 'assets/collections/banner_accessories_mob.webp', alt: 'Covertok Charger Cases & Charms' },
      tabId: 'cover-charms'
    },
    'hardware': {
      title: 'Screen & Desk Hardware',
      label: 'PRECISION HARDWARE',
      heading: 'Screen Protectors & Desk Mounts',
      desc: 'Auto-alignment sapphire tempered glass, privacy shields, and foldable aluminum desk stands.',
      banner: { pc: 'assets/collections/banner_accessories_pc.webp', mob: 'assets/collections/banner_accessories_mob.webp', alt: 'Covertok Screen & Desk Hardware' },
      tabId: 'other-accessories'
    },
    'cover-charms': {
      title: 'Cover Charms',
      label: 'TECH CHARMS',
      heading: 'Phone Charms & Lanyards',
      desc: 'Handcrafted wrist lanyards, tactile paracords, and minimal aesthetic hardware.',
      banner: { pc: 'assets/collections/banner_accessories_pc.webp', mob: 'assets/collections/banner_accessories_mob.webp', alt: 'Covertok Phone Charms' }
    },
    'other-accessories': {
      title: 'Other Accessories',
      label: 'DAILY ESSENTIALS',
      heading: 'Everyday Tech Essentials',
      desc: 'Sapphire lens shields, magnetic folding desktop stands, and daily mobile accessories.',
      banner: { pc: 'assets/collections/banner_accessories_pc.webp', mob: 'assets/collections/banner_accessories_mob.webp', alt: 'Covertok Everyday Tech Accessories' }
    },
    'our-bestsellers': {
      title: 'Bestsellers',
      label: 'MOST LOVED EDITIONS',
      heading: 'Most Loved Bestsellers',
      desc: 'Our highest-rated customer favorites, engineered for long-lasting durability and style.',
      banner: { pc: 'assets/collections/banner_all_pc.webp', mob: 'assets/collections/banner_all_mob.webp', alt: 'Covertok Bestsellers' }
    },
    'new-arrivals': {
      title: 'New Arrivals',
      label: 'SEASONAL RELEASES',
      heading: 'New Arrivals',
      desc: 'The latest technical gear additions to the Covertok portfolio, updated weekly.',
      banner: { pc: 'assets/collections/banner_all_pc.webp', mob: 'assets/collections/banner_all_mob.webp', alt: 'Covertok New Arrivals' }
    }
  };

  function normalizeCategoryParam(rawCat) {
    if (!rawCat) return 'all';
    const c = String(rawCat).trim().toLowerCase();
    if (c === 'watch-bands' || c === 'iwatch-bands') return 'watchbands';
    if (c === 'chargers') return 'power-essentials';
    return c;
  }

  function matchesCategory(product, catId) {
    if (!catId || catId === 'all') return true;
    if (catId === 'our-bestsellers') return !!product.is_bestseller;
    if (catId === 'new-arrivals') return !!product.is_new;
    if (catId === 'covers') {
      return product.category === 'iphone-cases' || product.category === 'mens-cover' || product.category === 'womens-cover' ||
        (product.collections && product.collections.includes('covers'));
    }
    if (catId === 'power-essentials' || catId === 'chargers') {
      return product.category === 'charger-and-cables' ||
        (product.collections && product.collections.includes('charger-and-cables')) ||
        /power\s*bank|wireless\s*charger|car\s*charger/i.test(product.title || '');
    }
    if (catId === 'power-accessories') {
      return product.category === 'other-accessories' || product.category === 'charger-and-cables' ||
        (product.collections && (product.collections.includes('other-accessories') || product.collections.includes('charger-and-cables')));
    }
    if (catId === 'cables-chargers') {
      return product.category === 'charger-covers' || product.category === 'charger-and-cables' ||
        (product.collections && (product.collections.includes('charger-covers') || product.collections.includes('charger-and-cables')));
    }
    if (catId === 'charger-cases-charms') {
      return product.category === 'charger-covers' || product.category === 'cover-charms' ||
        (product.collections && (product.collections.includes('charger-covers') || product.collections.includes('cover-charms')));
    }
    if (catId === 'hardware') {
      return product.category === 'other-accessories' ||
        /tempered\s*glass|stand|holder|mount|suction/i.test(product.title || '');
    }
    return product.category === catId || (product.collections && product.collections.includes(catId));
  }

  function getActiveTabId(catId) {
    return (CATEGORY_META[catId] && CATEGORY_META[catId].tabId) || catId;
  }

  function initCatalog() {
    allProducts = window.CovertokProducts || [];
    if (!allProducts.length) {
      console.warn('CovertokProducts not loaded yet');
      return;
    }

    // Read initial URL params
    const params = new URLSearchParams(window.location.search);
    const rawCat = params.get('cat') || params.get('category');
    if (rawCat === 'buy-three') {
      window.location.replace('combo.html');
      return;
    }
    if (rawCat) currentCategory = normalizeCategoryParam(rawCat);
    if (params.has('search')) currentSearch = params.get('search');
    else if (params.has('q')) currentSearch = params.get('q');
    if (params.has('sort')) currentSort = params.get('sort');
    if (params.has('price')) currentPriceBracket = params.get('price');
    if (params.has('instock')) inStockOnly = params.get('instock') === 'true';
    if (params.has('model')) currentModel = params.get('model');
    if (params.has('badge')) currentBadge = params.get('badge');
    if (params.has('page')) {
      const pageVal = parseInt(params.get('page'), 10);
      if (!isNaN(pageVal) && pageVal > 0) catalogCurrentPage = pageVal;
    }

    window.addEventListener('popstate', () => {
      const p = new URLSearchParams(window.location.search);
      const pg = parseInt(p.get('page') || '1', 10);
      catalogCurrentPage = (!isNaN(pg) && pg > 0) ? pg : 1;
      const cat = normalizeCategoryParam(p.get('cat') || p.get('category') || 'all');
      if (cat !== currentCategory) {
        currentCategory = cat;
        const activeTab = getActiveTabId(currentCategory);
        document.querySelectorAll('.catalog-cat-card').forEach(el => {
          const isActive = el.getAttribute('data-cat') === activeTab;
          el.classList.toggle('active', isActive);
          el.setAttribute('aria-selected', isActive ? 'true' : 'false');
        });
      }
      filterAndRenderProducts();
    });

    renderCategoryTabs();
    setupEventListeners();
    filterAndRenderProducts();
  }

  // Render top category cards track (Luxury capsule pills with circular avatars)
  function renderCategoryTabs() {
    const navBar = document.getElementById('catalogNavBar');
    if (!navBar) return;

    const activeTab = getActiveTabId(currentCategory);
    navBar.innerHTML = '';
    CATEGORIES.forEach(cat => {
      const count = allProducts.filter(p => matchesCategory(p, cat.id)).length;

      const isComboPill = cat.id === 'buy-three';
      const card = document.createElement('div');
      card.className = `catalog-cat-card ${activeTab === cat.id ? 'active' : ''}`;
      card.setAttribute('data-cat', cat.id);
      card.setAttribute('role', 'tab');
      card.setAttribute('aria-selected', activeTab === cat.id ? 'true' : 'false');

      if (isComboPill) {
        card.innerHTML = `
          <span class="cat-pill-title">3-Piece Combo</span>
          <span class="cat-pill-badge">₹1,199</span>
        `;
      } else {
        card.innerHTML = `
          <span class="cat-pill-title">${cat.title}</span>
          <span class="cat-pill-count">${count}</span>
        `;
      }

      card.addEventListener('click', () => {
        if (cat.id === 'buy-three') {
          window.location.href = 'combo.html';
          return;
        }
        currentCategory = cat.id;
        catalogCurrentPage = 1;
        document.querySelectorAll('.catalog-cat-card').forEach(el => {
          el.classList.remove('active');
          el.setAttribute('aria-selected', 'false');
        });
        card.classList.add('active');
        card.setAttribute('aria-selected', 'true');
        
        // Update URL query without page reload
        const newUrl = new URL(window.location);
        newUrl.searchParams.set('cat', cat.id);
        window.history.pushState({}, '', newUrl);

        filterAndRenderProducts();
      });

      navBar.appendChild(card);
    });
  }

  // Filter, sort, and render grid
  function filterAndRenderProducts() {
    const grid = document.getElementById('catalogGrid');
    const countEl = document.getElementById('catalogCount');
    const currentHeading = document.getElementById('catalogCategoryTitle');
    const currentSubtext = document.getElementById('catalogCategoryDesc');
    const chipsContainer = document.getElementById('catalogActiveChips');

    if (!grid) return;

    // 1. Filter by category using unified catalog matcher
    let filtered = allProducts.filter(p => matchesCategory(p, currentCategory));

    // 2. Filter by Price Bracket
    if (currentPriceBracket !== 'all') {
      if (currentPriceBracket === 'under-500') {
        filtered = filtered.filter(p => p.price < 500);
      } else if (currentPriceBracket === '500-999') {
        filtered = filtered.filter(p => p.price >= 500 && p.price <= 999);
      } else if (currentPriceBracket === '1000-1499') {
        filtered = filtered.filter(p => p.price >= 1000 && p.price <= 1499);
      } else if (currentPriceBracket === '1500-plus') {
        filtered = filtered.filter(p => p.price >= 1500);
      }
    }

    // 2b. Custom Min & Max Price Range
    if (minCustomPrice !== null && !isNaN(minCustomPrice) && minCustomPrice > 0) {
      filtered = filtered.filter(p => p.price >= minCustomPrice);
    }
    if (maxCustomPrice !== null && !isNaN(maxCustomPrice) && maxCustomPrice > 0) {
      filtered = filtered.filter(p => p.price <= maxCustomPrice);
    }

    // 3. In-Stock Only Filter
    if (inStockOnly) {
      filtered = filtered.filter(p => p.in_stock);
    }

    // 3b. Device / Phone Model Filter
    if (currentModel && currentModel !== 'all') {
      const qm = currentModel.toLowerCase();
      filtered = filtered.filter(p => {
        if (!p.models || !p.models.length) {
          // Fallback to title or category check if models array empty
          return p.title.toLowerCase().includes(qm) || (p.category && p.category.toLowerCase().includes(qm));
        }
        return p.models.some(m => m.toLowerCase().includes(qm)) || p.title.toLowerCase().includes(qm);
      });
    }

    // 3c. Special Offers / Badge Filter
    if (currentBadge === 'sale') {
      filtered = filtered.filter(p => (p.discount_percent && p.discount_percent >= 20) || (p.compare_at_price && p.compare_at_price > p.price));
    } else if (currentBadge === 'bestseller') {
      filtered = filtered.filter(p => p.is_bestseller);
    } else if (currentBadge === 'new') {
      filtered = filtered.filter(p => p.is_new);
    }

    // 4. Filter by search (tokenized multi-field matching)
    if (currentSearch.trim()) {
      const q = currentSearch.trim().toLowerCase();
      const terms = q.split(/\s+/).filter(Boolean);
      filtered = filtered.filter(p => {
        const text = (
          (p.title || '') + ' ' +
          (p.category_name || '') + ' ' +
          (p.category || '') + ' ' +
          ((p.tags || []).join(' ')) + ' ' +
          ((p.models || []).join(' ')) + ' ' +
          ((p.colors || []).map(c => c.name).join(' '))
        ).toLowerCase();
        return terms.every(t => text.includes(t));
      });
    }

    // 5. Sort
    if (currentSort === 'price-low') {
      filtered.sort((a, b) => a.price - b.price);
    } else if (currentSort === 'price-high') {
      filtered.sort((a, b) => b.price - a.price);
    } else if (currentSort === 'rating') {
      filtered.sort((a, b) => b.rating - a.rating);
    } else if (currentSort === 'newest') {
      filtered.sort((a, b) => (b.is_new ? 1 : 0) - (a.is_new ? 1 : 0));
    } else if (currentSort === 'title-az') {
      filtered.sort((a, b) => a.title.localeCompare(b.title));
    } else {
      // featured / bestsellers first
      filtered.sort((a, b) => (b.is_bestseller ? 1 : 0) - (a.is_bestseller ? 1 : 0));
    }

    // Update Category Headings & Editorial Descriptions from unified CATEGORY_META
    const activeCatObj = CATEGORIES.find(c => c.id === currentCategory) || CATEGORIES[0];
    const meta = CATEGORY_META[currentCategory] || {
      title: activeCatObj.title,
      label: activeCatObj.title.toUpperCase(),
      heading: activeCatObj.title,
      desc: 'Curated authentic Covertok accessories designed to elevate your everyday setup.',
      banner: CATEGORY_META['all'].banner
    };
    if (currentHeading) {
      currentHeading.textContent = meta.title;
    }

    const eyebrowTag = document.getElementById('catalogEyebrowTag');
    const mainHeading = document.getElementById('catalogMainHeading');
    const categoryDesc = document.getElementById('catalogCategoryDesc');
    const bannerImg = document.getElementById('catalogBannerImg');
    const bannerSourceMob = document.getElementById('catalogBannerSourceMob');

    if (eyebrowTag) {
      eyebrowTag.innerHTML = `
        <span class="eyebrow-accent-badge">COVERTOK ATELIER</span>
        <span class="eyebrow-sep">/</span>
        <span class="eyebrow-edition-label">${meta.label}</span>
      `;
    }

    if (mainHeading) {
      mainHeading.textContent = meta.heading;
    }

    if (categoryDesc) {
      categoryDesc.textContent = meta.desc;
    }

    if (bannerImg) {
      const activeBanner = meta.banner || CATEGORY_META['all'].banner;
      if (!bannerImg.src.endsWith(activeBanner.pc)) {
        bannerImg.style.opacity = '0';
        bannerImg.style.transform = 'scale(0.98)';
        setTimeout(() => {
          bannerImg.src = activeBanner.pc;
          bannerImg.alt = activeBanner.alt;
          if (bannerSourceMob) {
            bannerSourceMob.srcset = activeBanner.mob;
          }
          bannerImg.style.opacity = '1';
          bannerImg.style.transform = 'scale(1)';
        }, 120);
      }
    }

    if (countEl) {
      countEl.innerHTML = `<span class="catalog-count-num">${filtered.length}</span> Products`;
    }

    // Bind filters panel toggle button
    const filtersBtn = document.getElementById('catalogFiltersToggleBtn');
    const filtersPanel = document.getElementById('catalogFiltersPanel');
    if (filtersBtn && filtersPanel && !filtersBtn.__hasBoundToggle) {
      filtersBtn.__hasBoundToggle = true;
      filtersBtn.addEventListener('click', () => {
        const isOpen = filtersPanel.classList.toggle('show');
        filtersBtn.classList.toggle('active', isOpen);
      });
    }

    // Update Active Filter Chips
    renderActiveFilterChips(chipsContainer);

    currentFilteredProducts = filtered;
    // Batch & Pagination Calculation
    const totalPages = Math.ceil(filtered.length / CATALOG_PAGE_SIZE);
    if (catalogCurrentPage > totalPages) catalogCurrentPage = Math.max(1, totalPages);
    if (catalogCurrentPage < 1) catalogCurrentPage = 1;

    const startIdx = (catalogCurrentPage - 1) * CATALOG_PAGE_SIZE;
    const pagedProducts = filtered.slice(startIdx, startIdx + CATALOG_PAGE_SIZE);

    // Render Grid with Cinematic Rearrangement
    cinematicGridRender(grid, pagedProducts, createProductCard);

    // Render Batch Pagination Controls
    renderCatalogPagination(totalPages, filtered.length);

    // Setup Infinite Loading on scroll
    setupCatalogInfiniteScroll(totalPages);
  }

  // Cinematic FLIP & Staggered Rearrangement Engine
  function cinematicGridRender(gridEl, newProducts, createCardFn) {
    if (!gridEl) return;

    if (newProducts.length === 0) {
      gridEl.innerHTML = `
        <div style="grid-column: 1 / -1; text-align: center; padding: 60px 20px; background: rgba(255, 255, 255, 0.75); backdrop-filter: blur(20px); border-radius: 24px; border: 1px dashed #CBD5E1;">
          <div style="display:flex; justify-content:center; margin-bottom: 12px; color: #52525B;">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          </div>
          <h3 style="font-size: 1.25rem; font-weight: 800; color: #0A0A0A; margin-bottom: 6px;">No products match your filters</h3>
          <p style="color: #52525B; font-size: 0.9rem; font-weight: 500;">Try broadening your price range or resetting all active filters.</p>
          <button type="button" class="btn btn-pill-dark" id="clearFiltersBtn" style="margin-top: 16px; padding: 10px 24px; cursor: pointer; border-radius: 999px; background: #0A0A0A; color: #FFFFFF; font-weight: 800;">Clear All Filters</button>
        </div>
      `;
      document.getElementById('clearFiltersBtn')?.addEventListener('click', resetAllFilters);
      return;
    }

    const currentCards = Array.from(gridEl.children).filter(el => el.classList && el.classList.contains('catalog-card'));

    // First render: Staggered cinematic entrance
    if (currentCards.length === 0) {
      gridEl.innerHTML = '';
      const fragment = document.createDocumentFragment();
      newProducts.forEach((prod, idx) => {
        const card = createCardFn(prod, idx);
        card.style.opacity = '0';
        card.style.transform = 'translateY(24px) scale(0.93)';
        card.style.filter = 'blur(6px)';
        fragment.appendChild(card);
      });
      gridEl.appendChild(fragment);

      requestAnimationFrame(() => {
        const cards = gridEl.querySelectorAll('.catalog-card');
        cards.forEach((card, idx) => {
          const delay = Math.min(idx * 30, 240);
          card.style.transition = `transform 0.5s cubic-bezier(0.19, 1, 0.22, 1) ${delay}ms, opacity 0.4s ease ${delay}ms, filter 0.4s ease ${delay}ms`;
          card.style.opacity = '1';
          card.style.transform = 'translateY(0) scale(1)';
          card.style.filter = 'blur(0)';
        });
        setTimeout(() => {
          cards.forEach(card => {
            card.style.transform = '';
            card.style.transition = '';
            card.style.filter = '';
            card.style.opacity = '';
          });
        }, 650);
      });
      return;
    }

    // Clean instant transition without locking stale grid heights
    gridEl.style.transition = 'opacity 0.12s ease';
    gridEl.style.opacity = '0.2';

    setTimeout(() => {
      gridEl.style.minHeight = 'auto';
      gridEl.innerHTML = '';
      const fragment = document.createDocumentFragment();
      newProducts.forEach((prod, idx) => {
        const card = createCardFn(prod, idx);
        fragment.appendChild(card);
      });
      gridEl.appendChild(fragment);

      requestAnimationFrame(() => {
        gridEl.style.opacity = '1';
        gridEl.style.minHeight = '';
      });
    }, 80);
  }

  // Render Active Filter Chips
  function renderActiveFilterChips(container) {
    if (!container) return;

    const chips = [];

    if (currentCategory !== 'all') {
      const catMeta = CATEGORY_META[currentCategory];
      const catObj = CATEGORIES.find(c => c.id === currentCategory);
      chips.push({
        label: `Category: ${catMeta ? catMeta.title : (catObj ? catObj.title : currentCategory)}`,
        onRemove: () => {
          currentCategory = 'all';
          catalogCurrentPage = 1;
          document.querySelectorAll('.catalog-cat-card').forEach(el => {
            const isAll = el.getAttribute('data-cat') === 'all';
            el.classList.toggle('active', isAll);
            el.setAttribute('aria-selected', isAll ? 'true' : 'false');
          });
          const newUrl = new URL(window.location);
          newUrl.searchParams.delete('cat');
          newUrl.searchParams.delete('category');
          newUrl.searchParams.delete('page');
          window.history.pushState({}, '', newUrl);
          filterAndRenderProducts();
        }
      });
    }

    if (currentPriceBracket !== 'all') {
      const labels = {
        'under-500': 'Under ₹500',
        '500-999': '₹500 – ₹999',
        '1000-1499': '₹1,000 – ₹1,499',
        '1500-plus': '₹1,500+'
      };
      chips.push({
        label: `Price: ${labels[currentPriceBracket] || currentPriceBracket}`,
        onRemove: () => {
          currentPriceBracket = 'all';
          document.querySelectorAll('.catalog-price-btn').forEach(b => b.classList.remove('active'));
          document.querySelector('.catalog-price-btn[data-price="all"]')?.classList.add('active');
          filterAndRenderProducts();
        }
      });
    }

    if (minCustomPrice !== null || maxCustomPrice !== null) {
      chips.push({
        label: `Price: ₹${minCustomPrice || 0} – ₹${maxCustomPrice || '5000+'}`,
        onRemove: () => {
          minCustomPrice = null;
          maxCustomPrice = null;
          const minIn = document.getElementById('catalogMinPrice');
          const maxIn = document.getElementById('catalogMaxPrice');
          if (minIn) minIn.value = '';
          if (maxIn) maxIn.value = '';
          filterAndRenderProducts();
        }
      });
    }

    if (inStockOnly) {
      chips.push({
        label: `In Stock Only`,
        onRemove: () => {
          inStockOnly = false;
          const cb = document.getElementById('catalogInStockCheckbox');
          if (cb) cb.checked = false;
          filterAndRenderProducts();
        }
      });
    }

    if (currentSearch.trim()) {
      chips.push({
        label: `Search: "${currentSearch}"`,
        onRemove: () => {
          currentSearch = '';
          const searchInput = document.getElementById('catalogSearchInput');
          if (searchInput) searchInput.value = '';
          filterAndRenderProducts();
        }
      });
    }

    if (currentModel && currentModel !== 'all') {
      chips.push({
        label: `Model: ${currentModel}`,
        onRemove: () => {
          currentModel = 'all';
          document.querySelectorAll('#catalogModelPills .catalog-filter-pill').forEach(b => b.classList.remove('active'));
          document.querySelector('#catalogModelPills .catalog-filter-pill[data-model="all"]')?.classList.add('active');
          filterAndRenderProducts();
        }
      });
    }

    if (currentBadge && currentBadge !== 'all') {
      const badgeLabels = { 'sale': 'On Sale', 'bestseller': 'Bestsellers', 'new': 'New Drops' };
      chips.push({
        label: `Offer: ${badgeLabels[currentBadge] || currentBadge}`,
        onRemove: () => {
          currentBadge = 'all';
          document.querySelectorAll('#catalogBadgePills .catalog-badge-btn').forEach(b => b.classList.remove('active'));
          document.querySelector('#catalogBadgePills .catalog-badge-btn[data-badge="all"]')?.classList.add('active');
          filterAndRenderProducts();
        }
      });
    }

    if (chips.length === 0) {
      container.style.display = 'none';
      container.innerHTML = '';
      return;
    }

    container.style.display = 'flex';
    container.innerHTML = `
      <span style="font-size: 0.775rem; font-weight: 800; color: #27272A; text-transform: uppercase;">Active Filters:</span>
      ${chips.map((c, idx) => `
        <span class="catalog-chip" data-idx="${idx}">
          <span>${c.label}</span>
          <button type="button" class="catalog-chip-remove" data-idx="${idx}" aria-label="Remove filter">&times;</button>
        </span>
      `).join('')}
      <button type="button" class="catalog-reset-btn" id="catalogClearAllFiltersBtn">Clear All</button>
    `;

    container.querySelectorAll('.catalog-chip-remove').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = parseInt(btn.getAttribute('data-idx'), 10);
        if (chips[idx] && chips[idx].onRemove) {
          chips[idx].onRemove();
        }
      });
    });

    document.getElementById('catalogClearAllFiltersBtn')?.addEventListener('click', resetAllFilters);
  }

  // Reset all filters
  function resetAllFilters() {
    currentCategory = 'all';
    currentPriceBracket = 'all';
    minCustomPrice = null;
    maxCustomPrice = null;
    inStockOnly = false;
    currentSearch = '';
    currentModel = 'all';
    currentBadge = 'all';

    document.querySelectorAll('#catalogModelPills .catalog-filter-pill').forEach(b => b.classList.remove('active'));
    document.querySelector('#catalogModelPills .catalog-filter-pill[data-model="all"]')?.classList.add('active');

    document.querySelectorAll('#catalogBadgePills .catalog-badge-btn').forEach(b => b.classList.remove('active'));
    document.querySelector('#catalogBadgePills .catalog-badge-btn[data-badge="all"]')?.classList.add('active');

    document.querySelectorAll('.catalog-nav-pill, .catalog-cat-card').forEach(el => {
      el.classList.remove('active');
      el.setAttribute('aria-selected', 'false');
    });
    const allTab = document.querySelector('.catalog-nav-pill[data-cat="all"], .catalog-cat-card[data-cat="all"]');
    if (allTab) {
      allTab.classList.add('active');
      allTab.setAttribute('aria-selected', 'true');
    }

    document.querySelectorAll('.catalog-price-btn').forEach(b => b.classList.remove('active'));
    document.querySelector('.catalog-price-btn[data-price="all"]')?.classList.add('active');

    const searchInput = document.getElementById('catalogSearchInput');
    if (searchInput) searchInput.value = '';

    const minIn = document.getElementById('catalogMinPrice');
    const maxIn = document.getElementById('catalogMaxPrice');
    if (minIn) minIn.value = '';
    if (maxIn) maxIn.value = '';

    const inStockCb = document.getElementById('catalogInStockCheckbox');
    if (inStockCb) inStockCb.checked = false;

    // Reset URL
    const newUrl = new URL(window.location);
    newUrl.search = '';
    window.history.pushState({}, '', newUrl);

    filterAndRenderProducts();
  }

  // Create single editorial luxury product card (Clean, dominant image, no messy swatches)
  function createProductCard(product, cardIdx = 99) {
    const card = document.createElement('div');
    card.className = 'catalog-card';
    card.setAttribute('data-id', product.id);

    const hasColors = product.colors && product.colors.length > 0;
    
    // Globally match default color swatch to product's actual primary image
    const cleanPrimary = (product.primary_image || '').split('?')[0];
    let defaultColorIdx = 0;
    if (hasColors && cleanPrimary) {
      const matchIdx = product.colors.findIndex(c => {
        const cImg = (c.image || c.img || '').split('?')[0];
        return cImg === cleanPrimary;
      });
      if (matchIdx >= 0) defaultColorIdx = matchIdx;
    }
    const defaultColor = hasColors ? product.colors[defaultColorIdx] : null;
    const initialImg = (defaultColor && (defaultColor.image || defaultColor.img)) ? (defaultColor.image || defaultColor.img) : (product.primary_image || '');

    // Clean Discount Pill Only (No arbitrary text labeling)
    let badgeHtml = '';
    if (product.discount_percent >= 10) {
      badgeHtml = `<span class="luxury-card-tag">-${product.discount_percent}%</span>`;
    }

    // Format Prices cleanly
    const priceFormatted = `₹${Math.round(product.price).toLocaleString('en-IN')}`;
    const origPriceFormatted = product.original_price && product.original_price > product.price 
      ? `₹${Math.round(product.original_price).toLocaleString('en-IN')}`
      : '';

    // Cache buster to ensure clients and CDNs immediately receive freshly updated packshots
    const bustUrl = (u) => {
      if (!u) return '';
      const v = '20261205_v62';
      return u.includes('?') ? `${u}&v=${v}` : `${u}?v=${v}`;
    };

    // Color Swatches Palette: Show for all products with colors (>= 1) so single-color items also display their luxury swatch
    let paletteHtml = '';
    if (hasColors && product.colors.length >= 1) {
      // Ensure default/active color is always first among visible swatches
      let displayColors = [...product.colors];
      if (defaultColorIdx > 0 && defaultColorIdx < displayColors.length) {
        const [activeC] = displayColors.splice(defaultColorIdx, 1);
        displayColors.unshift(activeC);
        defaultColorIdx = 0;
      }
      const visible = displayColors.slice(0, 3);
      const remaining = displayColors.length - 3;
      const dots = visible.map((c, i) => {
        const cImg = c.image || c.img || '';
        return `
          <span class="color-dot ${i === 0 ? 'active' : ''}" 
                style="background-color: ${c.hex || c.value || '#18181B'};" 
                title="${c.name}"
                ${cImg ? `data-color-img="${bustUrl(cImg)}"` : ''}></span>
        `;
      }).join('');
      const morePill = remaining > 0 ? `<a href="product.html?handle=${product.handle}" class="color-more-pill" onclick="event.stopPropagation();" style="text-decoration:none;"><span class="more-pc">+${remaining} more</span><span class="more-mob">+${remaining}</span></a>` : '';
      paletteHtml = `
        <div class="product-color-palette" aria-label="Available Colors">
          ${dots}
          ${morePill}
        </div>
      `;
    }

    card.innerHTML = `
      <div class="card-media-stage" onclick="window.location.href='product.html?handle=${product.handle}'">
        ${badgeHtml ? `<div class="card-badges-row">${badgeHtml}</div>` : ''}
        <div class="card-img-wrap">
          <img src="${bustUrl(initialImg)}" alt="${product.title}" class="card-main-img" id="cardImg_${product.id}" loading="${cardIdx < 4 ? 'eager' : 'lazy'}" decoding="async" onerror="if(this.src.split('?')[0].endsWith('.webp')){this.src=this.src.replace(/\\.webp(\\?|$)/,'.png$1');}">
        </div>
      </div>

      <div class="card-body-wrap">
        <a href="product.html?handle=${product.handle}" class="card-product-title" title="${product.title}">
          ${product.title}
        </a>

        <div class="card-price-swatch-row">
          <div class="card-price-row">
            <span class="card-price-now">${priceFormatted}</span>
            ${origPriceFormatted ? `<span class="card-price-was">${origPriceFormatted}</span>` : ''}
          </div>
          ${paletteHtml}
        </div>

        <button type="button" class="card-add-btn" aria-label="Add ${product.title} to cart">
          <span>ADD TO CART</span>
        </button>
      </div>
    `;

    // Interactive color swatch clicks and hovers with smooth transition
    card.querySelectorAll('.color-dot').forEach(dot => {
      const applyColor = (e) => {
        if (e && e.type === 'click') e.stopPropagation();
        card.querySelectorAll('.color-dot').forEach(d => d.classList.remove('active'));
        dot.classList.add('active');
        const imgUrl = dot.getAttribute('data-color-img');
        const colorName = dot.getAttribute('title') || '';
        
        // Dynamically update card media stage and title links so opening product page carries selected color
        const targetUrl = colorName
          ? `product.html?handle=${encodeURIComponent(product.handle)}&color=${encodeURIComponent(colorName)}`
          : `product.html?handle=${encodeURIComponent(product.handle)}`;
        const mediaStage = card.querySelector('.card-media-stage');
        if (mediaStage) mediaStage.onclick = () => window.location.href = targetUrl;
        const titleLink = card.querySelector('.card-product-title');
        if (titleLink) titleLink.href = targetUrl;

        const mainImg = card.querySelector('.card-main-img');
        if (imgUrl && mainImg && mainImg.src !== imgUrl && !mainImg.src.endsWith(imgUrl)) {
          mainImg.style.opacity = '0.35';
          mainImg.style.transform = 'scale(0.98)';
          setTimeout(() => {
            mainImg.src = imgUrl;
            mainImg.style.opacity = '1';
            mainImg.style.transform = 'scale(1)';
          }, 60);
        }
      };

      dot.addEventListener('click', applyColor);
      dot.addEventListener('mouseenter', applyColor);
    });

    // Wishlist Toggle
    const wishBtn = card.querySelector('.card-wishlist-btn');
    if (wishBtn) {
      wishBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        wishBtn.classList.toggle('liked');
        const isLiked = wishBtn.classList.contains('liked');
        wishBtn.querySelector('svg').setAttribute('fill', isLiked ? '#EF4444' : 'none');
        wishBtn.querySelector('svg').setAttribute('stroke', isLiked ? '#EF4444' : 'currentColor');
        if (window.showToast) {
          window.showToast(isLiked ? 'Added to Wishlist' : 'Removed from Wishlist', 'heart');
        }
      });
    }


    // Add To Cart button (respects currently active color swatch)
    card.querySelector('.card-add-btn')?.addEventListener('click', (e) => {
      e.stopPropagation();
      const activeDot = card.querySelector('.color-dot.active');
      const chosenColor = activeDot ? activeDot.getAttribute('title') : (product.colors && product.colors[0] ? product.colors[0].name : '');
      const chosenImg = (activeDot && activeDot.getAttribute('data-color-img')) || product.primary_image || (product.colors && product.colors[0] ? product.colors[0].image : '');
      const chosenModel = product.models && product.models[0] ? product.models[0] : '';

      window.CovertokStore.addToCart({
        id: product.id,
        title: product.title,
        price: product.price,
        img: chosenImg,
        color: chosenColor,
        model: chosenModel,
        qty: 1
      });
    });

    // Quick View Trigger (optional)
    card.querySelector('.qv-trigger')?.addEventListener('click', () => {
      openQuickViewModal(product);
    });

    return card;
  }

  // Quick View Modal Controller
  function setupQuickViewModal() {
    let overlay = document.getElementById('quickViewOverlay');
    if (!overlay) {
      overlay = document.createElement('div');
      overlay.id = 'quickViewOverlay';
      overlay.className = 'quickview-overlay';
      overlay.innerHTML = `
        <div class="quickview-modal" id="quickViewModalBox">
          <button type="button" class="quickview-close" id="closeQuickViewBtn">&times;</button>
          <div class="qv-media-stage">
            <img src="" alt="" class="qv-main-img" id="qvMainImg">
            <div class="qv-thumbs-strip" id="qvThumbsStrip"></div>
          </div>
          <div class="qv-info-col">
            <span class="qv-brand-tag" id="qvBrandTag">COVERTOK OFFICIAL</span>
            <h2 class="qv-title" id="qvTitle">Product Title</h2>
            <div class="qv-price-box">
              <span class="qv-price-now" id="qvPriceNow">Rs. 649.00</span>
              <span class="qv-price-was" id="qvPriceWas">Rs. 999.00</span>
              <span class="qv-discount-pill" id="qvDiscountPill">35% OFF</span>
            </div>

            <!-- Model Selection -->
            <div class="qv-option-group" id="qvModelGroup">
              <div class="qv-option-header">
                <span id="qvModelLabel">Select Device / Model</span>
              </div>
              <select class="catalog-select" id="qvModelSelect" style="width: 100%; border-radius: 12px; padding: 10px 14px;"></select>
            </div>

            <!-- Color Swatches -->
            <div class="qv-option-group" id="qvColorGroup">
              <div class="qv-option-header">
                <span>Color Option</span>
                <span style="font-weight: 800; color: #1193FA;" id="qvSelectedColorName">Cosmic Orange</span>
              </div>
              <div class="qv-swatches-grid" id="qvSwatchesGrid"></div>
            </div>

            <!-- Description -->
            <div class="qv-desc-text" id="qvDescText"></div>

            <div class="qv-actions-row">
              <button type="button" class="btn btn-pill-dark" id="qvAddToCartBtn" style="flex: 1; padding: 14px 20px; font-weight: 800;">
                ADD TO CART
              </button>
              <a href="#" class="btn btn-pill-outline" id="qvFullDetailsLink" style="padding: 14px 20px; font-weight: 700; text-align: center; display: inline-flex; align-items: center; justify-content: center; gap: 8px;">
                <span>FULL DETAILS</span>
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                  <line x1="5" y1="12" x2="19" y2="12"></line>
                  <polyline points="12 5 19 12 12 19"></polyline>
                </svg>
              </a>
            </div>
          </div>
        </div>
      `;
      document.body.appendChild(overlay);

      document.getElementById('closeQuickViewBtn')?.addEventListener('click', closeQuickViewModal);
      overlay.addEventListener('click', (e) => {
        if (e.target === overlay) closeQuickViewModal();
      });
    }
  }

  function openQuickViewModal(product) {
    setupQuickViewModal();
    const overlay = document.getElementById('quickViewOverlay');
    const mainImg = document.getElementById('qvMainImg');
    const thumbsStrip = document.getElementById('qvThumbsStrip');
    const titleEl = document.getElementById('qvTitle');
    const brandTag = document.getElementById('qvBrandTag');
    const priceNow = document.getElementById('qvPriceNow');
    const priceWas = document.getElementById('qvPriceWas');
    const discountPill = document.getElementById('qvDiscountPill');
    const modelGroup = document.getElementById('qvModelGroup');
    const modelLabel = document.getElementById('qvModelLabel');
    const modelSelect = document.getElementById('qvModelSelect');
    const colorGroup = document.getElementById('qvColorGroup');
    const colorNameEl = document.getElementById('qvSelectedColorName');
    const swatchesGrid = document.getElementById('qvSwatchesGrid');
    const descText = document.getElementById('qvDescText');
    const addBtn = document.getElementById('qvAddToCartBtn');
    const fullLink = document.getElementById('qvFullDetailsLink');

    if (!overlay) return;

    // Populate data
    titleEl.textContent = product.title;
    brandTag.textContent = `${product.category_name.toUpperCase()} · COVERTOK`;
    priceNow.textContent = product.price_formatted;
    fullLink.href = `product.html?handle=${product.handle}`;

    if (product.original_price > product.price) {
      priceWas.textContent = product.original_price_formatted;
      priceWas.style.display = 'inline';
      discountPill.textContent = `${product.discount_percent}% OFF`;
      discountPill.style.display = 'inline';
    } else {
      priceWas.style.display = 'none';
      discountPill.style.display = 'none';
    }

    descText.textContent = product.description;

    let selectedImg = product.primary_image;
    let selectedColor = product.colors && product.colors[0] ? product.colors[0].name : '';

    // Models
    if (product.models && product.models.length > 0) {
      modelGroup.style.display = 'block';
      modelLabel.textContent = product.model_label || 'Select Model';
      modelSelect.innerHTML = product.models.map(m => `<option value="${m}">${m}</option>`).join('');
    } else {
      modelGroup.style.display = 'none';
    }

    // Color Swatches
    if (product.colors && product.colors.length >= 1) {
      colorGroup.style.display = 'block';
      let defIdx = 0;
      if (product.primary_image) {
        const m = product.colors.findIndex(c => c.image === product.primary_image);
        if (m >= 0) defIdx = m;
      }
      colorNameEl.textContent = product.colors[defIdx].name;
      selectedColor = product.colors[defIdx].name;
      selectedImg = product.colors[defIdx].image || product.primary_image;

      swatchesGrid.innerHTML = product.colors.map((c, i) => `
        <button type="button" 
          class="qv-color-swatch ${i === defIdx ? 'active' : ''}" 
          data-color="${c.name}" 
          data-img="${c.image}" 
          style="background: ${c.hex || c.value || '#18181B'};" 
          title="${c.name}">
        </button>
      `).join('');

      swatchesGrid.querySelectorAll('.qv-color-swatch').forEach(swatch => {
        swatch.addEventListener('click', () => {
          swatchesGrid.querySelectorAll('.qv-color-swatch').forEach(s => s.classList.remove('active'));
          swatch.classList.add('active');

          selectedColor = swatch.getAttribute('data-color');
          selectedImg = swatch.getAttribute('data-img');
          colorNameEl.textContent = selectedColor;

          // Swap image smoothly:
          // "we will keep the color change option but it will change whole the product image window, while keeping the descriptoin , even the product name will be stay same."
          mainImg.style.opacity = '0.3';
          mainImg.style.transform = 'scale(0.95)';
          setTimeout(() => {
            mainImg.src = selectedImg;
            mainImg.style.opacity = '1';
            mainImg.style.transform = 'scale(1)';
          }, 150);
        });
      });
    } else {
      colorGroup.style.display = 'none';
    }

    // Set initial image
    mainImg.src = selectedImg;

    // Thumbnails: Selected packshot followed by 5-part visual showcase or product gallery
    thumbsStrip.innerHTML = '';
    const allImgs = [];
    if (selectedImg) allImgs.push(selectedImg);
    if (Array.isArray(product.showcase) && product.showcase.length > 0) {
      product.showcase.forEach(src => {
        if (!allImgs.includes(src)) allImgs.push(src);
      });
    } else if (Array.isArray(product.images)) {
      product.images.forEach(src => {
        if (!allImgs.includes(src)) allImgs.push(src);
      });
    }
    if (allImgs.length > 1) {
      thumbsStrip.style.display = 'flex';
      allImgs.forEach((src, idx) => {
        const thumb = document.createElement('img');
        thumb.src = src;
        thumb.className = `qv-thumb ${idx === 0 ? 'active' : ''}`;
        thumb.addEventListener('click', () => {
          thumbsStrip.querySelectorAll('.qv-thumb').forEach(t => t.classList.remove('active'));
          thumb.classList.add('active');
          selectedImg = src;
          mainImg.src = src;
        });
        thumbsStrip.appendChild(thumb);
      });
    } else {
      thumbsStrip.style.display = 'none';
    }

    // Add to cart in modal
    addBtn.onclick = () => {
      const chosenModel = modelSelect?.value || (product.models && product.models[0]) || '';
      window.CovertokStore.addToCart({
        id: product.id,
        title: product.title,
        price: product.price,
        img: selectedImg,
        color: selectedColor,
        model: chosenModel,
        qty: 1
      });
      closeQuickViewModal();
    };

    overlay.classList.add('show', 'active');
    document.body.style.overflow = 'hidden';
  }

  function closeQuickViewModal() {
    const overlay = document.getElementById('quickViewOverlay');
    if (overlay) {
      overlay.classList.remove('show', 'active');
      document.body.style.overflow = '';
    }
  }

  // Setup Toolbar event listeners
  function setupEventListeners() {
    setupQuickViewModal();

    const searchInput = document.getElementById('catalogSearchInput');
    const sortSelect = document.getElementById('catalogSortSelect');
    const pricePills = document.querySelectorAll('.catalog-price-btn');
    const minInput = document.getElementById('catalogMinPrice');
    const maxInput = document.getElementById('catalogMaxPrice');
    const applyPriceBtn = document.getElementById('catalogApplyPriceBtn');
    const inStockCheckbox = document.getElementById('catalogInStockCheckbox');

    // 1. Search input
    if (searchInput) {
      if (currentSearch) searchInput.value = currentSearch;
      searchInput.addEventListener('input', (e) => {
        currentSearch = e.target.value;
        filterAndRenderProducts();
      });
    }

    // 2. Luxury Custom Sort Dropdown Controller
    const catalogSortDropdown = document.getElementById('catalogSortDropdown');
    const catalogSortTrigger = document.getElementById('catalogSortTrigger');
    const catalogSortSelectedLabel = document.getElementById('catalogSortSelectedLabel');
    const catalogSortOptions = document.querySelectorAll('#catalogSortDropdownMenu .luxury-sort-option');

    const sortLabelsMap = {
      'featured': 'Featured / Best Sellers',
      'price-low': 'Price: Low to High',
      'price-high': 'Price: High to Low',
      'rating': 'Customer Rating',
      'newest': 'New Arrivals',
      'title-az': 'Name: A to Z'
    };

    function syncCustomSortUI(val) {
      if (catalogSortSelectedLabel) {
        catalogSortSelectedLabel.textContent = sortLabelsMap[val] || 'Featured';
      }
      catalogSortOptions.forEach(opt => {
        if (opt.getAttribute('data-value') === val) {
          opt.classList.add('active');
        } else {
          opt.classList.remove('active');
        }
      });
      if (sortSelect && sortSelect.value !== val) {
        sortSelect.value = val;
      }
    }

    if (sortSelect) {
      if (currentSort) {
        sortSelect.value = currentSort;
        syncCustomSortUI(currentSort);
      }
      sortSelect.addEventListener('change', (e) => {
        currentSort = e.target.value;
        syncCustomSortUI(currentSort);
        filterAndRenderProducts();
      });
    }

    if (catalogSortTrigger && catalogSortDropdown) {
      catalogSortTrigger.addEventListener('click', (e) => {
        e.stopPropagation();
        const isOpen = catalogSortDropdown.classList.contains('open');
        catalogSortDropdown.classList.toggle('open', !isOpen);
        catalogSortTrigger.setAttribute('aria-expanded', !isOpen ? 'true' : 'false');
      });

      catalogSortOptions.forEach(opt => {
        opt.addEventListener('click', (e) => {
          e.stopPropagation();
          const val = opt.getAttribute('data-value');
          if (val) {
            currentSort = val;
            syncCustomSortUI(val);
            catalogSortDropdown.classList.remove('open');
            catalogSortTrigger.setAttribute('aria-expanded', 'false');
            filterAndRenderProducts();
          }
        });
      });

      document.addEventListener('click', (e) => {
        if (!catalogSortDropdown.contains(e.target)) {
          catalogSortDropdown.classList.remove('open');
          catalogSortTrigger.setAttribute('aria-expanded', 'false');
        }
      });

      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && catalogSortDropdown.classList.contains('open')) {
          catalogSortDropdown.classList.remove('open');
          catalogSortTrigger.setAttribute('aria-expanded', 'false');
          catalogSortTrigger.focus();
        }
      });
    }

    // 3. Price Pills
    pricePills.forEach(btn => {
      btn.addEventListener('click', () => {
        pricePills.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentPriceBracket = btn.getAttribute('data-price') || 'all';
        minCustomPrice = null;
        maxCustomPrice = null;
        if (minInput) minInput.value = '';
        if (maxInput) maxInput.value = '';
        filterAndRenderProducts();
      });
    });

    // 3b. Device / Model Filter Pills
    const modelPills = document.querySelectorAll('#catalogModelPills .catalog-filter-pill');
    modelPills.forEach(btn => {
      btn.addEventListener('click', () => {
        modelPills.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentModel = btn.getAttribute('data-model') || 'all';
        filterAndRenderProducts();
      });
    });

    // 3c. Special Offer & Deals Badges
    const badgePills = document.querySelectorAll('#catalogBadgePills .catalog-badge-btn');
    badgePills.forEach(btn => {
      btn.addEventListener('click', () => {
        badgePills.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentBadge = btn.getAttribute('data-badge') || 'all';
        filterAndRenderProducts();
      });
    });

    // 3d. Apply Filters Panel Action Button (Closes panel and scrolls to grid)
    document.getElementById('catalogApplyFiltersPanelBtn')?.addEventListener('click', () => {
      const panel = document.getElementById('catalogFiltersPanel');
      if (panel) {
        panel.classList.remove('show');
        panel.style.display = 'none';
      }
      document.getElementById('catalogGrid')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });

    // 3e. Reset Filters Panel Action Button
    document.getElementById('catalogResetFiltersPanelBtn')?.addEventListener('click', () => {
      resetAllFilters();
    });

    // 4. Custom Min/Max Price Inputs
    function applyCustomRange() {
      const minVal = minInput ? parseFloat(minInput.value) : null;
      const maxVal = maxInput ? parseFloat(maxInput.value) : null;
      minCustomPrice = (!isNaN(minVal) && minVal >= 0) ? minVal : null;
      maxCustomPrice = (!isNaN(maxVal) && maxVal >= 0) ? maxVal : null;
      if (minCustomPrice !== null || maxCustomPrice !== null) {
        currentPriceBracket = 'all';
        pricePills.forEach(b => b.classList.remove('active'));
      }
      filterAndRenderProducts();
    }

    if (applyPriceBtn) {
      applyPriceBtn.addEventListener('click', applyCustomRange);
    }
    if (minInput) {
      minInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') applyCustomRange();
      });
    }
    if (maxInput) {
      maxInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') applyCustomRange();
      });
    }

    // 5. In-Stock Only
    if (inStockCheckbox) {
      inStockCheckbox.checked = inStockOnly;
      inStockCheckbox.addEventListener('change', (e) => {
        inStockOnly = e.target.checked;
        filterAndRenderProducts();
      });
    }
  }

  // Render Clean Luxury Batch Pagination Controls
  function renderCatalogPagination(totalPages, totalItems) {
    const container = document.getElementById('catalogPagination');
    if (!container) return;

    if (totalPages <= 1) {
      container.innerHTML = '';
      return;
    }

    let html = '';
    const current = catalogCurrentPage;
    const hasPrev = current > 1;
    const hasNext = current < totalPages;

    // Previous Button
    html += `
      <button type="button" class="catalog-page-prev" ${hasPrev ? '' : 'disabled'} aria-label="Previous page">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" stroke="none">
          <polygon points="19 21 5 12 19 3 19 21"/>
        </svg>
      </button>
    `;

    // Dynamic Page Number Window (Always aligns neatly in a single row)
    const pages = [];
    if (totalPages <= 10) {
      for (let i = 1; i <= totalPages; i++) pages.push(i);
    } else {
      if (current <= 4) {
        for (let i = 1; i <= 5; i++) pages.push(i);
        pages.push('...');
        pages.push(totalPages);
      } else if (current >= totalPages - 3) {
        pages.push(1);
        pages.push('...');
        for (let i = totalPages - 4; i <= totalPages; i++) pages.push(i);
      } else {
        pages.push(1);
        pages.push('...');
        pages.push(current - 1);
        pages.push(current);
        pages.push(current + 1);
        pages.push('...');
        pages.push(totalPages);
      }
    }

    pages.forEach(p => {
      if (p === '...') {
        html += '<span class="catalog-page-dots">...</span>';
      } else {
        const activeClass = p === current ? 'active' : '';
        html += `<button type="button" class="catalog-page-btn ${activeClass}" data-page="${p}" aria-label="Page ${p}" ${p === current ? 'aria-current="page"' : ''}>${p}</button>`;
      }
    });

    // Next Button
    html += `
      <button type="button" class="catalog-page-next" ${hasNext ? '' : 'disabled'} aria-label="Next page">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" stroke="none">
          <polygon points="5 3 19 12 5 21 5 3"/>
        </svg>
      </button>
    `;

    container.innerHTML = html;

    // Single Clean Event Listeners (No duplicate handlers)
    const prevBtn = container.querySelector('.catalog-page-prev');
    if (prevBtn && hasPrev) {
      prevBtn.addEventListener('click', (e) => {
        e.preventDefault();
        jumpToCatalogPage(catalogCurrentPage - 1, totalPages);
      });
    }

    container.querySelectorAll('.catalog-page-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        const targetPage = parseInt(btn.getAttribute('data-page'), 10);
        if (targetPage && targetPage !== catalogCurrentPage) {
          jumpToCatalogPage(targetPage, totalPages);
        }
      });
    });

    const nextBtn = container.querySelector('.catalog-page-next');
    if (nextBtn && hasNext) {
      nextBtn.addEventListener('click', (e) => {
        e.preventDefault();
        jumpToCatalogPage(catalogCurrentPage + 1, totalPages);
      });
    }
  }

  function jumpToCatalogPage(targetPage, totalPages) {
    if (targetPage < 1 || targetPage > totalPages || targetPage === catalogCurrentPage) return;
    catalogCurrentPage = targetPage;

    // Update URL query in address bar without full page reload
    const url = new URL(window.location);
    if (catalogCurrentPage > 1) {
      url.searchParams.set('page', catalogCurrentPage);
    } else {
      url.searchParams.delete('page');
    }
    window.history.pushState({}, '', url);

    const grid = document.getElementById('catalogGrid');
    if (grid) {
      const startIdx = (catalogCurrentPage - 1) * CATALOG_PAGE_SIZE;
      const pagedProducts = currentFilteredProducts.slice(startIdx, startIdx + CATALOG_PAGE_SIZE);
      cinematicGridRender(grid, pagedProducts, createProductCard);

      // Intelligent non-jolting scroll: only smooth-scroll if grid top is scrolled far above viewport
      const anchor = document.getElementById('catalogSection') || grid;
      if (anchor) {
        const rect = anchor.getBoundingClientRect();
        if (rect.top < -60 || rect.top > window.innerHeight) {
          const targetScroll = window.scrollY + rect.top - 80;
          window.scrollTo({ top: Math.max(0, targetScroll), behavior: 'smooth' });
        }
      }
    }
    renderCatalogPagination(totalPages, currentFilteredProducts.length);
  }

  function setupCatalogInfiniteScroll(totalPages) {
    // Numbered pagination replaces infinite scroll to prevent layout fluctuation
    if (catalogInfiniteObserver) {
      catalogInfiniteObserver.disconnect();
      catalogInfiniteObserver = null;
    }
    const loader = document.getElementById('catalogInfiniteLoader');
    if (loader) loader.style.display = 'none';
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initCatalog);
  } else {
    initCatalog();
  }
})();
