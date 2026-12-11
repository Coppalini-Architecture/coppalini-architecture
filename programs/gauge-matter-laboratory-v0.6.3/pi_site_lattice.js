/* Clear Onyx CMMM 010y · exact 28-site π-address lattice.
 * The mathematical π office is held once. Twenty-eight source-addressed sites
 * read the K8 exterior-square components; they are representations, not
 * independent origins or physical pixels. No sampling/calibration claim.
 */
(function(factory){
  const K=typeof module==='object'&&module.exports?require('./cmmm_core_010w.js'):globalThis.CMMM010w;
  const A=typeof module==='object'&&module.exports?require('./aperture_core.js'):globalThis.CMMMAperture010x;
  const M=factory(K,A);
  if(typeof module==='object'&&module.exports)module.exports=M;
  if(typeof globalThis==='object')globalThis.CMMMPiLattice010y=M;
})(function(K,A){
  'use strict';
  const almost=(a,b,e=3e-10)=>Math.abs(a-b)<e;
  const sourceSite=(m,q,ell,slot)=>{
    const [a,b]=K.match(ell)[slot];
    const signed=m[a]*q[b]-m[b]*q[a];
    const band=K.bands[ell];
    return {site:`π[${ell},${slot}]`,pi:'π',ell,slot,address:[ell,slot],edge:[a,b],
      signed,weight:signed*signed,score:band.score,color:band.color,colorName:band.name,
      spectralOffice:band.office};
  };
  function sitesOf(read){
    const sites=[];
    for(let ell=0;ell<7;ell++)for(let slot=0;slot<4;slot++)sites.push(sourceSite(read.m,read.q,ell,slot));
    return sites;
  }
  function packetSites(packet,theta,side='inside'){
    const read=A.signalRead(packet,theta,side);
    const sites=sitesOf(read);
    const bandSums=Array.from({length:7},(_,ell)=>sites.filter(s=>s.ell===ell).reduce((sum,s)=>sum+s.weight,0));
    const innerSquared=read.inner*read.inner;
    return {sites,read,bandSums,innerSquared,total:innerSquared+bandSums.reduce((a,b)=>a+b,0),
      totalSites:sites.length,oneOperator:'π',coframe:'Π=I₄',
      sourceHash:packet.hash,theta,side};
  }
  function mirrorAddress(site){
    const ell=K.mod(-site.ell,7),slot=site.slot;
    const [a,b]=site.edge.map(K.mirrorVertex);
    const sorted=K.match(ell)[slot];
    if((a!==sorted[0]||b!==sorted[1])&&(b!==sorted[0]||a!==sorted[1]))
      throw Error(`Mirror address changes K8 slot: ${site.site}`);
    const orientation=a<b?1:-1;
    return {ell,slot,address:[ell,slot],edge:sorted,orientation};
  }
  function test(){
    let count=0; const errors=[],check=(name,ok)=>{count++;if(!ok)errors.push(name)};
    const sources=['π','Color Meaning Memory Motion','ζ Ξ / √5 / i / Π','hello'];
    for(const text of sources){
      const packet=A.sourcePacket(text);check('packet '+text,packet.valid);
      if(!packet.valid)continue;
      for(const phase of [0,Math.PI/7,Math.PI/2,Math.PI,2*Math.PI]){
        const inside=packetSites(packet,phase,'inside'),outside=packetSites(packet,phase,'outside');
        const addressSet=new Set(inside.sites.map(x=>x.edge.join('-')));
        check('28 unique K8 edges '+text,inside.totalSites===28&&addressSet.size===28);
        check('28 typed π sites '+text,inside.sites.every(x=>x.pi==='π'&&x.site.startsWith('π[')));
        check('Lagrange identity '+text,almost(inside.total,1)&&almost(outside.total,1));
        for(let ell=0;ell<7;ell++){
          check('matching four '+ell,inside.sites.filter(s=>s.ell===ell).length===4);
          check('band/projector '+ell,almost(inside.bandSums[ell],inside.read.values[ell].weight));
        }
        for(const site of inside.sites){
          const m=mirrorAddress(site),paired=outside.sites[m.ell*4+m.slot];
          check('mirror weight '+site.site,almost(paired.weight,site.weight));
          check('mirror oriented signed '+site.site,almost(paired.signed,m.orientation*site.signed));
          const back=mirrorAddress(paired);check('mirror involution '+site.site,back.ell===site.ell&&back.slot===site.slot);
        }
      }
    }
    return {pass:errors.length===0,errors,totalTests:count};
  }
  return {sourceSite,sitesOf,packetSites,mirrorAddress,test};
});
