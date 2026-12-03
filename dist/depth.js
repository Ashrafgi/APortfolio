(()=>{
 const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const track=document.querySelector('.archiveTrack');
 if(track){
  const slides=[...track.children],prev=document.querySelector('[data-earlier]'),next=document.querySelector('[data-later]'),status=document.querySelector('.archiveControls output');
  let index=0;
  function distance(slide){const box=slide.getBoundingClientRect(),frame=track.getBoundingClientRect();return box.left+box.width/2-frame.left-frame.width/2}
  function paint(){
   let nearest=Infinity;
   slides.forEach((slide,i)=>{const d=Math.abs(distance(slide))/slide.offsetWidth;
    slide.style.transform='scale('+Math.max(.52,1-d*.20)+')';slide.style.filter='blur('+Math.min(6,d*1.8)+'px)';
    if(d<nearest){nearest=d;index=i}
   });
   prev.disabled=index===0;next.disabled=index===slides.length-1;
   const counter=(index+1)+' / '+slides.length;if(status.value!==counter)status.value=counter;
  }
  function move(i,instant=false){if(slides[i])track.scrollBy({left:distance(slides[i]),behavior:instant||reduce?'instant':'smooth'})}
  prev.onclick=()=>move(index-1);next.onclick=()=>move(index+1);
  track.onkeydown=e=>{if(!['ArrowLeft','ArrowRight'].includes(e.key))return;e.preventDefault();move(index+(e.key==='ArrowRight'?1:-1)*(document.dir==='rtl'?-1:1))};
  let wheelAt=0;
  track.addEventListener('wheel',event=>{
   if(event.ctrlKey||Math.abs(event.deltaX)>=Math.abs(event.deltaY))return;
   const target=index+Math.sign(event.deltaY);if(!slides[target])return;
   event.preventDefault();
   if(Date.now()-wheelAt>430){move(target);wheelAt=Date.now()}
  },{passive:false});
  track.onfocusin=e=>{if(slides.includes(e.target))move(slides.indexOf(e.target))};
  track.onscroll=paint;addEventListener('resize',paint);move(Math.floor(slides.length/2),true);paint();
 }
 const home=document.querySelector('.landing');
 if(home){
  const dock=()=>home.classList.toggle('logoDocked',scrollY>16);
  dock();addEventListener('scroll',dock,{passive:true});
 }
 const hero=document.querySelector('.hero');
 if(!hero||reduce)return;
 const faces=document.documentElement.lang==='ar'
  ? ['Camel','Amiri','Plex Arabic','Reem Kufi','Alexandria']
  : ['Manrope','Georgia','Reem Kufi','Courier New','Alexandria'];
 async function cycle(){
  await Promise.all(faces.map(face=>document.fonts.load('1em "'+face+'"')));
  await document.fonts.ready;
  const heading=hero.querySelector('h1');
  const original=document.createElement('span');original.className='headlineBase';
  original.append(...heading.childNodes);heading.append(original);
  const overlay=original.cloneNode(true);overlay.className='headlineInk';overlay.setAttribute('aria-hidden','true');heading.append(overlay);
  original.style.opacity='0';
  try{
   for(const face of faces){
    overlay.style.setProperty('--opening-font','"'+face+'"');
    overlay.style.transform='none';
    const ratio=Math.min(1,original.offsetHeight/overlay.offsetHeight,original.offsetWidth/overlay.scrollWidth);
    overlay.style.transform='scale('+ratio+')';
    await new Promise(done=>setTimeout(done,160));
   }
  }finally{overlay.remove();original.style.opacity=''}
 }
 cycle().catch(()=>{});
})();
