(() => {
 const btn = document.querySelector('#palette'), root = document.documentElement;
 if(!btn) return;
 btn.hidden=false;
 const refresh = () => {
   const night = root.dataset.theme==='night';
   btn.setAttribute('aria-pressed',String(night));
   btn.title = night ? 'Switch to light mode' : 'Switch to dark mode';
   document.querySelector('meta[name="theme-color"]')?.setAttribute('content',night?'#050a13':'#071e49');
 };
 btn.onclick=()=>{
   const next=root.dataset.theme==='night'?'day':'night';
   root.dataset.theme=next;
   try { localStorage.setItem('kavrix.palette',next); } catch {}
   refresh();
 };
 refresh();
})();
(() => {
 const menu = document.querySelector('#menu'), nav = document.querySelector('nav');
 function setMenu(open){
   menu.setAttribute('aria-expanded',String(open));
   nav.classList.toggle('open',open);
 }
 menu.onclick=()=>setMenu(!nav.classList.contains('open'));
 document.addEventListener('click', e=>{if(nav.classList.contains('open')&&!menu.contains(e.target))setMenu(false)});
 document.addEventListener('focusin',e=>{if(!e.target.closest('header'))setMenu(false)});
 document.addEventListener('keydown',e=>{
   if(e.key==='Escape'&&nav.classList.contains('open')){setMenu(false);menu.focus()}
 });
 if(!document.querySelector('#work'))return;
 const filters=[...document.querySelectorAll('[data-filter]')],projects=[...document.querySelectorAll('[data-kind]')];
 filters.forEach(btn=>btn.onclick=()=>{
   filters.forEach(b=>b.setAttribute('aria-pressed',String(btn===b)));
   const kind=btn.dataset.filter;
   projects.forEach(p=>p.hidden=kind!=='all'&&p.dataset.kind!==kind);
   document.querySelector('#count').textContent=projects.filter(p=>!p.hidden).length+' projects shown';
 });
 // Legacy bookmarks lead to the closest retained section.
 const aliases={showreel:'founder','film-title':'founder','signature-film':'founder','motion-toggle':'founder'};
 function resolve(){
   const key=location.hash.slice(1);
   if(Object.prototype.hasOwnProperty.call(aliases,key)) document.getElementById(aliases[key]).scrollIntoView();
 }
 window.addEventListener('hashchange',resolve);resolve();
 const hero=document.querySelector('.hero'),light=document.querySelector('.light');
 const motion=matchMedia('(prefers-reduced-motion: no-preference) and (pointer:fine)');
 if(!document.documentElement.classList.contains('lite')){
   hero.addEventListener('pointermove',e=>{
     if(!motion.matches)return;
     const rect=hero.getBoundingClientRect();
     light.style.transform='translate3d('+((e.clientX/rect.width-.5)*16)+'px,'+(((e.clientY-rect.top)/rect.height-.5)*12)+'px,0)';
   });
   hero.onpointerleave=()=>light.style.transform='';
 }
})();
