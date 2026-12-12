const { chromium } = require('playwright'); const path=require('path');
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:588,height:888},deviceScaleFactor:1});
  await p.goto('file://'+path.resolve('build_int/book.html')); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
  const res=await p.evaluate(()=>{
    const bad=[], shrunk=[]; const sizes=[[10.5,18.7],[10,17.6],[9.6,16.8],[9.2,16.2],[8.8,15.6]];
    document.querySelectorAll('.pg').forEach(pg=>{
      const w=pg.querySelector('.wrap'); if(!w||/title|toc|end|opener|blank/.test(pg.className)) return;
      const ok=()=>w.scrollHeight<=w.clientHeight+0.5 && [...w.querySelectorAll('.task,.qbox')].every(t=>t.scrollHeight<=t.clientHeight+0.5);
      let i=0; while(!ok()&&i<sizes.length-1){i++; pg.style.setProperty('--fs',sizes[i][0]+'pt'); pg.style.setProperty('--lh',sizes[i][1]+'pt');}
      if(i>0) shrunk.push([pg.dataset.n,sizes[i][0]]); if(!ok()) bad.push(pg.dataset.n);
    });
    return {bad,shrunk};
  });
  console.log(JSON.stringify(res));
  if(process.argv[2]==='pdf') await p.pdf({path:'build_int/book.pdf',width:'6.125in',height:'9.25in',printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
  const shots=(process.argv[3]||'').split(',').filter(Boolean);
  for(const n of shots){ const el=await p.$(`section[data-n="${n}"]`); await el.screenshot({path:`build_int/pg_${n}.png`}); }
  await b.close();
})();
