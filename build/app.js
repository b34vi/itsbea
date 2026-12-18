const D=window.DATA||{},$=s=>document.querySelector(s);
// panel
const P=$('#panel');
if(P){
 const body=document.body;
 const open=slug=>{const s=D[slug];if(!s)return;
  let h='<span class="x" onclick="closeP()">close ×</span><h2>'+s.title+'</h2>'+(s.line?'<p class="ln lab">'+s.line+'</p>':'<p class="ln"></p>');
  if(s.yt)h+=s.yt.map(i=>'<iframe class="vid" loading="lazy" allowfullscreen src="https://www.youtube-nocookie.com/embed/'+i+'?controls=0&modestbranding=1&rel=0&playsinline=1&loop=1&playlist='+i+'"></iframe>').join('');
  if(s.imgs)h+='<div class="th">'+s.imgs.map((f,i)=>'<img loading="lazy" data-i="'+i+'" src="'+s.th[i]+'">').join('')+'</div>';
  P.innerHTML=h;P.scrollTop=0;body.classList.add('open');cur=s;
  if(location.hash!=='#'+slug)history.replaceState(null,'','#'+slug);};
 window.closeP=()=>{body.classList.remove('open');history.replaceState(null,'',location.pathname);P.innerHTML=''};
 let cur;
 document.addEventListener('click',e=>{
  const t=e.target.closest('[data-slug]');if(t){e.preventDefault();open(t.dataset.slug);return}
  const im=e.target.closest('.th img');if(im){show(+im.dataset.i)}
  if(e.target.closest('#lb'))lb.classList.remove('on')});
 const lb=$('#lb');let li=0;
 const show=i=>{li=(i+cur.imgs.length)%cur.imgs.length;lb.firstChild.src=cur.imgs[li];lb.classList.add('on')};
 document.addEventListener('keydown',e=>{
  if(lb.classList.contains('on')){if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowRight')show(li+1);if(e.key==='ArrowLeft')show(li-1)}
  else if(e.key==='Escape'&&body.classList.contains('open'))closeP()});
 if(location.hash)open(location.hash.slice(1));
 // tabs
 const tabs=[...document.querySelectorAll('.tabs a')];
 const tab=g=>{tabs.forEach(a=>a.classList.toggle('on',a.dataset.g===g));document.querySelectorAll('.t').forEach(t=>t.style.display=t.dataset.g===g?'':'none')};
 tabs.forEach(a=>a.onclick=e=>{e.preventDefault();tab(a.dataset.g)});
 if(tabs.length){const h=location.hash.slice(1);tab(D[h]?D[h].g:tabs[0].dataset.g)}
}
// landing fallback: blurred photo hard-cuts
const bg=$('#bg');
if(bg&&window.HOME){
 const v=bg.querySelector('video');
 let live=false;
 if(v){v.addEventListener('canplay',()=>{live=true;bg.querySelectorAll('.f').forEach(f=>f.remove());v.play()});v.addEventListener('error',()=>v.remove())}
 const fs=[0,1,2].map(()=>{const d=document.createElement('div');d.className='f';bg.prepend(d);return d});
 if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
  let n=0;const tick=()=>{if(live)return;fs.forEach(f=>f.classList.remove('on'));const f=fs[n++%3];f.style.backgroundImage='url('+HOME[Math.random()*HOME.length|0]+')';f.classList.add('on');setTimeout(tick,120+Math.random()*260)};tick();
 }else{fs[0].style.backgroundImage='url('+HOME[0]+')';fs[0].classList.add('on')}
}
// local time
const lt=$('#lt');
if(lt){const f=()=>lt.textContent=new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',timeZone:'Asia/Manila'}).format(new Date())+' PHT';f();setInterval(f,30000)}

// headline font cycling + scroll depth
const nm=$('#nm');
if(nm&&bg){
 const F=[['Fraunces',800,'italic'],['Bagel Fat One',400],['Caveat',700],['Rubik Mono One',400],['Instrument Serif',400,'italic'],['Gloock',400],['Syne',800],['Pacifico',400],['DM Serif Display',400,'italic'],['Martian Mono',400]];
 const set=f=>{nm.style.fontFamily='"'+f[0]+'",serif';nm.style.fontWeight=f[1];nm.style.fontStyle=f[2]||'normal'};
 set(F[0]);
 if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
  Promise.all(F.map(f=>document.fonts.load((f[2]||'normal')+' '+f[1]+' 60px "'+f[0]+'"').catch(()=>0))).then(()=>{
   let l=0;const t=()=>{let i;do{i=Math.random()*F.length|0}while(i===l);l=i;set(F[i]);setTimeout(t,260+Math.random()*340)};t()});
 }
 const sc=()=>{const p=Math.min(1,scrollY/innerHeight);bg.style.transform='scale('+(1+p*.05)+')';bg.style.filter='brightness('+(1-p*.4)+')';nm.style.opacity=1-p*1.1;nm.style.transform='scale('+(1-p*.06)+')'};
 addEventListener('scroll',()=>requestAnimationFrame(sc),{passive:true});sc();
}
