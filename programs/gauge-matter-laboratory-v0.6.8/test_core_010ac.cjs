/* 010ac — source/renderer boundaries, depth chart, cache, Δ display selection */
'use strict';
const assert=require('node:assert/strict');
const K=require('./cmmm_core_010w.js');
const A=require('./aperture_core.js');
const L=require('./pi_site_lattice.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
const almost=(a,b,e=3e-10)=>Math.abs(a-b)<=e;
let count=0;
function check(name,pass){assert.ok(pass,name);count++;}
check('legacy renderer interface retained',typeof F.spots==='function'&&typeof F.sample==='function'&&typeof F.draw==='function'&&F.test().pass);
const grid=F.getGrid(240,140,1320,550),again=F.getGrid(240,140,1320,550),other=F.getGrid(240,140,1180,550);
check('coordinate cache stable at identical viewport',grid===again);
check('cache recomputed at changed viewport aspect',grid!==other&&grid.key!==other.key);
check('iris mask genuinely reduces pixel work',grid.activeCount>0&&grid.activeCount<grid.totalCount*.7);
check('outside iris dark pixel mask, center exposed',grid.inside[Math.floor(140*.52)*240+120]===1);
const packet=A.sourcePacket('π / Φ / 7 bands / √5');
const inside=A.signalRead(packet,2*Math.PI,'inside');
const sites=L.packetSites(packet,2*Math.PI,'inside');
check('28 signed projected site reads retained',sites.sites.length===28&&almost(sites.total,1));
check('seven projector bands unchanged',inside.values.every((b,i)=>almost(b.weight,sites.bandSums[i])));
const sp=F.spots(sites,2*Math.PI,'inside',1,inside,28);
check('three finite ordered display depths',sp.every(p=>p.zPre>p.zGate&&p.zGate>p.zPost&&p.zPost>0));
check('one R8 harmonic per slot',sp.every(p=>p.mode===p.slot+1));
check('all 28 selected RGB inputs finite',sp.every(p=>Number.isFinite(p.signed)&&p.rgb.length===3));
const baseline=F.pixels(480,270,sites,2*Math.PI,'inside',1,1,inside,28);
check('center is computed scalar pupil, never opaque overlay',baseline.center.every(c=>c>=0&&c<=14)&&baseline.pupilRadius>=.135&&baseline.pupilRadius<=.2301);
check('held rendering byte-identical',Buffer.from(baseline.data).equals(Buffer.from(F.pixels(480,270,sites,2*Math.PI,'inside',1,1,inside,28).data)));
check('circular ROI skips work',baseline.skippedPixels>0&&baseline.activePixels>0&&baseline.skippedPixels+baseline.activePixels===baseline.width*baseline.height);
const states=[];
for(let step=29;step<=34;step++){
 const selected=F.deltaSelection(step,'inside'),selectedOutside=F.deltaSelection(step,'outside');
 check(`Δ source P${step-28} selected`,selected.sourceBand===step-28&&selected.readBand===step-28);
 check(`Δ mirror counterpart ${step}`,selectedOutside.sourceBand===step-28&&selectedOutside.readBand===(7-(step-28))%7);
 const sl=F.spots(sites,2*Math.PI,'inside',1,inside,step);
 check(`Δ four sites selected ${step}`,sl.filter(x=>x.selectedDelta).length===4&&sl.filter(x=>x.selectedDelta).every(x=>x.ell===step-28));
 const pix=F.pixels(480,270,sites,2*Math.PI,'inside',1,1,inside,step);
 check(`Δ display changes ${step}`,!Buffer.from(pix.data).equals(Buffer.from(baseline.data)));
 check(`Δ selected read is held ${step}`,Buffer.from(pix.data).equals(Buffer.from(F.pixels(480,270,sites,2*Math.PI,'inside',1,1,inside,step).data)));
 check(`Δ image keeps mathematical input ${step}`,almost(sites.total,1)&&inside.values.every((b,i)=>almost(b.weight,sites.bandSums[i])));
 states.push(Buffer.from(pix.data));
}
check('each Δ address has distinct RGB read',new Set(states.map(b=>b.toString('base64'))).size===6);
const machine=new A.ApertureMachine(source);
for(let n=1;n<=34;n++){
 const rec=machine.next();
 check(`contact ${n} receipt`,rec.occurrence===n&&almost(machine.read().stage.theta,2*Math.PI*Math.min(n,28)/28));
}
check('all six Δ source phases equal returned θ',machine.base.history.filter(h=>h.kind==='turn').slice(27).every(x=>x.thetaMultiplePi===2));
const mirror=F.pixels(480,270,L.packetSites(packet,2*Math.PI,'outside'),2*Math.PI,'outside',1,1,A.signalRead(packet,2*Math.PI,'outside'),34);
check('mirror Δ read points to P1',mirror.selection.readBand===1&&mirror.selection.sourceBand===6);
check('source-coframe mirror remains exact',almost(A.sourceCoframeRead(packet,2*Math.PI,1,'inside').metric,A.sourceCoframeRead(packet,2*Math.PI,1,'outside').metric)&&almost(A.sourceCoframeRead(packet,2*Math.PI,1,'inside').flux,-A.sourceCoframeRead(packet,2*Math.PI,1,'outside').flux));
console.log(`PASS 010ac · ${count} new depth/cache/Δ/source/receipt checks`);
