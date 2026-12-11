/* 010ab witness: source-owned signed K8 amplitudes enter coherent
 * intra-band SCREEN interference, without changing the finite carrier.
 */
'use strict';
const assert=require('node:assert/strict');
const A=require('./aperture_core.js'),L=require('./pi_site_lattice.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
let tests=0;
function test(label,pass){assert.ok(pass,label);tests++;}
const hashes=new Set(), thetas=[0,2*Math.PI/28,Math.PI/2,2*Math.PI];
const texts=['π','Meaning is the memory of return 🌈','i√7 Ξ Φ(π)'];
for(const text of texts){
 const packet=A.sourcePacket(text);test('prepared source '+text,packet.valid);
 for(const theta of thetas){
  for(const side of ['inside','outside']){
   const read=A.signalRead(packet,theta,side);
   const sites=L.packetSites(packet,theta,side);
   test('28 signed source sites',sites.sites.length===28);
   test('Lagrange in source, not pixel',Math.abs(sites.total-1)<3e-10);
   test('seven projector weights retained',sites.bandSums.every((w,ell)=>Math.abs(w-read.values[ell].weight)<3e-10));
   const sp=F.spots(sites,theta,side,1,read,0);
   test('one site for each slot/frequency',sp.every(p=>p.mode===p.slot+1&&Number.isFinite(p.signed)));
   const at=F.complexBands(sp,.29,-.13);
   test('seven complex-band screen amplitudes',at.re.length===7&&at.im.length===7);
   const pix=F.pixels(480,270,sites,theta,side,1,1,read,0);
   test('valid RGB buffer',pix.data.length===pix.width*pix.height*4&&pix.data.every(x=>x>=0&&x<=255));
   test('held bytes deterministic',Buffer.from(pix.data).equals(Buffer.from(F.pixels(480,270,sites,theta,side,1,1,read,0).data)));
   hashes.add(Buffer.from(pix.data).toString('base64').slice(0,70)+pix.mean.toFixed(2));
   // Delta carries a new band selection address; it is not a new R8 state.
   if(theta===2*Math.PI){
    const d=F.pixels(480,270,sites,theta,side,1,1,read,34);
    // Revised 010ac display contract: contact 34 selects P6 in the display;
    // the 28->34 SOURCE read remains at precisely the same returned θ=2π.
    test('28->34 unmodified source projector identity',sites.bandSums.every((w,ell)=>Math.abs(w-read.values[ell].weight)<3e-10));
    test('28->34 Δ display attention changes emitted RGB',!Buffer.from(pix.data).equals(Buffer.from(d.data)));
    const f=F.spots(sites,theta,side,1,read,34);
    const selected=side==='inside'?6:1;
    test('delta band selector has the mirror-correct address',f.filter(s=>s.selectedDelta).length===4&&f.filter(s=>s.selectedDelta).every(s=>s.ell===selected));
   }
  }
 }
}
test('different sources/angles produce different fields',hashes.size>3);
// Intra-band complex interference: for a band, |sum ψ_j|² differs from
// sum |ψ_j|² due to explicit cross terms, with the same d and w inputs.
const packet=A.sourcePacket('π · signed K8 interference');
const r=A.signalRead(packet,Math.PI/7,'inside');
const pi=L.packetSites(packet,Math.PI/7,'inside');
const spots=F.spots(pi,Math.PI/7,'inside',1,r);
const full=F.complexBands(spots,.24,.33);
let hasCrossTerms=false;
for(let ell=0;ell<7;ell++){
 const intensity=full.re[ell]**2+full.im[ell]**2;
 let singles=0;
 for(const p of spots.filter(s=>s.ell===ell)){
  const other=spots.map(s=>({...s,amplitude:s===p?s.amplitude:0}));
  const amp=F.complexBands(other,.24,.33);
  singles+=amp.re[ell]**2+amp.im[ell]**2;
 }
 if(Math.abs(intensity-singles)>1e-5)hasCrossTerms=true;
}
test('actual coherent intra-band interference cross terms',hasCrossTerms);
// Same signed coefficients at 0 and 2π; same emitted pixels.
const zero=L.packetSites(packet,0,'inside'),turn=L.packetSites(packet,2*Math.PI,'inside');
const z=F.pixels(640,360,zero,0,'inside',1,1,zero.read,0).data;
const t=F.pixels(640,360,turn,2*Math.PI,'inside',1,1,turn.read,28).data;
test('full phase return within one sRGB quantum',z.every((value,i)=>Math.abs(value-t[i])<=1));
const m=new A.ApertureMachine(source);
const z0=m.read();test('zero contact has zero phase',m.occurrence===0&&z0.stage.theta===0);
for(let i=1;i<=34;i++){const receipt=m.next();test('receipted one-to-one clock '+i,receipt.occurrence===i&&m.read().stage.theta===2*Math.PI*Math.min(i,28)/28);}
test('return phase stays at 2π through Drift',m.read().stage.theta===2*Math.PI&&m.base.history.at(-1).word==='Drift');
console.log(`PASS 010ac replay of 010ab source invariants · ${tests} signed-source / interference / Δ-selection / deterministic RGB / closure checks`);
