/* 010ad — S2 hemisphere / K8 addresses / retained signal & receipt checks */
'use strict';
const assert=require('node:assert/strict');
const A=require('./aperture_core.js');
const K=require('./cmmm_core_010w.js');
const L=require('./pi_site_lattice.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
const EPS=3e-6;
let count=0;
const check=(s,v)=>{assert.ok(v,s);count++;};
const approx=(a,b,e=EPS)=>Math.abs(a-b)<=e;
const norm2=a=>a.reduce((s,v)=>s+v*v,0);
const test=F.test();check('renderer self-test',test.pass);
for(const [width,height] of [[1320,550],[480,270],[390,620],[1200,400]]){
 const grid=F.getGrid(128,92,width,height),again=F.getGrid(128,92,width,height);
 check('grid cache returned same instance',grid===again);
 check('spherical ROI has both parts',grid.activeCount>0&&grid.activeCount<grid.totalCount);
 let checked=0;
 for(let i=0;i<grid.totalCount;i++)if(grid.inside[i]){
  check('unit normal within float32 tolerance',approx(grid.nx[i]**2+grid.ny[i]**2+grid.nz[i]**2,1,3e-6));checked++;
 }
 check('all active normals checked',checked===grid.activeCount);
}
check('viewport keyed cache',F.getGrid(128,92,480,270)!==F.getGrid(128,92,490,270));
for(const text of ['π','Phi^2 = Phi + 1','Q=[[1,1],[1,0]]','Z/4 (+) Z/137 = Z/548','su(2) -> su(3) color lift','Color Meaning Memory Motion']){
 const packet=A.sourcePacket(text);
 check('valid exact encoded seed',packet.valid);
 const reads=[];
 for(const theta of [0,Math.PI/7,Math.PI/2,2*Math.PI]){
  const norm=A.signalRead(packet,theta,'inside'),sites=L.packetSites(packet,theta,'inside');
  const mirrored=A.signalRead(packet,theta,'outside');
  check('28 unique exact K8 edges',new Set(sites.sites.map(x=>x.edge.join(','))).size===28);
  check('finite Lagrange identity',approx(norm.total,1,1e-9));
  check('all seven band projectors',sites.bandSums.every((w,i)=>approx(w,norm.values[i].weight,1e-9)));
  check('mirror moment anti-symmetric',approx(norm.moment+mirrored.moment,0,1e-9));
  const vertices=F.eightVertices(theta,'inside',norm.inner,norm.moment);
  check('8 unit/unique S2 vertices',vertices.length===8&&vertices.every(x=>approx(norm2(x),1,1e-11))&&new Set(vertices.map(x=>x.map(n=>n.toFixed(4)).join(','))).size===8);
  const sp=F.spots(sites,theta,'inside',1,norm,28);
  check('28 source-owned signed edge addresses',sp.length===28&&sp.every(p=>p.edge.length===2&&approx(p.weight,p.signed**2,1e-12)));
  for(const p of sp){
   check('geodesic midpoint unit',approx(norm2(p.mid),1,1e-10));
   for(const t of [0,.25,.5,.75,1]){
    const arc=F.geodesic(p.vA,p.vB,t);
    check('geodesic point unit',approx(norm2(arc),1,1e-11));
    if(t===0)check('geodesic starts at native K8 vertex',arc.every((x,k)=>approx(x,p.vA[k],1e-10)));
    if(t===1)check('geodesic ends at native K8 vertex',arc.every((x,k)=>approx(x,p.vB[k],1e-10)));
   }
  }
  const pix=F.pixels(480,270,sites,theta,'inside',1,1,norm,28);
  check('pixel field 28 sites and masked hemisphere',pix.sites===28&&pix.activePixels>0&&pix.skippedPixels>0);
  check('scalar source controls dark pupil',pix.center.every(x=>x>=0&&x<=14)&&Math.abs(pix.pupilRadius-F.pupilRadius(norm.inner))<1e-12);
  check('same source/phase gives same RGB bytes',Buffer.from(pix.data).equals(Buffer.from(F.pixels(480,270,sites,theta,'inside',1,1,norm,28).data)));
  if(theta===2*Math.PI){
   const zero=L.packetSites(packet,0,'inside'),r0=A.signalRead(packet,0,'inside');
   const p0=F.pixels(480,270,zero,0,'inside',1,1,r0,0);
   check('full 2π return within one RGB value',p0.data.every((x,i)=>Math.abs(x-pix.data[i])<=1));
   for(let delta=29;delta<=34;delta++){
    const sel=F.deltaSelection(delta,'inside'),d=F.pixels(480,270,sites,theta,'inside',1,1,norm,delta);
    check('source band selected',sel.readBand===delta-28);
    check('Δ attention affects display only',!Buffer.from(pix.data).equals(Buffer.from(d.data))&&approx(norm.total,1));
    check('Δ deterministic receipt display',Buffer.from(d.data).equals(Buffer.from(F.pixels(480,270,sites,theta,'inside',1,1,norm,delta).data)));
   }
  }
  reads.push(F.sample(sp,.36,.21,theta,'inside',1,norm).join(','));
 }
 check('phase shifts retinal field in selected packet',new Set(reads).size>=2);
}
const m=new A.ApertureMachine(source);
const start=m.read().read.total;
for(let i=1;i<=34;i++){const rec=m.next();check('one contact one receipt',rec.occurrence===i);}
check('source closed at drift',m.base.history.at(-1).word==='Drift'&&m.occurrence===34);
check('28+6 keeps returned phase',m.read().stage.theta===2*Math.PI);
check('full retained source identity',approx(start,m.read().read.total,1e-10));
console.log(`PASS 010ad · ${count} spherical grid, K8 arcs, sourced RGB, Δ, and receipt checks`);
