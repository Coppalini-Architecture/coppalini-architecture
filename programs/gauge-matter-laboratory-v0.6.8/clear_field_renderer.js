/* Clear Onyx / CMMM 010ae — scalar-governed pupil and distinguished 7/21 K8 edge families.
 * Source: unchanged, normalized real 8-vector pair; K8 exterior-square coefficients.
 * Projection: an ORTHOGRAPHIC DISPLAY EMBEDDING of P1(F7)'s eight labels on S².
 * Its chosen vertex positions, interference phases and color transfer are
 * declared visual adapters. They are not physical SU(3) or quantum states.
 * U(theta) is receipted by the 010w contact machine; no independent clock.
 */
(function (factory) {
 const V = typeof module === 'object' && module.exports
  ? require('./axial_projection.js') : globalThis.CMMMAxialProjection010y;
 const R = factory(V);
 if (typeof module === 'object' && module.exports) module.exports = R;
 if (typeof globalThis === 'object') globalThis.CMMMClearField010z = R;
})(function (V) {
'use strict';
const TAU=2*Math.PI, clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const PALETTE=Object.freeze({
 Green:[64,241,167],Blue:[36,168,255],Indigo:[104,103,255],
 Violet:[213,80,250],Red:[255,70,102],Orange:[255,137,58],Yellow:[255,237,54]
});
function linear(rgb){return rgb.map(v=>{const x=v/255;return x<=.04045?x/12.92:((x+.055)/1.055)**2.4;});}
const LINEAR=Object.fromEntries(Object.entries(PALETTE).map(([n,c])=>[n,linear(c)]));
function encoded(x){const v=clamp(x,0,1);return Math.round(255*(v<=.0031308?12.92*v:1.055*v**(1/2.4)-.055));}
const sphereCache=new Map();
function getGrid(rw,rh,width,height){
 if(!(rw>0&&rh>0&&width>0&&height>0))throw Error('010ad: invalid viewport');
 const key=`S2:${rw}x${rh}:${width}:${height}`;
 const cached=sphereCache.get(key);if(cached)return cached;
 const n=rw*rh, nx=new Float32Array(n),ny=new Float32Array(n),nz=new Float32Array(n);
 const rs=new Float32Array(n),punctures=new Float32Array(n),inside=new Uint8Array(n);
 const rad=Math.min(width,height)*.485,cx=width*.5,cy=height*.51;
 let activeCount=0;
 for(let iy=0;iy<rh;iy++){
  const y=(cy-(iy+.5)*height/rh)/rad;
  for(let ix=0;ix<rw;ix++){
   const k=iy*rw+ix,x=((ix+.5)*width/rw-cx)/rad,r2=x*x+y*y;
   if(r2<=1){
    const z=Math.sqrt(Math.max(0,1-r2)),r=Math.sqrt(r2);
    nx[k]=x;ny[k]=y;nz[k]=z;rs[k]=r;
    punctures[k]=Math.exp(-.5*(r/.34)**2)*z;
    inside[k]=1;activeCount++;
   }
  }
 }
 const grid={nx,ny,nz,rs,punctures,inside,activeCount,totalCount:n,key,
  projection:'orthographic S2 upper hemisphere',radius:rad,cx,cy};
 if(sphereCache.size>=4)sphereCache.clear();sphereCache.set(key,grid);
 return grid;
}
function deltaSelection(step,side){
 if(!(step>=29&&step<=34))return null;
 const sourceBand=step-28;
 return {contact:step,sourceBand,readBand:side==='outside'?(7-sourceBand)%7:sourceBand,
  activeGain:1.55,backgroundGain:.62};
}
const dot3=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
function unit(a){const l=Math.hypot(...a);if(l<1e-12)throw Error('010ad: degenerate sphere vector');return a.map(x=>x/l);}
// One DECLARED embedding of the eight P1(F7) vertex labels in S2.
// The finite projective addresses are exact; their coordinates are a display chart.
function eightVertices(theta,side,inner=0,moment=0){
 if(!Number.isFinite(theta)||!Number.isFinite(inner)||!Number.isFinite(moment))throw Error('010ad: invalid sphere phase');
 if(side!=='inside'&&side!=='outside')throw Error('010ad: invalid side');
 const ori=side==='outside'?-1:1;
 const verts=[];
 for(let i=0;i<7;i++){
  const alpha=ori*theta+i*TAU/7;
  const lat=.31+.105*Math.sin(2*ori*theta+i*TAU/7)+.065*moment;
  verts[i]=[Math.cos(lat)*Math.cos(alpha),Math.cos(lat)*Math.sin(alpha),Math.sin(lat)];
 }
 // Display pole: infinity is the fixed receiving-axis address; the 7
 // incident K8 edges reach it as rails. This fixes a CHART, not an origin.
 verts[7]=[0,0,1];
 return verts;
}
// Spherical shortest-geodesic interpolation for an edge, independent of the
// exact source edge coefficient. Distinct from the Lorentzian g metric.
function geodesic(a,b,t){
 const d=clamp(dot3(a,b),-1,1),ang=Math.acos(d);
 if(ang<1e-7)return unit(a.map((v,i)=>v*(1-t)+b[i]*t));
 const k=Math.sin(ang),x=Math.sin((1-t)*ang)/k,y=Math.sin(t*ang)/k;
 return unit(a.map((v,i)=>x*v+y*b[i]));
}
function spots(siteLattice,theta,side,lens=1,sourceRead=null,step=0){
 if(!siteLattice||siteLattice.sites.length!==28||!Number.isFinite(theta)||!(lens>0))throw Error('010ad: invalid 28-site source');
 if(side!=='inside'&&side!=='outside')throw Error('010ad: invalid mirror');
 const read=sourceRead&&typeof sourceRead==='object'?sourceRead:siteLattice.read;
 const inner=read?.inner??0,moment=read?.moment??0;
 const wedge=siteLattice.sites.reduce((acc,s)=>acc+s.weight,0),base=Math.sqrt(Math.max(wedge,1e-15)/28);
 const map=read?.values?new Map(read.values.map(b=>[b.ell,b])):null;
 const vertices=eightVertices(theta,side,inner,moment);
 const orientation=side==='outside'?-1:1;
 const delta=deltaSelection(step,side);
 return siteLattice.sites.map(site=>{
  const band=map?.get(site.ell),score=band?.score??site.score;
  const bandWeight=band?.weight??siteLattice.bandSums[site.ell];
  const [ia,ib]=site.edge,a=vertices[ia],b=vertices[ib];
  const mid=unit(a.map((x,i)=>x+b[i]));
  const tangent=unit(a.map((x,i)=>b[i]-x));
  const phaseOfEdge=Math.atan2(site.signed,Math.sqrt(Math.max(bandWeight,1e-15)));
  const selectedDelta=!!delta&&delta.readBand===site.ell;
  const isInfinityRail=ia===7||ib===7; // exactly one edge per K8 matching
  const mode=site.slot+1;
  return {site:site.site,edge:site.edge,ell:site.ell,slot:site.slot,mode,score,
   signed:site.signed,weight:site.weight,bandWeight,
   rgb:LINEAR[site.colorName],color:site.color,isInfinityRail,
   vA:a,vB:b,mid,tang:tangent,inner,moment,orientation,
   phase:orientation*mode*theta+.6*phaseOfEdge+.35*score+.2*moment,
   width:(isInfinityRail?.74:1)*(.21+.025*site.slot)/clamp(lens,.75,1.4),
   // Preserve native depth-register office for predecessor receipts; the
   // S2 chart supersedes its placement in this display.
   zPre:V.CAMERA.far,zGate:V.CAMERA.gate,zPost:V.CAMERA.near,
   amplitude:clamp(Math.sqrt(site.weight)/Math.max(base,1e-11),0,3.3),
   selectedDelta,deltaGain:delta?(selectedDelta?delta.activeGain:delta.backgroundGain):1};
 });
}
// The dark center is an exact-source READER APODIZATION, not a geometric
// theorem that the 8D wedge tensor vanishes at a spatial point. The scalar
// overlap fixes the pupil radius and rim power; the source K8 weights remain.
function pupilRadius(inner) { return .135+.095*Math.abs(inner); }
function complexBands(sp,nx,ny,nz=Math.sqrt(Math.max(0,1-nx*nx-ny*ny)),
 puncture=Math.exp(-.5*(nx*nx+ny*ny)/(.34*.34))*nz,theta=0,
 side=sp[0]?.orientation===-1?'outside':'inside',v=1,sourceRead=null){
 if(sp.length!==28)throw Error('010ae: 28 sites required');
 const inner=sourceRead?.inner??sp[0].inner??0;
 const moment=sourceRead?.moment??sp[0].moment??0,ori=side==='outside'?-1:1;
 const r2=nx*nx+ny*ny,r=Math.sqrt(r2);
 const rp=pupilRadius(inner),inner2=inner*inner;
 const pupilMask=1-Math.exp(-.5*r2/(rp*rp));
 const pupilRim=Math.exp(-.5*((r-rp)/.032)**2);
 const re=new Float64Array(7),im=new Float64Array(7),rgb=new Array(7);
 const holonomy=ori*(1-nz)*(.72+.38*inner);
 let R=0,G=0,B=0;
 for(const p of sp){
  if(!rgb[p.ell])rgb[p.ell]=p.rgb;
  const dotMid=nx*p.mid[0]+ny*p.mid[1]+nz*p.mid[2];
  const dotTang=nx*p.tang[0]+ny*p.tang[1]+nz*p.tang[2];
  const chord2=Math.max(0,2*(1-clamp(dotMid,-1,1)));
  const bend=(p.isInfinityRail?.12:.20)*p.signed*Math.sin(p.mode*dotTang*Math.PI+p.phase);
  const env=Math.exp(-.5*(chord2/(p.width*p.width)+bend*bend));
  const arg=(p.isInfinityRail?6.4:4.8+1.7*p.mode)*dotTang-
    (2.2+.45*p.score)*dotMid-p.phase-holonomy;
  const a=p.amplitude*p.deltaGain*env*(p.isInfinityRail?1.18:1);
  re[p.ell]+=a*Math.cos(arg);im[p.ell]+=a*Math.sin(arg);
 }
 const power=new Float64Array(7);
 for(let ell=0;ell<7;ell++){
  const c=rgb[ell];if(!c)continue;
  const intensity=(re[ell]*re[ell]+im[ell]*im[ell])*pupilMask;
  power[ell]=intensity;
  R+=intensity*c[0];G+=intensity*c[1];B+=intensity*c[2];
 }
 // The chromatic exterior-square read is suppressed at the chosen optical
 // zero. Only the scalar overlap illuminates the narrow horizon rim.
 const rimGlow=pupilRim*(.06+.28*inner2);
 R+=rimGlow*(ori>0?.92:.35);
 G+=rimGlow*(ori>0?.78:.76);
 B+=rimGlow*(ori>0?.48:.92);
 const limb=.18+.82*clamp(nz,0,1)**.6;
 const amp=(.72+.28*clamp(v,0,2))*limb;
 const floor=.006*limb,exposure=.235*amp;
 return {re,im,power,moment,pupilRadius:rp,scalarOverlapSquared:inner2,
   pupilMask,pupilRim,rgb:[
  encoded(1-Math.exp(-exposure*(R+floor))),
  encoded(1-Math.exp(-exposure*(G+floor))),
  encoded(1-Math.exp(-exposure*(B+floor)))
 ]};
}
function sample(sp,x,y,theta=0,side='inside',v=1,sourceRead=null){
 if(sp.length!==28)throw Error('010ad: 28 sites required');
 const r2=x*x+y*y;
 if(r2>1)return [5,7,12];
 const z=Math.sqrt(Math.max(0,1-r2));
 return complexBands(sp,x,y,z,Math.exp(-.5*r2/(.34*.34))*z,theta,side,v,sourceRead).rgb;
}
let bufferCanvas=null,bufferCtx=null,shape='';
function pixels(width,height,siteLattice,theta,side,v,lens,sourceRead=null,step=0){
 const rw=clamp(Math.round(width*.29),96,240),rh=clamp(Math.round(height*.29),80,140);
 const sp=spots(siteLattice,theta,side,lens,sourceRead,step);
 const grid=getGrid(rw,rh,width,height);
 const data=new Uint8ClampedArray(rw*rh*4);
 let sum=0;
 for(let k=0;k<grid.totalCount;k++){
  const off=k*4;
  if(!grid.inside[k]){data[off]=5;data[off+1]=7;data[off+2]=12;data[off+3]=255;continue;}
  const c=complexBands(sp,grid.nx[k],grid.ny[k],grid.nz[k],grid.punctures[k],theta,side,v,sourceRead).rgb;
  data[off]=c[0];data[off+1]=c[1];data[off+2]=c[2];data[off+3]=255;
  sum+=c[0]+c[1]+c[2];
 }
 const center=sample(sp,0,0,theta,side,v,sourceRead);
 const inner=sourceRead?.inner??siteLattice.read.inner;
 return {width:rw,height:rh,data,center,
  pupilRadius:pupilRadius(inner),scalarOverlapSquared:inner*inner,
  families:{infinityRails:7,transverseChords:21},
  mean:grid.activeCount?sum/(grid.activeCount*3):0,
  sites:28,activePixels:grid.activeCount,skippedPixels:grid.totalCount-grid.activeCount,
  gridCacheKey:grid.key,selection:deltaSelection(step,side),
  depth:[V.CAMERA.far,V.CAMERA.gate,V.CAMERA.near],
  mode:'S² retina · 7 infinity rails / 21 transverse K8 chords',
  lut:'scalar pupil and signed-edge K8 interference → declared sRGB emission'};
}
function draw(ctx,args){
 const {width,height,siteLattice,theta,side,v,lens=1,sourceRead=null,step=0}=args;
 const field=pixels(width,height,siteLattice,theta,side,v,lens,sourceRead,step);
 if(typeof document==='undefined')return field;
 const signature=field.width+'x'+field.height;
 if(!bufferCanvas||shape!==signature){
  bufferCanvas=document.createElement('canvas');bufferCanvas.width=field.width;bufferCanvas.height=field.height;
  bufferCtx=bufferCanvas.getContext('2d',{alpha:false});shape=signature;
 }
 bufferCtx.putImageData(new ImageData(field.data,field.width,field.height),0,0);
 ctx.save();ctx.fillStyle='#05070c';ctx.fillRect(0,0,width,height);
 // The rendered pixel values are evaluated ON the hemisphere, including
 // its limb; no second opaque cover or separate cookie-cut circle.
 ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';
 ctx.drawImage(bufferCanvas,0,0,width,height);ctx.restore();
 const grid=getGrid(field.width,field.height,width,height),verts=eightVertices(theta,side,sourceRead?.inner??siteLattice.read.inner,sourceRead?.moment??siteLattice.read.moment);
 const sx=vec=>grid.cx+grid.radius*vec[0],sy=vec=>grid.cy-grid.radius*vec[1];
 const sp=spots(siteLattice,theta,side,lens,sourceRead,step);
 ctx.save();ctx.globalCompositeOperation='screen';
 // The 7 infinity-to-retina rails share a selected optical-pole endpoint.
 // The remaining 21 edges weave the retinal ring. The overlay never paints
 // the source-computed scalar pupil: only the RGB emission establishes it.
 const rp=field.pupilRadius, inner2=field.scalarOverlapSquared;
 for(const p of sp){
  const isRail=p.isInfinityRail;
  ctx.globalAlpha=clamp((isRail?.14:.04)+Math.sqrt(p.weight)*(isRail?.78:.52)*p.deltaGain,.03,.72);
  ctx.strokeStyle=p.color;
  ctx.lineWidth=p.selectedDelta?2:(isRail?1.15+Math.sqrt(p.weight)*3.1:.55+Math.sqrt(p.weight)*2.1);
  ctx.beginPath();let drawing=false;
  for(let j=0;j<=18;j++){
   const vv=geodesic(p.vA,p.vB,j/18);
   if(Math.hypot(vv[0],vv[1])<rp){drawing=false;continue;}
   const x=sx(vv),y=sy(vv);
   if(!drawing)ctx.moveTo(x,y);else ctx.lineTo(x,y);
   drawing=true;
  }
  ctx.stroke();
 }
 // The pole is a receiving address in the coordinate chart, not a bright
 // pixel that erases the scalar-weighted pupil. Draw its source rim instead.
 for(let i=0;i<7;i++){
  const v=verts[i];ctx.globalAlpha=.32+.45*clamp(v[2],0,1);
  ctx.fillStyle='#b9e7e0';ctx.beginPath();ctx.arc(sx(v),sy(v),2.1,0,TAU);ctx.fill();
 }
 ctx.globalAlpha=clamp(.10+.48*inner2,.10,.58);
 ctx.strokeStyle=side==='outside'?'#77bcd9':'#e6c98b';ctx.lineWidth=1.15;
 ctx.beginPath();ctx.arc(grid.cx,grid.cy,grid.radius*rp,0,TAU);ctx.stroke();
 ctx.globalAlpha=.18;ctx.strokeStyle='#9bc8d2';ctx.lineWidth=.8;
 ctx.beginPath();ctx.arc(grid.cx,grid.cy,grid.radius,0,TAU);ctx.stroke();
 ctx.restore();
 const cam=V.camera(width,height,lens);
 return {camera:cam,piSites:field.sites,total:siteLattice.total,bandSums:siteLattice.bandSums.slice(),side,
  pixelCenter:field.center,meanRGB:field.mean,sampling:[field.width,field.height],lut:field.lut,
  activePixels:field.activePixels,skippedPixels:field.skippedPixels,
  selectedDelta:field.selection,depth:field.depth,
  pupil:{radius:field.pupilRadius,scalarOverlapSquared:field.scalarOverlapSquared,
    mechanism:'declared scalar-apodized RGB, zero opaque cover'},
  edgeFamilies:field.families,
  spherical:{chart:'orthographic S2 display',vertexCount:8,edgeCount:28,limb:'z=0'}};
}
function test(){
 let count=0,errors=[];const check=(name,v)=>{count++;if(!v)errors.push(name)};
 check('seven retained spectral colors',Object.keys(PALETTE).length===7);
 for(const color of Object.values(PALETTE))check('sRGB 0..255',color.length===3&&color.every(v=>v>=0&&v<=255));
 const g=getGrid(80,48,480,270);check('spherical ROI',g.activeCount>0&&g.activeCount<g.totalCount*.7);
 let norm=true;for(let i=0;i<g.totalCount;i++)if(g.inside[i]){
  norm=norm&&Math.abs(g.nx[i]**2+g.ny[i]**2+g.nz[i]**2-1)<2e-6;
 }
 check('unit hemisphere normals',norm);
 const vv=eightVertices(1,'inside',.1,.1);
 check('eight unit vertices',vv.length===8&&vv.every(v=>Math.abs(dot3(v,v)-1)<1e-12));
 check('geodesic at vertices',geodesic(vv[0],vv[3],0).every((v,i)=>Math.abs(v-vv[0][i])<1e-11));
 check('geodesic closes',geodesic(vv[0],vv[3],1).every((v,i)=>Math.abs(v-vv[3][i])<1e-11));
 check('root source planes retained',V.CAMERA.far>V.CAMERA.gate&&V.CAMERA.gate>V.CAMERA.near);
 check('scalar pupil radius monotone',pupilRadius(0)<pupilRadius(.5)&&pupilRadius(.5)<pupilRadius(1));
 check('infinity is chart pole',eightVertices(.9,'inside')[7].every((v,i)=>v===[0,0,1][i]));
 return {pass:errors.length===0,tests:count,errors};
}
return {PALETTE,linear,encoded,getGrid,getSphereGrid:getGrid,deltaSelection,eightVertices,geodesic,
 pupilRadius,spots,complexBands,sample,pixels,draw,test};
});
