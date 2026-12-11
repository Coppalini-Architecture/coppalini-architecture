const assert=require('node:assert/strict');
const K=require('./cmmm_core_010w.js');
const A=require('./aperture_core.js');
const receipt=require('./source_010v_receipt.json');
const all=A.preflight(); assert(all.pass, all.failures.join('\n'));
assert.equal(all.total,109);assert.equal(all.predecessor.total,46);
assert(K.checkSource(receipt).pass);
const p=A.sourcePacket('π'); assert(p.valid);assert.equal(p.byteLength,2);
assert(!A.sourcePacket('').valid); assert(!A.sourcePacket('a'.repeat(385)).valid);
for(const input of ['π','Θ-PRISM ζ+Ξ','A test in 7 spectral bands']){
 const packet=A.sourcePacket(input);const s1=A.signalRead(packet,Math.PI/2,'inside');const s2=A.signalRead(packet,Math.PI/2,'outside');
 assert(A.close(s1.total,1));assert(A.close(s2.total,1));assert(A.close(s1.moment,-s2.moment));
}
const m=new A.ApertureMachine(receipt);assert.equal(m.read().stage.position,0);
const before=m.read().read.values.map(x=>x.weight);
m.source('The meaning is the memory of return');
assert.notDeepEqual(before,m.read().read.values.map(x=>x.weight));
assert.equal(m.occurrence,0);assert.equal(m.base.history[0].kind,'source');
m.office('Memory');assert.equal(m.meaning,'Memory');
const expected=.5*(m.packet.m0[0]**2+m.packet.m0[1]**2);
assert(A.close(A.punctureRead(0,1,'inside').flux,.5)); // legacy 010x witness preserved
m.config(1,'outside'); assert(A.close(m.read().contact.flux,-expected));
m.config(0,'outside'); assert(A.close(m.read().contact.metric,0));
m.config(1,'inside'); assert(A.close(m.read().contact.flux,expected));
assert(A.close(m.read().contact.intertwinerResidual,0));
for(let i=0;i<28;i++)m.next();assert.equal(m.read().stage.position,28);
for(let i=0;i<6;i++)m.next();assert.equal(m.read().stage.position,34);
assert.equal(m.base.history.filter(x=>x.kind==='turn').length,34);
assert.equal(m.export().history.filter(x=>x.kind==='turn').at(-1).word,'Drift');
console.log(`PASS · ${all.total}/109 aperture finite checks; predecessor 46/46; eight station checks; source/phase/mirror/Higgs/34-receipt tests.`);
