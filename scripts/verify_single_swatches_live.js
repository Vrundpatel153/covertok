const puppeteer = require('puppeteer');
const path = require('path');

async function safeGoto(page, url, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      console.log(`Navigating to ${url} (attempt ${i + 1})...`);
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 });
      return;
    } catch (e) {
      console.warn(`Attempt ${i + 1} failed: ${e.message}`);
      if (i === maxRetries - 1) throw e;
      await new Promise(r => setTimeout(r, 3000));
    }
  }
}

async function verify() {
  const artifactDir = "C:\\Users\\vrund\\.gemini\\antigravity\\brain\\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba";
  const chromePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";

  console.log("Launching visible Chrome...");
  const browser = await puppeteer.launch({
    executablePath: chromePath,
    headless: false,
    defaultViewport: { width: 412, height: 915, isMobile: true, hasTouch: true },
    args: ['--window-size=430,950', '--no-sandbox']
  });

  const page = await browser.newPage();
  
  // 1. Check exact user screenshot page: Soft Silicone Cover With-Lip Balm PDP related slider
  const targetUrl = 'https://covertok.vercel.app/product.html?handle=phone-cover-with-built-in-lip-balm-holder-copy-copy-6';
  await safeGoto(page, targetUrl);
  await new Promise(r => setTimeout(r, 4000));

  // Scroll down to related products
  await page.evaluate(() => {
    const el = document.getElementById('pdpRelatedSection') || document.getElementById('pdpRelatedGrid');
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
  await new Promise(r => setTimeout(r, 2000));

  // Check the swatches in the related grid
  const relatedResults = await page.evaluate(() => {
    const cards = Array.from(document.querySelectorAll('#pdpRelatedGrid .catalog-card'));
    return cards.map(c => {
      const title = c.querySelector('.card-product-title')?.innerText?.trim() || 'unknown';
      const palette = c.querySelector('.product-color-palette');
      const dots = palette ? Array.from(palette.querySelectorAll('.color-dot')).map(d => ({
        bg: d.style.backgroundColor,
        title: d.getAttribute('title'),
        active: d.classList.contains('active')
      })) : [];
      return { title, hasPalette: !!palette, dotsCount: dots.length, dots };
    });
  });

  console.log("PDP Related Cards Swatch Status:");
  relatedResults.forEach(r => {
    console.log(`- ${r.title}: palette=${r.hasPalette}, dots=${r.dotsCount}`, JSON.stringify(r.dots));
  });

  // Verify specifically the user's flagged item: Crystal Studded Luxe Case – Orange
  const crystalCard = relatedResults.find(r => r.title.toLowerCase().includes('crystal studded'));
  if (crystalCard) {
    console.log("Found Crystal Studded Luxe Case card in related products:");
    console.log(JSON.stringify(crystalCard, null, 2));
    if (crystalCard.hasPalette && crystalCard.dotsCount >= 1) {
      console.log("PASS: Crystal Studded Luxe Case successfully has its color dot!");
    } else {
      console.error("FAIL: Crystal Studded Luxe Case still missing color dot!");
    }
  }

  // Capture screenshot of related products section
  const pdpRelatedSnap = path.join(artifactDir, "live_pdp_related_swatches_verified.png");
  await page.screenshot({ path: pdpRelatedSnap, fullPage: false });
  console.log(`Saved screenshot to ${pdpRelatedSnap}`);

  // 2. Check collections page
  await safeGoto(page, 'https://covertok.vercel.app/collections.html');
  await new Promise(r => setTimeout(r, 4000));

  const collectionResults = await page.evaluate(() => {
    const cards = Array.from(document.querySelectorAll('.catalog-card'));
    return cards.map(c => {
      const title = c.querySelector('.card-product-title')?.innerText?.trim() || 'unknown';
      const palette = c.querySelector('.product-color-palette');
      const dots = palette ? Array.from(palette.querySelectorAll('.color-dot')).map(d => ({
        bg: d.style.backgroundColor,
        title: d.getAttribute('title')
      })) : [];
      return { title, hasPalette: !!palette, dotsCount: dots.length, dots };
    });
  });

  console.log(`Collections Grid: Total cards = ${collectionResults.length}`);
  const withoutPalette = collectionResults.filter(c => !c.hasPalette);
  console.log(`Cards without palette: ${withoutPalette.length}`);
  if (withoutPalette.length > 0) {
    withoutPalette.forEach(c => console.log("Missing palette:", c.title));
  } else {
    console.log("SUCCESS: 100% of collection cards have color palettes!");
  }

  const collectionsSnap = path.join(artifactDir, "live_collections_swatches_verified.png");
  await page.screenshot({ path: collectionsSnap, fullPage: false });
  console.log(`Saved screenshot to ${collectionsSnap}`);

  await browser.close();
  console.log("Verification finished successfully.");
}

verify().catch(err => {
  console.error("Verification failed:", err);
  process.exit(1);
});
