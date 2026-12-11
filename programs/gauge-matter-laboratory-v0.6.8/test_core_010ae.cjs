/* 010ae — scalar-governed pupil, seven infinity rails, 21 retinal chords. */
'use strict';
const assert=require('node:assert/strict');
const A=require('./aperture_core.js');
const K=require('./cmmm_core_010w.js');
const L=require('./pi_site_lattice.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
let count=0;const check=(name,p)=>{assert.ok(p,name);count++;};
const close=(a,b,e=2e-9)=>Math.abs(a-b)<=e;
check('renderer self-test',F.test().pass);
for(const seed of ['π','Phi^2 = Phi + 1','Color Meaning Memory Motion','Q=[[1,1],[1,0]]']){
 const packet=A.sourcePacket(seed);
 for(const theta of [0,Math.PI/7,Math.PI/2,Math.PI,2*Math.PI]){
  const read=A.signalRead(packet,theta,'inside'),sites=L.packetSites(packet,theta,'inside');
  check('source Lagrange held',close(read.total,1)&&close(sites.total,1));
  const edge=F.spots(sites,theta,'inside',1,read,0);
  check('28 source edges retained',edge.length===28&&edge.every(p=>close(p.signed*p.signed,p.weight,1e-12)));
  const rails=edge.filter(p=>p.isInfinityRail),chords=edge.filter(p=>!p.isInfinityRail);
  check('7 + 21 families',rails.length===7&&chords.length===21);
  check('one infinity rail per band',new Set(rails.map(p=>p.ell)).size===7);
  check('rail endpoints at optical pole',rails.every(p=>p.vB[0]===0&&p.vB[1]===0&&p.vB[2]===1));
  check('native signed coefficients on every rail',rails.every(p=>p.edge.includes(7)&&p.mode===1));
  check('rail display width narrower than transverse',rails[0].width<chords[0].width);
  const radi=F.pupilRadius(read.inner);
  check('scalar-governed radius',close(radi,.135+.095*Math.abs(read.inner),1e-14));
  const center=F.complexBands(edge,0,0,1,1,theta,'inside',1,read);
  check('scalar pupil suppresses 7 display powers',center.power.every(w=>w===0)&&center.pupilMask===0);
  check('dark center computed not painted',center.rgb.every(v=>v>=0&&v<=14));
  const rim=F.sample(edge,radi,0,theta,'inside',1,read);
  check('source rim brighter than pupil',rim.reduce((a,b)=>a+b,0)>center.rgb.reduce((a,b)=>a+b,0)+12);
  const mid=F.sample(edge,.45,.17,theta,'inside',1,read);
  check('retinal field finite',mid.length===3&&mid.every(v=>v>=0&&v<=255));
  const pr=F.pixels(480,270,sites,theta,'inside',1,1,read,0);
  check('receipt carries pupil and family register',close(pr.pupilRadius,radi)&&close(pr.scalarOverlapSquared,read.inner**2)&&pr.families.infinityRails===7&&pr.families.transverseChords===21);
  check('held pixel byte identity',Buffer.from(pr.data).equals(Buffer.from(F.pixels(480,270,sites,theta,'inside',1,1,read,0).data)));
  const mirror=A.signalRead(packet,theta,'outside');
  check('mirrored K8 weights and moment',close(read.moment,-mirror.moment)&&close(mirror.total,1));
 }
}
const packet=A.sourcePacket('Color Meaning Memory Motion');
const read=A.signalRead(packet,2*Math.PI,'inside'),sites=L.packetSites(packet,2*Math.PI,'inside');
const zeroRead=A.signalRead(packet,0,'inside'),zeroSites=L.packetSites(packet,0,'inside');
const at28=F.pixels(480,270,sites,2*Math.PI,'inside',1,1,read,28);
const at0=F.pixels(480,270,zeroSites,0,'inside',1,1,zeroRead,0);
check('28 contact pixel return',Buffer.from(at28.data).equals(Buffer.from(at0.data)));
const deltas=[];
for(let n=29;n<=34;n++){
 const rr=F.spots(sites,2*Math.PI,'inside',1,read,n);
 const selected=rr.filter(p=>p.selectedDelta);
 check('one four-edge Delta matching',selected.length===4&&selected.every(p=>p.ell===n-28));
 check('Delta gain visible only to screen',selected.every(p=>p.deltaGain===1.55)&&rr.filter(p=>!p.selectedDelta).every(p=>p.deltaGain===.62));
 const pix=F.pixels(480,270,sites,2*Math.PI,'inside',1,1,read,n);
 check('Delta RGB differs from base',!Buffer.from(pix.data).equals(Buffer.from(at28.data)));
 check('Delta does not mutate source norms',close(read.total,1)&&sites.bandSums.every((w,i)=>close(w,read.values[i].weight)));
 deltas.push(Buffer.from(pix.data).toString('base64'));
}
check('six different Delta pixel images',new Set(deltas).size===6);
const p2=A.sourcePacket('π');
check('different sources change optical radius',Math.abs(F.pupilRadius(read.inner)-F.pupilRadius(A.signalRead(p2,0).inner))>1e-3);
for(const theta of [0,Math.PI/3,Math.PI,2*Math.PI]){
 const a=A.sourceCoframeRead(packet,theta,1,'inside'),b=A.sourceCoframeRead(packet,theta,1,'outside');
 check('four dimensional coframe g invariant',close(a.metric,b.metric)&&close(a.metric,a.expectedMetric));
 check('four dimensional f mirror reversal',close(a.flux,-b.flux));
}
const m=new A.ApertureMachine(source);
for(let i=1;i<=34;i++){
 const c=m.next();check('one contact one receipt',c.occurrence===i&&c.stateChecksumFNV32?.length===8);
}
check('Drift endpoint',m.occurrence===34&&m.base.history.at(-1).word==='Drift');
console.log(`PASS 010ae · ${count} scalar pupil, 7+21 rail/chord, contrast, delta, mirror, and receipt checks`);
