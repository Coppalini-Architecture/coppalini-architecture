/* Clear Onyx CMMM 010y · perspective camera / display-only adapter.
 * Screen axes and camera depth are not identified with the Lorentzian g.
 * A π-site value never changes under projection, zoom, or pixel resampling.
 */
(function(factory){const v=factory();if(typeof module==='object'&&module.exports)module.exports=v;
  if(typeof globalThis==='object')globalThis.CMMMAxialProjection010y=v;
})(function(){
'use strict';
const TAU=2*Math.PI, clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const CAMERA={near:.95,gate:3.85,far:9.4};
function camera(width,height,lens=1){
  if(!(width>0&&height>0&&lens>0))throw Error('Camera viewport/lens invalid');
  return {width,height,cx:width*.5,cy:height*.52,focal:Math.min(width*.93,height*1.08)*lens,...CAMERA};
}
function project(point,cam){
  const [x,y,z]=point;
  if(!(z>0))throw Error('Projection requires positive depth');
  const factor=cam.focal/z;
  return [cam.cx+x*factor,cam.cy-y*factor];
}
function siteAngle(site,theta){return TAU*site.ell/7+theta+(site.slot-1.5)*.026;}
function siteRadius(site){return .42+.112*site.slot;}
function location(site,theta,z){
  const angle=siteAngle(site,theta);
  // The source radius is shared by each occurrence, and camera depth is the
  // only perspective expansion; this law adds gentle source-independent shear.
  const r=siteRadius(site)*(1+.065*(CAMERA.gate-z));
  return [r*Math.cos(angle),r*Math.sin(angle),z];
}
function path(site,theta,cam,steps=56){
  const values=[];
  for(let i=0;i<=steps;i++){
    const z=cam.far+(cam.near-cam.far)*i/steps;
    values.push({z,screen:project(location(site,theta,z),cam)});
  }
  return values;
}
function ring(cam,z,radius=.85,steps=100,angleOffset=0){
  const pts=[];
  for(let i=0;i<=steps;i++){
    const t=angleOffset+TAU*i/steps;
    pts.push(project([radius*Math.cos(t),radius*Math.sin(t),z],cam));
  }
  return pts;
}
function test(){
 const cases={},put=(n,v)=>{cases[n]=Boolean(v)};
 for(const [w,h] of [[1280,660],[390,650],[800,560],[1600,800]]){
  const c=camera(w,h,1),centre=project([0,0,c.gate],c);
  put('center invariant '+w,Math.abs(centre[0]-w/2)<1e-10&&Math.abs(centre[1]-h*.52)<1e-10);
  const a=project([.4,0,c.far],c),b=project([.4,0,c.near],c);
  put('near expands '+w,Math.abs(b[0]-c.cx)>Math.abs(a[0]-c.cx));
  put('focal scales '+w,camera(w,h,1.5).focal>c.focal);
  const site={ell:5,slot:2},samples=path(site,.72,c,30);
  put('projected path '+w,samples.length===31&&samples.every(p=>p.screen.every(Number.isFinite)));
  put('phase rotates '+w,siteAngle(site,.72)!==siteAngle(site,.98));
  put('draw ring finite '+w,ring(c,c.gate).every(p=>p.every(Number.isFinite)));
  const siteGate=project(location(site,.72,c.gate),c);
  put('gate site inside '+w,siteGate[0]>0&&siteGate[0]<w&&siteGate[1]>0&&siteGate[1]<h);
 }
 return {pass:Object.values(cases).every(Boolean),tests:Object.keys(cases).length,errors:Object.entries(cases).filter(([,v])=>!v).map(([k])=>k)};
}
return {TAU,clamp,CAMERA,camera,project,siteAngle,siteRadius,location,path,ring,test};
});
