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
