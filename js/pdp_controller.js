/**
 * Covertok Product Details Page (PDP) Dynamic Controller
 * Dynamically loads any product from CovertokProducts, renders real images,
 * and handles the strict multi-color image-window swap while keeping title and description constant.
 * Tailors option visibility (models, finishes, specs) dynamically by product category.
 */
(function() {
  let currentProduct = null;
  let selectedColor = null;
  let selectedModel = null;
  let selectedFinishPrice = 0;
  let selectedAddons = [];
  let currentQty = 1;
  let selectedCapacity = '';
  let selectedCapacityPrice = 0;
  let selectedCapacityOrig = 0;
  let selectedBundleItems = [];

  function initPDP() {
    window.CovertokProducts = window.CovertokProducts || window.PRODUCTS;
    window.PRODUCTS = window.PRODUCTS || window.CovertokProducts;
    if (!window.CovertokProducts || !window.CovertokProducts.length) {
      console.warn('CovertokProducts not ready');
      return;
    }

    // 1. Identify product to display
    if (window.__PDP_INITIAL_PRODUCT__) {
      currentProduct = window.__PDP_INITIAL_PRODUCT__;
    } else {
      currentProduct = resolvePDPProduct();
    }

    // Preserve requested color, handle, or alias ID before rewriting URL
    const initialUrlParams = new URLSearchParams(window.location.search);
    const initialReqColor = (initialUrlParams.get('color') || '').trim();
    const initialReqHandle = (initialUrlParams.get('handle') || '').trim();
    const initialReqId = (initialUrlParams.get('id') || initialUrlParams.get('prodId') || '').trim();
    window.__PDP_INITIAL_REQ__ = { handle: initialReqHandle, id: initialReqId, color: initialReqColor };

    // Determine target color from alias map if applicable
    const aliasColorMap = {
      'magnetic-loop-smartwatch-bands-dual-color-edition-copy': 'Cloud Grey+Blue',
      'magnetic-loop-smartwatch-bands-dual-color-edition-copy-1': 'Black+Grey',
      'magnetic-loop-smartwatch-bands-dual-color-edition-copy-2': 'Starlight+Pink',
      'magnetic-loop-smartwatch-bands-dual-color-edition-copy-copy': 'Orange+Midnight Black',
      '9871354528042': 'Cloud Grey+Blue',
      '9871358624042': 'Black+Grey',
      '9871367274794': 'Starlight+Pink',
      '9871361442090': 'Orange+Midnight Black',
      'premium-magnetic-leather-loop-straps-for-apple-watch-copy': 'Black',
      'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy': 'Light Blue',
      'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy-1': 'Orange+Grey',
      'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy-2': 'Grey+Black',
      'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy-3': 'Yellow',
      '9873108828458': 'Yellow',
      '9873108435242': 'Grey+Black',
      '9873108238634': 'Orange+Grey',
      '9873108074794': 'Light Blue',
      '9873108042026': 'Black',
      'silver-3d-love-heart-phone-case-copy': 'Espresso Brown',
      '9869730382122': 'Espresso Brown'
    };
    const targetAliasColor = aliasColorMap[initialReqHandle] || aliasColorMap[initialReqId] || initialReqColor;

    // Ensure address bar reflects clean product URL (product.html?handle=<handle> or /products/<handle>)
    if (currentProduct && currentProduct.handle && window.history && window.history.replaceState) {
      try {
        const isPathStyle = window.location.pathname.startsWith('/products/');
        let cleanUrl = isPathStyle 
          ? `/products/${currentProduct.handle}`
          : `product.html?handle=${currentProduct.handle}`;
        if (targetAliasColor) {
          cleanUrl += `&color=${encodeURIComponent(targetAliasColor)}`;
        }
        window.history.replaceState({ id: currentProduct.id, handle: currentProduct.handle }, '', cleanUrl);
      } catch(e) {}
    }

    setupImageFallbacks();

    renderTopProductSwitcher();
    loadProductData(currentProduct);
    setupAddonsAndFinishes();
    setupCartActions();
    setupStickyBar();
    renderRelatedProducts();
    setupComboSync(currentProduct);
  }

  // Universal Global Image Error Fallback Handler
  function setupImageFallbacks() {
    window.addEventListener('error', function(e) {
      if (e.target && e.target.tagName === 'IMG') {
        const img = e.target;
        const currentSrc = img.getAttribute('src') || '';
        if (img.dataset.failedOnce) return;
        img.dataset.failedOnce = 'true';

        if (currentSrc.endsWith('.webp')) {
          img.src = currentSrc.replace(/\.webp$/, '.png');
        } else if (!currentSrc.startsWith('/') && !currentSrc.startsWith('http')) {
          img.src = '/' + currentSrc;
        }
      }
    }, true);
  }

  // Universal Product Resolver supporting paths, handles, slugs, and numeric IDs
  function resolvePDPProduct() {
    if (!window.CovertokProducts || !window.CovertokProducts.length) return null;
    const params = new URLSearchParams(window.location.search);
    const handleParam = params.get('handle');
    const idParam = params.get('id') || params.get('prodId');
    const qParam = params.get('q') || params.get('p') || params.get('product');

    const pathParts = window.location.pathname.split('/').filter(Boolean);
    let pathCandidate = null;
    if (pathParts.length > 0) {
      const last = pathParts[pathParts.length - 1].replace(/\.html$/i, '');
      if (last !== 'product' && last !== 'products' && last !== 'collections' && last !== 'index') {
        pathCandidate = last;
      }
    }

    const candidates = [handleParam, idParam, pathCandidate, qParam].filter(Boolean);
    for (const c of candidates) {
      const str = String(c).trim();
      if (!str) continue;

      let found = window.CovertokProducts.find(p => String(p.id) === str || (p.alias_ids && p.alias_ids.includes(str)));
      if (found) return found;

      found = window.CovertokProducts.find(p => p.handle === str || (p.alias_handles && p.alias_handles.includes(str)));
      if (found) return found;

      const norm = str.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
      found = window.CovertokProducts.find(p => p.handle === norm || (p.alias_handles && p.alias_handles.includes(norm)));
      if (found) return found;

      found = window.CovertokProducts.find(p => p.handle.includes(norm) || norm.includes(p.handle) || (p.alias_handles && p.alias_handles.some(ah => ah.includes(norm) || norm.includes(ah))));
      if (found) return found;

      found = window.CovertokProducts.find(p => p.title.toLowerCase().includes(norm.replace(/-/g, ' ')));
      if (found) return found;
    }

    return window.CovertokProducts[0] || null;
  }

  // Top Lineup Quick Switcher Bar
  function renderTopProductSwitcher() {
    const switcher = document.getElementById('pdpProductSwitcher');
    if (!switcher) return;

    // Pick 8 featured diverse products across categories
    const featuredProds = [];
    const usedCats = new Set();
    window.CovertokProducts.forEach(p => {
      if (!usedCats.has(p.category) && featuredProds.length < 8) {
        usedCats.add(p.category);
        featuredProds.push(p);
      }
    });
    // Add additional bestsellers if under 8
    window.CovertokProducts.forEach(p => {
      if (featuredProds.length < 8 && !featuredProds.some(fp => fp.id === p.id)) {
        featuredProds.push(p);
      }
    });

    switcher.innerHTML = featuredProds.map(p => `
      <button type="button" 
        class="pdp-switch-pill ${p.id === currentProduct.id ? 'active' : ''}" 
        data-id="${p.id}">
        <span>${p.title}</span>
      </button>
    `).join('');

    switcher.querySelectorAll('.pdp-switch-pill').forEach(btn => {
      btn.addEventListener('click', () => {
        const targetId = btn.getAttribute('data-id');
        const targetProd = window.CovertokProducts.find(p => String(p.id) === String(targetId));
        if (targetProd) {
          switcher.querySelectorAll('.pdp-switch-pill').forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          
          // Update URL
          const isPathStyle = window.location.pathname.startsWith('/products/');
          const cleanUrl = isPathStyle 
            ? `/products/${targetProd.handle}`
            : `product.html?handle=${targetProd.handle}`;
          window.history.pushState({ id: targetProd.id, handle: targetProd.handle }, '', cleanUrl);
          document.title = `${targetProd.title} | Covertok`;

          loadProductData(targetProd);
          setupComboSync(targetProd);
          renderRelatedProducts();
        }
      });
    });
  }

  // Load and populate product data
  function loadProductData(product) {
    currentProduct = product;
    selectedAddons = [];
    currentQty = 1;

    // 1. Breadcrumbs & Titles (Remain constant on color change)
    const breadcrumbTitle = document.getElementById('breadcrumbTitle');
    const pdpTitle = document.getElementById('pdpProductTitle');
    const pdpSubtitle = document.getElementById('pdpProductSubtitle');
    const brandTag = document.getElementById('pdpBrandTag');
    const stickyTitle = document.getElementById('stickyTitle');
    const heroDesc = document.getElementById('pdpHeroDesc');

    if (breadcrumbTitle) breadcrumbTitle.textContent = product.title;
    if (String(product.id) === '9888955924778') {
      if (pdpTitle) pdpTitle.textContent = 'Magnetic Wireless Power Bank';
      if (pdpSubtitle) {
        pdpSubtitle.textContent = 'Ultra Sleek 5000mAh/10000 mAh';
        pdpSubtitle.style.display = 'block';
      }
      if (brandTag) brandTag.textContent = 'TECH ESSENTIALS • COVERTOK ORIGINAL';
      if (heroDesc) {
        heroDesc.textContent = 'Stay charged in style with Covertok. This ultra-slim 5000mAh/10000 mAh power bank is designed for modern lifestyles – lightweight, sleek, and powerful. With its digital LED display, you always know your battery level.';
      }
    } else {
      if (pdpTitle) pdpTitle.textContent = product.title;
      if (pdpSubtitle) {
        if (product.subtitle) {
          pdpSubtitle.textContent = product.subtitle;
          pdpSubtitle.style.display = 'block';
        } else {
          pdpSubtitle.textContent = '';
          pdpSubtitle.style.display = 'none';
        }
      }
      if (brandTag) {
        const cat = (product.category_name || '').toUpperCase();
        const displayTag = (cat === 'OTHER ACCESSORIES' || cat === 'OTHER-ACCESSORIES') 
          ? 'TECH ESSENTIALS' 
          : (cat || 'COVERTOK');
        brandTag.textContent = `${displayTag} • COVERTOK ORIGINAL`;
      }
    }
    if (stickyTitle) stickyTitle.textContent = product.title;

    // Toggle Capacity Group (Power Bank only)
    const capGroup = document.getElementById('capacityGroup');
    if (String(product.id) === '9888955924778') {
      const activeCapPill = document.querySelector('.pdp-capacity-pill.active') || document.querySelector('.pdp-capacity-pill');
      selectedCapacity = activeCapPill ? (activeCapPill.getAttribute('data-capacity') || '5000 mAh') : '5000 mAh';
      selectedCapacityPrice = activeCapPill ? (Number(activeCapPill.getAttribute('data-price')) || 2099) : 2099;
      selectedCapacityOrig = activeCapPill ? (Number(activeCapPill.getAttribute('data-orig')) || 3249) : 3249;
      if (capGroup) capGroup.style.display = 'flex';
    } else {
      selectedCapacity = '';
      selectedCapacityPrice = 0;
      selectedCapacityOrig = 0;
      if (capGroup) capGroup.style.display = 'none';
    }

    // 2. Rating & Review Count
    const ratingCountEl = document.querySelector('.pdp-review-count');
    if (ratingCountEl) {
      const starsEl = document.querySelector('.pdp-rating-row .pdp-stars');
    if (starsEl) {
      const starSvg = '<svg width="14" height="14" viewBox="0 0 24 24" fill="#F59E0B" stroke="#F59E0B" stroke-width="1"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>';
      starsEl.innerHTML = starSvg.repeat(5);
    }
    const scoreBigEl = document.getElementById('reviewBigScore');
    if (scoreBigEl) {
      scoreBigEl.textContent = (product.rating || 4.9).toFixed(1);
    }
    ratingCountEl.textContent = `(${product.reviews_count.toLocaleString()} Verified Reviews)`;
    }

    // 2A. Dynamic Trust Badge: 10ft Drop Protection for mobile covers, Precision Fit for other accessories
    const warrantyTitle = document.getElementById('pdpWarrantyTitle');
    const warrantyDesc = document.getElementById('pdpWarrantyDesc');
    const warrantyIcon = document.getElementById('pdpWarrantyIcon');
    if (warrantyTitle) {
      const cat = (product.category || '').toLowerCase();
      const catName = (product.category_name || '').toLowerCase();
      const title = (product.title || '').toLowerCase();
      const isMobileCover = (
        cat === 'iphone-cases' || cat === 'womens-cover' || cat === 'mens-cover' ||
        catName === 'iphone covers' || catName === 'women' || catName === 'men' ||
        ((title.includes('phone case') || title.includes('case with')) &&
         !title.includes('airpod') && !title.includes('charger') && !title.includes('watch') &&
         !title.includes('strap') && !title.includes('mount') && !title.includes('stand') && !title.includes('glass'))
      );

      if (isMobileCover) {
        warrantyTitle.textContent = '10ft Drop Protection';
        if (warrantyDesc) warrantyDesc.textContent = 'Military-grade defense';
        if (warrantyIcon) {
          warrantyIcon.className = 'covertok-trust-icon';
          warrantyIcon.innerHTML = `<img src="assets/icons/trust_drop.png" alt="" width="24" height="24" class="trust-badge-icon-img" style="width:24px;height:24px;object-fit:contain;display:block;" />`;
        }
      } else {
        warrantyTitle.textContent = 'Precision Fit';
        if (warrantyDesc) warrantyDesc.textContent = '100% device match';
        if (warrantyIcon) {
          warrantyIcon.className = 'covertok-trust-icon';
          warrantyIcon.innerHTML = `<img src="assets/icons/trust_fit.png" alt="" width="24" height="24" class="trust-badge-icon-img" style="width:24px;height:24px;object-fit:contain;display:block;" />`;
        }
      }
    }

    // 2B. Compact Authentic Product Description Overview with See More / See Less
    const overviewText = document.getElementById('pdpOverviewText');
    const overviewWrap = document.getElementById('pdpOverviewContentWrap');
    const overviewBox = document.getElementById('pdpOverviewBox');
    const seeMoreBtn = document.getElementById('pdpSeeMoreBtn');
    const seeMoreText = document.getElementById('pdpSeeMoreText');

    if (overviewText) {
      if (product.raw_html && product.raw_html.trim().length > 20) {
        let cleanHtml = product.raw_html
          // Purge all AI emojis (sparkles, stars, checks, fire, lightning, etc.)
          .replace(/[\u{1F300}-\u{1F9FF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}\u{1FA00}-\u{1FAFF}\u{203C}\u{2049}\u{2139}\u{2194}-\u{21AA}\u{2934}\u{2935}\u{2B05}-\u{2B07}\u{2B1B}\u{2B1C}\u{2B50}\u{2B55}\u{2728}\u{2714}\u{2705}]/gu, '')
          // Clean empty tags and whitespace
          .replace(/<p>\s*(&nbsp;|\u00a0|\s)*<\/p>/gi, '')
          .replace(/<p>\s*<br\s*\/?>\s*<\/p>/gi, '')
          .replace(/(<br\s*\/?>\s*){2,}/gi, '<br>')
          .trim();
        overviewText.innerHTML = cleanHtml;
      } else if (product.description) {
        const cleanDesc = product.description.replace(/[\u{1F300}-\u{1F9FF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}\u{1FA00}-\u{1FAFF}\u{203C}\u{2049}\u{2139}\u{2194}-\u{21AA}\u{2934}\u{2935}\u{2B05}-\u{2B07}\u{2B1B}\u{2B1C}\u{2B50}\u{2B55}\u{2728}\u{2714}\u{2705}]/gu, '');
        const paras = cleanDesc.split(/\n\n+/);
        overviewText.innerHTML = paras.map(p => `<p class="pdp-desc-lead">${p.replace(/\n/g, '<br>')}</p>`).join('');
      } else {
        overviewText.innerHTML = '<p class="pdp-desc-lead">Engineered with precision for everyday drop defense, authentic tactile grip, and minimalist design. Crafted to seamlessly fit your lifestyle.</p>';
      }

      // Enhance raw HTML / AI-style dashes into structured editorial typography & pill tags
      try {
        const blocks = Array.from(overviewText.querySelectorAll('p, ul, ol, h3, h4, strong'));
        // Normalize raw dash-separated lines inside <p> or <ul>
        overviewText.querySelectorAll('ul, ol').forEach(list => {
          list.classList.add('pdp-desc-features-list');
          list.querySelectorAll('li').forEach(li => {
            li.innerHTML = li.innerHTML.replace(/^[\s—–\-•*]+/, '').trim();
          });
        });

        // Convert <p> blocks containing "Key Features" or dash-prefixed lines
        const pNodes = Array.from(overviewText.querySelectorAll('p'));
        pNodes.forEach(p => {
          const txt = p.textContent.trim();
          if (/^(key\s+features|features|highlights|specifications)\s*:?$/i.test(txt)) {
            const lbl = document.createElement('div');
            lbl.className = 'pdp-desc-section-label';
            lbl.textContent = txt.replace(/:$/, '');
            p.replaceWith(lbl);
            return;
          }
          if (/^[\s—–\-•*]*(ideal\s+for|perfect\s+for)\s*:?$/i.test(txt)) {
            const lbl = document.createElement('div');
            lbl.className = 'pdp-desc-section-label';
            lbl.textContent = txt.replace(/^[\s—–\-•*]+/, '').replace(/:$/, '');
            p.replaceWith(lbl);
            return;
          }
          // Check if paragraph has bullet/dash lines separated by <br>
          const rawLines = p.innerHTML.split(/<br\s*\/?>/i).map(s => s.trim()).filter(Boolean);
          const hasDashes = rawLines.some(l => /^(&mdash;|&ndash;|—|–|-|\*)\s+/.test(l.replace(/<[^>]+>/g, '').trim()));
          if (hasDashes && rawLines.length >= 2) {
            const frag = document.createDocumentFragment();
            let ul = null;
            rawLines.forEach(lineHtml => {
              const plain = lineHtml.replace(/<[^>]+>/g, '').trim();
              if (/^(&mdash;|&ndash;|—|–|-|\*)?\s*(ideal\s+for|perfect\s+for)\s*:?$/i.test(plain)) {
                if (ul) { frag.appendChild(ul); ul = null; }
                const lbl = document.createElement('div');
                lbl.className = 'pdp-desc-section-label';
                lbl.textContent = plain.replace(/^[\s—–\-•*]+/, '').replace(/:$/, '');
                frag.appendChild(lbl);
              } else if (/^(&mdash;|&ndash;|—|–|-|\*)\s+/.test(plain)) {
                if (!ul) {
                  ul = document.createElement('ul');
                  ul.className = 'pdp-desc-features-list';
                }
                const li = document.createElement('li');
                li.innerHTML = lineHtml.replace(/^(\s*(&mdash;|&ndash;|—|–|-|\*)\s*)+/i, '').trim();
                ul.appendChild(li);
              } else {
                if (ul) { frag.appendChild(ul); ul = null; }
                const subP = document.createElement('p');
                subP.innerHTML = lineHtml;
                frag.appendChild(subP);
              }
            });
            if (ul) frag.appendChild(ul);
            p.replaceWith(frag);
            return;
          }
          // Convert "A • B • C" tag lines into sleek pill badges
          if (txt.includes('•') && txt.split('•').length >= 3 && txt.length < 180) {
            const tagsWrap = document.createElement('div');
            tagsWrap.className = 'pdp-desc-tags';
            txt.split('•').map(t => t.trim()).filter(Boolean).forEach(tagText => {
              const span = document.createElement('span');
              span.className = 'pdp-desc-tag';
              span.textContent = tagText;
              tagsWrap.appendChild(span);
            });
            p.replaceWith(tagsWrap);
          }
        });
      } catch (e) { /* keep fallback html */ }
      
      // Reset collapsed state on product load
      if (overviewWrap) {
        overviewWrap.classList.remove('expanded');
        overviewWrap.classList.add('collapsed');
      }
      if (overviewBox) {
        overviewBox.classList.remove('open');
      }
      if (seeMoreText) {
        seeMoreText.textContent = 'Read more';
      }
      if (seeMoreBtn) {
        seeMoreBtn.setAttribute('aria-expanded', 'false');
      }
    }

    if (seeMoreBtn && !seeMoreBtn.hasSeeMoreBound) {
      seeMoreBtn.hasSeeMoreBound = true;
      seeMoreBtn.addEventListener('click', () => {
        if (!overviewWrap) return;
        const isCollapsed = overviewWrap.classList.contains('collapsed');
        if (isCollapsed) {
          overviewWrap.classList.remove('collapsed');
          overviewWrap.classList.add('expanded');
          overviewBox?.classList.add('open');
          if (seeMoreText) seeMoreText.textContent = 'See less';
          seeMoreBtn.setAttribute('aria-expanded', 'true');
        } else {
          overviewWrap.classList.remove('expanded');
          overviewWrap.classList.add('collapsed');
          overviewBox?.classList.remove('open');
          if (seeMoreText) seeMoreText.textContent = 'Read more';
          seeMoreBtn.setAttribute('aria-expanded', 'false');
        }
      });
    }

    // 3. Set Initial Color & Image (Default chosen color matching primary image or requested variant)
    const hasColors = product.colors && product.colors.length > 0;
    let defaultColor = null;
    if (hasColors) {
      defaultColor = (product.primary_image ? product.colors.find(c => c.image === product.primary_image) : null) || product.colors[0];
    }
    selectedColor = defaultColor;

    if (hasColors) {
      const urlParams = new URLSearchParams(window.location.search);
      const initReq = window.__PDP_INITIAL_REQ__ || {};
      const reqHandle = (urlParams.get('handle') || initReq.handle || '').trim();
      const reqId = (urlParams.get('id') || urlParams.get('prodId') || initReq.id || '').trim();
      const reqColor = (urlParams.get('color') || initReq.color || '').trim();
      const aliasColorMap = {
        'magnetic-loop-smartwatch-bands-dual-color-edition-copy': 'Cloud Grey+Blue',
        'magnetic-loop-smartwatch-bands-dual-color-edition-copy-1': 'Black+Grey',
        'magnetic-loop-smartwatch-bands-dual-color-edition-copy-2': 'Starlight+Pink',
        'magnetic-loop-smartwatch-bands-dual-color-edition-copy-copy': 'Orange+Midnight Black',
        '9871354528042': 'Cloud Grey+Blue',
        '9871358624042': 'Black+Grey',
        '9871367274794': 'Starlight+Pink',
        '9871361442090': 'Orange+Midnight Black',
        'premium-magnetic-leather-loop-straps-for-apple-watch-copy': 'Black',
        'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy': 'Light Blue',
        'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy-1': 'Orange+Grey',
        'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy-2': 'Grey+Black',
        'premium-magnetic-leather-loop-straps-for-apple-watch-copy-copy-3': 'Yellow',
        '9873108828458': 'Yellow',
        '9873108435242': 'Grey+Black',
        '9873108238634': 'Orange+Grey',
        '9873108074794': 'Light Blue',
        '9873108042026': 'Black',
        'silver-3d-love-heart-phone-case-copy': 'Espresso Brown',
        '9869730382122': 'Espresso Brown'
      };
      const targetColorName = aliasColorMap[reqHandle] || aliasColorMap[reqId] || reqColor;
      if (targetColorName) {
        const found = product.colors.find(c => c.name.toLowerCase() === targetColorName.toLowerCase());
        if (found) selectedColor = found;
      }
    }

    const initialGallery = getColorGallery(product, selectedColor);
    const initialImg = (initialGallery && initialGallery.length > 0) ? initialGallery[0] : (selectedColor ? selectedColor.image : product.primary_image);

    updateMainImage(initialImg, true);
    renderThumbnails(product, initialImg);

    // 4. Multi-Color Option Render
    // STRICT REQUIREMENT:
    // "we will keep the color change option but it will change whole the product image window, while keeping the descriptoin , even the product name will be stay same. so it will be like this only for multi color option having products."
    renderColorOptions(product);

    // 5. Device / Model Selection (Auto-hidden for non-phone accessories)
    renderModelOptions(product);

    // 6. Case Finishes (Auto-hidden for accessories)
    setupFinishVisibility(product);

    // 7. Dynamic Category Perks
    renderPerks(product);

    // 8. Descriptions & Tech Specs
    renderDescriptions(product);

    // 8B. 5-Part Visual Craftsmanship Showcase
    renderVisualShowcase(product);

    // 9. Community Reviews tailored to this product
    renderCommunityReviews(product);

    // 10. Price Recalculation
    recalculatePrice();
  }

  const bustUrl = (u) => {
    if (!u) return '';
    const v = '20261205_v64';
    return u.includes('?') ? `${u}&v=${v}` : `${u}?v=${v}`;
  };

  // Update Main Image Window with smooth transition & automatic fallback
  function updateMainImage(src, isInitial = false) {
    if (window.__pdpResetZoom) window.__pdpResetZoom();
    const mainImg = document.getElementById('pdpMainImg');
    const stickyThumb = document.getElementById('stickyThumb');
    const finalSrc = bustUrl(src);

    if (mainImg) {
      mainImg.onerror = function() {
        if (this.src.split('?')[0].endsWith('.webp')) {
          this.src = this.src.replace(/\.webp(\?|$)/, '.png$1');
        } else if (currentProduct && currentProduct.primary_image && this.src !== currentProduct.primary_image) {
          this.src = bustUrl(currentProduct.primary_image);
        }
      };

      if (isInitial) {
        mainImg.src = finalSrc;
        mainImg.style.opacity = '1';
      } else {
        mainImg.style.opacity = '0.3';
        setTimeout(() => {
          mainImg.src = finalSrc;
          mainImg.style.opacity = '1';
        }, 120);
      }
    }

    if (stickyThumb) {
      stickyThumb.onerror = function() {
        if (this.src.split('?')[0].endsWith('.webp')) this.src = this.src.replace(/\.webp(\?|$)/, '.png$1');
      };
      stickyThumb.src = finalSrc;
      stickyThumb.style.opacity = '1';
    }
  }

  // Universal isolated gallery extractor: Strict Shopify-standard variant image filtering
  // When a color is selected on multi-color products: STRICTLY render ONLY that color's images,
  // enriched with the 5-part visual showcase (lifestyle model, 45-degree angle, macro craftsmanship, drop defense, EDC flatlay).
  function getColorGallery(product, color) {
    if (!product) return [];

    const hasMultipleColors = Array.isArray(product.colors) && product.colors.length > 1;

    if (!color) {
      if (hasMultipleColors && product.colors[0]) {
        color = product.colors[0];
      }
    }

    // Extract selected color folder slug (e.g. 'wine-red' from 'assets/products/.../wine-red/01_packshot.webp')
    const mainColorImg = (color && (color.image || color.img)) ? (color.image || color.img) : null;
    const selectedFolder = (() => {
      if (!mainColorImg) return '';
      const segs = mainColorImg.split('?')[0].split('/');
      return segs.length >= 2 ? segs[segs.length - 2] : '';
    })();

    // 1. Collect this selected color's dedicated images strictly in proper order (packshot -> variant gallery -> same-folder angles)
    const colorImgs = [];
    const pushUnique = (img) => {
      if (img && !colorImgs.includes(img)) colorImgs.push(img);
    };

    if (mainColorImg) pushUnique(mainColorImg);
    if (color && Array.isArray(color.images)) {
      color.images.forEach(pushUnique);
    }

    // Include additional images in product.images ONLY if they belong to the same color folder (never other colors' extra/lifestyle!)
    if (Array.isArray(product.images)) {
      if (hasMultipleColors) {
        if (selectedFolder && selectedFolder !== 'extra' && selectedFolder !== 'showcase') {
          product.images.forEach(img => {
            if (img && img.includes(`/${selectedFolder}/`)) {
              pushUnique(img);
            }
          });
        }
      } else {
        if (product.primary_image) pushUnique(product.primary_image);
        product.images.forEach(pushUnique);
      }
    }

    // Fallback to primary image if no color packshot
    if (colorImgs.length === 0) {
      if (product.primary_image) pushUnique(product.primary_image);
      else if (Array.isArray(product.images) && product.images[0]) pushUnique(product.images[0]);
    }

    // 2. Append editorial visual showcase images (product-wide or color-specific showcase, placed after selected color shots)
    const showcaseImgs = (color && Array.isArray(color.showcase) && color.showcase.length > 0)
      ? color.showcase
      : (product.showcase && Array.isArray(product.showcase) && product.showcase.length > 0)
        ? product.showcase
        : null;

    if (Array.isArray(showcaseImgs) && showcaseImgs.length > 0) {
      showcaseImgs.forEach(pushUnique);
    }

    return colorImgs.length > 0 ? colorImgs : (product.primary_image ? [product.primary_image] : []);
  }

  // Render Thumbnails Rail: Displays gallery below or beside the main showcase
  function renderThumbnails(product, activeSrc) {
    const strip = document.getElementById('pdpThumbnails');
    if (!strip) return;

    // Strict Requirement:
    // Separate product image gallery per product color!
    // When a color is chosen or a default is chosen, ONLY that color's images are in the gallery!
    const uniqueImgs = getColorGallery(product, selectedColor);

    const counter = document.getElementById('galleryCounter');
    // Check navigation controls
    const galleryPrev = document.getElementById('galleryPrevBtn');
    const galleryNext = document.getElementById('galleryNextBtn');

    if (!uniqueImgs || uniqueImgs.length === 0) {
      strip.style.display = 'none';
      if (counter) counter.style.display = 'none';
      if (galleryPrev) galleryPrev.style.display = 'none';
      if (galleryNext) galleryNext.style.display = 'none';
      return;
    }

    strip.style.display = uniqueImgs.length > 1 ? 'flex' : 'none';
    strip.classList.add('pdp-vertical-thumbs');
    if (counter) counter.style.display = uniqueImgs.length > 1 ? 'inline-block' : 'none';

    if (!activeSrc || !uniqueImgs.includes(activeSrc)) {
      activeSrc = uniqueImgs[0];
    }

    function updateGalleryCounter(currentIdx, total) {
      const counter = document.getElementById('galleryCounter');
      if (counter) {
        counter.textContent = `${currentIdx + 1} / ${total}`;
      }
    }

    // Render strictly only the images of the selected color
    strip.innerHTML = uniqueImgs.map((src, idx) => `
      <button type="button" class="pdp-vthumb pdp-thumb-btn ${src === activeSrc ? 'active' : ''}" data-img="${src}" aria-label="View product image ${idx + 1}">
        <img src="${bustUrl(src)}" alt="${product.title} angle ${idx + 1}" loading="eager" decoding="async" onerror="if(this.dataset.retried){var b=this.closest('.pdp-thumb-btn');if(b)b.style.display='none';}else if(this.src.split('?')[0].endsWith('.webp')){this.dataset.retried='1';this.src=this.src.replace(/\\.webp(\\?|$)/,'.png$1');}else{var b=this.closest('.pdp-thumb-btn');if(b)b.style.display='none';}">
      </button>
    `).join('');

    let activeIdx = uniqueImgs.indexOf(activeSrc);
    if (activeIdx === -1) activeIdx = 0;
    updateGalleryCounter(activeIdx, uniqueImgs.length);

    strip.querySelectorAll('.pdp-vthumb').forEach((btn, idx) => {
      btn.addEventListener('click', () => {
        strip.querySelectorAll('.pdp-vthumb').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const img = btn.getAttribute('data-img');
        if (img) updateMainImage(img);
        updateGalleryCounter(idx, uniqueImgs.length);
        btn.scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'center' });
      });
    });

    if (galleryPrev) {
      galleryPrev.style.display = uniqueImgs.length > 1 ? 'flex' : 'none';
      galleryPrev.onclick = (e) => {
        e.preventDefault();
        const thumbs = strip.querySelectorAll('.pdp-vthumb');
        if (!thumbs.length) return;
        let currentActive = Array.from(thumbs).findIndex(b => b.classList.contains('active'));
        let prevIdx = (currentActive <= 0) ? thumbs.length - 1 : currentActive - 1;
        thumbs[prevIdx].click();
      };
    }
    if (galleryNext) {
      galleryNext.style.display = uniqueImgs.length > 1 ? 'flex' : 'none';
      galleryNext.onclick = (e) => {
        e.preventDefault();
        const thumbs = strip.querySelectorAll('.pdp-vthumb');
        if (!thumbs.length) return;
        let currentActive = Array.from(thumbs).findIndex(b => b.classList.contains('active'));
        let nextIdx = (currentActive >= thumbs.length - 1 || currentActive < 0) ? 0 : currentActive + 1;
        thumbs[nextIdx].click();
      };
    }
  }

  // Render Color Options & Swatches
  function renderColorOptions(product) {
    const colorGroup = document.getElementById('colorGroup') || document.getElementById('colorSwatchesGrid')?.closest('.pdp-option-group');
    const colorGrid = document.getElementById('colorSwatchesGrid');
    const colorLabel = document.getElementById('selectedColorLabel');
    const stickyColor = document.getElementById('stickyColorName');
    const specsColor = document.getElementById('specsColorValue');

    if (!colorGrid) return;

    if (product.colors && product.colors.length >= 1) {
      if (colorGroup) colorGroup.style.display = 'block';
      const initialColorName = selectedColor ? selectedColor.name : product.colors[0].name;
      if (colorLabel) colorLabel.textContent = initialColorName;
      if (stickyColor) stickyColor.textContent = initialColorName;
      if (specsColor) specsColor.textContent = initialColorName;

      colorGrid.innerHTML = product.colors.map((c, idx) => `
        <button type="button" 
          class="pdp-color-swatch ${(selectedColor ? (c.name || '').trim().toLowerCase() === (selectedColor.name || '').trim().toLowerCase() : idx === 0) ? 'active' : ''}" 
          data-color="${c.name}" 
          data-img="${c.image || c.img || (c.images && c.images[0])}"
          title="${c.name}"
          aria-label="${c.name}">
          <span class="swatch-circle" style="background: ${c.hex || c.value || '#18181B'};"></span>
        </button>
      `).join('');

      colorGrid.querySelectorAll('.pdp-color-swatch').forEach(swatch => {
        swatch.addEventListener('click', () => {
          colorGrid.querySelectorAll('.pdp-color-swatch').forEach(s => s.classList.remove('active'));
          swatch.classList.add('active');

          const cName = swatch.getAttribute('data-color');
          const cImg = swatch.getAttribute('data-img');
          selectedColor = product.colors.find(c => (c.name || '').trim().toLowerCase() === (cName || '').trim().toLowerCase()) || { name: cName, image: cImg };

          if (colorLabel) colorLabel.textContent = cName;
          if (stickyColor) stickyColor.textContent = cName;
          if (specsColor) specsColor.textContent = cName;

          // Strictly isolate gallery to ONLY this chosen color's images
          const colorGallery = getColorGallery(product, selectedColor);
          const firstImg = (colorGallery && colorGallery.length > 0) ? colorGallery[0] : (selectedColor.image || cImg);
          
          updateMainImage(firstImg);
          renderThumbnails(product, firstImg);
          renderVisualShowcase(product, selectedColor);

          recalculatePrice();
        });
      });
    } else {
      if (colorGroup) colorGroup.style.display = 'none';
      selectedColor = null;
    }
  }

  // Render Device / Model Options (Intelligently hide for non-phone accessories)
  function renderModelOptions(product) {
    const select = document.getElementById('pdpModelSelect');
    const customDropdown = document.getElementById('pdpCustomDropdown');
    const dropdownTrigger = document.getElementById('pdpDropdownTrigger');
    const dropdownSelectedText = document.getElementById('pdpDropdownSelectedText');
    const dropdownMenu = document.getElementById('pdpDropdownMenu');
    const chipsGrid = document.querySelector('.pdp-chips-grid');
    const deviceLabel = document.getElementById('selectedDeviceLabel');
    const modelGroup = document.getElementById('modelGroup') || (select ? select.closest('.pdp-option-group') : null);

    // If product has no models (or uses dedicated capacityGroup for Power Bank), hide the selector group
    if (String(product.id) === '9888955924778' || !product.models || product.models.length === 0) {
      if (modelGroup) modelGroup.style.display = 'none';
      selectedModel = '';
      return;
    }

    if (modelGroup) modelGroup.style.display = 'flex';

    const optionHeader = modelGroup ? modelGroup.querySelector('.pdp-option-header span:first-child') : null;
    if (optionHeader) {
      let labelText = product.model_label || 'Select Model:';
      if (product.category === 'watchbands' && !(product.title || '').toLowerCase().includes('case')) {
        labelText = 'Select Watch Band Size:';
      }
      optionHeader.textContent = labelText;
    }

    const models = product.models;
    selectedModel = models[0];
    if (deviceLabel) deviceLabel.textContent = `${selectedModel} · In Stock`;
    if (dropdownSelectedText) dropdownSelectedText.textContent = selectedModel;

    if (select) {
      select.innerHTML = models.map(m => `<option value="${m}" ${m === selectedModel ? 'selected' : ''}>${m}</option>`).join('');
      select.onchange = (e) => {
        applyModelSelection(e.target.value);
      };
    }

    // Populate Custom Luxury Dropdown
    if (dropdownMenu) {
      dropdownMenu.innerHTML = models.map(m => `
        <div class="pdp-dropdown-item ${m === selectedModel ? 'selected' : ''}" data-value="${m}">
          <span class="pdp-dropdown-item-text">${m}</span>
          <svg class="pdp-dropdown-check" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="20 6 9 17 4 12"></polyline>
          </svg>
        </div>
      `).join('');

      dropdownMenu.querySelectorAll('.pdp-dropdown-item').forEach(item => {
        item.addEventListener('click', (e) => {
          e.stopPropagation();
          const val = item.getAttribute('data-value');
          applyModelSelection(val);
          customDropdown?.classList.remove('open');
          if (dropdownTrigger) dropdownTrigger.setAttribute('aria-expanded', 'false');
        });
      });
    }

    // Toggle dropdown open on trigger click
    if (dropdownTrigger && !dropdownTrigger.hasDropdownBound) {
      dropdownTrigger.hasDropdownBound = true;
      dropdownTrigger.addEventListener('click', (e) => {
        e.stopPropagation();
        const isOpen = customDropdown?.classList.toggle('open');
        dropdownTrigger.setAttribute('aria-expanded', !!isOpen);
      });
    }

    // Close dropdown on click outside
    if (!window.hasGlobalDropdownCloser) {
      window.hasGlobalDropdownCloser = true;
      document.addEventListener('click', (e) => {
        if (!e.target.closest('#pdpCustomDropdown')) {
          document.getElementById('pdpCustomDropdown')?.classList.remove('open');
          dropdownTrigger?.setAttribute('aria-expanded', 'false');
        }
      });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
          document.getElementById('pdpCustomDropdown')?.classList.remove('open');
          dropdownTrigger?.setAttribute('aria-expanded', 'false');
        }
      });
    }

    if (chipsGrid) {
      const topChips = models.slice(0, 5);
      chipsGrid.innerHTML = topChips.map((m, idx) => `
        <button type="button" class="pdp-chip-btn ${idx === 0 ? 'active' : ''}" data-model="${m}">
          ${m.replace('iPhone ', '').replace('Apple Watch ', '')}
        </button>
      `).join('');

      chipsGrid.querySelectorAll('.pdp-chip-btn').forEach(btn => {
        btn.addEventListener('click', () => {
          const m = btn.getAttribute('data-model');
          applyModelSelection(m);
        });
      });
    }

    // Synchronize 2-column mobile models grid
    const mobileGrid = document.getElementById('pdpMobileModelsGrid');
    if (mobileGrid) {
      mobileGrid.querySelectorAll('.pdp-m-model-btn').forEach(btn => {
        btn.onclick = () => {
          const m = btn.getAttribute('data-model');
          applyModelSelection(m);
        };
      });
    }
  }

  function applyModelSelection(m) {
    selectedModel = m;
    const select = document.getElementById('pdpModelSelect');
    const deviceLabel = document.getElementById('selectedDeviceLabel');
    const dropdownSelectedText = document.getElementById('pdpDropdownSelectedText');
    const dropdownMenu = document.getElementById('pdpDropdownMenu');
    const stickyModel = document.getElementById('stickyModelName');

    if (select) select.value = m;
    if (deviceLabel) deviceLabel.textContent = `${m} · In Stock`;
    if (dropdownSelectedText) dropdownSelectedText.textContent = m;
    if (stickyModel) stickyModel.textContent = m;

    if (dropdownMenu) {
      dropdownMenu.querySelectorAll('.pdp-dropdown-item').forEach(item => {
        item.classList.toggle('active', item.getAttribute('data-value') === m);
      });
    }

    updateChipActiveState(m);
    recalculatePrice();
  }

  function updateChipActiveState(m) {
    document.querySelectorAll('.pdp-chip-btn').forEach(b => {
      b.classList.toggle('active', b.getAttribute('data-model') === m);
    });
    const mobileGrid = document.getElementById('pdpMobileModelsGrid');
    if (mobileGrid) {
      mobileGrid.querySelectorAll('.pdp-m-model-btn').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-model') === m);
      });
    }
  }

  // Setup Case Finish visibility (Only for phone cases)
  function setupFinishVisibility(product) {
    const finishGroup = document.getElementById('finishCards')?.closest('.pdp-option-group');
    if (finishGroup) {
      const isCase = (product.category === 'iphone-cases');
      finishGroup.style.display = isCase ? 'block' : 'none';
      if (!isCase) {
        selectedFinishPrice = 0;
      }
    }
  }

  // Render Custom SVG Value Perks by category
  function renderPerks(product) {
    const perksList = document.querySelector('.pdp-perks-list');
    if (!perksList) return;

    if (product.category === 'other-accessories') {
      perksList.innerHTML = `
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10"></circle>
              <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path>
              <path d="M2 12h20"></path>
            </svg>
          </span>
          <span>360° Omnidirectional Rotation</span>
        </div>
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <path d="M6 3v7a6 6 0 0 0 12 0V3"></path>
              <line x1="6" y1="7" x2="10" y2="7"></line>
              <line x1="14" y1="7" x2="18" y2="7"></line>
            </svg>
          </span>
          <span>N52 Ultra-Strong Magnetic Hold</span>
        </div>
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#16A34A" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <path d="M5 18H3c-.6 0-1-.4-1-1V7c0-.6.4-1 1-1h10c.6 0 1 .4 1 1v12"></path>
              <path d="M14 9h4l4 4v4c0 .6-.4 1-1 1h-2"></path>
              <circle cx="7" cy="18" r="2"></circle>
              <circle cx="17" cy="18" r="2"></circle>
            </svg>
          </span>
          <span>Dispatches in 24 Hours Free</span>
        </div>
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <polyline points="23 4 23 10 17 10"></polyline>
              <polyline points="1 20 1 14 7 14"></polyline>
              <path d="M20.49 9A9 9 0 0 0 5.64 5.64L1 10m22 4l-4.64 4.36A9 9 0 0 1 3.51 15"></path>
            </svg>
          </span>
          <span>7-Day Easy Exchange</span>
        </div>
      `;
    } else {
      perksList.innerHTML = `
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
            </svg>
          </span>
          <span>10ft Military Grade Drop Certified</span>
        </div>
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
            </svg>
          </span>
          <span>Qi & MagSafe Wireless Friendly</span>
        </div>
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#16A34A" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <path d="M5 18H3c-.6 0-1-.4-1-1V7c0-.6.4-1 1-1h10c.6 0 1 .4 1 1v12"></path>
              <path d="M14 9h4l4 4v4c0 .6-.4 1-1 1h-2"></path>
              <circle cx="7" cy="18" r="2"></circle>
              <circle cx="17" cy="18" r="2"></circle>
            </svg>
          </span>
          <span>Dispatches in 24 Hours Worldwide</span>
        </div>
        <div class="pdp-perk-item">
          <span class="pdp-perk-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
              <polyline points="23 4 23 10 17 10"></polyline>
              <polyline points="1 20 1 14 7 14"></polyline>
              <path d="M20.49 9A9 9 0 0 0 5.64 5.64L1 10m22 4l-4.64 4.36A9 9 0 0 1 3.51 15"></path>
            </svg>
          </span>
          <span>7-Day Easy Exchange</span>
        </div>
      `;
    }
  }

  // Render Community Ratings & Verified Reviews section
  function renderCommunityReviews(product) {
    const scoreEl = document.getElementById('reviewBigScore');
    const reviewSub = document.getElementById('reviewTotalSub');
    const feed = document.getElementById('pdpReviewsFeed');

    if (scoreEl) scoreEl.textContent = (product.rating || 4.8).toFixed(1);
    if (reviewSub) reviewSub.textContent = `Based on ${(product.reviews_count || 203).toLocaleString()} verified purchases`;

    if (!feed) return;

    if (product.category === 'other-accessories') {
      feed.innerHTML = `
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Aryan M.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"The magnetic hold is seriously unbelievable. I use it at the gym on the squat rack and in the car dashboard, phone has never slipped even once. Build quality feels like aerospace alloy."</p>
          <div class="review-footer">
            <span>Reviewed 3 days ago</span>
            <span>Helpful (18)</span>
          </div>
        </div>
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Simran K.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"Super clean finish, smooth 360 rotation that stays stiff exactly at the angle you leave it. Delivered in 2 days to Bangalore in great packaging."</p>
          <div class="review-footer">
            <span>Reviewed 1 week ago</span>
            <span>Helpful (11)</span>
          </div>
        </div>
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Rohan S.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"Much better than the cheap plastic ones on Amazon. The 3M adhesive pad sticks rock solid to textured surfaces. 10/10 recommend Covertok."</p>
          <div class="review-footer">
            <span>Reviewed 2 weeks ago</span>
            <span>Helpful (24)</span>
          </div>
        </div>
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Kavita P.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#CBD5E1"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"Premium aesthetic and sleek profile. Holds my iPhone 15 Pro Max firmly with a MagSafe case on. Very satisfied with customer support too."</p>
          <div class="review-footer">
            <span>Reviewed 3 weeks ago</span>
            <span>Helpful (9)</span>
          </div>
        </div>
      `;
    } else {
      feed.innerHTML = `
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Varun D.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"The naked bumper feel is stunning! Everyone asks me where I got this frameless case. Feels ultra-thin in hands yet protected my phone from a concrete drop."</p>
          <div class="review-footer">
            <span>Reviewed 4 days ago</span>
            <span>Helpful (32)</span>
          </div>
        </div>
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Pooja M.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"Zero yellowing after 3 months! The buttons are super clicky and tactile. Best phone cover brand in India right now."</p>
          <div class="review-footer">
            <span>Reviewed 1 week ago</span>
            <span>Helpful (19)</span>
          </div>
        </div>
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Anand R.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"MagSafe magnetic lock is twice as strong as the original Apple silicone case. Snaps directly onto my car mount and magnetic wallet effortlessly."</p>
          <div class="review-footer">
            <span>Reviewed 2 weeks ago</span>
            <span>Helpful (14)</span>
          </div>
        </div>
        <div class="review-item-card">
          <div class="review-header">
            <span class="review-author">Sneha G.</span>
            <span class="review-verified-badge"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg> Verified Buyer</span>
          </div>
          <div class="pdp-stars" style="display: flex; gap: 2px;">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#F59E0B"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
            <svg width="13" height="13" viewBox="0 0 24 24" fill="#CBD5E1"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>
          </div>
          <p class="review-text">"Looks so aesthetic and premium! Shipping was fast and the quality feels 10x higher than regular covers."</p>
          <div class="review-footer">
            <span>Reviewed 3 weeks ago</span>
            <span>Helpful (8)</span>
          </div>
        </div>
      `;
    }
  }

  // Setup Addons & Finishes
  function setupAddonsAndFinishes() {
    // 1. Capacity Pills Selector (5000 mAh vs 10000 mAh)
    document.querySelectorAll('.pdp-capacity-pill').forEach(pill => {
      pill.addEventListener('click', () => {
        document.querySelectorAll('.pdp-capacity-pill').forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        selectedCapacity = pill.getAttribute('data-capacity') || '5000 mAh';
        selectedCapacityPrice = Number(pill.getAttribute('data-price')) || 2099;
        selectedCapacityOrig = Number(pill.getAttribute('data-orig')) || 3249;
        recalculatePrice();
      });
    });

    // 2. Dynamic "Complete Your Setup" (4 Real Complementary Products, excluding current product)
    const bundleGrid = document.querySelector('#bundleSection .pdp-bundle-grid');
    const allCatalog = Array.isArray(window.CovertokProducts) ? window.CovertokProducts : [];
    const curId = currentProduct ? String(currentProduct.id) : '';
    const curCat = currentProduct ? (currentProduct.category || '') : '';

    if (bundleGrid && allCatalog.length > 0) {
      const candidates = allCatalog.filter(p => String(p.id) !== curId && p.primary_image);
      const preferredCats = ['iphone-cases', 'watchbands', 'airpod-covers', 'charger-covers', 'other-accessories']
        .filter(c => c !== curCat);
      const picked = [];
      const usedIds = new Set();

      preferredCats.forEach(cat => {
        if (picked.length >= 4) return;
        const match = candidates.find(p => p.category === cat && !usedIds.has(String(p.id)));
        if (match) {
          picked.push(match);
          usedIds.add(String(match.id));
        }
      });

      for (const p of candidates) {
        if (picked.length >= 4) break;
        if (!usedIds.has(String(p.id))) {
          picked.push(p);
          usedIds.add(String(p.id));
        }
      }

      if (picked.length > 0) {
        bundleGrid.innerHTML = picked.map((p, idx) => {
          const price = Number(p.price) || 499;
          const orig = Number(p.original_price) || 0;
          const safeTitle = String(p.title || 'Covertok Accessory').replace(/"/g, '&quot;');
          const imgSrc = bustUrl(p.primary_image || '');
          const defColor = (p.colors && p.colors[0] && p.colors[0].name) ? String(p.colors[0].name).replace(/"/g, '&quot;') : '';
          return `
            <article class="pdp-bundle-card" data-bundle-id="${p.id}" data-bundle-price="${price}">
              <label class="pdp-bundle-checkbox-label">
                <input type="checkbox" class="bundle-check" data-id="${p.id}" data-name="${safeTitle}" data-price="${price}" data-img="${imgSrc}" data-color="${defColor}" id="bundleCheckDyn${idx + 1}">
                <span class="bundle-checkbox-custom"></span>
              </label>
              <a href="product.html?id=${encodeURIComponent(p.id)}" class="pdp-bundle-card-img-wrap" style="display:block;cursor:pointer;text-decoration:none;">
                <img src="${imgSrc}" alt="${safeTitle}" loading="eager" decoding="async">
              </a>
              <div class="pdp-bundle-card-footer">
                <label for="bundleCheckDyn${idx + 1}" class="bundle-card-title-label" title="${safeTitle}">
                  <span class="bundle-mini-check"></span>
                  <span class="bundle-prod-title">${p.title}</span>
                </label>
                <div class="bundle-price-row">
                  <span class="bundle-current-price">₹${Math.round(price).toLocaleString('en-IN')}</span>
                  ${orig > price ? `<span class="bundle-compare-price">₹${Math.round(orig).toLocaleString('en-IN')}</span>` : ''}
                </div>
                <button type="button" class="bundle-card-add-btn" data-id="${p.id}" data-name="${safeTitle}" data-price="${price}" data-img="${imgSrc}" data-color="${defColor}">Add to Cart</button>
              </div>
            </article>
          `;
        }).join('');
      }
    }

    const syncBundleCartButtons = () => {
      let cart = [];
      try { cart = JSON.parse(localStorage.getItem('covertok_cart_items_v2') || '[]'); } catch (e) {}
      document.querySelectorAll('.bundle-card-add-btn').forEach(btn => {
        const bId = String(btn.getAttribute('data-id') || '');
        const inCart = cart.some(i => String(i.id) === bId);
        if (inCart) {
          btn.classList.add('in-cart');
          btn.innerHTML = '<span class="bundle-btn-pc">In Cart · Add Again</span><span class="bundle-btn-mob">Add Again +</span>';
        } else {
          btn.classList.remove('in-cart');
          btn.textContent = 'Add to Cart';
        }
      });
    };

    document.querySelectorAll('.bundle-card-add-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        const bId = btn.getAttribute('data-id');
        const bName = btn.getAttribute('data-name') || 'Accessory';
        const bPrice = Number(btn.getAttribute('data-price')) || 299;
        const bImg = btn.getAttribute('data-img') || '';
        const bColor = btn.getAttribute('data-color') || '';
        if (window.CovertokStore && typeof window.CovertokStore.addToCart === 'function') {
          window.CovertokStore.addToCart({
            id: String(bId),
            title: bName,
            price: bPrice,
            qty: 1,
            img: bImg,
            color: bColor,
            model: '',
            _skipAlreadyPrompt: true
          });
        }
        syncBundleCartButtons();
      });
    });
    syncBundleCartButtons();
    window.addEventListener('covertok:cart-updated', syncBundleCartButtons);
    window.addEventListener('storage', syncBundleCartButtons);

    document.querySelectorAll('.bundle-check').forEach(cb => {
      cb.addEventListener('change', () => {
        selectedBundleItems = [];
        let bundlePriceSum = 0;
        document.querySelectorAll('.bundle-check:checked').forEach(checked => {
          const card = checked.closest('.pdp-bundle-card');
          if (card) card.classList.add('selected');
          const id = checked.getAttribute('data-id');
          const name = checked.getAttribute('data-name');
          const price = Number(checked.getAttribute('data-price')) || 0;
          const img = checked.getAttribute('data-img') || card?.querySelector('img')?.getAttribute('src') || '';
          const color = checked.getAttribute('data-color') || '';
          selectedBundleItems.push({ id, name, price, img, color });
          bundlePriceSum += price;
        });
        document.querySelectorAll('.bundle-check:not(:checked)').forEach(unchecked => {
          const card = unchecked.closest('.pdp-bundle-card');
          if (card) card.classList.remove('selected');
        });

        const countEl = document.getElementById('bundleSelectedCount');
        if (countEl) {
          if (selectedBundleItems.length === 0) {
            countEl.textContent = '0 selected (+ ₹0)';
          } else {
            countEl.textContent = `${selectedBundleItems.length} selected (+ ₹${bundlePriceSum.toLocaleString('en-IN')})`;
          }
        }
        recalculatePrice();
      });
    });

    // 3. Luxury Accordion Cards (Materials & Care, Delivery & Returns, Warranty)
    document.querySelectorAll('.pdp-accordion-trigger').forEach(trigger => {
      trigger.addEventListener('click', () => {
        const card = trigger.closest('.pdp-accordion-card');
        if (!card) return;
        const isOpen = card.classList.contains('open');
        card.classList.toggle('open', !isOpen);
        trigger.setAttribute('aria-expanded', !isOpen);
      });
    });

    // 4. Customer Review Feed Scroll Chevrons
    const revFeed = document.getElementById('pdpReviewCardsFeed');
    document.getElementById('revPrevBtn')?.addEventListener('click', () => {
      revFeed?.scrollBy({ left: -320, behavior: 'smooth' });
    });
    document.getElementById('revNextBtn')?.addEventListener('click', () => {
      revFeed?.scrollBy({ left: 320, behavior: 'smooth' });
    });

    // 5. Responsive Pan & Interactive Magnifier Controller
    const zoomBtn = document.getElementById('pdpZoomBtn');
    const mainImg = document.getElementById('pdpMainImg');
    const mainStage = document.getElementById('pdpMainStage');

    if (zoomBtn && mainImg && mainStage) {
      let isZoomed = false;

      const zoomInSvg = `
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="11" cy="11" r="7"></circle>
          <line x1="21" y1="21" x2="16.5" y2="16.5"></line>
          <line x1="11" y1="8" x2="11" y2="14"></line>
          <line x1="8" y1="11" x2="14" y2="11"></line>
        </svg>
      `;
      const zoomOutSvg = `
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="11" cy="11" r="7"></circle>
          <line x1="21" y1="21" x2="16.5" y2="16.5"></line>
          <line x1="8" y1="11" x2="14" y2="11"></line>
        </svg>
      `;

      function updateZoomPosition(clientX, clientY) {
        if (!isZoomed) return;
        const rect = mainStage.getBoundingClientRect();
        const x = Math.max(0, Math.min(100, ((clientX - rect.left) / rect.width) * 100));
        const y = Math.max(0, Math.min(100, ((clientY - rect.top) / rect.height) * 100));
        mainImg.style.transformOrigin = `${x.toFixed(1)}% ${y.toFixed(1)}%`;
      }

      function enableZoom(initialX, initialY) {
        isZoomed = true;
        mainStage.classList.add('is-zoomed');
        zoomBtn.classList.add('active');
        zoomBtn.setAttribute('title', 'Zoom out');
        zoomBtn.setAttribute('aria-label', 'Zoom out');
        zoomBtn.innerHTML = zoomOutSvg;

        if (initialX !== undefined && initialY !== undefined) {
          updateZoomPosition(initialX, initialY);
        } else {
          mainImg.style.transformOrigin = 'center center';
        }
        mainImg.style.transform = 'scale(2.2)';
      }

      function disableZoom() {
        if (!isZoomed) return;
        isZoomed = false;
        mainStage.classList.remove('is-zoomed');
        zoomBtn.classList.remove('active');
        zoomBtn.setAttribute('title', 'Zoom in');
        zoomBtn.setAttribute('aria-label', 'Zoom in');
        zoomBtn.innerHTML = zoomInSvg;
        mainImg.style.transform = 'scale(1)';
        mainImg.style.transformOrigin = 'center center';
      }

      function toggleZoom(e) {
        if (e) {
          e.stopPropagation();
          e.preventDefault();
        }
        if (isZoomed) {
          disableZoom();
        } else {
          enableZoom();
        }
      }

      zoomBtn.addEventListener('pointerdown', (e) => { e.stopPropagation(); });
      zoomBtn.addEventListener('click', toggleZoom);
      zoomBtn.addEventListener('touchend', (e) => {
        e.stopPropagation();
        e.preventDefault();
        toggleZoom(e);
      });

      // Clicking directly on image toggles zoom at click coordinates
      mainImg.addEventListener('click', (e) => {
        if (isZoomed) {
          disableZoom();
        } else {
          enableZoom(e.clientX, e.clientY);
        }
      });

      // Double-click/double-tap to zoom
      mainStage.addEventListener('dblclick', (e) => {
        e.preventDefault();
        toggleZoom(e);
      });

      // Escape key to reset zoom
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && isZoomed) disableZoom();
      });

      // Reset when clicking outside the stage
      document.addEventListener('click', (e) => {
        if (isZoomed && !mainStage.contains(e.target)) {
          disableZoom();
        }
      });

      // Smooth pan tracking on mouse move
      let zoomRaf = null;
      mainStage.addEventListener('mousemove', (e) => {
        if (isZoomed) {
          if (zoomRaf) cancelAnimationFrame(zoomRaf);
          zoomRaf = requestAnimationFrame(() => {
            updateZoomPosition(e.clientX, e.clientY);
          });
        }
      });

      // Touch drag tracking for mobile responsiveness
      mainStage.addEventListener('touchmove', (e) => {
        if (isZoomed && e.touches && e.touches.length > 0) {
          if (e.cancelable) e.preventDefault();
          updateZoomPosition(e.touches[0].clientX, e.touches[0].clientY);
        }
      }, { passive: false });

      window.__pdpResetZoom = disableZoom;
    }

    // 6. Finish Cards
    document.querySelectorAll('.pdp-finish-card').forEach(card => {
      card.addEventListener('click', () => {
        document.querySelectorAll('.pdp-finish-card').forEach(c => c.classList.remove('active'));
        card.classList.add('active');
        selectedFinishPrice = Number(card.getAttribute('data-price')) || 0;
        const finishLabel = document.getElementById('selectedFinishLabel');
        if (finishLabel) finishLabel.textContent = card.getAttribute('data-finish');
        recalculatePrice();
      });
    });

    // 7. Checkboxes for Addons
    document.querySelectorAll('.pdp-addon-checkbox').forEach(cb => {
      cb.addEventListener('change', () => {
        selectedAddons = [];
        document.querySelectorAll('.pdp-addon-checkbox:checked').forEach(checked => {
          selectedAddons.push({
            name: checked.getAttribute('data-name'),
            price: Number(checked.getAttribute('data-price')) || 0
          });
        });

        const addonsCountLabel = document.getElementById('selectedAddonsCount');
        if (addonsCountLabel) {
          const addTotal = selectedAddons.reduce((s, a) => s + a.price, 0);
          addonsCountLabel.textContent = `${selectedAddons.length} selected (+Rs. ${addTotal.toLocaleString('en-IN')}.00)`;
        }
        recalculatePrice();
      });
    });

    // 8. Special Combo Offer Button Handler
    document.getElementById('claimComboBtn')?.addEventListener('click', () => {
      const cbs = document.querySelectorAll('.pdp-addon-checkbox');
      cbs.forEach((cb, idx) => {
        cb.checked = (idx < 3);
      });
      if (cbs.length > 0) {
        cbs[0].dispatchEvent(new Event('change'));
      }
      if (window.showToast) {
        window.showToast('Special Combo Deal applied: 3 accessories selected!', 'sparkle');
      }
    });

    // 9. Technical Accordions (Legacy fallback)
    document.querySelectorAll('.pdp-spec-btn').forEach(btn => {
      btn.onclick = () => {
        const box = btn.parentElement;
        box.classList.toggle('open');
        const icon = btn.querySelector('.pdp-spec-icon-toggle');
        if (icon) {
          icon.textContent = box.classList.contains('open') ? '−' : '+';
        }
      };
    });

    // 10. Quantity stepper
    const qtyMinus = document.getElementById('qtyMinusBtn') || document.getElementById('pdpQtyMinus');
    const qtyPlus = document.getElementById('qtyPlusBtn') || document.getElementById('pdpQtyPlus');
    const qtyVal = document.getElementById('qtyVal') || document.getElementById('pdpQtyVal');

    qtyMinus?.addEventListener('click', () => {
      if (currentQty > 1) {
        currentQty--;
        if (qtyVal) qtyVal.textContent = currentQty;
        recalculatePrice();
      }
    });

    qtyPlus?.addEventListener('click', () => {
      if (currentQty < 10) {
        currentQty++;
        if (qtyVal) qtyVal.textContent = currentQty;
        recalculatePrice();
      }
    });
  }

  // Live Price Calculation in INR
  function recalculatePrice() {
    if (!currentProduct) return;

    const basePrice = (String(currentProduct.id) === '9888955924778' && selectedCapacityPrice) 
      ? selectedCapacityPrice 
      : ((selectedColor && selectedColor.price) ? selectedColor.price : currentProduct.price);
    const origBasePrice = (String(currentProduct.id) === '9888955924778' && selectedCapacityOrig)
      ? selectedCapacityOrig 
      : (currentProduct.original_price || currentProduct.price);

    const addonsSum = selectedAddons.reduce((s, a) => s + a.price, 0);
    const unitPrice = basePrice + addonsSum;
    const totalCurrent = unitPrice * currentQty;
    const totalOriginal = origBasePrice * currentQty;

    const priceDisplay = document.getElementById('pdpPriceDisplay');
    const origPriceDisplay = document.getElementById('pdpOriginalPrice');
    const discountTag = document.getElementById('pdpDiscountTag');
    const stickyAddBtn = document.getElementById('stickyAddBtn');
    const mainAddBtn = document.getElementById('pdpAddToCartBtn');

    const formattedUnit = `₹${Math.round(unitPrice).toLocaleString('en-IN')}`;
    const formattedTotal = `₹${Math.round(totalCurrent).toLocaleString('en-IN')}`;

    if (priceDisplay) priceDisplay.textContent = formattedUnit;
    if (origPriceDisplay) {
      if (totalOriginal > totalCurrent) {
        origPriceDisplay.textContent = `₹${Math.round(totalOriginal).toLocaleString('en-IN')}`;
        origPriceDisplay.style.display = 'inline';
      } else {
        origPriceDisplay.style.display = 'none';
      }
    }

    if (discountTag) {
      const diff = totalOriginal - totalCurrent;
      if (diff > 0) {
        const pct = Math.round((diff / totalOriginal) * 100);
        discountTag.textContent = `Save ₹${Math.round(diff).toLocaleString('en-IN')} (${pct}% OFF)`;
        discountTag.style.display = 'inline-block';
      } else {
        discountTag.style.display = 'none';
      }
    }

    if (mainAddBtn) {
      mainAddBtn.innerHTML = `
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path>
          <line x1="3" y1="6" x2="21" y2="6"></line>
          <path d="M16 10a4 4 0 0 1-8 0"></path>
        </svg>
        <span>ADD TO CART</span>
      `;
    }

    if (stickyAddBtn) {
      stickyAddBtn.innerHTML = `
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 5px; vertical-align: -2px;">
          <circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"/>
        </svg>
        <span id="stickyBtnText">ADD TO CART</span>
      `;
    }

    const stickyBuyBtn = document.getElementById('stickyBuyBtn');
    if (stickyBuyBtn) {
      stickyBuyBtn.innerHTML = `
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 6px; vertical-align: -2px;">
          <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
        </svg>
        <span>BUY NOW</span>
      `;
    }

    const stickyPriceEl = document.getElementById('stickyPrice');
    if (stickyPriceEl) {
      const bundleSum = (selectedBundleItems || []).reduce((sum, item) => sum + (Number(item.price) || 0), 0);
      stickyPriceEl.textContent = `₹${Math.round(totalCurrent + bundleSum).toLocaleString('en-IN')}`;
    }

    // Summary Box
    const summaryCaseTitle = document.getElementById('summaryCaseTitle');
    const summaryCasePrice = document.getElementById('summaryCasePrice');
    const summaryAddonsRow = document.getElementById('summaryAddonsRow');
    const summaryAddonsPrice = document.getElementById('summaryAddonsPrice');
    const summaryTotalPrice = document.getElementById('summaryTotalPrice');

    if (summaryCaseTitle) summaryCaseTitle.textContent = currentProduct.title;
    if (summaryCasePrice) summaryCasePrice.textContent = formattedUnit;
    if (summaryAddonsRow) {
      if (addonsSum > 0) {
        summaryAddonsRow.style.display = 'flex';
        if (summaryAddonsPrice) summaryAddonsPrice.textContent = `+₹${Math.round(addonsSum).toLocaleString('en-IN')}`;
      } else {
        summaryAddonsRow.style.display = 'none';
      }
    }
    if (summaryTotalPrice) summaryTotalPrice.textContent = formattedTotal;
  }

  // Render Real Dynamic Descriptions, Features & Tech Specs
  function renderDescriptions(product) {
    if (!product) return;

    // Technical Specifications Table (Directly Below Main Hero)

    // 3. Technical Specifications Table
    const specsTable = document.getElementById('pdpSpecsTableBody');
    if (specsTable && product.specs && product.specs.length) {
      specsTable.innerHTML = product.specs.map(s => `
        <tr>
          <td class="specs-label">${s.label}</td>
          <td class="specs-value">${s.value}</td>
        </tr>
      `).join('');
    }

    // 4. Update Social Proof and Live Stats
    if (product.social_proof) {
      const soldEl = document.getElementById('pdpSoldNumber');
      const hoursEl = document.getElementById('pdpSoldHours');
      const stockEl = document.getElementById('pdpStockNumber');
      if (soldEl) soldEl.textContent = (product.social_proof.sold_count || 842).toLocaleString('en-IN');
      if (hoursEl) hoursEl.textContent = product.social_proof.sold_hours || 6;
      if (stockEl) stockEl.textContent = product.social_proof.stock_left || 12;
    }

    // Keep Card 1 in Complete Your Setup as a distinct complementary item (not the open product)
  }

  // 8B. Render Visual Showcase (5-Part Editorial Craftsmanship Gallery)
  function renderVisualShowcase(product, activeColor) {
    const section = document.getElementById('pdpShowcaseSection');
    const grid = document.getElementById('pdpShowcaseGrid');
    if (!section || !grid) return;

    const showcaseList = (activeColor && Array.isArray(activeColor.showcase) && activeColor.showcase.length > 0)
      ? activeColor.showcase
      : (product && Array.isArray(product.showcase)) ? product.showcase : [];

    if (!showcaseList || showcaseList.length === 0) {
      section.style.display = 'none';
      return;
    }

    section.style.display = 'block';
    grid.innerHTML = showcaseList.map((src, idx) => {
      const perspectiveNum = idx + 1;
      return `
        <div class="pdp-showcase-item" data-src="${src}" tabindex="0" role="button" aria-label="Perspective 0${perspectiveNum}">
          <div class="pdp-showcase-img-wrap">
            <img src="${bustUrl(src)}" alt="Perspective 0${perspectiveNum}" class="pdp-showcase-img" loading="eager" decoding="async" onerror="if(this.src.split('?')[0].endsWith('.webp')){this.src=this.src.replace(/\\.webp(\\?|$)/,'.png$1');}">
          </div>
        </div>
      `;
    }).join('');

    // Interactivity: Clicking a showcase card brings it to the main PDP stage
    grid.querySelectorAll('.pdp-showcase-item').forEach(item => {
      item.addEventListener('click', () => {
        const targetSrc = item.getAttribute('data-src');
        if (!targetSrc) return;
        updateMainImage(targetSrc);
        const strip = document.getElementById('pdpThumbnails');
        if (strip) {
          strip.querySelectorAll('.pdp-vthumb').forEach(btn => {
            btn.classList.toggle('active', btn.getAttribute('data-img') === targetSrc);
          });
        }
        const stage = document.getElementById('pdpMainStage');
        if (stage) {
          stage.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      });
    });
  }

  // Setup Add To Cart & Sticky Actions
  function setupCartActions() {
    function performAdd(skipPrompt) {
      const skip = skipPrompt === true;
      const prod = currentProduct || (window.CovertokProducts ? window.CovertokProducts[0] : null);
      if (!prod) return;

      const isPowerBank = String(prod.id) === '9888955924778';
      const capLabel = isPowerBank ? (selectedCapacity || '5000 mAh') : '';
      const basePrice = (isPowerBank && selectedCapacityPrice)
        ? selectedCapacityPrice
        : ((selectedColor && selectedColor.price) ? selectedColor.price : prod.price);
      const addonsSum = (selectedAddons || []).reduce((s, a) => s + a.price, 0);
      const chosenImg = document.getElementById('pdpMainImg')?.getAttribute('src') || (selectedColor ? selectedColor.image : prod.primary_image);

      const cartItem = {
        id: String(prod.id),
        title: `${prod.title}${capLabel ? ' (' + capLabel + ')' : ''}`,
        price: Number(basePrice + addonsSum) || 2099,
        qty: Number(currentQty) || 1,
        img: chosenImg,
        color: selectedColor ? selectedColor.name : '',
        model: (isPowerBank ? capLabel : selectedModel) || '',
        addons: selectedAddons || [],
        _skipAlreadyPrompt: skip
      };

      if (window.CovertokStore && window.CovertokStore.addToCart) {
        window.CovertokStore.addToCart(cartItem);
      } else {
        try {
          const CART_KEY = 'covertok_cart_items_v2';
          const raw = localStorage.getItem(CART_KEY);
          const cart = raw ? JSON.parse(raw) : [];
          const existingIdx = cart.findIndex(i => i.id === cartItem.id && i.color === cartItem.color && i.model === cartItem.model);
          if (existingIdx > -1) {
            cart[existingIdx].qty += cartItem.qty;
          } else {
            cart.push(cartItem);
          }
          localStorage.setItem(CART_KEY, JSON.stringify(cart));
        } catch(e) {}
      }

      // Add any selected bundle items
      if (selectedBundleItems && selectedBundleItems.length > 0) {
        selectedBundleItems.forEach(bundle => {
          if (window.CovertokStore && window.CovertokStore.addToCart) {
            window.CovertokStore.addToCart({
              id: bundle.id ? String(bundle.id) : ('bundle-' + bundle.name.toLowerCase().replace(/[^a-z0-9]+/g, '-')),
              title: bundle.name,
              price: Number(bundle.price) || 299,
              qty: 1,
              img: bundle.img || '',
              color: bundle.color || '',
              model: ''
            });
          }
        });
      }

      // Ensure drawer is open and rendered with latest items
      if (window.renderCartUI) window.renderCartUI();
      if (window.CovertokFlows && window.CovertokFlows.openCart) {
        window.CovertokFlows.openCart();
      }
    }

    document.getElementById('pdpAddToCartBtn')?.addEventListener('click', () => performAdd(false));
    document.getElementById('stickyAddBtn')?.addEventListener('click', () => performAdd(false));
    document.getElementById('pdpBuyNowBtn')?.addEventListener('click', () => {
      performAdd(true);
      setTimeout(() => {
        if (window.CovertokFlows && window.CovertokFlows.openCheckout) {
          window.CovertokFlows.openCheckout();
        } else {
          document.getElementById('checkoutBtn')?.click();
        }
      }, 300);
    });
    document.getElementById('stickyBuyBtn')?.addEventListener('click', () => {
      performAdd(true);
      setTimeout(() => {
        if (window.CovertokFlows && window.CovertokFlows.openCheckout) {
          window.CovertokFlows.openCheckout();
        } else {
          document.getElementById('checkoutBtn')?.click();
        }
      }, 300);
    });

    // Pincode checker simulation
    const pinBtn = document.getElementById('checkPinBtn');
    const pinInput = document.getElementById('pinInput');
    const pinResult = document.getElementById('pinResult');
    pinBtn?.addEventListener('click', () => {
      const pin = pinInput?.value?.trim();
      if (!pin || pin.length < 6) {
        if (pinResult) pinResult.innerHTML = '<span style="color: #DC2626;">Please enter a valid 6-digit postal pincode.</span>';
        return;
      }
      if (pinResult) {
        pinResult.innerHTML = `<span style="color: #16A34A; font-weight: 700;">Delivery available to ${pin}! Estimated 2-3 business days. Free shipping included.</span>`;
      }
    });
  }

  // Setup Sticky Bar on scroll (Passive, requestAnimationFrame throttled)
  // Appears ONLY when scrolling down from the product description section
  function setupStickyBar() {
    const bar = document.getElementById('pdpStickyBar');
    if (!bar) return;

    // Checks if the user has scrolled down past the description section
    const isPastDescriptionSection = () => {
      const descBox = document.getElementById('pdpOverviewBox') || document.querySelector('.pdp-description-card');
      if (descBox) {
        const rect = descBox.getBoundingClientRect();
        // The description section bottom has scrolled past the top of the viewport
        return rect.bottom <= 0;
      }
      // Fallback: If no description box exists, check main actions row or heading
      const mainActions = document.querySelector('.pdp-actions-row') || document.getElementById('pdpProductTitle');
      if (mainActions) {
        const rect = mainActions.getBoundingClientRect();
        return rect.bottom <= 0;
      }
      return (window.pageYOffset || document.documentElement.scrollTop) > 700;
    };

    const footer = document.getElementById('siteFooter') || document.querySelector('.site-footer');

    let isScrollingToTop = false;

    // Listen for Back to Top clicks to smoothly keep the bar hidden while scrolling all the way up
    document.querySelectorAll('.footer-back-to-top, [href="#top"]').forEach(btn => {
      btn.addEventListener('click', () => {
        isScrollingToTop = true;
        bar.classList.remove('visible');
        document.body.classList.remove('sticky-bar-visible');
      });
    });

    let ticking = false;
    const checkScroll = () => {
      const scrollTop = window.pageYOffset || document.documentElement.scrollTop;

      if (isScrollingToTop) {
        if (scrollTop <= 80) {
          isScrollingToTop = false;
        } else {
          bar.classList.remove('visible');
          document.body.classList.remove('sticky-bar-visible');
          ticking = false;
          return;
        }
      }

      const isPastDesc = isPastDescriptionSection();

      // Check if user has scrolled near or into the footer
      let isAtFooter = false;
      if (footer) {
        const footerRect = footer.getBoundingClientRect();
        // Hide as soon as the footer top approaches the bottom of the viewport (with 20px comfortable margin)
        // so it never collides with or obscures footer content, contact info, legal text, payment badges, or the Back to Top button
        isAtFooter = footerRect.top <= (window.innerHeight - 20);
      }

      if (isPastDesc && !isAtFooter) {
        bar.classList.add('visible');
        document.body.classList.add('sticky-bar-visible');
      } else {
        bar.classList.remove('visible');
        document.body.classList.remove('sticky-bar-visible');
      }
      ticking = false;
    };

    window.addEventListener('scroll', () => {
      if (!ticking) {
        window.requestAnimationFrame(checkScroll);
        ticking = true;
      }
    }, { passive: true });

    window.addEventListener('resize', () => {
      if (!ticking) {
        window.requestAnimationFrame(checkScroll);
        ticking = true;
      }
    }, { passive: true });

    // Initial check in case user loaded the page already scrolled
    setTimeout(checkScroll, 250);
  }

  // Render Related Products Carousel / Grid
  function renderRelatedProducts() {
    const container = document.getElementById('pdpRelatedGrid');
    if (!container || !currentProduct) return;

    // Pick 4 products in same category or bestsellers
    const related = window.CovertokProducts.filter(p => p.id !== currentProduct.id && (p.category === currentProduct.category || p.is_bestseller)).slice(0, 4);

    container.innerHTML = related.map(p => {
      const hasC = p.colors && p.colors.length >= 1;
      const initialImg = p.primary_image || (hasC ? p.colors[0].image : '');

      let badgeHtml = '';
      if (p.discount_percent >= 10) {
        badgeHtml = `<span class="luxury-card-tag">-${p.discount_percent}%</span>`;
      }

      const priceFormatted = `₹${Math.round(p.price).toLocaleString('en-IN')}`;
      const origPriceFormatted = p.original_price && p.original_price > p.price 
        ? `₹${Math.round(p.original_price).toLocaleString('en-IN')}`
        : '';

      // Color Swatches Palette: Show for all products with colors (>= 1) so single-color items also show their luxury swatch
      let paletteHtml = '';
      if (p.colors && p.colors.length >= 1) {
        let displayColors = [...p.colors];
        let defaultIdx = 0;
        if (p.primary_image) {
          const cleanP = p.primary_image.split('?')[0];
          const match = p.colors.findIndex(c => ((c.image || c.img || '').split('?')[0]) === cleanP);
          if (match >= 0) defaultIdx = match;
        }
        if (defaultIdx > 0 && defaultIdx < displayColors.length) {
          const [activeC] = displayColors.splice(defaultIdx, 1);
          displayColors.unshift(activeC);
          defaultIdx = 0;
        }
        const visible = displayColors.slice(0, 3);
        const remaining = displayColors.length - 3;

        const dots = visible.map((c, i) => {
          const cImg = c.image || c.img || '';
          return `
            <span class="color-dot ${i === 0 ? 'active' : ''}" 
                  style="background-color: ${c.hex || c.value || '#18181B'};" 
                  title="${c.name}"
                  ${cImg ? `data-color-img="${cImg}"` : ''}></span>
          `;
        }).join('');
        const morePill = remaining > 0 ? `<a href="product.html?handle=${p.handle}" class="color-more-pill" onclick="event.stopPropagation();" style="text-decoration:none;">+${remaining}</a>` : '';
        paletteHtml = `
          <div class="product-color-palette" aria-label="Available Colors">
            ${dots}
            ${morePill}
          </div>
        `;
      }

      return `
        <div class="catalog-card" data-id="${p.id}">
          <div class="card-media-stage" onclick="window.location.href='product.html?handle=${p.handle}'" style="cursor: pointer;">
            <div class="card-badges-row">${badgeHtml}</div>
            <div class="card-img-wrap">
              <img src="${initialImg}" alt="${p.title}" class="card-main-img" id="relatedImg_${p.id}" loading="eager" onerror="if(this.src.endsWith('.webp')){this.src=this.src.replace(/\\.webp$/,'.png');}">
            </div>
          </div>
          <div class="card-body-wrap">
            <a href="product.html?handle=${p.handle}" class="card-product-title" title="${p.title}">
              ${p.title}
            </a>
            <div class="card-price-swatch-row">
              <div class="card-price-row">
                <span class="card-price-now">${priceFormatted}</span>
                ${origPriceFormatted ? `<span class="card-price-was">${origPriceFormatted}</span>` : ''}
              </div>
              ${paletteHtml}
            </div>
            <button type="button" class="card-add-btn" aria-label="Add ${p.title} to cart" onclick="event.stopPropagation(); window.CovertokStore && window.CovertokStore.addToCart({ id: '${p.id}', title: '${p.title.replace(/'/g, "\\'")}', price: ${p.price}, img: '${initialImg}', color: '${p.colors && p.colors[0] ? p.colors[0].name : ''}', qty: 1 });">
              <span>ADD TO CART</span>
            </button>
          </div>
        </div>
      `;
    }).join('');

    // Attach swatch switchers (click & mouseenter hover preview)
    container.querySelectorAll('.color-dot').forEach(dot => {
      const switchSwatch = (e) => {
        e.stopPropagation();
        const card = dot.closest('.catalog-card');
        if (!card) return;
        card.querySelectorAll('.color-dot').forEach(d => d.classList.remove('active'));
        dot.classList.add('active');
        const imgUrl = dot.getAttribute('data-color-img');
        const mainImg = card.querySelector('.card-main-img');
        if (imgUrl && mainImg && mainImg.src !== imgUrl && !mainImg.src.endsWith(imgUrl)) {
          mainImg.style.opacity = '0.4';
          mainImg.style.transition = 'opacity 0.12s ease';
          setTimeout(() => {
            mainImg.src = imgUrl;
            mainImg.style.opacity = '1';
          }, 60);
        }
      };
      dot.addEventListener('click', switchSwatch);
      dot.addEventListener('mouseenter', switchSwatch);
    });
  }

  // 3-Piece Combo Synchronization & Return Controller
  function setupComboSync(prod) {
    if (!prod) return;

    const STORAGE_KEY = 'covertok_custom_combo_slots';
    function getSlots() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          return {
            1: parsed[1] || null,
            2: parsed[2] || null,
            3: parsed[3] || null
          };
        }
      } catch(e) {}
      return { 1: null, 2: null, 3: null };
    }

    function saveSlots(slots) {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(slots));
      } catch(e) {}
    }

    // Determine if product is eligible for 3-piece combo (strictly items <= ₹799 across eligible categories)
    const prodPrice = Number(prod.price || 0);
    const cat = prod.category || '';
    const title = (prod.title || '').toLowerCase();
    let isEligible = false;
    let comboCatLabel = 'Accessory';
    let comboIcon = '';

    if (prodPrice > 0 && prodPrice <= 799) {
      if (cat === 'iphone-cases' || cat === 'mens-cover' || cat === 'womens-cover') {
        isEligible = true;
        comboCatLabel = 'Mobile Cover';
      } else if (cat === 'watchbands') {
        isEligible = true;
        if (title.includes('case') || title.includes('armor') || title.includes('protective')) {
          comboCatLabel = 'Watch Armor';
        } else {
          comboCatLabel = 'Watch Band';
        }
      } else if (cat === 'charger-covers') {
        isEligible = true;
        comboCatLabel = 'Charger Case';
      } else if (cat === 'airpod-covers') {
        isEligible = true;
        comboCatLabel = 'AirPod Case';
      } else if (cat === 'cover-charms' || cat === 'other-accessories') {
        isEligible = true;
        comboCatLabel = 'Accessory';
      }
    }

    const actionAddBtn = document.getElementById('pdpActionAddToComboBtn');
    const topAddBtn = document.getElementById('pdpTopAddToComboBtn');
    const comboOfferCard = document.getElementById('pdpComboOfferCard');
    if (comboOfferCard) {
      comboOfferCard.style.display = isEligible ? 'flex' : 'none';
    }

    function updateComboPdpUI() {
      const slots = getSlots();
      const inSlotKey = Object.keys(slots).find(k => slots[k] && String(slots[k].id) === String(prod.id));

      if (isEligible && actionAddBtn) {
        actionAddBtn.style.display = 'inline-flex';

        if (inSlotKey) {
          actionAddBtn.innerHTML = `<span><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#0A0A0C" stroke-width="2.5" style="vertical-align:-1px; margin-right:4px;"><polyline points="20 6 9 17 4 12"/></svg>In Your Combo (Slot ${inSlotKey}) • Tap to Remove</span>`;
          actionAddBtn.style.background = '#0A0A0A';
          actionAddBtn.style.color = '#FFFFFF';
          actionAddBtn.style.borderColor = '#0A0A0C';
        } else {
          actionAddBtn.innerHTML = `<span><svg width="12" height="12" viewBox="0 0 24 24" fill="#0A0A0C" stroke="none" style="vertical-align:-1px; margin-right:4px;"><line x1="12" y1="5" x2="12" y2="19" stroke="currentColor" stroke-width="2.5"/><line x1="5" y1="12" x2="19" y2="12" stroke="currentColor" stroke-width="2.5"/></svg>Add to 3-Piece Combo • ₹1,199 Deal</span>`;
          actionAddBtn.style.background = '#FFFFFF';
          actionAddBtn.style.color = '#0A0A0A';
          actionAddBtn.style.borderColor = '#0A0A0C';
        }
      } else if (actionAddBtn) {
        actionAddBtn.style.display = 'none';
      }
    }

    function toggleComboSelection() {
      const slots = getSlots();
      const inSlotKey = Object.keys(slots).find(k => slots[k] && String(slots[k].id) === String(prod.id));

      if (inSlotKey) {
        slots[inSlotKey] = null;
        saveSlots(slots);
        updateComboPdpUI();
        if (window.showToast) window.showToast(`Removed from Combo Slot ${inSlotKey}`, 'trash');
        return;
      }

      let emptySlot = null;
      if (!slots[1]) emptySlot = 1;
      else if (!slots[2]) emptySlot = 2;
      else if (!slots[3]) emptySlot = 3;

      if (!emptySlot) {
        if (window.showToast) {
          window.showToast('All 3 combo slots are filled! Visit Combo Studio to swap.', 'trash');
        } else {
          alert('All 3 combo slots are filled! Go back to Combo Studio to remove an item first.');
        }
        return;
      }

      slots[emptySlot] = {
        id: prod.id,
        title: prod.title,
        price: prod.price,
        original_price: prod.original_price || prod.price,
        image: prod.primary_image || (prod.images && prod.images[0]) || 'assets/phone_cream.webp',
        category: prod.category,
        category_label: comboCatLabel,
        category_icon: comboIcon
      };

      saveSlots(slots);
      updateComboPdpUI();
      if (window.showToast) {
        window.showToast(`Added "${prod.title.slice(0, 24)}..." to Slot ${emptySlot}!`, 'bag');
      }
    }

    if (actionAddBtn) actionAddBtn.onclick = toggleComboSelection;
    if (topAddBtn) topAddBtn.onclick = toggleComboSelection;

    updateComboPdpUI();
  }

  window.initPDP = initPDP;

  if (document.readyState === 'interactive' || document.readyState === 'complete') {
    initPDP();
  } else {
    document.addEventListener('DOMContentLoaded', initPDP);
  }
})();
