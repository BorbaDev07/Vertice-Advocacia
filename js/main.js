const $=s=>document.querySelector(s),head=$('header'),menu=$('#menu'),top_=$('#top');
function scrolled(){const y=scrollY,max=document.documentElement.scrollHeight-innerHeight;
head.classList.toggle('solid',y>40);top_.hidden=y<600;$('#progress').style.transform=`scaleX(${max?y/max:0})`}
addEventListener('scroll',scrolled,{passive:true});scrolled();
function setMenu(open){head.classList.toggle('open',open);menu.setAttribute('aria-expanded',open)}
menu.onclick=()=>setMenu(!head.classList.contains('open'));
addEventListener('keydown',e=>{if(e.key==='Escape')setMenu(false)});
top_.onclick=()=>scrollTo({top:0});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}));
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
const form=$('form');
if(form)form.onsubmit=e=>{e.preventDefault();let first;
for(const f of form.querySelectorAll('input,textarea')){const v=f.value.trim();
const ok=v&&(f.type!=='email'||/^\S+@\S+\.\S+$/.test(v))&&(f.type!=='tel'||v.replace(/\D/g,'').length>=10);
f.setAttribute('aria-invalid',!ok);if(!ok)first??=f}
const out=$('#status');out.className=first?'err':'';
if(first){out.textContent='Confira o campo destacado: '+first.name+'.';first.focus();return}
if(!CONFIG.whatsapp){out.textContent='Campos válidos. Modo demonstração: nada foi enviado.';return}
const msg=[...new FormData(form)].map(([k,v])=>k+': '+v).join('\n');
open('https://wa.me/'+CONFIG.whatsapp+'?text='+encodeURIComponent(msg),'_blank','noopener');out.textContent='Conclua o envio no WhatsApp.'};
