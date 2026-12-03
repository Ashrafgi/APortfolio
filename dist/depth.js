(()=>{
 const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const depth=document.querySelector('.depth');
 if(depth&&!reduce){
  depth.classList.add('fly');
  const stage=depth.firstElementChild, posters=[...stage.querySelectorAll('.posters a')],planes=[...stage.querySelectorAll('.planes i')];
  const lanes=[[-.49,-.18],[.46,.20],[.04,-.29],[-.42,.24],[.48,-.20],[-.06,.31]];
  function draw(){
   const rect=depth.getBoundingClientRect(),w=stage.clientWidth,h=stage.clientHeight;
   const progress=Math.min(1,Math.max(0,(parseFloat(getComputedStyle(stage).top)-rect.top)/(rect.height-h)));
   posters.forEach((a,i)=>{
    const phase=1.02-i*.23+progress*(posters.length-1)*.23;
    const visible=phase>0&&phase<1.28;
    a.style.visibility=visible?'visible':'hidden';a.tabIndex=visible?0:-1;if(!visible)return;
    const z=.24+Math.pow(phase,1.9)*1.44,[x,y]=lanes[i%lanes.length];
    a.style.transform='translate(-50%,-50%) translate('+x*w*z+'px,'+y*h*z+'px) scale('+z+')';
    a.style.zIndex=Math.round(phase*100);a.style.opacity=Math.min(1,phase*6,(1.28-phase)*6);
    a.style.filter='blur('+Math.max(0,phase-.96)*18+'px)';
   });
   planes.forEach((p,i)=>{const cycle=(progress*3+i/3)%1;p.style.transform='scale('+(.18+cycle*2.7)+')';p.style.opacity=Math.sin(Math.PI*cycle)*.75});
  }
  addEventListener('scroll',draw,{passive:true});addEventListener('resize',draw);draw();
 }
 const home=document.querySelector('.landing');
 if(home){
  const mark=home.querySelector('.mark');
  function locate(){const parent=mark.parentElement.getBoundingClientRect(),style=getComputedStyle(mark),width=mark.offsetWidth;
   const x=mark.offsetLeft+width/2,y=mark.offsetTop+mark.offsetHeight/2;
   mark.style.transform=scrollY>16?'none':'translate('+(innerWidth/2-x)+'px,'+(parent.bottom+(innerWidth<650?45:72)-y)+'px) scale('+(innerWidth<650?1.9:2.9)+')';
  }locate();requestAnimationFrame(()=>home.classList.add('motionReady'));addEventListener('scroll',locate,{passive:true});addEventListener('resize',locate);document.fonts.ready.then(locate)
 }
 if(reduce)return;
 const arabic=document.documentElement.lang==='ar';
 const nodes=document.querySelectorAll('.hero h1,.hero .kicker,.hero>div>p,.notepaper p,.notepaper small');
 
 for(const el of nodes){
  let n=0, stretched=false;
  const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),texts=[];while(walker.nextNode())texts.push(walker.currentNode);
  for(const node of texts){
   const frag=document.createDocumentFragment();
   for(const word of node.textContent.split(/(\s+)/)){
    if(!word.trim()){frag.append(word);continue}
    const span=document.createElement('span');span.className='chunk';
    if(arabic){
     const m=word.match(/([بتثجحخسشصضطظعغفقكلمنهيئ])([\u064b-\u0652]*)(?=[ء-ي])/);
     if(m&&(!stretched||word.includes('لهدف')||word.includes('لمعنى'))){stretched=true;const at=word.includes('لهدف')?word.indexOf('ه')+1:word.includes('لمعنى')?word.indexOf('ع')+1:m.index+m[0].length;span.className='kword';span.setAttribute('aria-label',word);
      const delay=45*(n++%5);for(let k=0;k<=4;k++){const set=()=>{span.textContent=word.slice(0,at)+'ـ'.repeat(4-k)+word.slice(at);if(k)span.animate([{transform:'scaleX(1.035)'},{transform:'scaleX(1)'}],{duration:100})};if(!k)set();else setTimeout(set,delay+k*115)}
     }else span.textContent=word;
    }else{for(const char of word){const l=document.createElement('span');l.className='letter';l.style.setProperty('--wait',Math.min(n++*9,900)+'ms');l.textContent=char;span.append(l)}}
    frag.append(span)
   }node.replaceWith(frag)
  }
 }
})();
