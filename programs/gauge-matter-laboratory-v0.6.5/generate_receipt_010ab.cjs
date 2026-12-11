const fs=require('node:fs');
const K=require('./cmmm_core_010w.js');
const A=require('./aperture_core.js');
const L=require('./pi_site_lattice.js');
const F=require('./clear_field_renderer.js');
const source=require('./source_010v_receipt.json');
const machine=new A.ApertureMachine(source);
machine.source('π · Color Meaning Memory Motion');
const probes=[];
function probe(){const a=machine.read(),sites=L.packetSites(machine.packet,a.stage.theta,machine.side),rgb=F.pixels(800,520,sites,a.stage.theta,machine.side,machine.v,1,a.read,a.stage.position);
 probes.push({contact:machine.occurrence,phase:a.stage.theta,sourceHash:machine.packet.hash,mirror:machine.side,
 g:a.contact.metric,f:a.contact.flux,sourceNorm2:a.contact.sourceNorm2,intertwinerResidual:a.contact.intertwinerResidual,
 lagrangeTotal:sites.total,rgbCenter:rgb.center,bandWeights:sites.bandSums});}
probe();machine.next();probe();
for(let i=2;i<=28;i++)machine.next();probe();
for(let i=29;i<=34;i++)machine.next();probe();
const receipt={version:'CMMM 010ab v0.6.5 signed-site screen interference',sourceBranch:'codex/clear-onyx-cmmm-contact-locked-010aa',
 probes,run:machine.export(),notes:['π fixed','Π=I4 source prepared','U(theta) committed per contact','28 return, six delta stationary field','stateChecksumFNV32 not cryptographic']};
fs.writeFileSync('CMMM_010ab_example_receipt.json',JSON.stringify(receipt,null,2)+'\n');
console.log('example receipt',receipt.probes.length,'samples',receipt.run.history.filter(x=>x.kind==='turn').length,'contacts',receipt.probes.map(x=>x.rgbCenter));
