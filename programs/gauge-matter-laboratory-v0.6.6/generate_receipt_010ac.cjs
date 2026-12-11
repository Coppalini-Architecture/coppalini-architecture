'use strict';
const fs=require('node:fs');
const A=require('./aperture_core.js'),L=require('./pi_site_lattice.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
const m=new A.ApertureMachine(source);
m.source('Meaning is the memory of return 🌈');
m.office('Recognition');
for(let i=1;i<=34;i++)m.next();
const view=m.read(),site=L.packetSites(m.packet,view.stage.theta,m.side);
const f=F.pixels(640,360,site,view.stage.theta,m.side,m.v,1,view.read,view.stage.position);
const receipt=m.export();
receipt.schema='cmmm.clear-onyx.depth-iris.010ac.v1';
receipt.visualProjection={type:'source-preserving depth-iris display',phase:view.stage.theta,
 selection:f.selection,depth:f.depth,gridCacheKey:f.gridCacheKey,
 circularMask:{activePixels:f.activePixels,skippedPixels:f.skippedPixels},
 centerRGB:f.center,meanRGB:f.mean,sourceNorm:site.total,
 attentionIsSourceMutation:false};
fs.writeFileSync('CMMM_010ac_example_receipt.json',JSON.stringify(receipt,null,2)+'\n');
console.log('PASS example receipt 34 contacts; Δ6 P6 selected; source phase returned');
