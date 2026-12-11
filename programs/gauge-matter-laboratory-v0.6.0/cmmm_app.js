(function(){
'use strict';
const K=globalThis.CMMM010w;
const source=JSON.parse(document.getElementById('source-010v').textContent);
const sourceAudit=K.checkSource(source), finite=K.runChecks();
const machine=new K.StateMachine(source);
const $=id=>document.getElementById(id);
const color=K.bands;
const premiseKeys=['hDensityCovariance','gaugeHamiltonianVariationZero','gaussSmearingCovariance','sourceNormalGradient','sourceMomentumAddress','boundaryNormal','boundaryH'];
const brackets=['{G[α],G[β]}=0','{G[α],H[N]}=0','{D[v],G[α]}=G[ℒvα]','{D[u],D[v]}=D[[u,v]]','{D[v],H[N]}=H[ℒvN]','{H[N],H[M]}=D[w]−G[wⁱAᵢ]'];
$('premises').innerHTML=premiseKeys.map((x,i)=>`<span>Premise ${i+1} · ${x}</span>`).join('');
$('brackets').innerHTML=brackets.map((x,i)=>`<span>Bracket ${i+1} · ${x}</span>`).join('');
$('check-state').textContent=finite.pass&&sourceAudit.pass?`${finite.total}/${finite.total} finite tests · 34 contact source PASS`:'FINITE CONTRACT FAILURE';
$('proof-scope').textContent=`${finite.total} local finite equalities + eight receipt constraints: ${finite.pass&&sourceAudit.pass?'PASS':'FAIL'}`;
const BAND_COLORS={Green:'#62c49e',Blue:'#69a9e9',Indigo:'#a2a1f2',Violet:'#c890ec',Red:'#e68085',Orange:'#f0ac6a',Yellow:'#dfce72'};
function fmt(x,n=3){return Math.abs(x)<1e-9?'0':Number(x.toFixed(n)).toFixed(n)}
function matTable(a){return a.map(row=>`<tr>${row.map(x=>`<td class="${Math.abs(x)>1e-9?'nonzero':''}">${Math.abs(x)<1e-9?'0':Math.round(x)===x?x:fmt(x,2)}</td>`).join('')}</tr>`).join('')}
function line(ctx,x1,y1,x2,y2,stroke,width=1,alpha=1){ctx.save();ctx.globalAlpha=alpha;ctx.strokeStyle=stroke;ctx.lineWidth=width;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();ctx.restore()}
function text(ctx,s,x,y,color='#c7d9d8',size=14,align='left',font='monospace'){ctx.fillStyle=color;ctx.textAlign=align;ctx.font=`${size}px ${font}`;ctx.fillText(s,x,y)}
function dot(ctx,x,y,r,fill){ctx.fillStyle=fill;ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fill()}
function arrow(ctx,x,y,vx,vy,size,stroke,w=3){const ex=x+vx*size,ey=y+vy*size;line(ctx,x,y,ex,ey,stroke,w);const a=Math.atan2(vy,vx);const wing=size>.7?12:11;line(ctx,ex,ey,ex-wing*Math.cos(a-.45),ey-wing*Math.sin(a-.45),stroke,w);line(ctx,ex,ey,ex-wing*Math.cos(a+.45),ey-wing*Math.sin(a+.45),stroke,w)}
function fieldFrame(){
 const canvas=$('field-canvas'),ctx=canvas.getContext('2d');
 const narrow=window.innerWidth<750;
 canvas.width=narrow?440:960;canvas.height=narrow?825:550;
 const w=canvas.width,h=canvas.height;ctx.clearRect(0,0,w,h);
 const a=machine.occurrence>0?machine.view().stage:{theta:0,wheel:0,isDelta:false,position:0};
 const th=a.theta,phase=[Math.cos(th),Math.sin(th)];
 const x1=narrow?220:265,y1=narrow?200:268,x2=narrow?220:715,y2=narrow?572:268,r1=narrow?126:169,r2=narrow?126:169;
 // Metered grid and two independently scoped two-planes.
 for(let x=35;x<w;x+=40)line(ctx,x,20,x,h-20,'#25424b',.5,.4);
 for(let y=25;y<h;y+=40)line(ctx,20,y,w-20,y,'#25424b',.5,.4);
 if(narrow){
   line(ctx,28,396,w-28,396,'#7a978e',1.2,.58);
   text(ctx,'ROOT 2D · SIGNED G',25,37,'#a2bdc3',17);
   text(ctx,'TRANSVERSE 2D · U(θ)',25,433,'#a2bdc3',17);
   text(ctx,'FIXED Π = I₄',220,389,'#e8c782',14,'center');
   line(ctx,x1,y1+130,x2,y2-130,'#e8c782',2,.6);
 }else{
   line(ctx,490,45,490,h-60,'#7a978e',1.2,.58);
   text(ctx,'ROOT 2D · SIGNED G',47,39,'#a2bdc3',17);
   text(ctx,'TRANSVERSE 2D · U(θ)',518,39,'#a2bdc3',17);
   text(ctx,'FIXED Π = I₄',481,75,'#e8c782',14,'center');
   line(ctx,x1+110,y1,x2-110,y2,'#e8c782',2,.6);
 }
 ctx.save();ctx.setLineDash([4,7]);
 for(const [cx,cy,r] of [[x1,y1,r1],[x2,y2,r2]]){ctx.strokeStyle='#385e6d';ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(cx,cy,r,0,Math.PI*2);ctx.stroke();line(ctx,cx-r-14,cy,cx+r+14,cy,'#597782',1);line(ctx,cx,cy-r-14,cx,cy+r+14,'#597782',1);}
 ctx.restore();
 // Root null lines of v_Phi and v_Psi in native signed G block.
 const phi=(1+Math.sqrt(5))/2,psi=(1-Math.sqrt(5))/2;
 for(const [val,label,col] of [[phi,'Φ','#e8c782'],[psi,'Ψ','#7ba7df']]){
   const norm=Math.hypot(val,1),dx=val/norm,dy=1/norm;
   line(ctx,x1-r1*.86*dx,y1+r1*.86*dy,x1+r1*.86*dx,y1-r1*.86*dy,col,2.8,.72);
   text(ctx,label,x1+r1*.82*dx+10,y1-r1*.82*dy-9,col,19);
 }
 // A root vector and its H-mirrored image hold the signed metric norm.
 const seed=[1,0],ref=[K.h[0][0],K.h[1][0]];
 arrow(ctx,x1,y1,seed[0],-seed[1],86,'#e8c782',3);
 arrow(ctx,x1,y1,ref[0],-ref[1],86,'#7ed0d9',3);
 text(ctx,'r',x1+89,y1-7,'#e8c782',13);
 text(ctx,'Hr',x1+ref[0]*95-24,y1-ref[1]*95+4,'#7ed0d9',13);
 // Across center: physical transverse turn U(theta) and H mirror inverse U(-theta).
 const mir=[K.h[0][0]*phase[0]+K.h[0][1]*phase[1],K.h[1][0]*phase[0]+K.h[1][1]*phase[1]];
 for(let k=0;k<28;k++){
   const aa=2*Math.PI*k/28;
   const x=x2+Math.cos(aa)*r2, y=y2-Math.sin(aa)*r2;
   const active=k===((a.wheel||0)%28),isHalf=k===14;
   dot(ctx,x,y,active?5.4:isHalf?4.0:2.6,active?'#e8c782':isHalf?'#ae9ff1':'#557787');
 }
 ctx.strokeStyle='rgba(98,196,158,.28)';ctx.lineWidth=20;ctx.beginPath();ctx.arc(x2,y2,r2-23,0,Math.PI*2);ctx.stroke();
 const isOutside=machine.comparison==='outside';
 arrow(ctx,x2,y2,phase[0],-phase[1],132,isOutside?'#638b99':'#e8c782',isOutside?2.5:5);
 arrow(ctx,x2,y2,mir[0],-mir[1],125,isOutside?'#80d6e0':'#62818e',isOutside?5:2.4);
 dot(ctx,x2+phase[0]*132,y2-phase[1]*132,7,'#e8c782');
 dot(ctx,x2+mir[0]*125,y2-mir[1]*125,5,'#80d6e0');
 text(ctx,'inside / Uθ',narrow?40:x2-154,y2+(narrow?159:194),'#e8c782',13);
 text(ctx,'outside / H Uθ',narrow?247:x2+32,y2+(narrow?159:194),'#80d6e0',13);
 // Puncture holds recognition address even when phase or side advances.
 dot(ctx,x1,y1,24,'#102c36');dot(ctx,x2,y2,27,'#102c36');
 text(ctx,'π',x1,y1+10,'#f3d89b',34,'center','Georgia');
 text(ctx,'π',x2,y2+10,'#f3d89b',34,'center','Georgia');
 if(narrow){
   text(ctx,'Mᵀ g M = g',220,360,'#c2d2d0',13,'center');
   text(ctx,'Mᵀ f M = −f',220,378,'#c2d2d0',13,'center');
   text(ctx,'θ / π = '+(a.wheel||0)+'/14',x2,764,'#cfdfde',15,'center');
   if(a.isDelta)text(ctx,'Δ: phase returned · receipt advances',220,799,'#d6bff8',12,'center');
 }else{
   text(ctx,'Mᵀ g M = g',470,465,'#c2d2d0',14,'center');
   text(ctx,'Mᵀ f M = −f',470,490,'#c2d2d0',14,'center');
   text(ctx,'θ / π = '+(a.wheel||0)+'/14',x2,y2+218,'#cfdfde',14,'center');
   if(a.isDelta)text(ctx,'Δ: phase returned; band and receipt advance',x2,y2-215,'#d6bff8',12,'center');
 }
}
function wheelFrame(){
 const canvas=$('wheel-canvas'),ctx=canvas.getContext('2d'),w=canvas.width,h=canvas.height;
 ctx.clearRect(0,0,w,h);const cx=w*.5,cy=h*.5,R=Math.min(w,h)*.38;
 const view=machine.view(),band=view.band,selected=band.ell;
 const positions=Array.from({length:8},(_,i)=>{const angle=-Math.PI/2+2*Math.PI*i/8;return {x:cx+R*Math.cos(angle),y:cy+R*Math.sin(angle)}});
 const highlight=new Set(K.match(selected).map(K.edgeKey));
 for(let a=0;a<8;a++)for(let b=a+1;b<8;b++){
   const edgeKey=`${a}-${b}`,on=highlight.has(edgeKey);
   line(ctx,positions[a].x,positions[a].y,positions[b].x,positions[b].y,on?band.color:'#46606c',on?5:1.2,on?0.94:.22);
 }
 for(let i=0;i<8;i++){
   const p=positions[i],isInfinity=i===7;
   dot(ctx,p.x,p.y,15,isInfinity?'#6b5f45':'#172d38');
   ctx.beginPath();ctx.arc(p.x,p.y,15,0,2*Math.PI);ctx.strokeStyle=isInfinity?'#e8c782':'#8da5ae';ctx.lineWidth=1.7;ctx.stroke();
   text(ctx,isInfinity?'∞':String(i),p.x,p.y+5,isInfinity?'#f2d390':'#d2e3e0',15,'center');
 }
 text(ctx,'4 / 28 edges',cx,h-7,band.color,14,'center');
}
function renderBands(){
 const selected=machine.view().band.ell;
 $('band-list').innerHTML=K.bands.map(b=>`<button class="band-btn" type="button" data-band="${b.ell}" aria-pressed="${selected===b.ell}" title="Spectral office ${b.office}; semantic cue ${K.semanticPalette[b.name]} is separate"><i class="swatch" style="--swatch:${b.color}"></i><strong>${b.name} · ${b.office}</strong><small>ν=${b.score>=0?'+':''}${b.score}</small></button>`).join('');
 $('band-list').querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{const selected=Number(b.dataset.band);machine.selectedBand=machine.selectedBand===selected?null:selected;render();}));
}
function renderTimeline(){
 const active=machine.occurrence===0?0:machine.view().stage.position;
 $('timeline').innerHTML=source.contacts.map(c=>`<div class="tick ${c.n>28?'delta':''} ${c.n===active?'active':''}" title="${c.n} ${c.owner} · ${c.word}">${c.n}</div>`).join('');
}
function renderReceipts(){
 const recent=machine.history.slice(-9).reverse();
 $('receipt-list').innerHTML=recent.length?recent.map(item=>item.kind==='turn'?`<div><b>#${item.occurrence} · ${item.contact.toString().padStart(2,'0')} ${item.word}</b> · θ/π=${item.thetaMultiplePi.toFixed(3)} · ${item.stage} · Π=I₄</div>`:`<div><b>config @${item.atOccurrence}</b> · v ${item.from.v}→${item.to.v} · ${item.from.side}→${item.to.side}</div>`).join(''):'No contact has been executed.';
}
function render(){
 const view=machine.view(),stage=machine.occurrence?view.stage:null,H=K.higgs(machine.v),active=machine.occurrence?view.active:null;
 const theta=stage?stage.theta:0;
 $('phase-read').innerHTML=`${Math.abs(Math.sin(theta))<1e-9?(Math.cos(theta)>0?'I':'−I'):'Uθ'}<small>θ/π = ${(stage?stage.wheel:0)}/14</small>`;
 $('flux-read').innerHTML=`${machine.comparison==='inside'?'+':'−'}χ<small>${machine.comparison} orientation</small>`;
 $('vevread').textContent=machine.v.toFixed(2);
 $('neutral').firstChild.textContent=fmt(H.neutralResidual);
 $('broken').firstChild.textContent=fmt(H.brokenT1Magnitude);
 $('norm2').textContent=fmt(H.norm2);
 $('potential').textContent=fmt(H.potential);
 $('higgs-state').textContent=machine.v===0?'symmetric reference':'U(1)em survives';
 $('metric-matrix').innerHTML=matTable(machine.comparison==='inside'?K.gInside:K.gOutside);
 $('flux-matrix').innerHTML=matTable(machine.comparison==='inside'?K.fInside:K.fOutside);
 $('metric-res').textContent=K.equal(K.gInside,K.gOutside)?'0 · PASS':'FAIL';
 $('flux-res').textContent=K.equal(K.fOutside,K.sm(K.fInside,-1))?'0 · PASS':'FAIL';
 for(const side of ['inside','outside']){$(side).classList.toggle('active',side===machine.comparison);$(side).setAttribute('aria-pressed',String(side===machine.comparison))}
 $('contact-title').innerHTML=active?`<span>${String(active.n).padStart(2,'0')}</span> · ${active.word}`:'<span>00</span> · Ready';
 $('contact-meta').textContent=active?`${active.owner} · ${active.angle} · ${view.stage.isDelta?'Δ spectral lift':'wheel traversal'} · receipt ${machine.occurrence}`:'One fixed reference. A new receipt for each executed contact.';
 $('contact-count').textContent=`${stage?stage.position:0} / 34`;
 $('cycles').textContent=Math.floor(machine.occurrence/34);
 $('stage-status').textContent=stage?(stage.isDelta?'6Δ · spectral carriage':'28-wheel · clock'):'Ready';
 $('state-label').textContent=`CLOCK ${machine.running?'RUNNING':'HELD'} · OCCURRENCE ${machine.occurrence}`;
 const band=view.band,other=view.mirrorBand;
 $('band-read').textContent=`${band.name} · ${band.office} · ν=${band.score}`;
 $('band-mirror').textContent=`${other.name} · ${other.office} · ν=${other.score}`;
 fieldFrame();wheelFrame();renderBands();renderTimeline();renderReceipts();
}
function next(n=1){machine.selectedBand=null;for(let i=0;i<n;i++)machine.next();render()}
function advanceTo(target){const current=machine.occurrence;const rem=current%34;let count;if(current===0)count=target;else if(rem===0)count=target;else if(rem<target)count=target-rem;else count=34-rem+target;next(count)}
function stop(){machine.running=false;if(timer!==null){clearInterval(timer);timer=null;}$('play').textContent='▶ Play';render()}
let timer=null;
$('play').addEventListener('click',()=>{if(timer!==null){stop();return;}machine.running=true;$('play').textContent='Ⅱ Pause';timer=setInterval(()=>next(1),700);render()});
$('step').addEventListener('click',()=>{stop();next(1)});
$('to28').addEventListener('click',()=>{stop();advanceTo(28)});
$('to34').addEventListener('click',()=>{stop();advanceTo(34)});
$('reset').addEventListener('click',()=>{stop();machine.reset();render()});
$('inside').addEventListener('click',()=>{machine.config(machine.v,'inside');render()});
$('outside').addEventListener('click',()=>{machine.config(machine.v,'outside');render()});
$('vev').addEventListener('input',()=>{machine.config(Number($('vev').value),machine.comparison);render()});
$('export').addEventListener('click',()=>{
 const report=JSON.stringify(machine.export(),null,2),blob=new Blob([report],{type:'application/json'}),url=URL.createObjectURL(blob),link=document.createElement('a');link.href=url;link.download='CMMM_010w_occurrence_receipt.json';document.body.appendChild(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),500);
});
addEventListener('pagehide',()=>{if(timer!==null){clearInterval(timer);timer=null;}});
addEventListener('resize',()=>render());
machine.running=false;
render();
})();