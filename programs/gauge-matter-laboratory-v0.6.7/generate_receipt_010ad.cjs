'use strict';
const fs=require('node:fs'),crypto=require('node:crypto');
const A=require('./aperture_core.js'),L=require('./pi_site_lattice.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
const m=new A.ApertureMachine(source);
m.source('Color Meaning Memory Motion');
const states=[];
for(let i=0;i<=34;i++){
 if(i>0)m.next();
 const view=m.read(),sites=L.packetSites(m.packet,view.stage.theta,m.side);
 const field=F.pixels(480,270,sites,view.stage.theta,m.side,m.v,1,view.read,view.stage.position);
 const digest=crypto.createHash('sha256').update(Buffer.from(field.data)).digest('hex');
 states.push({occurrence:i,contact:view.stage.position,theta:view.stage.theta,
  sourceHash:m.packet.hash,sourceBandNorm:sites.bandSums,
  lagrange:sites.total,selectedDelta:field.selection,
  metric:view.contact.metric,flux:view.contact.flux,
  pixelChecksumSHA256:digest,centerRGB:field.center});
}
const first=states[0],return28=states[28];
if(first.pixelChecksumSHA256!==return28.pixelChecksumSHA256)throw Error('Source phase did not return at 28');
if(new Set(states.slice(29).map(s=>s.pixelChecksumSHA256)).size!==6)throw Error('The six Δ display choices were not distinct');
if(states.slice(28).some(s=>Math.abs(s.theta-2*Math.PI)>1e-10))throw Error('Δ phase drift');
if(states.slice(29).some(s=>s.sourceBandNorm.some((v,i)=>Math.abs(v-return28.sourceBandNorm[i])>1e-10)))throw Error('Δ source mutation');
const receipt={...m.export(),schema:'cmmm.clear-onyx.retinal-sphere.010ad.v1',
 apparatus:'010ad S2 orthographic display adapter',
 sourceSeed:{label:'m∧q · 28-edge wedge',packet:'Color Meaning Memory Motion',type:'declared UTF-8 source seed'},
 visualProjection:{chart:'orthographic upper hemisphere',vertices:8,edges:28,method:'shortest great-circle arcs',
  spectralSource:'unchanged 010ac K8 projectors',phaseDrive:'admitted contact only',
  displayOnly:'hemisphere coordinates, vertex positions, RGB interference and delta gains'},
 steps:states,
 verification:{pixelReturnContact28:true,deltaSixDistinct:true,deltaSourcePhaseHeld:true,sourceLagrangeHeld:true}};
fs.writeFileSync('CMMM_010ad_example_receipt.json',JSON.stringify(receipt,null,2)+'\n');
console.log('PASS 010ad example · 34 receipts, pixel return at 28, six distinct Δ screen reads, source phase fixed');
