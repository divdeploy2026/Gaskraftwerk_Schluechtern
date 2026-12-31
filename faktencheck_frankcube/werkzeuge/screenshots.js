const {chromium}=require('playwright');const fs=require('fs');
const seed=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const URL={"Start":"","Kraftwerk Schlüchtern":"kraftwerk-schluechtern","Faktencheck":"faktencheck","Rechenzentrum Birstein":"rechenzentrum-birstein","Chancen":"chancen","Kritik":"kritik","Mitmachen":"mitmachen","Aktuelles":"aktuelles"};
const HINT={P018:'Die nächsten zehn',P051:'Höchstens 10.000 m³',P004:'Rund 60 % Windkraft der Region, 5 %',P005:'Darum ist sein Anteil auf höchstens',P054:'200 MVA Anschlussleistung',P055:'Der Gasanteil ist auf höchstens 35',P060:'Offenes als Tatsache',P061:'Die Halbwahrheit',P062:'Selektive Wahrnehmung'};
const IMG={P063:'img[alt*="Kraftwerk Schlüchtern, fünf Fakten"]'};
function kandidaten(p){if(HINT[p.id])return [HINT[p.id]];const a=p.aussage;const q=[...a.matchAll(/„([^“]+)“/g)].map(m=>m[1]);const c=[];
 if(p.fiktion){const w=p.fiktion.replace(/[„“"]/g,'').split(/\s+/);c.push(w.slice(0,6).join(' '))}
 for(const s of (q.length?q:[a])){const w=s.replace(/[„“"]/g,'').split(/\s+/);c.push(w.slice(0,8).join(' '));c.push(w.slice(0,5).join(' '));}
 return c.filter(x=>x.length>6)}
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:900},deviceScaleFactor:2});
const res={};let cur=null;
for(const p of seed.punkte){
 if(p.bereich==='Bild Fiktion/Wirklichkeit'||p.id==='P028'){res[p.id]={bild:1};continue}
 const u='https://frankcube.de/'+URL[p.seite];
 if(cur!==u){await pg.goto(u,{waitUntil:'networkidle'});cur=u}
 await pg.evaluate(()=>{document.querySelectorAll('[data-fcmark]').forEach(e=>{e.style.cssText=e.dataset.fcmark;delete e.dataset.fcmark})});
 let box=null,hit=null;
 const cands=IMG[p.id]?[null]:kandidaten(p);
 for(const k of cands){
  box=await pg.evaluate(([k,sel])=>{const norm=s=>s.replace(/\s+/g,' ').replace(/[„“”"]/g,'').trim().toLowerCase();
   let E;
   if(sel){E=document.querySelector(sel);if(!E)return null}
   else{const K=norm(k);const els=[...document.querySelectorAll('body *')].filter(e=>!['SCRIPT','STYLE','NOSCRIPT'].includes(e.tagName)&&e.offsetHeight>0&&norm(e.textContent).includes(K));
    if(!els.length)return null;E=els.reduce((a,c)=>a.contains(c)?c:a);
    while(getComputedStyle(E).display.startsWith('inline')&&E.parentElement)E=E.parentElement;
    const hh=E.closest('h2,h3,h4');if(hh){E=hh;let y=E;while(y.parentElement&&y.parentElement.offsetHeight<E.offsetHeight*2.2)y=y.parentElement;if(y.parentElement&&y.parentElement.offsetHeight<1200)E=y.parentElement;}
    // Fiktion/Fakt-Karte oder Methoden-Karte
    let x=E;for(let i=0;i<6&&x.parentElement;i++){x=x.parentElement;const t=x.textContent;if(x.offsetHeight>520)break;
      if((/FAKT IST/i.test(t)&&/AUSSAGE/i.test(t))||false){E=x;break}}}
   E.dataset.fcmark=E.style.cssText;E.style.outline='4px solid #f2b705';E.style.outlineOffset='4px';E.style.background='rgba(255,224,102,.28)';E.style.borderRadius='4px';
   E.scrollIntoView({block:'center'});
   // Inhaltsspalte
   let col=E;while(col.parentElement&&col.getBoundingClientRect().width<560)col=col.parentElement;
   const r=E.getBoundingClientRect(),c=col.getBoundingClientRect();
   const top=r.top-110,bot=r.bottom+45;
   return {x:Math.min(c.left,r.left)-12,y:top+scrollY,w:Math.max(c.width,r.width)+24,h:Math.min(bot-top,1100)}},[k,IMG[p.id]]);
  if(box){hit=k||'Bild';break}}
 if(box){await pg.waitForTimeout(120);const clip={x:Math.max(0,box.x),y:Math.max(0,box.y),width:Math.min(1280-Math.max(0,box.x),box.w),height:box.h};
  await pg.screenshot({path:`${out}/${p.id}.png`,clip,fullPage:true});res[p.id]={treffer:hit,h:Math.round(box.h)}}
 else res[p.id]=null;
 console.log(p.id,res[p.id]?('OK '+res[p.id].h):'---');}
fs.writeFileSync(out+'/_ergebnis.json',JSON.stringify(res,null,1));await b.close()})();
