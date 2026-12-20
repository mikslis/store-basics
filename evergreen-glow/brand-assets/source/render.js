const { chromium } = require('playwright');
const path = require('path');
const jobs = [['logo-header',1120,200,true],['logo-on-ivory',1200,300,true],['logo-on-evergreen',1200,300],['logo-mark-square',800,800],['hero-banner',2880,1440],
 ['tile-christmas-lighting',1200,1200],['tile-tree-decor',1200,1200],['tile-gifts-personalized',1200,1200],['tile-cozy-novelty',1200,1200],
 ['product-photo-template',2048,2048],['product-photo-template-guide',2048,2048]];
(async()=>{ const b=await chromium.launch(); 
 for (const [n,w,h,t] of jobs){ const p=await b.newPage({viewport:{width:w,height:h}});
  await p.goto('file://'+path.resolve(n+'.html')); await p.evaluate(()=>document.fonts.ready);
  await p.screenshot({path:`out/${n}.png`, omitBackground:!!t}); await p.close(); }
 await b.close(); })();
