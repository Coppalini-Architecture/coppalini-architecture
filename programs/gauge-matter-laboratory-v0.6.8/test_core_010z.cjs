const assert=require('node:assert/strict');
const K=require('./cmmm_core_010w.js');
const A=require('./aperture_core.js');
const L=require('./pi_site_lattice.js');
const V=require('./axial_projection.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
let count=0;const check=(label,condition)=>{assert(condition,label);count++};
check('109 predecessor aperture checks',A.preflight().pass&&A.preflight().total===109);
check('2024 inherited lattice checks',L.test().pass&&L.test().totalTests===2024);
check('28 inherited camera checks',V.test().pass&&V.test().tests===28);
check('display palette itself passes',F.test().pass);
for(const text of ['π','Ξ / memory return','Higgs Φ(π) · rainbow 🌈']){
 const packet=A.sourcePacket(text);check('source valid '+text,packet.valid);
 for(const theta of [0,Math.PI/7,Math.PI/2,Math.PI,2*Math.PI]){
  const inside=L.packetSites(packet,theta,'inside');const outside=L.packetSites(packet,theta,'outside');
  check('28 values exactly',inside.sites.length===28&&outside.sites.length===28);
  check('Lagrange retains 1',Math.abs(inside.total-1)<3e-10&&Math.abs(outside.total-1)<3e-10);
  check('7 weights exactly',inside.bandSums.every((w,i)=>Math.abs(w-inside.read.values[i].weight)<1e-10));
  const field=F.pixels(960,540,inside,theta,'inside',1,1,.16);
  check('pixel dimensions/bounded values',field.width>50&&field.height>50&&field.data.every(x=>x>=0&&x<=255));
  check('full screen is RGB',field.data.length===field.width*field.height*4&&field.data[3]===255);
  check('center is source-apodized optical pupil',field.center.every(x=>x>=0&&x<=14)&&field.pupilRadius>=.135&&field.pupilRadius<=.2301);
 }
}
const m=new A.ApertureMachine(source),packet=m.packet;
const initial=L.packetSites(packet,0,'inside');
const sr=F.spots(initial,0,'inside',1,0);
const p0=F.sample(sr,0,0,0,'inside',1);
const different=A.sourcePacket('Meaning is the memory of return');
const sd=F.spots(L.packetSites(different,0,'inside'),0,'inside',1,0);
check('source changes scalar pupil radius',Math.abs(F.pupilRadius(initial.read.inner)-F.pupilRadius(L.packetSites(different,0,'inside').read.inner))>1e-4);
check('source changes optical field',JSON.stringify(F.sample(sr,.43,.21,0,'inside',1))!==JSON.stringify(F.sample(sd,.43,.21,0,'inside',1)));
const pm=L.packetSites(packet,0,'outside');const ss=F.spots(pm,0,'outside',1,0);
check('mirror changes emitted field',JSON.stringify(F.sample(sr,.4,.2,0,'inside',1))!==JSON.stringify(F.sample(ss,.4,.2,0,'outside',1)));
check('mirror preserves metric',Math.abs(A.punctureRead(0,1,'inside').metric-A.punctureRead(0,1,'outside').metric)<1e-10);
check('mirror reverses 2-form',Math.abs(A.punctureRead(0,1,'inside').flux+A.punctureRead(0,1,'outside').flux)<1e-10);
check('lens changes only projection',JSON.stringify(F.sample(sr,.4,.2,0,'inside',1))!==JSON.stringify(F.sample(F.spots(initial,0,'inside',1.35,0),.4,.2,0,'inside',1))&&initial.total===L.packetSites(packet,0,'inside').total);
check('phase return maps same pixel',F.sample(sr,.24,.63,0,'inside',1).every((x,i)=>Math.abs(x-F.sample(F.spots(L.packetSites(packet,2*Math.PI,'inside'),2*Math.PI,'inside',1,0),.24,.63,2*Math.PI,'inside',1)[i])<=1));
for(let i=0;i<34;i++)m.next();
check('34 contacts and Drift',m.occurrence===34&&m.base.history.filter(e=>e.kind==='turn').at(-1).word==='Drift');
console.log(`PASS Clear RGB Field 010z · ${count} additional checks; inherited 109 / 2024 / 28 source audits; 34-contact receipt.`);
