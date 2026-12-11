{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement,CFG=window.CFG||{};
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* Reiter: aktiver Abschnitt */
const secs=$$('main section[id]:not(#suche)'),tabs=$$('.tabs a,.mtabs a'),mtabs=$('.mtabs');
let curSec='';
function navTick(){
  const vh=innerHeight;let cur=secs[0].id;
  for(const s of secs){if(s.getBoundingClientRect().top<vh*.38)cur=s.id}
  if(innerHeight+scrollY>=root.scrollHeight-4)cur=secs[secs.length-1].id;
  if(cur===curSec)return;curSec=cur;
  tabs.forEach(a=>{const on=a.getAttribute('href')==='#'+cur;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});
  const m=mtabs&&$('a.on',mtabs);
  if(m&&mtabs.scrollWidth>mtabs.clientWidth){const sl=$('.mslot',mtabs),L=mtabs.getBoundingClientRect().left,off=sl?sl.getBoundingClientRect().right-L+14:0;mtabs.scrollTo({left:Math.max(0,mtabs.scrollLeft+m.getBoundingClientRect().left-L-off),behavior:reduce?'auto':'smooth'})}
}


/* Porträt wandert beim Scrollen in die linke Spalte (Handy: in die Reiterleiste) */
const hero=$('.hero'),fly=$('.fly'),hs=$('.hslot'),ss=$('.sslot'),ms=$('.mslot');
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
function flyTick(){
  if(!fly||!hs)return;
  if(reduce){root.classList.remove('flying','pre');return}
  const H=hero.offsetHeight,p=Math.min(1,Math.max(0,scrollY/H));
  root.classList.toggle('pre',p<1);
  const on=p>0&&p<1;root.classList.toggle('flying',on);
  if(!on)return;
  const t=innerWidth>900&&!document.body.classList.contains('top')?ss:ms;if(!t)return;
  const a=hs.getBoundingClientRect(),b=t.getBoundingClientRect(),e=ease(p);
  const x=a.left+(b.left-a.left)*e,y=a.top+(b.top-a.top)*e,w=a.width+(b.width-a.width)*e;
  fly.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${(w/400).toFixed(4)})`;
}
if(fly){fly.style.width=fly.style.height='400px'}

/* Info-Knopf: kurze Erklärung, jederzeit erreichbar */
const ip=$('#infopop');let ipFrom=null;
function closeInfo(back=true){if(!ip||ip.hidden)return;ip.hidden=true;$$('[data-info]').forEach(b=>b.setAttribute('aria-expanded','false'));if(back&&ipFrom)ipFrom.focus()}
function openInfo(btn){
  ipFrom=btn;ip.hidden=false;$$('[data-info]').forEach(b=>b.setAttribute('aria-expanded',b===btn?'true':'false'));
  if(innerWidth>900){const r=btn.getBoundingClientRect(),h=ip.offsetHeight,w=ip.offsetWidth;
    const below=r.bottom+10+h<innerHeight;const x=Math.min(innerWidth-w-12,Math.max(12,r.left));
    ip.style.setProperty('--ipx',x+'px');ip.style.setProperty('--ipy',(below?r.bottom+10:r.top-10-h)+'px');ip.style.setProperty('--ipo',below?'top left':'bottom left')}
  $('.x',ip).focus();
}
$$('[data-info]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();ip.hidden||ipFrom!==b?openInfo(b):closeInfo()}));
if(ip){$('.x',ip).addEventListener('click',()=>closeInfo());ip.addEventListener('click',e=>e.stopPropagation());
  document.addEventListener('click',()=>closeInfo(false));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!ip.hidden)closeInfo()});
  addEventListener('scroll',()=>{if(!ip.hidden&&innerWidth>900)closeInfo(false)},{passive:true})}

/* Über mich: Mehr lesen */
$$('.readmore').forEach(b=>{const m=document.getElementById(b.getAttribute('aria-controls'));m.inert=true;
  b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);m.classList.toggle('open',o);m.inert=!o;$('span',b).textContent=o?'Weniger anzeigen':'Mehr lesen'})});

/* Download-Knöpfe: in der Probe nur ein Hinweis */
const toastEl=$('.toast');let tt=0;
function toast(t){toastEl.textContent=t;toastEl.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>toastEl.classList.remove('on'),3600)}


/* Elemente, die beim Scrollen ankommen */
const inEls=$$('[data-in]');
if('IntersectionObserver' in window&&!reduce){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -18% 0px'});
  inEls.forEach(el=>io.observe(el));
}else inEls.forEach(el=>el.classList.add('in'));

/* Was mich ausmacht: Ringe, die sich beim Scrollen öffnen */
const sk=$('.skills'),orbit=$('.orbit');
let ringTick=()=>{};
if(sk&&orbit){
  const pin=$('.pin',sk),bubs=$$('.bub',orbit),core=$('.core',orbit),det=$('.detail',sk),svg=$('svg',orbit),leg=$$('.legend button',sk);
  const NAMES=['Wie ich bin','Wie ich arbeite','Was ich kann'];
  const F=CFG.rings||[.34,.67,.98];
  const OFF=CFG.offset||[-90,-54,-72];
  let shown=-2,tightTried=false;
  addEventListener('resize',()=>{sk.classList.remove('tight','crowd')});
  let embed=false;
  /* Eingebettet in einen iframe, der so hoch ist wie die Seite: dann scrollt die Elternseite, hier kommt kein Scrollen an */
  const chkEmbed=()=>{if(embed)return;let e=false;try{e=self!==top&&(document.documentElement.scrollHeight<=innerHeight+2||innerHeight>Math.max(screen.height||0,1000)*1.5)}catch(x){}
    if(e){embed=true;document.documentElement.classList.add('embed');sk.classList.add('static');requestAnimationFrame(()=>{layout();ringTick()})}};
  chkEmbed();addEventListener('resize',chkEmbed);addEventListener('load',chkEmbed);
  const isStatic=()=>reduce||embed||innerHeight<520||sk.classList.contains('crowd');
  /* Ohne eigenes Scrollen (eingebettet, sehr niedrige Fenster, enges Layout): Ringe öffnen sich nacheinander, sobald sie sichtbar sind */
  let seqDone=false,seqT=0;
  const runSeq=()=>{if(seqDone)return;seqDone=true;setRings(0);seqT=setTimeout(()=>{setRings(1);seqT=setTimeout(()=>setRings(2),850)},850)};
  if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&e.intersectionRatio>=.3&&isStatic()&&!reduce)runSeq()}),{threshold:[0,.3,.6]}).observe(orbit);
  function layout(){
    const W=orbit.clientWidth,H=orbit.clientHeight;if(!W||!H)return;
    const cx=W/2,cy=H/2,pad=6,gap=W<500?5:(CFG.gap||8);
    const it=bubs.map(b=>({b,w:b.offsetWidth,h:b.offsetHeight,r:+b.dataset.ring,i:+b.dataset.i,n:+b.dataset.n}));
    if(W<640)return bands(it,W,H,cx,cy);
    const maxW=Math.max(...it.map(o=>o.w));
    const RX=Math.max(40,W/2-pad-maxW*.42),RY=Math.max(40,H/2-pad-24);
    it.forEach(o=>{const th=(OFF[o.r]+360*o.i/o.n)*Math.PI/180;o.x=o.tx=cx+Math.cos(th)*RX*F[o.r];o.y=o.ty=cy+Math.sin(th)*RY*F[o.r]});
    const cv=core&&core.offsetParent,cw=cv?core.offsetWidth*.9:0,ch=cv?core.offsetHeight+10:0;
    for(let k=0;k<(CFG.relax||0);k++){
      let moved=false;
      if(k<200)it.forEach(o=>{o.x+=(o.tx-o.x)*.06;o.y+=(o.ty-o.y)*.06});
      for(let a=0;a<it.length;a++){
        const A=it[a];
        for(let c=a+1;c<it.length;c++){
          const B=it[c],dx=B.x-A.x,dy=B.y-A.y,ox=(A.w+B.w)/2+gap-Math.abs(dx),oy=(A.h+B.h)/2+gap-Math.abs(dy);
          if(ox>0&&oy>0){moved=true;if(ox*.55<oy){const s=ox/2*(dx<0?-1:1);A.x-=s;B.x+=s}else{const s=oy/2*(dy<0?-1:1);A.y-=s;B.y+=s}}
        }
        if(cv){const dx=A.x-cx,dy=A.y-cy,ox=(A.w+cw)/2-Math.abs(dx),oy=(A.h+ch)/2-Math.abs(dy);
          if(ox>0&&oy>0){moved=true;if(ox<oy)A.x+=ox*(dx<0?-1:1);else A.y+=oy*(dy<0?-1:1)}}
        A.x=Math.min(W-A.w/2-pad,Math.max(A.w/2+pad,A.x));A.y=Math.min(H-A.h/2-pad,Math.max(A.h/2+pad,A.y));
      }
      if(!moved)break;
    }
    let ov=0;for(let a=0;a<it.length;a++)for(let c=a+1;c<it.length;c++){const A=it[a],B=it[c];if(Math.abs(A.x-B.x)<(A.w+B.w)/2-1&&Math.abs(A.y-B.y)<(A.h+B.h)/2-1)ov++}
    if(ov&&!sk.classList.contains('tight')){sk.classList.add('tight');return layout()}
    if(ov&&!sk.classList.contains('crowd')){sk.classList.add('crowd');ringTick();return layout()}
    if(!ov&&sk.classList.contains('tight')&&!tightTried){tightTried=true}
    it.forEach(o=>{o.b.style.setProperty('--x',o.x.toFixed(1)+'px');o.b.style.setProperty('--y',o.y.toFixed(1)+'px')});
    if(svg){svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.innerHTML=F.map((f,i)=>[f,i]).reverse().map(([f,i])=>`<ellipse data-r="${i}" cx="${cx}" cy="${cy}" rx="${(RX*f).toFixed(1)}" ry="${(RY*f).toFixed(1)}"${CFG.dash?` stroke-dasharray="${CFG.dash}"`:''}/>`).join('');shown=-2;ringTick()}
  }


  /* Handy: geordnete Bänder. Jeder Ring ist ein abgerundetes Rechteck, seine Punkte stehen in zentrierten Zeilen oberhalb und unterhalb des inneren Rings */
  function bands(it,W,H,cx,cy){
    const g=8,R=[0,1,2].map(r=>it.filter(o=>o.r===r)),bh=it[0].h,step=26;let rg=10,band=16;
    const rowW=row=>row.reduce((t,o)=>t+o.w,0)+g*(row.length-1);
    const split=(arr,max)=>{const rows=[];let row=[];arr.forEach(o=>{if(row.length&&rowW(row.concat(o))>max){rows.push(row);row=[]}row.push(o)});if(row.length)rows.push(row);return rows};
    const half=a=>[a.slice(0,Math.ceil(a.length/2)),a.slice(Math.ceil(a.length/2))];
    const wMax=W-8,w2=wMax,w1=w2-2*step,w0=w1-2*step;
    const c0=split(R[0],w0-24),[t1,b1]=half(R[1]),[t2,b2]=half(R[2]);
    const r1t=split(t1,w1-24),r1b=split(b1,w1-24),r2t=split(t2,w2-24),r2b=split(b2,w2-24);
    const block=rows=>rows.length*bh+(rows.length-1)*rg;
    const total=block(r2t)+block(r2b)+block(r1t)+block(r1b)+block(c0)+10*band;
    if(total>H-8&&!sk.classList.contains('tight')){sk.classList.add('tight');return layout()}
    let total2=total;
    if(total>H-8){const nr=[c0,r1t,r1b,r2t,r2b].reduce((t,r)=>t+r.length,0),f=Math.max(.3,(H-8-nr*bh)/(total-nr*bh));rg*=f;band*=f;total2=nr*bh+(total-nr*bh)*f}
    let y=cy-total2/2;const box=[{},{},{}];
    const place=rows=>{rows.forEach(row=>{let x=cx-rowW(row)/2;row.forEach(o=>{o.x=x+o.w/2;o.y=y+bh/2;x+=o.w+g});y+=bh+rg});y-=rg};
    box[2].t=y;y+=band;place(r2t);y+=band;
    box[1].t=y;y+=band;place(r1t);y+=band;
    box[0].t=y;y+=band;place(c0);y+=band;box[0].b=y;
    y+=band;place(r1b);y+=band;box[1].b=y;
    y+=band;place(r2b);y+=band;box[2].b=y;
    const ws=[w0,w1,w2];
    it.forEach(o=>{o.b.style.setProperty('--x',o.x.toFixed(1)+'px');o.b.style.setProperty('--y',o.y.toFixed(1)+'px')});
    if(svg){svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.innerHTML=[2,1,0].map(i=>{const w=ws[i],h=box[i].b-box[i].t;return `<rect data-r="${i}" x="${(cx-w/2).toFixed(1)}" y="${box[i].t.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="${Math.min(28,h/2).toFixed(1)}"${CFG.dash?` stroke-dasharray="${CFG.dash}"`:''}/>`}).join('');shown=-2;ringTick()}
  }
  function setRings(k){
    if(k===shown)return;shown=k;
    bubs.forEach(b=>{const on=+b.dataset.ring<=k;b.classList.toggle('on',on);b.tabIndex=on?0:-1;
      if(on)b.removeAttribute('aria-hidden');else{b.setAttribute('aria-hidden','true');if(b.getAttribute('aria-expanded')==='true')closeDet()}});
    if(svg)$$('ellipse,rect',svg).forEach(e=>e.classList.toggle('on',+e.dataset.r<=k));
    leg.forEach((l,i)=>{l.classList.toggle('on',i<=k);l.setAttribute('aria-pressed',i<=k?'true':'false')});
    if(core){const kk=Math.max(0,k);$('b',core).textContent=NAMES[kk];$('span',core).textContent=CFG.coreSub?CFG.coreSub[kk]:''}
  }
  ringTick=function(){
    if(isStatic()){sk.classList.add('static');if(reduce||!('IntersectionObserver' in window))setRings(2);else if(!seqDone)setRings(-1);return}
    sk.classList.remove('static');
    const r=pin.getBoundingClientRect(),vh=innerHeight,tot=r.height-vh,p=tot>0?Math.min(1,Math.max(0,-r.top/tot)):1;
    setRings(r.top>vh*.5?-1:p<.3?0:p<.64?1:2);
  };
  leg.forEach((l,i)=>l.addEventListener('click',()=>{
    if(isStatic()){clearTimeout(seqT);seqDone=true;setRings(i);return}const r=pin.getBoundingClientRect(),tot=r.height-innerHeight;
    scrollTo({top:scrollY+r.top+tot*[.08,.44,.8][i]+2,behavior:reduce?'auto':'smooth'});
  }));
  const RING=['Wie ich bin','Wie ich arbeite','Was ich kann'];
  function openDet(b){
    bubs.forEach(x=>x.setAttribute('aria-expanded',x===b?'true':'false'));
    $('.dk',det).textContent=RING[+b.dataset.ring];
    $('.dt',det).textContent=b.dataset.t||b.textContent;
    $('.db',det).textContent=b.dataset.b||'';
    const m=$('.dm',det);m.textContent=b.dataset.m?'Im Studium: '+b.dataset.m:'';m.hidden=!b.dataset.m;
    det.classList.add('open');det.setAttribute('aria-hidden','false');
  }
  function closeDet(){bubs.forEach(x=>x.setAttribute('aria-expanded','false'));det.classList.remove('open');det.setAttribute('aria-hidden','true')}
  bubs.forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();b.getAttribute('aria-expanded')==='true'?closeDet():openDet(b)}));
  $('.x',det).addEventListener('click',()=>{const b=$('.bub[aria-expanded=true]',orbit);closeDet();b&&b.focus()});
  det.addEventListener('click',e=>e.stopPropagation());
  document.addEventListener('click',()=>{if(det.classList.contains('open'))closeDet()});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&det.classList.contains('open')){const b=$('.bub[aria-expanded=true]',orbit);closeDet();b&&b.focus()}});
  const ro=new ResizeObserver(()=>layout());ro.observe(orbit);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);
  layout();
}

/* Projekte: klein in der Liste, groß im Dialog */
const pop=$('#pop'),popc=$('#popc');
const ORDER=[...new Set($$('[data-p]').map(x=>x.dataset.p))];
let src=null;
const nm=(el,n)=>{if(el)el.style.viewTransitionName=n||''};
const vt=f=>{if(!document.startViewTransition||reduce){f();return Promise.resolve()}root.classList.add('vt');const t=document.startViewTransition(f);return t.finished.finally(()=>root.classList.remove('vt'))};
function fill(id){
  popc.replaceChildren(document.getElementById('t-'+id).content.cloneNode(true));
  const i=ORDER.indexOf(id),n=ORDER[(i+1)%ORDER.length],body=$('.body',popc);
  const nav=document.createElement('p');nav.className='nav';
  const c=document.createElement('span');c.textContent='Projekt '+(i+1)+' von '+ORDER.length;
  const b=document.createElement('button');b.type='button';b.textContent='Nächstes: '+$('#t-'+n).content.querySelector('h3').textContent;
  b.addEventListener('click',()=>{fill(n);pop.scrollTop=0;liveFit();$('h3',popc).focus()});
  nav.append(c,b);body.append(nav);
  pop.setAttribute('aria-label',$('h3',popc).textContent);
  const lv=$('.live',popc);if(lv)$$('iframe',lv).forEach(f=>{f.src=lv.dataset.live});
  if($('.zoom',popc))$('.lead',popc).classList.add('wh');
}
function openP(trigger){
  const id=trigger.dataset.p;fill(id);pop.showModal();pop.scrollTop=0;liveFit();$('h3',popc).focus({preventScroll:true});
}
function closeP(){
  if(!pop.open)return;
  const back=()=>{const t=$('[data-p="'+ORDER[ORDER.indexOf(curP())]+'"]');t&&t.focus({preventScroll:true})};
  pop.close();back();
}
const curP=()=>{const h=$('h3',popc);const t=h&&ORDER.find(id=>$('#t-'+id).content.querySelector('h3').textContent===h.textContent);return t||ORDER[0]};
if(pop){
  $$('button[data-p],a[data-p]').forEach(t=>t.addEventListener('click',e=>{e.preventDefault();openP(t)}));
  $('.close',pop).addEventListener('click',closeP);
  pop.addEventListener('cancel',e=>{e.preventDefault();closeP()});
  pop.addEventListener('click',e=>{if(e.target===pop)closeP()});
}


/* Live-Ansicht einer Kundenseite, verkleinert */
function liveFit(){$$('.live .lv',popc).forEach(l=>{const f=$('iframe',l),bw=l.classList.contains('lv-m')?390:1280,k=l.clientWidth/bw;f.style.width=bw+'px';f.style.height=(l.clientHeight/k)+'px';f.style.transform=`scale(${k})`})}
addEventListener('resize',()=>{if(pop&&pop.open)liveFit()});
/* Modell der Masterarbeit in voller Größe */
const zv=$('#zoomv');
if(zv){document.addEventListener('click',e=>{const z=e.target.closest('[data-zoom]');if(!z)return;const im=$('img',zv);im.src=z.dataset.zoom;im.width=z.dataset.zw||2896;im.height=z.dataset.zh||2172;zv.classList.toggle('tall',!!z.dataset.zw);zv.showModal();zv.scrollTo(0,0);$('.close',zv).focus()});
  $('.close',zv).addEventListener('click',()=>zv.close())}

let raf=0;
const onScroll=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;navTick();ringTick();flyTick()})};
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);
navTick();ringTick();flyTick();
/* Website teilen: auf dem Handy das Teilen-Menü des Systems, sonst ein kleines Menü */
const SHARE_URL='https://kufs-anschau.de';
function closeShare(back){$$('.shmenu').forEach(m=>{if(!m.hidden){m.hidden=true;const b=m.parentNode.querySelector('[data-share]');b.setAttribute('aria-expanded','false');if(back)b.focus()}})}
async function copyLink(){
  try{await navigator.clipboard.writeText(SHARE_URL)}catch(e){const t=document.createElement('textarea');t.value=SHARE_URL;t.setAttribute('readonly','');t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy')}catch(x){}t.remove()}
  toast('Link kopiert: kufs-anschau.de');
}
$$('[data-share]').forEach(b=>b.addEventListener('click',async e=>{
  e.stopPropagation();
  const touch=matchMedia('(pointer:coarse)').matches;
  if(touch&&navigator.share){try{await navigator.share({title:'Daniel Kufs-Anschau',url:SHARE_URL});return}catch(x){if(x&&x.name==='AbortError')return}}
  const m=b.parentNode.querySelector('.shmenu'),open=m.hidden;closeShare(false);
  if(open){m.hidden=false;b.setAttribute('aria-expanded','true');const f=m.querySelector('[role=menuitem]');f&&f.focus()}
}));
$$('[data-copy]').forEach(x=>x.addEventListener('click',e=>{copyLink();closeShare(e.detail===0)}));
$$('.shmenu a').forEach(x=>x.addEventListener('click',()=>closeShare(false)));
document.addEventListener('click',e=>{if(!e.target.closest('.share'))closeShare(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeShare(true)});
$$('.shmenu').forEach(m=>m.addEventListener('keydown',e=>{if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return;e.preventDefault();const it=[...m.querySelectorAll('[role=menuitem]')],i=it.indexOf(document.activeElement);it[(i+(e.key==='ArrowDown'?1:it.length-1))%it.length].focus()}));
}
