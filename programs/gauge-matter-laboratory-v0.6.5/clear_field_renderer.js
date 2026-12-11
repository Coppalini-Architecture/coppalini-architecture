/* Clear Onyx / CMMM 010ab — contact-locked signed-site complex-screen interference adapter.
 * Source authority: 010y 28 signed K8 edge reads and 010x unit source pair.
 * Display: a declared normalized spatial interpolation of those exact values
 * into an RGB pixel lattice. It is neither the SU(3) gauge operator nor a
 * physical model of transmission through an LCD. No opaque puncture mask.
 */
(function (factory) {
 const V = typeof module === 'object' && module.exports
   ? require('./axial_projection.js') : globalThis.CMMMAxialProjection010y;
 const R = factory(V);
 if (typeof module === 'object' && module.exports) module.exports = R;
 if (typeof globalThis === 'object') globalThis.CMMMClearField010z = R;
})(function (V) {
'use strict';
const TAU = 2*Math.PI;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const PALETTE=Object.freeze({
  Green:[64,241,167],Blue:[36,168,255],Indigo:[104,103,255],
  Violet:[213,80,250],Red:[255,70,102],Orange:[255,137,58],Yellow:[255,237,54]
});
function linear(rgb){return rgb.map(v=>{
  const x=v/255;return x<=.04045?x/12.92:((x+.055)/1.055)**2.4;
});}
const LINEAR=Object.fromEntries(Object.entries(PALETTE).map(([k,v])=>[k,linear(v)]));
function encoded(x){const a=clamp(x,0,1);return Math.round(255*(a<=.0031308?12.92*a:1.055*a**(1/2.4)-.055));}
// Screen-space modes are a *declared display adapter*. The coefficient d_ell,j
// and the projector norm w_ell come from the exact CMMM R8 state at the
// admitted contact.  Phase offsets and image scale below specify the virtual
// screen chart; they are not reconstructed quantum wavefunctions or SU(3).
function spots(siteLattice,theta,side,lens=1,sourceRead=null,step=0){
 if(!siteLattice||siteLattice.sites.length!==28||!Number.isFinite(theta)||!(lens>0))throw Error('010ab: invalid π-site carrier');
 if(side!=='inside'&&side!=='outside')throw Error('010ab: invalid mirror side');
 const orientation=side==='outside'?-1:1;
 const read=(sourceRead&&typeof sourceRead==='object')?sourceRead:siteLattice.read;
 const wedge=siteLattice.sites.reduce((sum,s)=>sum+s.weight,0);
 const base=Math.sqrt(Math.max(wedge,1e-15)/28);
 const inner=read?.inner??0;
 const moment=read?.moment??0;
 const bandMap=read?.values?new Map(read.values.map(b=>[b.ell,b])):null;
 // This is a projection/attention read of Δ29–34; phase remains θ=2π.
 const deltaBand=step>=29&&step<=34?(side==='outside'?(7-(step-28))%7:step-28):null;
 return siteLattice.sites.map(site=>{
   const band=bandMap?.get(site.ell);
   const score=band?.score??site.score;
   const bandWeight=band?.weight??siteLattice.bandSums[site.ell];
   const mode=site.slot+1; // declared four-slot display harmonic register (1..4)
   const chiralShift=Math.atan2(site.signed,Math.sqrt(Math.max(bandWeight,1e-15)))*.38;
   // Source-dependent skew of the retinal address; all θ terms are integer
   // harmonics or 2π-periodic functions, so wheel return is preserved.
   const angle=orientation*(theta+chiralShift)+site.ell*TAU/7+
        (site.slot-1.5)*.085*Math.cos(theta+score*.3);
   const amp=clamp(Math.sqrt(site.weight)/Math.max(base,1e-11),0,3.3);
   const radialCoupling=1+.14*inner*Math.cos(mode*theta)-.08*moment*Math.sin(theta);
   return {site:site.site,ell:site.ell,slot:site.slot,mode,score,
     signed:site.signed,weight:site.weight,bandWeight,
     rgb:LINEAR[site.colorName],cos:Math.cos(angle),sin:Math.sin(angle),
     phase:orientation*(mode*theta)+chiralShift+score*.35,
     radius:(.28+.23*site.slot)*lens*clamp(radialCoupling,.65,1.45),
     // Δ selects a band for its separately receipted reader; the returned
     // source field is stationary at θ=2π through contacts 29..34.
     selectedDelta:deltaBand===site.ell,
     amplitude:amp,
     width:.15+.024*site.slot+.03*Math.sqrt(bandWeight),
     length:.54+.12*site.slot};
 });
}
// The four addressed complex *screen amplitudes* of each band interfere
// before squaring; seven independent band intensities are then mapped to
// fixed sRGB display primaries. Their band norms are computed separately by
// the mathematical projector, and the Lagrange identity applies THERE.
function complexBands(spots,x,y){
 if(spots.length!==28)throw Error('010ab: 28 sites required');
 const re=new Float64Array(7),im=new Float64Array(7);
 const rgb=new Array(7);
 for(const p of spots){
   if(!rgb[p.ell])rgb[p.ell]=p.rgb;
   const along=x*p.cos+y*p.sin;
   const across=-x*p.sin+y*p.cos;
   const bend=.22*p.signed*Math.sin(p.mode*along+p.phase);
   const sd=(across-bend)/p.width;
   const rd=(along-p.radius)/p.length;
   const envelope=Math.exp(-.5*(sd*sd+rd*rd));
   const arg=(3.2+1.65*p.mode)*along-(1.4+.55*p.score)*across-p.phase;
   const mag=p.amplitude*envelope;
   re[p.ell]+=mag*Math.cos(arg);
   im[p.ell]+=mag*Math.sin(arg);
 }
 return {re,im,rgb};
}
function sample(sp,x,y,theta,side,v=1,sourceRead=null){
 if(sp.length!==28)throw Error('010ab: 28 sites required');
 const inner2=(sourceRead&&typeof sourceRead==='object'?sourceRead.inner:0)**2;
 const r=Math.hypot(x,y);
 const puncture=Math.exp(-.5*(r/(.38+.14*inner2))**2);
 const amplitudes=complexBands(sp,x,y);
 let R=0,G=0,B=0;
 // The direct axial carrier at the puncture has no opaque center mask.
 for(const p of sp){
   const gate=p.amplitude*puncture*(.016+.036/(1+.3*p.slot))*(.75+.5*inner2);
   R+=gate*p.rgb[0];G+=gate*p.rgb[1];B+=gate*p.rgb[2];
 }
 for(let ell=0;ell<7;ell++){
   const rgb=amplitudes.rgb[ell];if(!rgb)continue;
   const intensity=amplitudes.re[ell]**2+amplitudes.im[ell]**2;
   R+=intensity*rgb[0];G+=intensity*rgb[1];B+=intensity*rgb[2];
 }
 const amplitude=.64+.25*clamp(v,0,2);
 const soft=.05+puncture*(.04+.03*inner2);
 const exposure=.12*amplitude;
 return [encoded(1-Math.exp(-exposure*(R+soft))),
         encoded(1-Math.exp(-exposure*(G+soft))),
         encoded(1-Math.exp(-exposure*(B+soft)))];
}
let bufferCanvas=null,bufferCtx=null,image=null,shape='';
function pixels(width,height,siteLattice,theta,side,v,lens,sourceRead=null,step=0){
 const rw=clamp(Math.round(width*.29),96,240);
 const rh=clamp(Math.round(height*.29),80,140);
 const sp=spots(siteLattice,theta,side,lens,sourceRead,step);
 const raw=new Uint8ClampedArray(rw*rh*4);
 // Coordinate unit: half the viewport height; preserves the retinal frame
 // on wide and tall screens while the scalar g is unchanged.
 const zoom=height*.5;
 const rx=width/2,cy=height*.52;
 for(let iy=0;iy<rh;iy++){
   const y=(cy-(iy+.5)*height/rh)/zoom;
   for(let ix=0;ix<rw;ix++){
     const x=((ix+.5)*width/rw-rx)/zoom;
     const rgb=sample(sp,x,y,theta,side,v,sourceRead);
     const off=(iy*rw+ix)*4;
     raw[off]=rgb[0];raw[off+1]=rgb[1];raw[off+2]=rgb[2];raw[off+3]=255;
   }
 }
 const center=sample(sp,0,0,theta,side,v,sourceRead);
 const mean=raw.reduce((a,_,i)=>i%4!==3?a+raw[i]:a,0)/(rw*rh*3);
 return {width:rw,height:rh,data:raw,center,mean,sites:28,mode:'RGB field · 28 exact K8 π-sites',lut:'spectral band → declared sRGB emission'};
}
function draw(ctx,args){
 const {width,height,siteLattice,theta,side,v,lens=1,sourceRead=null,step=0}=args;
 const field=pixels(width,height,siteLattice,theta,side,v,lens,sourceRead,step);
 if(typeof document==='undefined')return field;
 const signature=field.width+'x'+field.height;
 if(!bufferCanvas||shape!==signature){bufferCanvas=document.createElement('canvas');bufferCanvas.width=field.width;bufferCanvas.height=field.height;bufferCtx=bufferCanvas.getContext('2d',{alpha:false});shape=signature;}
 image=new ImageData(field.data,field.width,field.height);
 bufferCtx.putImageData(image,0,0);
 ctx.save();ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';ctx.drawImage(bufferCanvas,0,0,width,height);
 // Depth geometry is a translucent registration, never an occluding disc.
 const cam=V.camera(width,height,lens);
 const cX=cam.cx,cY=cam.cy;
 const radius=cam.focal*.45/cam.gate;
 ctx.globalCompositeOperation='screen';
 for(const [scale,alpha] of [[.73,.17],[1,.37],[1.28,.1]]){
   ctx.beginPath();ctx.ellipse(cX,cY,radius*scale,radius*scale,0,0,TAU);
   ctx.lineWidth=scale===1?1.8:.75;ctx.strokeStyle=`rgba(188,255,233,${alpha})`;ctx.stroke();
 }
 for(const site of siteLattice.sites){
   const [sx,sy]=V.project(V.location(site,side==='outside'?-theta:theta,cam.gate),cam);
   const a=.15+Math.min(.50,Math.sqrt(site.weight)*1.9);
   const w=1.5+Math.sqrt(site.weight)*7;
   ctx.globalAlpha=a;ctx.fillStyle=site.color;ctx.fillRect(sx-w/2,sy-w/2,w,w);
 }
 ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';
 // The iris is the transparent field at the optical axis; no text/black mask.
 // Small status typography sits only on the scope rim, outside the optical read.
 // The frame carries its office labels outside the optical pixel field.
 ctx.restore();
 return {camera:cam,piSites:field.sites,total:siteLattice.total,bandSums:siteLattice.bandSums.slice(),side,
   pixelCenter:field.center,meanRGB:field.mean,sampling:[field.width,field.height],lut:field.lut};
}
function test(){
 let tests=0,errors=[];const check=(name,x)=>{tests++;if(!x)errors.push(name)};
 check('seven palettized signed bands',Object.keys(PALETTE).length===7);
 for(const v of Object.values(PALETTE))check('screen band color',v.length===3&&v.every(x=>x>=0&&x<=255));
 check('transparent source code carries no opaque center mask',!draw.toString().includes('ctx.arc(cX,cY,radius'));
 return {pass:!errors.length,tests,errors};
}
return {PALETTE,linear,encoded,spots,complexBands,sample,pixels,draw,test};
});
