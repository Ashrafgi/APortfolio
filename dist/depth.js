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
  for(const face of faces){
   hero.style.setProperty('--opening-font','"'+face+'"');
   hero.classList.add('fontCycle');
   await new Promise(done=>setTimeout(done,160));
  }
  hero.classList.remove('fontCycle');
  hero.style.removeProperty('--opening-font');
 }
 cycle().catch(()=>hero.classList.remove('fontCycle'));
})();
