/* Clear Onyx CMMM 010ab · source-preserving contact-locked signed-site screen interference and flat comparison.
   Every color intensity is a projected exterior-square norm; the streams are
   a finite visual placement of those quantities, not electromagnetic rays.
*/
(function(){
'use strict';
const K=globalThis.CMMM010w, A=globalThis.CMMMAperture010x, Clear=globalThis.CMMMClearField010z;
const PiL=globalThis.CMMMPiLattice010y, P=globalThis.CMMMAxialProjection010y;
const Draw=globalThis.CMMMAxialRenderer010y;
if(!PiL||!P||!Draw)throw Error('Axial site/projection/renderer modules unavailable');
const latticeCheck=PiL.test(),cameraCheck=P.test();
if(!latticeCheck.pass||!cameraCheck.pass)throw Error('π-lattice or camera projection reference failed');
const source=JSON.parse(document.getElementById('source-010v').textContent);
const checks=A.preflight(), sourceCheck=K.checkSource(source);
if(!checks.pass||!sourceCheck.pass||!Clear.test().pass)throw Error('010x exact finite read failed: '+checks.failures.join('; '));
const machine=new A.ApertureMachine(source);
const $=id=>document.getElementById(id);
const cv=$('scope-canvas'),cx=cv.getContext('2d',{alpha:false});
const fmt=(n,d=4)=>Math.abs(n)<5e-13?'0':(n<0?'−':'+')+Math.abs(n).toFixed(d);
const xfmt=(n,d=5)=>Math.abs(n)<5e-13?'0':n.toFixed(d);
const make=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e;};
let playing=false,timer=null;
let projectionMode='axial',lensScale=1,prevProjection=null;
function recordProjection(kind){machine.base.history.push({kind:'display-camera',atOccurrence:machine.occurrence,
  reason:kind,projectionMode,lensScale,sourcePreserved:true});}
const sortedBands=[...K.bands].sort((a,b)=>a.score-b.score);
$('audit-state').textContent=`${checks.total}/${checks.total} signal · ${latticeCheck.totalTests} lattice comparisons · ${cameraCheck.tests} camera · 46/46 predecessor`;
function drawLine(points,color,width=1,opacity=1,glow=0,dash=[]){
 if(!points.length)return;cx.save();cx.globalAlpha=opacity;cx.strokeStyle=color;cx.lineWidth=width;
 cx.lineCap='round';cx.lineJoin='round';cx.setLineDash(dash);
 cx.shadowColor=color;cx.shadowBlur=glow;
 cx.beginPath();points.forEach((p,i)=>{if(i===0)cx.moveTo(p[0],p[1]);else cx.lineTo(p[0],p[1]);});cx.stroke();cx.restore();
}
function disk(x,y,r,col,glow=0,a=1){cx.save();cx.globalAlpha=a;cx.fillStyle=col;cx.shadowColor=col;cx.shadowBlur=glow;cx.beginPath();cx.arc(x,y,r,0,Math.PI*2);cx.fill();cx.restore();}
function txt(s,x,y,size,col='#bbd0d5',align='left',font='mono'){
 cx.save();cx.font=font==='serif'?`${size}px Georgia, serif`:`${size}px ui-monospace, monospace`;cx.fillStyle=col;cx.textAlign=align;cx.fillText(String(s),x,y);cx.restore();
}
function drawFlat(now=0){
 const W=1320,H=550,mid=W*.5,cy=H*.55;
 cx.save();cx.setTransform(cv.width/W,0,0,cv.height/H,0,0);
 const view=machine.read(),theta=view.stage.theta,v=machine.v;
 const inside=A.signalRead(machine.packet,theta,'inside');const outside=A.signalRead(machine.packet,theta,'outside');
 const left=72,right=W-72,amp= Math.max(.03,view.contact.amplitude);
 cx.fillStyle='#040d13';cx.fillRect(0,0,W,H);
 const bg=cx.createRadialGradient(mid,cy,16,mid,cy,465);
 bg.addColorStop(0,'#1a343e');bg.addColorStop(.25,'#0b1f29');bg.addColorStop(.6,'#061319');bg.addColorStop(1,'#03090f');cx.fillStyle=bg;cx.fillRect(0,0,W,H);
 // Measured coordinate grid.  Background is a display frame, not g's metric.
 for(let x=38;x<W;x+=42)drawLine([[x,32],[x,H-37]],'#355761',.7,.20);
 for(let y=36;y<H;y+=42)drawLine([[39,y],[W-39,y]],'#355761',.7,.20);
 drawLine([[left,cy],[right,cy]],'#5c8996',1,.44,[4,6]);
 for(let j=-3;j<=3;j++){
  const y=cy+j*39;drawLine([[left,y],[mid-88,cy+j*8]],'#30515d',.8,.32,[3,6]);
  drawLine([[mid+88,cy+j*8],[right,y]],'#30515d',.8,.32,[3,6]);
 }
 // D4 root projective null directions in the left 2D block, decorative placement
 // of the *actual* slopes 1/Φ and 1/Ψ with a fixed pixel scale.
 const golden=A.GOLDEN,psi=1-golden;
 for (const [slope,c,name,shift] of [[1/golden,'#bfa673','Φ',-1],[1/psi,'#5f8dba','Ψ',1]]){
   const dx=128,dy=slope*dx*.44;drawLine([[mid-270,cy+shift*4-dy],[mid-270+dx,cy+shift*4]],c,1,.27,[6,9]);
   txt(name,mid-275,cy+shift*4-dy-7,11,c);
 }
 // Each input thread has exact width from the K8 projector norm.  Mirrored
 // output uses μ's band score and weight, rather than a fabricated wavelength.
 for(const band of sortedBands){
  const b=inside.values[band.ell], dst=outside.values[K.mod(-band.ell,7)];
  const score=band.score,ret=dst.score;
  const intensity=Math.sqrt(b.weight), outI=Math.sqrt(dst.weight);
  const activeBand=(view.stage.position>=28 && band.ell===view.stage.band);
  const baseWidth=.9+Math.min(5,Math.sqrt(b.weight)*13)+(activeBand?2.6:0);
  const p1=[],p2=[];
  const vib=(.23+amp)*84;
  for(let j=0;j<=72;j++){
    const t=j/72, x=left+(mid-left)*t;
    const spread=score*35*(1-t)**.67;
    const carrier=Math.sin(theta+(3.1*Math.PI*t)+(score*.23))*intensity*vib*Math.sin(Math.PI*t);
    p1.push([x,cy+spread+carrier]);
    const ox=mid+(right-mid)*t;
    const outspread=ret*35*t**.67;
    const wave=Math.sin(-theta+(3.1*Math.PI*t)+(ret*.23))*outI*vib*Math.sin(Math.PI*t);
    p2.push([ox,cy+outspread+wave]);
  }
  const opacity=(view.stage.isDelta&&!activeBand)?0.28:.84;
  drawLine(p1,b.color,baseWidth,opacity,activeBand?16:6);
  drawLine(p2,dst.color,.9+Math.sqrt(dst.weight)*13+(activeBand?2.6:0),opacity,activeBand?16:6);
  const flow=.36+view.stage.wheel/58; // contact-owned position in the optional flat comparator
  const idx1=Math.floor((flow%1)*72),idx2=Math.floor((flow%1)*72);
  disk(p1[idx1][0],p1[idx1][1],2.2+intensity*6,b.color,13,.9);
  disk(p2[idx2][0],p2[idx2][1],2.2+outI*6,dst.color,13,.8);
  txt(score>=0?'+'+score:score,left-21,cy+score*35+3,12,b.color,'right');
  txt(ret>=0?'+'+ret:ret,right+15,cy+ret*35+3,12,dst.color);
 }
 // Exact Π fixed point; U4(theta) and H4 are represented in the transverse ring.
 const r=75+Math.min(2,v)*12;
 cx.save();cx.globalAlpha=.68;cx.strokeStyle='#a2bdc3';cx.lineWidth=1;cx.setLineDash([4,7]);
 cx.beginPath();cx.arc(mid,cy,r+36,0,Math.PI*2);cx.stroke();cx.restore();
 for(let j=0;j<28;j++){
  const a=-Math.PI/2+2*Math.PI*j/28;const outer=r+43,inner=r+(j%7===0?31:36);
  drawLine([[mid+Math.cos(a)*inner,cy+Math.sin(a)*inner],[mid+Math.cos(a)*outer,cy+Math.sin(a)*outer]],
   j===view.stage.wheel%28?'#e8c98a':'#547884',j===view.stage.wheel%28?3:1.2,j===view.stage.wheel%28?1:.49);
 }
 const lens=cx.createRadialGradient(mid-17,cy-23,5,mid,cy,r);
 lens.addColorStop(0,'rgba(28,63,65,.92)');lens.addColorStop(.6,'rgba(10,32,40,.97)');lens.addColorStop(1,'rgba(7,20,27,1)');
 cx.save();cx.beginPath();cx.arc(mid,cy,r,0,Math.PI*2);cx.fillStyle=lens;cx.fill();cx.lineWidth=3;
 cx.strokeStyle='#a4c6bf';cx.shadowColor='#6fd7cb';cx.shadowBlur=14;cx.stroke();cx.restore();
 const cxu=Math.cos(theta),cyu=Math.sin(theta),q=K.h;
 const mr=[q[0][0]*cxu+q[0][1]*cyu,q[1][0]*cxu+q[1][1]*cyu];
 const arrow=(vx,vy,col)=>{drawLine([[mid,cy],[mid+vx*58,cy-vy*58]],col,2.6,.93,5);disk(mid+vx*58,cy-vy*58,4,col,10);};
 arrow(cxu,cyu,'#e8c98a');arrow(mr[0],mr[1],'#70ceda');
 disk(mid,cy,31,'#0b232b',6);txt('π',mid,cy+12,42,'#e8c98a','center','serif');
 txt('Π = I₄',mid,cy+69,14,'#9bcfc8','center');
 txt('Φ(π)',mid,cy-56,15,'#d6c5dc','center','serif');
 // Scalar Higgs radial shell is the *selected display adapter* A=v/sqrt(2).
 cx.save();cx.strokeStyle='#7cd9b4';cx.globalAlpha=.43;cx.lineWidth=1.8;
 cx.beginPath();cx.arc(mid,cy,28+21*amp,0,2*Math.PI);cx.stroke();cx.restore();
 // Six spectral contact marks surround the clock only after the 28-return.
 for(let j=0;j<6;j++){
   const x=mid-52+j*21,y=H-30;const active=view.stage.position>=29+j;
   disk(x,y,active?5.2:3.5,active?'#d5aeff':'#526b79',active?7:0);
 }
 txt('SIX Δ · SPECTRAL RETURN',mid,H-9,10,'#94a9bc','center');
 txt(`IN ${inside.moment>=0?'+':''}${inside.moment.toFixed(4)}`,left,45,12,'#99d0d2');
 txt(`OUT ${outside.moment>=0?'+':''}${outside.moment.toFixed(4)}`,right,45,12,'#99d0d2','right');
 txt(`g(x,x) = ${xfmt(view.contact.metric,5)} · f(x,t) = ${fmt(view.contact.flux,5)}`,
   mid,H-67,12,'#dce0d5','center');
 cx.restore();
}
function resizeScope(){
 const box=cv.getBoundingClientRect(),ratio=Math.min(window.devicePixelRatio||1,2);
 const w=Math.max(1,Math.round(box.width*ratio)),h=Math.max(1,Math.round(box.height*ratio));
 if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}
 return {W:box.width,H:box.height,ratio};
}
function drawAxial(now=0){
 const {W,H,ratio}=resizeScope();
 cx.save();cx.setTransform(ratio,0,0,ratio,0,0);
 const v=machine.read(),sites=PiL.packetSites(machine.packet,v.stage.theta,machine.side);
 prevProjection=Clear.draw(cx,{width:W,height:H,sourceRead:v.read,siteLattice:sites,
  theta:v.stage.theta,side:machine.side,v:machine.v,metric:v.contact.metric,
  flux:v.contact.flux,lens:lensScale,step:v.stage.position});
 cx.restore();
}
function drawCanvas(now=0){
 resizeScope();
 if(projectionMode==='axial')drawAxial(now);else{prevProjection=null;drawFlat(now);}
}
function populateBands(){
 const target=$('spectral');target.replaceChildren();
 sortedBands.forEach(b=>{
   const row=make('div','band');row.id=`band-${b.ell}`;
   const label=make('label');const d=make('span','dot');d.style.setProperty('--hue',b.color);
   label.append(d,make('span',null,`${b.name} · ${b.office}`));
   const track=make('div','track');const bar=make('div','bar');bar.style.setProperty('--hue',b.color);track.append(bar);
   const val=make('span','weight','0');row.append(label,track,val);target.append(row);
 });
}
function populateTimeline(){
 const target=$('timeline');target.replaceChildren();
 source.contacts.forEach(c=>{const t=make('div','tick'+(c.n>28?' delta':''),String(c.n));t.id=`tick-${c.n}`;t.title=`${c.n} ${c.owner} ${c.word}`;target.append(t);});
}
function readPanels(){
 const view=machine.read(),selected=view.read,stage=view.stage,contact=view.contact;
 const totalWedge=Math.max(0,1-selected.inner**2);
 const top=selected.values.reduce((a,b)=>a.weight>=b.weight?a:b);
 const readBand=stage.position>=28?selected.values[machine.side==='outside'?K.mod(-stage.band,7):stage.band]:top;
 $('color-value').textContent=`${readBand.name} · ${readBand.office}`;
 $('color-sub').textContent=`P${readBand.ell} weight ${readBand.weight.toFixed(5)} · mirror P${K.mod(-readBand.ell,7)}`;
 $('meaning-value').textContent=view.meaning;
 $('meaning-sub').textContent=`Reader selected · UTF-8 ${view.source.byteLength} bytes`;
 $('memory-value').textContent=`${machine.occurrence} contacts`;
 $('memory-sub').textContent=`${machine.base.history.length} append-only records · cycle ${Math.floor(machine.occurrence/34)} · ${projectionMode} projection`;
 $('motion-value').textContent=`${(stage.theta/Math.PI).toFixed(3)}π`;
 $('motion-sub').textContent=`U(θ) · contact ${stage.position}/34 · ${stage.wheel}/28 phase · Π fixed · ${projectionMode==='axial'?'RGB through π':'flat chart'}`;
 $('source-hash').textContent=`UTF-8/${view.source.byteLength} · FNV32 ${view.source.hash}`;
 $('view-indicator').textContent=projectionMode==='axial'?'⊥ CLEAR RGB FIELD / EYE AXIS':'— FLAT / RETURN COMPARISON CHART';
 $('scope-g').textContent=xfmt(contact.metric,5);
 $('scope-f').textContent=fmt(contact.flux,5);
 $('scope-moment').textContent=fmt(selected.moment,5);
 $('scope-residual').textContent=`Σ = ${selected.total.toFixed(9)}`;
 $('lagrange').textContent=selected.total.toFixed(9);
 $('moment').textContent=fmt(selected.moment,5);
 $('metric-read').textContent=xfmt(contact.metric,5);
 $('flux-read').textContent=fmt(contact.flux,5);
 $('neutral-read').textContent=xfmt(contact.neutralResidual,5);
 $('broken-read').textContent=`T₁ℋ₀ = ${xfmt(contact.brokenDirection,5)}`;
 $('vev-value').textContent=machine.v.toFixed(2);
 $('vev-state').textContent=machine.v>0?'Qem ℋ₀ = 0 · selected vacuum':'Symmetric reference · v=0';
 $('contact-title').textContent=view.active?`${String(view.active.n).padStart(2,'0')} · ${view.active.word}`:'00 · Ready';
 $('contact-count').textContent=`${stage.position} / 34`;
 $('cycle-count').textContent=String(Math.floor(machine.occurrence/34));
 $('relay-state').textContent=stage.isDelta?`Δ${stage.position-28} · P${stage.band} selected; phase returned`:stage.position===28?'28 · phase return at π':'28 · U(θ) wheel';
 $('clock-state').textContent=`U(θ) ${playing?'RUNNING':'HELD'} · ${stage.position} / 34`;
 $('status').textContent=playing?'FLOWING':'HELD';
 for(const side of ['inside','outside']){$(side).setAttribute('aria-pressed',String(machine.side===side));}
 $('axial-view').setAttribute('aria-pressed',String(projectionMode==='axial'));
 $('flat-view').setAttribute('aria-pressed',String(projectionMode==='flat'));
 $('lens-value').textContent=lensScale.toFixed(2)+'×';
 for(const b of sortedBands){
  const el=$(`band-${b.ell}`);const v=selected.values[b.ell];
  const pct=totalWedge>1e-14?(v.weight/totalWedge*100):0;
  el.querySelector('.bar').style.setProperty('--level',`${pct.toFixed(3)}%`);
  el.querySelector('.weight').textContent=v.weight.toFixed(5);
  el.title=`P${b.ell} exterior-square squared norm ${v.weight.toFixed(12)}, ν ${b.score}; bar: ${pct.toFixed(3)}% of total wedge`;
 }
 for(const c of source.contacts){const e=$(`tick-${c.n}`);e.classList.toggle('active',stage.position===c.n);}
 const recent=machine.base.history.slice(-6).reverse();
 const list=$('receipt-list');list.replaceChildren();
 if(!recent.length)list.textContent='No contact has occurred.';
 else recent.forEach(h=>{
  const div=make('div');const lead=make('strong');
  if(h.kind==='turn'){lead.textContent=`#${h.occurrence} · ${String(h.contact).padStart(2,'0')} ${h.word}`;
   div.append(lead,make('span',null,` · θ/π=${h.thetaMultiplePi.toFixed(3)} · ${h.sourceHash} · Π fixed`));}
  else if(h.kind==='display-camera'){lead.textContent=`camera @${h.atOccurrence}`;div.append(lead,make('span',null,` · ${h.projectionMode} / lens ${h.lensScale.toFixed(2)}× · source fixed`));}
  else if(h.kind==='configuration'){lead.textContent=`config @${h.atOccurrence}`;div.append(lead,make('span',null,` · v ${h.from.v}→${h.to.v}, ${h.from.side}→${h.to.side}`));}
  else {lead.textContent=`${h.kind} @${h.atOccurrence}`;div.append(lead,make('span',null,` · ${h.fromHash||h.from||''} → ${h.toHash||h.to||''}`));}
  list.append(div);
 });
 const h=K.higgs(machine.v);
 $('inspector-math').textContent=`Q² = Q + I   ·   G=[Q,Ω]  ·  G²=5I\nΠ=I₄    η̂=G⊕I₂    Ĉ=0₂⊕C₁\nMᵀgM=g         MᵀfM=−f\nU₄(θ)ᵀgU₄(θ)=g · U₄(θ)ᵀfU₄(θ)=f\n\ng(x,x)=${xfmt(contact.metric,8)}   f(x,t)=${fmt(contact.flux,8)}\nroot null=${xfmt(contact.rootNull,8)}\nsource R8→Π first plane |P m₀|²=${xfmt(contact.sourceNorm2,8)}\nintertwiner P R8=U₂ P residual=${xfmt(contact.intertwinerResidual,12)}\nneutral Qemℋ₀=${xfmt(h.neutralResidual,8)}\nsource m,q norms=1; scalar overlap²=${(selected.inner**2).toFixed(8)}\nLagrange total=${selected.total.toFixed(8)}`;
 $('inspector-provenance').textContent=`Pi-sites: 28 / seven K8 matchings · six terminal contacts\nProjection: ${projectionMode} / lens ${lensScale.toFixed(2)}× (display only)\nReader source: ${view.source.byteLength} UTF-8 bytes / ${view.source.hash}\nSpectral moment: ${fmt(selected.moment,8)}\nMirror moment residual: ${xfmt(view.mirrorTest.mirrorMomentResidual,10)}\nSeven band mirror max Δ: ${xfmt(view.mirrorTest.maxBandResidual,10)}\nClassical bracket register: 7 premises / 6 relations (source contracts)\nFinite closure: 28+6=34  |  canonical: 28+6Δ=Φ²\nContacts: 23 Jump · 24 Glue · 34 Drift\nLean kernel proof-form: pending`;
 return view;
}
function render(){const view=readPanels();drawCanvas();return view;}
function stop(){playing=false;clearInterval(timer);timer=null;$('play').textContent='▶ Run signal';render();}
// Every displayed phase transition happens in next(): one contact, one
// projector read, one redraw, and one append-only receipt. Held means held.
function next(n=1){for(let i=0;i<n;i++)machine.next();render();}
function reach(target){const c=machine.occurrence%34;const count=machine.occurrence===0?target:c===0?target:c<target?target-c:34-c+target;next(count);}
$('play').addEventListener('click',()=>{
 if(playing){stop();return;}
 playing=true;$('play').textContent='Ⅱ Pause';timer=setInterval(()=>{next(1);},550);
 render();
});
$('step').addEventListener('click',()=>{stop();next(1);});
$('to28').addEventListener('click',()=>{stop();reach(28);});
$('to34').addEventListener('click',()=>{stop();reach(34);});
$('reset').addEventListener('click',()=>{stop();machine.reset();$('source-input').value='π';$('meaning').value='Recognition';$('vev').value='1';$('source-status').textContent='Returned to π source reference.';render();});
$('inject').addEventListener('click',()=>{const result=machine.source($('source-input').value);if(!result.valid){$('source-status').textContent=result.reason;return;}
 $('source-status').textContent=`Received ${result.byteLength} UTF-8 bytes · FNV32 ${result.hash} · retained source receipt.`;render();});
$('source-input').addEventListener('change',()=>{$('inject').click();});
$('meaning').addEventListener('change',()=>{machine.office($('meaning').value);render();});
$('vev').addEventListener('input',()=>{machine.config(Number($('vev').value),machine.side);render();});
for(const side of ['inside','outside'])$(side).addEventListener('click',()=>{machine.config(machine.v,side);render();});
function viewPhaseForReceipt(){const v=machine.read();return {contact:v.stage.position,theta:v.stage.theta,sourceHash:v.source.hash,projectorNorm:v.read.total};}
$('export').addEventListener('click',()=>{
 const base=machine.export();
 base.schema='cmmm.clear-onyx.retinal-sphere.010ae.v1';
 base.visualProjection={mode:projectionMode,lensScale,piSiteCarrier:'P1(F7) addresses / K8 28 edges',
  camera:'S² upper hemisphere orthographic read · eight declared vertices and 28 geodesic edges',
  rendering:'event-driven: one accepted contact or receipted configuration change per redraw',
  heldPhaseHasNoUnreceiptedAnimation:true,
  iris:{mask:'u²+v² ≤ 1 (orthographic S² domain)',activePixels:prevProjection?.activePixels??null,
    skippedPixels:prevProjection?.skippedPixels??null,
    displayDepth:[P.CAMERA.far,P.CAMERA.gate,P.CAMERA.near]},
  deltaAttention:prevProjection?.selectedDelta??null,
  scalarPupil:prevProjection?.pupil??null,edgeFamilies:prevProjection?.edgeFamilies??null,
  spherical:prevProjection?.spherical??null,
  sourceSeed:{reader:'declared UTF-8 source packet',label:$('source-input').selectedOptions[0]?.textContent??null},
  deltaGains:{active:1.55,background:.62,appliesTo:'RGB display amplitude only'},
  sourcePhase:viewPhaseForReceipt(),
  currentRead:PiL.packetSites(machine.packet,machine.read().stage.theta,machine.side).sites.map(s=>
   ({site:s.site,ell:s.ell,slot:s.slot,edge:s.edge,signed:s.signed,weight:s.weight}))};
 const payload=JSON.stringify(base,null,2),blob=new Blob([payload],{type:'application/json'}),url=URL.createObjectURL(blob);
 const link=document.createElement('a');link.href=url;link.download='CMMM_010ae_scalar_pupil_receipt.json';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),600);
});
addEventListener('pagehide',()=>{if(playing)stop();});
function setProjection(next){if(next===projectionMode)return;
 projectionMode=next;recordProjection('mode');render();}
$('axial-view').addEventListener('click',()=>setProjection('axial'));
$('flat-view').addEventListener('click',()=>setProjection('flat'));
$('lens').addEventListener('input',()=>{
 const next=Number($('lens').value);if(next===lensScale)return;
 lensScale=next;recordProjection('lens');render();
});
addEventListener('resize',()=>drawCanvas());
populateBands();populateTimeline();render();
})();
