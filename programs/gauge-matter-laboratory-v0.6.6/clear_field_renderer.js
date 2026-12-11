/* Clear Onyx / CMMM 010ac — cached, depth-addressed, contact-locked screen read.
 * Source authority: 010ab exact K8 signed sites / band norms and 010aa clock.
 * The finite 3-depth-plane screen synthesis and Δ attention are DISPLAY reads.
 * They do not change the source's R8 state, Π coframe or K8 projector weights.
 */
(function (factory) {
 const V = typeof module === 'object' && module.exports
   ? require('./axial_projection.js') : globalThis.CMMMAxialProjection010y;
 const R = factory(V);
 if (typeof module === 'object' && module.exports) module.exports = R;
 if (typeof globalThis === 'object') globalThis.CMMMClearField010z = R;
})(function (V) {
'use strict';
const TAU=2*Math.PI;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
// Preserve the seven-band CMMM spectral palette; the semantic palette is separate.
const PALETTE=Object.freeze({
 Green:[64,241,167],Blue:[36,168,255],Indigo:[104,103,255],
 Violet:[213,80,250],Red:[255,70,102],Orange:[255,137,58],Yellow:[255,237,54]
});
function linear(rgb){return rgb.map(v=>{const x=v/255;return x<=.04045?x/12.92:((x+.055)/1.055)**2.4;});}
const LINEAR=Object.fromEntries(Object.entries(PALETTE).map(([key,rgb])=>[key,linear(rgb)]));
function encoded(x){const a=clamp(x,0,1);return Math.round(255*(a<=.0031308?12.92*a:1.055*a**(1/2.4)-.055));}
const IRIS_RADIUS=1.04;
// Pixel chart coordinates depend on the actual viewport aspect ratio, even if
// rw/rh are clamped to the same size. Include width and height in the key.
const gridCache=new Map();
function getGrid(rw,rh,width,height){
 if(!(rw>0&&rh>0&&width>0&&height>0))throw Error('010ac: invalid viewport');
 const key=`${rw}x${rh}:${width}:${height}`;
 if(gridCache.has(key))return gridCache.get(key);
 const count=rw*rh, xs=new Float32Array(count),ys=new Float32Array(count);
 const rs=new Float32Array(count),punctures=new Float32Array(count),inside=new Uint8Array(count);
 const zoom=height*.5,rx=width*.5,cy=height*.52;
 let activeCount=0;
 for(let iy=0;iy<rh;iy++){
  const y=(cy-(iy+.5)*height/rh)/zoom;
  for(let ix=0;ix<rw;ix++){
   const k=iy*rw+ix,x=((ix+.5)*width/rw-rx)/zoom,r=Math.hypot(x,y);
   xs[k]=x;ys[k]=y;rs[k]=r;
   const active=r<=IRIS_RADIUS;inside[k]=active?1:0;
   if(active){punctures[k]=Math.exp(-.5*(r/.37)**2);activeCount++;}
  }
 }
 const grid={xs,ys,rs,punctures,inside,activeCount,totalCount:count,key};
 if(gridCache.size>=4)gridCache.clear();
 gridCache.set(key,grid);
 return grid;
}
function deltaSelection(step,side){
 if(!(step>=29&&step<=34))return null;
 const sourceBand=step-28;
 return {contact:step,sourceBand,readBand:side==='outside'?(7-sourceBand)%7:sourceBand,
  activeGain:1.42,backgroundGain:.76};
}
function spots(siteLattice,theta,side,lens=1,sourceRead=null,step=0){
 if(!siteLattice||siteLattice.sites.length!==28||!Number.isFinite(theta)||!(lens>0))throw Error('010ac: invalid π-site carrier');
 if(side!=='inside'&&side!=='outside')throw Error('010ac: invalid mirror side');
 const orientation=side==='outside'?-1:1;
 const read=sourceRead&&typeof sourceRead==='object'?sourceRead:siteLattice.read;
 const wedge=siteLattice.sites.reduce((sum,s)=>sum+s.weight,0);
 const base=Math.sqrt(Math.max(wedge,1e-15)/28);
 const inner=read?.inner??0,moment=read?.moment??0;
 const bandMap=read?.values?new Map(read.values.map(b=>[b.ell,b])):null;
 const delta=deltaSelection(step,side);
 // Depth places are CAMERA chart addresses, not Lorentzian coordinates.
 const {far,gate,near}=V.CAMERA;
 return siteLattice.sites.map(site=>{
  const band=bandMap?.get(site.ell);
  const score=band?.score??site.score;
  const bandWeight=band?.weight??siteLattice.bandSums[site.ell];
  const mode=site.slot+1;
  const signedPhase=Math.atan2(site.signed,Math.sqrt(Math.max(bandWeight,1e-15)));
  const angle=orientation*(theta+.26*signedPhase)+site.ell*TAU/7+
        (site.slot-1.5)*(.062+.014*score);
  const amplitude=clamp(Math.sqrt(site.weight)/Math.max(base,1e-11),0,3.3);
  const radialCoupling=1+.14*inner*Math.cos(mode*theta)-.08*moment*Math.sin(theta);
  const zPre=gate+(far-gate)*(.25+.13*site.slot);
  const zPost=gate-(gate-near)*(.16+.11*site.slot);
  const zGate=gate;
  const selectedDelta=delta!==null&&delta.readBand===site.ell;
  return {site:site.site,ell:site.ell,slot:site.slot,mode,score,
    signed:site.signed,weight:site.weight,bandWeight,
    rgb:LINEAR[site.colorName],cos:Math.cos(angle),sin:Math.sin(angle),
    phase:orientation*mode*theta+.55*signedPhase+.32*score+.18*moment,
    radius:(.25+.20*site.slot-.03*inner)*lens*clamp(radialCoupling,.65,1.45),
    width:.145+.022*site.slot+.015*Math.sqrt(bandWeight),
    length:.50+.11*site.slot,
    inner,moment,orientation,
    zPre,zGate,zPost,preScale:gate/zPre,postScale:gate/zPost,
    // Gain is a separately admitted Δ DISPLAY readout, never a changed w_ell.
    selectedDelta,deltaGain:delta?(selectedDelta?delta.activeGain:delta.backgroundGain):1,
    amplitude};
 });
}
// Three source-owned/display-separated sections: incoming depth, gate passage,
// and emerging depth. Two complex path amplitudes interfere inside each K8
// band; the gate is an unobstructed direct RGB source read. This is a finite
// chart interpolation, not a Yang–Mills holonomy / physical wavefunction.
function complexBands(sp,x,y,r=Math.hypot(x,y),puncture=Math.exp(-.5*(r/.37)**2),theta=0,side=(sp[0]?.orientation===-1?'outside':'inside'),v=1,sourceRead=null){
 if(sp.length!==28)throw Error('010ac: 28 sites required');
 const inner=sourceRead?.inner??sp[0].inner??0;
 const moment=sourceRead?.moment??sp[0].moment??0;
 const orientation=side==='outside'?-1:1;
 const re=new Float64Array(7),im=new Float64Array(7),rgb=new Array(7);
 const piTwist=orientation*(1-r)*(.45+.25*inner);
 let R=0,G=0,B=0;
 for(const p of sp){
  if(!rgb[p.ell])rgb[p.ell]=p.rgb;
  const along=x*p.cos+y*p.sin;
  const across=-x*p.sin+y*p.cos;
  const bend=(.19*p.signed+.05*p.score)*Math.sin(p.mode*along+p.phase+piTwist);
  const acrossNorm=(across-bend)/p.width;
  const preRad=(along-p.radius*p.preScale)/p.length;
  const postRad=(along-p.radius*p.postScale)/p.length;
  const ePre=Math.exp(-.5*(acrossNorm*acrossNorm+preRad*preRad));
  const ePost=Math.exp(-.5*(acrossNorm*acrossNorm+postRad*postRad));
  const argPre=(4.2+1.65*p.mode)*along-(1.7+.42*p.score)*across-p.phase-piTwist;
  const argPost=(2.8+1.15*p.mode)*along+(1.3+.35*p.score)*across+p.phase-piTwist;
  const zPhasePre=(p.zPre-p.zGate)/p.zGate*(.36*p.score+.2*p.signed);
  const zPhasePost=(p.zPost-p.zGate)/p.zGate*(.36*p.score+.2*p.signed);
  const a=p.amplitude*p.deltaGain;
  const ar=a*.55*ePre,br=a*.45*ePost;
  re[p.ell]+=ar*Math.cos(argPre+zPhasePre)+br*Math.cos(argPost+zPhasePost);
  im[p.ell]+=ar*Math.sin(argPre+zPhasePre)+br*Math.sin(argPost+zPhasePost);
  // Source-coupled light THROUGH the virtual gate, without an opaque disc.
  const gate=a*puncture*(.015+.03/(1+.3*p.slot))*(.75+.5*inner*inner);
  R+=gate*p.rgb[0];G+=gate*p.rgb[1];B+=gate*p.rgb[2];
 }
 const power=new Float64Array(7);
 for(let ell=0;ell<7;ell++){
  const col=rgb[ell];if(!col)continue;
  const intensity=re[ell]*re[ell]+im[ell]*im[ell];
  power[ell]=intensity;
  R+=intensity*col[0];G+=intensity*col[1];B+=intensity*col[2];
 }
 const amp=.62+.25*clamp(v,0,2),soft=.028+puncture*(.048+.035*inner*inner);
 const exposure=.155*amp;
 return {re,im,power,rgb:[
  encoded(1-Math.exp(-exposure*(R+soft))),
  encoded(1-Math.exp(-exposure*(G+soft))),
  encoded(1-Math.exp(-exposure*(B+soft)))
 ],moment};
}
function sample(sp,x,y,theta,side,v=1,sourceRead=null){
 if(sp.length!==28)throw Error('010ac: 28 sites required');
 const r=Math.hypot(x,y),puncture=Math.exp(-.5*(r/.37)**2);
 return complexBands(sp,x,y,r,puncture,theta,side,v,sourceRead).rgb;
}
let bufferCanvas=null,bufferCtx=null,shape='';
function pixels(width,height,siteLattice,theta,side,v,lens,sourceRead=null,step=0){
 const rw=clamp(Math.round(width*.29),96,240),rh=clamp(Math.round(height*.29),80,140);
 const sp=spots(siteLattice,theta,side,lens,sourceRead,step);
 const grid=getGrid(rw,rh,width,height),raw=new Uint8ClampedArray(rw*rh*4);
 let sum=0;
 for(let k=0;k<grid.totalCount;k++){
  const off=k*4;
  if(!grid.inside[k]){raw[off]=5;raw[off+1]=7;raw[off+2]=12;raw[off+3]=255;continue;}
  const rgb=complexBands(sp,grid.xs[k],grid.ys[k],grid.rs[k],grid.punctures[k],theta,side,v,sourceRead).rgb;
  raw[off]=rgb[0];raw[off+1]=rgb[1];raw[off+2]=rgb[2];raw[off+3]=255;
  sum+=rgb[0]+rgb[1]+rgb[2];
 }
 const center=sample(sp,0,0,theta,side,v,sourceRead);
 return {width:rw,height:rh,data:raw,center,
  mean:grid.activeCount?sum/(grid.activeCount*3):0,sites:28,
  activePixels:grid.activeCount,skippedPixels:grid.totalCount-grid.activeCount,
  gridCacheKey:grid.key,depth:[V.CAMERA.far,V.CAMERA.gate,V.CAMERA.near],
  selection:deltaSelection(step,side),
  mode:'RGB field · π iris / 28 K8 site reads',
  lut:'three virtual display-depth sections → seven band sRGB synthesis'};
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
 ctx.beginPath();ctx.arc(width*.5,height*.52,height*.5*IRIS_RADIUS,0,TAU);ctx.clip();
 ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';
 ctx.drawImage(bufferCanvas,0,0,width,height);
 ctx.restore();
 const cam=V.camera(width,height,lens),cx=cam.cx,cy=cam.cy;
 ctx.save();ctx.globalCompositeOperation='screen';
 for(const [factor,alpha]of [[.73,.13],[1,.27],[1.28,.08]]){
  const radius=cam.focal*.45/cam.gate;
  ctx.beginPath();ctx.ellipse(cx,cy,radius*factor,radius*factor,0,0,TAU);
  ctx.lineWidth=factor===1?1.4:.75;ctx.strokeStyle=`rgba(188,255,233,${alpha})`;ctx.stroke();
 }
 for(const site of siteLattice.sites){
  const [sx,sy]=V.project(V.location(site,side==='outside'?-theta:theta,cam.gate),cam);
  const a=.12+Math.min(.36,Math.sqrt(site.weight)*1.2),w=1+Math.sqrt(site.weight)*5;
  ctx.globalAlpha=a;ctx.fillStyle=site.color;ctx.fillRect(sx-w/2,sy-w/2,w,w);
 }
 ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.restore();
 return {camera:cam,piSites:field.sites,total:siteLattice.total,bandSums:siteLattice.bandSums.slice(),side,
  pixelCenter:field.center,meanRGB:field.mean,sampling:[field.width,field.height],lut:field.lut,
  activePixels:field.activePixels,skippedPixels:field.skippedPixels,
  selectedDelta:field.selection,depth:field.depth};
}
function test(){
 let tests=0;const errors=[],check=(name,pass)=>{tests++;if(!pass)errors.push(name)};
 check('seven retained color bands',Object.keys(PALETTE).length===7);
 for(const rgb of Object.values(PALETTE))check('sRGB band bytes',rgb.length===3&&rgb.every(c=>c>=0&&c<=255));
 check('no central opaque mask',!draw.toString().includes('ctx.fillStyle=lens'));
 check('depth chart bounded',V.CAMERA.near>0&&V.CAMERA.gate>V.CAMERA.near&&V.CAMERA.far>V.CAMERA.gate);
 return {pass:errors.length===0,tests,errors};
}
return {PALETTE,linear,encoded,getGrid,deltaSelection,spots,complexBands,sample,pixels,draw,test};
});
