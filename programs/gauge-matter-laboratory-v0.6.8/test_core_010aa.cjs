const assert=require('node:assert/strict');
const K=require('./cmmm_core_010w.js');
const A=require('./aperture_core.js');
const L=require('./pi_site_lattice.js');
const V=require('./axial_projection.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
let count=0;
function check(message,predicate){assert(predicate,message);count++;}
const close=(a,b=0,eps=2e-10)=>Math.abs(a-b)<eps;
check('legacy root exact',K.runChecks().pass&&K.runChecks().total===46);
check('legacy aperture exact',A.preflight().pass&&A.preflight().total===109);
check('site lattice',L.test().pass&&L.test().totalTests===2024);
check('camera projection',V.test().pass&&V.test().tests===28);
check('RGB display module',F.test().pass);
const prepares=['π','Meaning is the memory of return 🌈','ζ Ξ / √5 / i / Π'];
const metricValues=[];
for(const sentence of prepares){
 const packet=A.sourcePacket(sentence);
 check('typed source '+sentence,packet.valid);
 const v=1.35, expected=(v*v/2)*(packet.m0[0]**2+packet.m0[1]**2);
 metricValues.push(expected);
 for(const theta of [0,Math.PI/7,Math.PI/2,Math.PI,2*Math.PI]){
  const inside=A.sourceCoframeRead(packet,theta,v,'inside');
  const outside=A.sourceCoframeRead(packet,theta,v,'outside');
  check('metric first-plane isometric '+sentence+'@'+theta,close(inside.metric,expected)&&close(outside.metric,expected));
  check('two-form sign '+sentence+'@'+theta,close(inside.flux,expected)&&close(outside.flux,-expected));
  check('actual source and phase intertwiner '+sentence+'@'+theta,close(inside.intertwinerResidual)&&close(outside.intertwinerResidual));
  check('neutral vacuum '+sentence+'@'+theta,close(inside.neutralResidual)&&close(outside.neutralResidual));
 }
}
check('two prepared sources differ physically on the declared carrier',metricValues.some((x,i)=>i>0&&Math.abs(x-metricValues[0])>1e-4));
const m=new A.ApertureMachine(source);
function readPixels(){const r=m.read(),sites=L.packetSites(m.packet,r.stage.theta,m.side);
 return {stage:r.stage,sites,read:r,pixels:F.pixels(640,360,sites,r.stage.theta,m.side,m.v,1)};}
const zero=readPixels();
const zeroBytes=Buffer.from(zero.pixels.data);
check('source at contact zero is prepared and held',m.occurrence===0&&zero.stage.theta===0&&m.base.history.length===0);
check('two redraws have identical bytes at contact zero',zeroBytes.equals(Buffer.from(readPixels().pixels.data)));
for(let i=1;i<=34;i++){
 const rec=m.next(),v=readPixels();
 check('one contact admitted per transition '+i,m.occurrence===i&&rec.occurrence===i&&m.base.history.filter(x=>x.kind==='turn').length===i);
 check('contact n, phase, checksum retained '+i,rec.stateChecksumFNV32?.length===8 && rec.sourceHash===m.packet.hash);
 check('recorded phase agrees with state '+i,close(rec.thetaMultiplePi*Math.PI,v.stage.theta));
 check('recorded Lagrange projector weights '+i,rec.projectorWeights.every((x,j)=>close(x,v.read.read.values[j].weight,2e-9))&&close(v.sites.total,1));
 check('metric read from current source and phase '+i,close(rec.metricNorm,v.read.contact.metric)&&close(rec.twoForm,v.read.contact.flux));
 check('source plane intertwiner '+i,close(v.read.contact.intertwinerResidual)&&rec.sourceHash===m.packet.hash);
 check('held repeated pixel bytes agree '+i,Buffer.from(v.pixels.data).equals(Buffer.from(readPixels().pixels.data)));
 if(i===1)check('first admitted tick changes image',!zeroBytes.equals(Buffer.from(v.pixels.data)));
 if(i===28){
  const a=zero.pixels.data,b=v.pixels.data;
  check('28-contact screen return is pixelwise exact within rounding',a.every((x,j)=>Math.abs(x-b[j])<=1));
 }
 if(i===29){
  const earlier=L.packetSites(m.packet,2*Math.PI,'inside');
  check('first delta keeps returned phase and weights',v.stage.theta===2*Math.PI&&v.sites.bandSums.every((w,j)=>close(w,earlier.bandSums[j])));
 }
 if(i>=29)check('six delta contacts retain the spectral field',v.stage.theta===2*Math.PI&&close(v.sites.total,1));
}
check('terminal station holds 34 Drift',m.base.history.filter(x=>x.kind==='turn').at(-1).word==='Drift');
check('receipt includes coframe source projection',m.export().puncture.sourceProjection.length===2&&close(m.export().puncture.intertwinerResidual));
const prior=m.read().contact.metric;
m.source('Changed source 011a');
check('source change has new coframe metric',!close(prior,m.read().contact.metric,1e-5));
check('source change is recorded and does not increment phase',m.occurrence===34&&m.base.history.at(-1).kind==='source');
const beforeOutside=m.read().contact;
m.config(m.v,'outside');const afterOutside=m.read().contact;
check('mirror metric preserved',close(afterOutside.metric,beforeOutside.metric));
check('mirror flux reversed',close(afterOutside.flux,-beforeOutside.flux));
check('configuration change is recorded',m.base.history.at(-1).kind==='configuration');
console.log(`PASS CMMM 010aa · ${count} contact-locked/source-coframe tests; prior 46,109,2024,28 and 010z RGB checks retained`);
