{
const $=s=>document.querySelector(s);
const b=$('.burger'),m=$('#menu');
if(b&&m){
 const close=()=>{m.classList.remove('open');b.setAttribute('aria-expanded','false');b.setAttribute('aria-label','Мәзірді ашу')};
 b.addEventListener('click',()=>{const o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Мәзірді жабу':'Мәзірді ашу')});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('open')){close();b.focus()}});
 m.addEventListener('click',e=>{if(e.target.closest('a'))close()});
}
const rv=document.querySelectorAll('.rv');
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
 const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{rootMargin:'0px 0px -6% 0px'});
 rv.forEach(el=>io.observe(el));
}else rv.forEach(el=>el.classList.add('in'));
const pre=$('#code');
if(pre){
 const src=[['k','class '],['f','Teacher'],['','(Researcher):\n'],['','  name  = '],['s','"Мұсират Ерзат"\n'],['','  role  = '],['s','"Аға оқытушы, ҚазҰПУ"\n'],['','  focus = ['],['s','"AI"'],['',', '],['s','"EdTech"'],['',',\n           '],['s','"Robotics"'],['',']\n\n'],['','  '],['k','def '],['f','teach'],['','(self, student):\n'],['c','    # әр шәкірттің өз жолы бар\n'],['','    '],['k','return '],['','student.grow()']];
 const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
 const sp=(c,t)=>c?`<span class="${c}">${esc(t)}</span>`:esc(t);
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){pre.innerHTML=src.map(([c,t])=>sp(c,t)).join('')+'<span class="cur"></span>'}
 else{let seg=0,ch=0,done='';
  const tick=()=>{if(seg>=src.length){pre.innerHTML=done+'<span class="cur"></span>';return}
   const [c,t]=src[seg];ch++;pre.innerHTML=done+sp(c,t.slice(0,ch))+'<span class="cur"></span>';
   if(ch>=t.length){done+=sp(c,t);seg++;ch=0}
   setTimeout(tick,t[ch-1]==='\n'?160:28)};
  setTimeout(tick,500)}
}
const f=$('#waform');
if(f){f.addEventListener('submit',e=>{e.preventDefault();
 const n=$('#f-name').value.trim(),t=$('#f-topic').value,msg=$('#f-msg').value.trim();
 if(!n){$('#f-name').focus();$('#f-note').textContent='Атыңызды жазыңыз.';return}
 const text=`Сәлеметсіз бе! Менің атым ${n}.\nТақырып: ${t}`+(msg?`\n${msg}`:'');
 location.href='https://wa.me/77070213767?text='+encodeURIComponent(text)})}
}
