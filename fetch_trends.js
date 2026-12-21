// Pulls 5 years of weekly Google Trends data (India) for each search term.
// How to use: open https://trends.google.com/trends/explore?geo=IN in a browser,
// open the developer console, paste this file and press Enter.
// It prints JSON in the same shape as data/trends_raw.json.

async function series(keyword) {
  const req = { comparisonItem: [{ keyword, geo: 'IN', time: 'today 5-y' }], category: 0, property: '' };
  const r1 = await fetch('/trends/api/explore?hl=en-US&tz=-330&req=' + encodeURIComponent(JSON.stringify(req)));
  const t1 = await r1.text();
  const widget = JSON.parse(t1.slice(t1.indexOf('{'))).widgets.find(w => w.id === 'TIMESERIES');
  const r2 = await fetch('/trends/api/widgetdata/multiline?hl=en-US&tz=-330&req=' +
    encodeURIComponent(JSON.stringify(widget.request)) + '&token=' + widget.token);
  const t2 = await r2.text();
  return JSON.parse(t2.slice(t2.indexOf('{'))).default.timelineData.map(p => [+p.time, p.value[0]]);
}

const terms = ['smartphone', 'smartwatch', 'earbuds', 'laptop', 'smart tv', 'air fryer', 'washing machine',
  'refrigerator', 'mixer grinder', 'saree', 'kurta', 'sneakers', 'lehenga', 'diya', 'home decor',
  'gift hamper', 'dry fruits', 'perfume', 'lipstick', 'toys', 'jewellery', 'cookware'];

const out = {};
for (const term of terms) {
  out[term] = await series(term);
  console.log('got', term);
  await new Promise(r => setTimeout(r, 3500)); // wait between requests so Google doesn't block us
}
const first = out[terms[0]].map(p => p[0]);
console.log(JSON.stringify({
  start: first[0], step: first[1] - first[0], n: first.length,
  v: Object.fromEntries(terms.map(t => [t, out[t].map(p => p[1]).join(',')]))
}));
