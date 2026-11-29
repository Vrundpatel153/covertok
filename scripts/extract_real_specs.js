const fs = require('fs');

let code = fs.readFileSync('assets/products_data.js', 'utf8');

const sandbox = { window: {} };
const fn = new Function('window', code + '; return window.CovertokProducts;');
const products = fn(sandbox.window);

console.log('Total products:', products.length);

const mobileCovers = products.filter(p => p.category === 'iphone-cases');
console.log('Mobile covers (iphone-cases):', mobileCovers.length);

const result = {};
mobileCovers.forEach(p => {
  result[p.handle] = {
    handle: p.handle,
    title: p.title,
    badge: p.badge || (p.is_bestseller ? 'BESTSELLER' : (p.is_new ? 'NEW ARRIVAL' : 'SIGNATURE SERIES')),
    specs: p.specs || {},
    features: p.features || [],
    description: p.description || '',
    subtitle: p.subtitle || ''
  };
});

fs.writeFileSync('scripts/extracted_mobile_covers.json', JSON.stringify(result, null, 2), 'utf8');
console.log('Saved to scripts/extracted_mobile_covers.json');
