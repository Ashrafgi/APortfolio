(()=>{
 const arabic=document.documentElement.lang==='ar';
 const reduced=matchMedia('(prefers-reduced-motion:reduce)').matches;
 const quotes=arabic?['في زحامِ الصورِ يُفتقدُ المعنى.','لِلْخَيَالِ هَنْدَسَةٌ، وَلِلْمَعْنَى مَلَامِحُ.','العينُ تفهم قبل النطق أحيانًا.','ما ضاق معنىً إلا وسعه فنٌ.','لكلِّ فكرةٍ ملامحُها.','وللصورةِ فصاحةٌ لا تُنطق.']:['In a crowd of images, meaning goes missing.','Imagination has its geometry, and meaning its contours.','Sometimes the eye understands before a word is spoken.','Art makes room for meaning when words feel too narrow.','Every idea has a face of its own.','An image has an eloquence that needs no voice.'];
 const anchor=document.querySelector('.noteAnchor');
 if(anchor){
  let last=-1;try{last=Number(sessionStorage.getItem('lastSketch')??-1)}catch{}
  let current=last<0?Math.floor(Math.random()*quotes.length):(last+1+Math.floor(Math.random()*(quotes.length-1)))%quotes.length;
  try{sessionStorage.setItem('lastSketch',String(current))}catch{}
  anchor.querySelector('p').textContent=quotes[current];
  const hero=anchor.closest('.hero'),timeline=hero.nextElementSibling;
  if(timeline?.classList.contains('timeline')&&!reduced){
   timeline.classList.add('afterNote');
   let travel=0;
   function place(){
    const note=anchor.firstElementChild.getBoundingClientRect(),heading=timeline.querySelector('h2').getBoundingClientRect();
    const stop=innerWidth<=760?heading.top-18:heading.bottom;
    const limit=Math.max(0,stop-(note.bottom-travel)-6);
    travel=Math.min(limit,Math.max(0,-hero.getBoundingClientRect().top+70)*.72);
    anchor.style.setProperty('--travel',travel+'px');
   }
   addEventListener('scroll',place,{passive:true});addEventListener('resize',place);document.fonts.ready.then(place);place();
  }
 }
 const list=document.querySelector('.partnerRail');
 if(list){const rest=[...list.children].slice(2);for(let i=rest.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[rest[i],rest[j]]=[rest[j],rest[i]]}list.append(...rest)}
 const glass=document.querySelector('.contactBox');
 glass.addEventListener('click',e=>{if(e.target!==glass)return;const b=glass.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)glass.close()});
 const word=document.querySelector('.closingWord'),words=arabic?['له معنى.','احترافيًا.','مبتكرًا.','مختلفًا.']:['meaningful.','professional.','creative.','different.'];
 if(word&&!reduced){let index=0,timer;new IntersectionObserver(([entry])=>{clearInterval(timer);if(entry.isIntersecting)timer=setInterval(()=>word.textContent=words[++index%words.length],1000)}).observe(word.closest('footer'))}
 const gallery=document.querySelector('.stackGallery');
 if(gallery){gallery.querySelectorAll('img').forEach(img=>img.draggable=false);for(const event of ['dragstart','contextmenu'])gallery.addEventListener(event,e=>e.preventDefault())}
 if(!reduced){const observer=new IntersectionObserver(entries=>{for(const entry of entries)entry.target.classList.toggle('workInView',entry.isIntersecting)},{threshold:.06});document.querySelectorAll('.grid .card,.picks>a').forEach(el=>observer.observe(el))}
 const grids=[...document.querySelectorAll('.section:has(>.grid),.section:has(>.picks),.products')];
 function fade(){for(const el of grids){el.style.setProperty('--gridAlpha',Math.max(0,Math.min(.8,(el.getBoundingClientRect().top+150)/300)))}}
 if(grids.length){addEventListener('scroll',fade,{passive:true});fade()}
})();
