document.documentElement.classList.add('js');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
/* loader */
const loader=document.getElementById('loader');
function killLoader(){ if(!loader||loader.dataset.done)return; loader.dataset.done=1; loader.classList.add('open');
  setTimeout(()=>{loader.style.transition='opacity .7s';loader.style.opacity='0';setTimeout(()=>loader.remove(),750);heroIntro();},reduced?0:650); }
if(loader){ setTimeout(killLoader, reduced?50:1400); setTimeout(killLoader,3200);
  const sk=document.getElementById('skip'); if(sk)sk.onclick=killLoader; }
/* lenis + gsap */
let lenis=null;
if(!reduced && window.Lenis){ lenis=new Lenis({lerp:.09,smoothWheel:true});
  function raf(t){lenis.raf(t);requestAnimationFrame(raf)} requestAnimationFrame(raf);
  if(window.ScrollTrigger){ lenis.on('scroll',ScrollTrigger.update); } }
if(window.gsap && window.ScrollTrigger) gsap.registerPlugin(ScrollTrigger);
/* hero intro */
function heroIntro(){ if(!window.gsap||reduced)return;
  gsap.fromTo('.hero h1 .line>span,.ihero h1',{yPercent:110},{yPercent:0,duration:1.15,stagger:.1,ease:'expo.out'}); }
/* header hide/solid */
const header=document.querySelector('header'); let lastY=0;
function onScroll(){ const y=scrollY; if(!header)return;
  header.classList.toggle('solid',y>window.innerHeight*.72);
  if(y>lastY&&y>420&&!document.getElementById('menu')?.classList.contains('open'))header.classList.add('hide');else header.classList.remove('hide');
  lastY=y; }
addEventListener('scroll',onScroll,{passive:true}); onScroll();
/* menu bay-plan */
const menu=document.getElementById('menu');
function setMenu(open){ if(!menu)return; menu.classList.toggle('open',open);
  document.body.style.overflow=open?'hidden':''; if(lenis){open?lenis.stop():lenis.start();}
  if(open&&window.gsap&&!reduced)gsap.fromTo('#menu .bay, #mindex a',{y:36,opacity:0},{y:0,opacity:1,duration:.8,stagger:.05,ease:'expo.out',delay:.25}); }
const mb=document.getElementById('menuBtn'), mc=document.getElementById('menuClose');
if(mb)mb.onclick=()=>setMenu(true); if(mc)mc.onclick=()=>setMenu(false);
addEventListener('keydown',e=>{if(e.key==='Escape')setMenu(false)});
document.querySelectorAll('[data-sync]').forEach(el=>{
  const key=el.dataset.sync;
  el.addEventListener('mouseenter',()=>document.querySelectorAll(`[data-sync="${key}"]`).forEach(x=>x.classList.add('hot')));
  el.addEventListener('mouseleave',()=>document.querySelectorAll(`[data-sync="${key}"]`).forEach(x=>x.classList.remove('hot')));
});
/* curtain transitions */
const curtain=document.getElementById('curtain');
document.querySelectorAll('a[href$=".html"]').forEach(a=>{
  a.addEventListener('click',e=>{ const href=a.getAttribute('href');
    if(!curtain||reduced||e.metaKey||e.ctrlKey||href===location.pathname.split('/').pop())return;
    e.preventDefault(); setMenu(false);
    if(window.gsap){ gsap.timeline({onComplete:()=>location.href=href})
      .set(curtain,{transformOrigin:'bottom'}).to(curtain,{scaleY:1,duration:.65,ease:'power4.inOut'})
      .to({},{duration:.15}); }
    else location.href=href; }); });
/* hero slideshow + index */
const slides=[...document.querySelectorAll('.slide')], rows=[...document.querySelectorAll('.irow')];
if(slides.length){ let cur=0,timer=null; const DUR=5200;
  function show(i){ cur=(i+slides.length)%slides.length;
    slides.forEach((s,k)=>s.classList.toggle('on',k===cur));
    rows.forEach((r,k)=>{ r.classList.toggle('on',k===cur);
      const p=r.querySelector('.prog'); if(p){p.style.transition='none';p.style.width='0';
        if(k===cur&&!reduced)requestAnimationFrame(()=>{p.style.transition=`width ${DUR}ms linear`;p.style.width='100%';});} }); }
  function play(){ clearInterval(timer); if(!reduced)timer=setInterval(()=>show(cur+1),DUR); }
  rows.forEach((r,k)=>r.onclick=()=>{show(k);play();}); show(0); play(); }
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
/* counters */
const cio=new IntersectionObserver(es=>es.forEach(e=>{ if(!e.isIntersecting)return; cio.unobserve(e.target);
  const el=e.target,end=parseFloat(el.dataset.count),dec=el.dataset.dec?1:0,t0=performance.now();
  (function tick(t){ const p=reduced?1:Math.min(1,(t-t0)/1700),v=end*(1-Math.pow(1-p,3));
    el.textContent=dec?v.toFixed(1):Math.round(v).toLocaleString('en-US');
    if(p<1)requestAnimationFrame(tick); })(t0); }),{threshold:.4});
document.querySelectorAll('[data-count]').forEach(el=>cio.observe(el));
/* tabs */
const tabs=[...document.querySelectorAll('.tab')];
if(tabs.length){ const stage=document.getElementById('tabStage');
  tabs.forEach(t=>t.onclick=()=>{ tabs.forEach(x=>x.classList.toggle('on',x===t));
    const d=JSON.parse(t.dataset.tab);
    stage.querySelector('.panel').className='panel '+d.cls;
    stage.querySelector('.pnum').textContent=d.num;
    stage.querySelector('.pword').innerHTML=d.word;
    stage.querySelector('.tabcopy h3').innerHTML=d.title;
    stage.querySelector('.tabcopy p').textContent=d.body;
    stage.querySelector('.tabcopy .xlink').href=d.href;
    if(window.gsap&&!reduced)gsap.fromTo(stage,{opacity:.35,y:14},{opacity:1,y:0,duration:.7,ease:'expo.out'}); }); }
/* pinned expansion scrub */
const pinImg=document.getElementById('pinImg');
if(pinImg&&window.gsap&&window.ScrollTrigger&&!reduced){
  gsap.timeline({scrollTrigger:{trigger:'#pinWrap',start:'top top',end:'+=180%',scrub:1,pin:true,anticipatePin:1}})
    .to('#pinHead',{opacity:0,y:-40,duration:.25},0)
    .to(pinImg,{width:'100%',height:'86svh',aspectRatio:'auto',duration:1,ease:'none'},0)
    .to('#pinMeta',{opacity:1,y:0,duration:.35},.65);
} else if(pinImg){ pinImg.style.width='100%'; const m=document.getElementById('pinMeta'); if(m)m.style.opacity=1; }
/* philosophy parallax */
if(window.gsap&&window.ScrollTrigger&&!reduced)
  document.querySelectorAll('.philo .panel').forEach(p=>gsap.fromTo(p,{yPercent:-8,scale:1.15},{yPercent:8,scale:1.15,ease:'none',
    scrollTrigger:{trigger:p.parentElement,start:'top bottom',end:'bottom top',scrub:1}}));
/* carousel */
const car=document.querySelector('.car');
if(car){ const cs=[...car.querySelectorAll('.cslide')]; let ci=0;
  const cnt=car.querySelector('.cnt');
  function cshow(i){ ci=(i+cs.length)%cs.length; cs.forEach((s,k)=>s.classList.toggle('on',k===ci));
    if(cnt)cnt.textContent=String(ci+1).padStart(2,'0')+' / '+String(cs.length).padStart(2,'0'); }
  car.querySelector('.prev').onclick=()=>cshow(ci-1);
  car.querySelector('.next').onclick=()=>cshow(ci+1); cshow(0);
  if(!reduced)setInterval(()=>cshow(ci+1),7000); }
/* accordion */
document.querySelectorAll('.accitem').forEach(item=>{
  const btn=item.querySelector('.accbtn'),body=item.querySelector('.accbody');
  btn.onclick=()=>{ const open=item.classList.contains('open');
    document.querySelectorAll('.accitem.open').forEach(o=>{o.classList.remove('open');o.querySelector('.accbody').style.maxHeight='0';});
    if(!open){item.classList.add('open');body.style.maxHeight=body.scrollHeight+'px';} }; });
/* view badge follower */
const badge=document.getElementById('viewBadge');
if(badge&&matchMedia('(hover:hover)').matches){
  addEventListener('mousemove',e=>{badge.style.left=e.clientX+'px';badge.style.top=e.clientY+'px';});
  document.querySelectorAll('[data-view]').forEach(el=>{
    el.addEventListener('mouseenter',()=>badge.classList.add('on'));
    el.addEventListener('mouseleave',()=>badge.classList.remove('on')); }); }
/* booking form -> messenger/call summary */
const form=document.getElementById('bookForm');
if(form)form.addEventListener('submit',e=>{ e.preventDefault();
  const fd=new FormData(form);
  const msg=`Hi Auto RR! I want to book: ${fd.get('service')||'Paint inspection'} for my ${fd.get('vehicle')||'car'} (${fd.get('name')||''}, ${fd.get('phone')||''}). Preferred: ${fd.get('date')||'flexible'}. ${fd.get('notes')||''}`;
  const out=document.getElementById('formOut');
  out.innerHTML=`Your request is ready — send it in one tap: <a class="xlink" target="_blank" rel="noopener" href="https://m.me/AutoRRcarwash">Message on Facebook →</a> or call <a class="xlink" href="tel:+639173215962">0917 321 5962</a><br><span class="note">“${msg}”</span>`;
  out.scrollIntoView({behavior:reduced?'auto':'smooth',block:'center'}); });
const news=document.getElementById('newsForm');
if(news)news.addEventListener('submit',e=>{e.preventDefault();
  news.innerHTML='<span style="padding:14px 0">Follow the bay on <a href="https://www.facebook.com/AutoRRcarwash" target="_blank" rel="noopener" style="color:var(--tan)">Facebook →</a></span>';});

/* v2: tab image swap, video play only in view, image parallax */
document.querySelectorAll('.tab').forEach(t=>t.addEventListener('click',()=>{
  try{const d=JSON.parse(t.dataset.tab);const img=document.querySelector('#tabStage .panel .media');
  if(img&&d.img)img.src=d.img;}catch(e){}}));
const vio=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;
  if(e.isIntersecting){v.play&&v.play().catch(()=>{});}else{v.pause&&v.pause();}}),{threshold:.15});
document.querySelectorAll('video').forEach(v=>vio.observe(v));
if(window.gsap&&window.ScrollTrigger&&!reduced){
  document.querySelectorAll('.split .panel .media,.locgrid .panel .media,.bayvideo video').forEach(m=>{
    gsap.fromTo(m,{yPercent:-7},{yPercent:7,ease:'none',scrollTrigger:{trigger:m.closest('section,div'),start:'top bottom',end:'bottom top',scrub:1}});});
  gsap.utils.toArray('.card,.tcard,.wcard').forEach((c,i)=>{
    gsap.fromTo(c,{y:44,opacity:0},{y:0,opacity:1,duration:.9,delay:(i%3)*.08,ease:'expo.out',
      scrollTrigger:{trigger:c,start:'top 92%'}});});
}
