const ar=document.documentElement.lang==='ar';
const contact=document.querySelector('.contactBtn'),box=document.querySelector('.contactBox');
function dock(){contact.parentElement.classList.toggle('dockedPair',scrollY>85)}
dock();addEventListener('scroll',dock,{passive:true});
contact.onclick=()=>box.showModal();box.querySelector('[data-dismiss]').onclick=()=>box.close();
const rail=document.querySelector('.rail');
if(rail){
 const slides=[...rail.children],back=document.querySelector('[data-back]'),next=document.querySelector('[data-forward]');
 let index=0,last=0;
 function select(i){slides.forEach((s,n)=>s.classList.toggle('active',n===i));index=i;back.disabled=i===0;next.disabled=i===slides.length-1;document.querySelector('.railbuttons output').textContent=(i+1)+' / '+slides.length}
 function move(i){if(i<0||i>=slides.length)return;const rect=slides[i].getBoundingClientRect(),bounds=rail.getBoundingClientRect();rail.scrollBy({left:rect.left+rect.width/2-bounds.left-bounds.width/2,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'})}
 rail.onscroll=()=>{const mid=rail.getBoundingClientRect().left+rail.clientWidth/2;const distances=slides.map(s=>Math.abs(s.getBoundingClientRect().left+s.offsetWidth/2-mid));select(distances.indexOf(Math.min(...distances)))};
 back.onclick=()=>move(index-1);next.onclick=()=>move(index+1);
 rail.addEventListener('wheel',e=>{if(Math.abs(e.deltaY)<Math.abs(e.deltaX)||!e.deltaY)return;const i=index+Math.sign(e.deltaY);if(i<0||i>=slides.length)return;e.preventDefault();if(Date.now()-last>420){move(i);last=Date.now()}},{passive:false});
 rail.onkeydown=e=>{if(!['ArrowLeft','ArrowRight'].includes(e.key))return;e.preventDefault();move(index+(e.key==='ArrowRight'?1:-1)*(ar?-1:1))};
 select(0)
}
const pause=document.querySelector('#pause');if(pause)pause.onclick=()=>{const stopped=document.querySelector('.film').classList.toggle('paused');pause.textContent=stopped?pause.dataset.play:pause.dataset.pause;pause.setAttribute('aria-pressed',stopped)};
const kind=document.querySelector('#kind');
if(kind){
 function filter(){
  let count=0;
  for(const card of document.querySelectorAll('[data-kind]')){
   card.hidden=Boolean(kind.value && card.dataset.kind!==kind.value);
   if(!card.hidden)count++;
  }
  document.querySelector('.result').textContent=ar?'عدد المشروعات المعروضة: '+count:count+' projects shown';
 }
 kind.onchange=filter;filter();
}
