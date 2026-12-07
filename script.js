(()=>{const d=document,w=window,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=d)=>c.querySelector(s),$$=(s,c=d)=>[...c.querySelectorAll(s)];
const TEL='+19365209639',MAIL='haydenmarsh02@icloud.com';
// intro: chalk-line snap + enso
const sn=$('.snap');
if(sn){let seen=false;try{seen=sessionStorage.getItem('h1_intro')}catch(e){}
 if(RM||seen){sn.remove()}else{sn.hidden=false;try{sessionStorage.setItem('h1_intro','1')}catch(e){}
  const end=()=>{if(!sn.isConnected)return;sn.classList.add('up');setTimeout(()=>sn.remove(),520)};
  $('.sk',sn).addEventListener('click',end);addEventListener('keydown',e=>{if(e.key==='Escape')end()},{once:true});setTimeout(end,1700)}}
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
// menu
const mt=$('.mtog'),mn=$('#mnav');
if(mt&&mn){mt.addEventListener('click',()=>{const o=mt.getAttribute('aria-expanded')!=='true';mt.setAttribute('aria-expanded',o);mn.classList.toggle('open',o);d.body.style.overflow=o?'hidden':''});
 const acc=$('.acc',mn);acc&&acc.addEventListener('click',()=>{const o=acc.getAttribute('aria-expanded')!=='true';acc.setAttribute('aria-expanded',o);$('.sub',mn).hidden=!o});
 $$('a',mn).forEach(a=>a.addEventListener('click',()=>{mt.setAttribute('aria-expanded','false');mn.classList.remove('open');d.body.style.overflow=''}))}
$$('.dd-btn').forEach(b=>b.addEventListener('click',()=>{const dd=b.closest('.dd');const o=!dd.classList.contains('open');dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o)}));
// reveal
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -6% 0px'});
$$('[data-r]').forEach(e=>RM?e.classList.add('in'):io.observe(e));
// counters
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,t=el.dataset.count,v=parseFloat(t);if(RM||isNaN(v))return;let s=null;
 const f=ts=>{s=s||ts;const p=Math.min(1,(ts-s)/1100),k=1-Math.pow(1-p,3);el.textContent=Math.round(v*k);if(p<1)requestAnimationFrame(f);else el.textContent=t};requestAnimationFrame(f)}),{threshold:.6});
$$('[data-count]').forEach(e=>co.observe(e));
// tape meter
const tp=$('.tape');if(tp){const u=()=>{const h=d.documentElement.scrollHeight-innerHeight;tp.style.setProperty('--p',h>0?Math.min(1,scrollY/h):0)};addEventListener('scroll',u,{passive:true});u()}
// picket gate
$$('[data-gate]').forEach(g=>{const L=JSON.parse(g.dataset.gate),pn=$('.panel',g),n=$('[data-n]',g);let i=0,busy=false,t;
 L.slice(1).forEach(x=>{const im=new Image();im.src=x.s});
 const go=k=>{if(busy)return;const j=(i+k+L.length)%L.length,nx=L[j];
  const done=()=>{pn.classList.add('reset');pn.style.setProperty('--img',`url('${nx.s}')`);pn.classList.remove('flip');void pn.offsetWidth;pn.classList.remove('reset');busy=false};
  i=j;n.textContent=i+1;pn.setAttribute('aria-label',nx.a);
  if(RM){pn.style.setProperty('--img',`url('${nx.s}')`);return}
  busy=true;pn.style.setProperty('--img2',`url('${nx.s}')`);pn.classList.add('flip');setTimeout(done,720+70*7+40)};
 $$('[data-gnav]',g).forEach(b=>b.addEventListener('click',()=>{go(+b.dataset.gnav);clearInterval(t)}));
 if(!RM)t=setInterval(()=>{if(!d.hidden)go(1)},5600)});
// process line fill
const pr=$('.proc');if(pr&&!RM){const u=()=>{const r=pr.getBoundingClientRect();pr.style.setProperty('--pp',Math.max(0,Math.min(1,(innerHeight*.85-r.top)/(r.height+innerHeight*.3))))};addEventListener('scroll',u,{passive:true});u()}
// quote form
function body(f){const g=n=>(f.elements[n]&&f.elements[n].value||'').trim();const L=['Job request (website)'];
 if(g('name'))L.push('Name: '+g('name'));if(g('phone'))L.push('Phone: '+g('phone'));if(g('service'))L.push('Service: '+g('service'));if(g('where'))L.push('Where: '+g('where'));
 if(g('message'))L.push('Details: '+g('message'));return L.join('\n')}
$$('[data-qf]').forEach(f=>{const ml=$('[data-mail]',f);
 const sync=()=>{const b=encodeURIComponent(body(f));f.dataset.sms='sms:'+TEL+'?&body='+b;if(ml)ml.href='mailto:'+MAIL+'?subject='+encodeURIComponent('Job request from the website')+'&body='+b};
 f.addEventListener('input',sync);f.addEventListener('change',sync);sync();
 f.addEventListener('submit',e=>{e.preventDefault();if(!f.reportValidity())return;sync();location.href=f.dataset.sms})});
try{const q=new URLSearchParams(location.search).get('svc');const sel=$('#q-svc');if(q&&sel){const o=$$('option',sel).find(o=>o.value.toLowerCase().includes(q.toLowerCase()));if(o){sel.value=o.value;sel.dispatchEvent(new Event('change',{bubbles:true}))}}}catch(e){}
// fence measure tool
$$('[data-ftool]').forEach(t=>{const r=$('#ft-len',t),o=$('#ft-out b',t),go=$('#ft-g',t),sum=$('[data-fsum]',t),sms=$('[data-fsms]',t),tape=$('.ft-tape',t);let gates=1;
 const kind=()=>($('input[name=fk]:checked',t)||{}).value||'New privacy fence';
 const txt=()=>{const k=kind(),ft=r.value,gt=gates+' gate'+(gates===1?'':'s');
  if(/^New|^Other/.test(k))return `About ${ft} ft of ${k.toLowerCase().replace('other new fence','new fence')} with ${gt}.`;
  return `${k} on about ${ft} ft of fence, ${gt}.`};
 const u=()=>{o.textContent=r.value;go.textContent=gates;tape.style.setProperty('--f',(r.value-10)/590*.92+.08);const s=txt();sum.textContent=s;
  sms.href='sms:'+TEL+'?&body='+encodeURIComponent('Fence job (website): '+s+' Address: ')};
 r.addEventListener('input',u);$$('input[name=fk]',t).forEach(x=>x.addEventListener('change',u));
 $$('[data-g]',t).forEach(b=>b.addEventListener('click',()=>{gates=Math.max(0,Math.min(6,gates+ +b.dataset.g));u()}));
 const ff=$('[data-fform]',t);ff&&ff.addEventListener('click',()=>{const f=$('[data-qf]');if(!f)return;const sel=$('#q-svc',f),m=$('#q-msg',f);
  sel.value='Fencing & Gates';m.value=(m.value?m.value+'\n':'')+txt();f.dispatchEvent(new Event('input'));f.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'});setTimeout(()=>$('#q-name',f).focus({preventScroll:true}),RM?0:600)});
 u()});
// lightbox (no captions)
const lb=$('dialog.lb');if(lb){const bs=$$('.gbtn'),li=$('img',lb);let k=0;
 const show=i=>{k=(i+bs.length)%bs.length;const b=bs[k];li.src=b.dataset.full;li.alt=b.dataset.alt};
 bs.forEach((b,i)=>b.addEventListener('click',()=>{show(i);lb.showModal()}));
 $('.lb-x',lb).addEventListener('click',()=>lb.close());$('.lb-p',lb).addEventListener('click',()=>show(k-1));$('.lb-n',lb).addEventListener('click',()=>show(k+1));
 lb.addEventListener('click',e=>{if(e.target===lb)lb.close()});lb.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(k-1);if(e.key==='ArrowRight')show(k+1)})}
const dm=$('.demo');dm&&$('button',dm).addEventListener('click',()=>dm.remove());
// "measure" easter egg
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea,select'))return;buf=(buf+(e.key||'').toLowerCase()).slice(-7);
 if(buf==='measure'){buf='';const t=d.createElement('div');t.className='toast';t.setAttribute('role','status');t.textContent='Measured twice. Now let’s build it once: (936) 520-9639';d.body.appendChild(t);
  if(!RM){d.body.classList.add('chalked');setTimeout(()=>d.body.classList.remove('chalked'),700)}setTimeout(()=>t.remove(),3800)}});
})();
