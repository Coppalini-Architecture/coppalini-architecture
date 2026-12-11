/* Clear Onyx CMMM 010y · first-person axial signal-frame renderer.
 * Every chromatic filament is attached to an actual K8 oriented edge site.
 * The 3D camera is a declared display projection, distinct from g and Π.
 */
(function(factory){
 const V=typeof module==='object'&&module.exports?require('./axial_projection.js'):globalThis.CMMMAxialProjection010y;
 const R=factory(V);
 if(typeof module==='object'&&module.exports)module.exports=R;
 if(typeof globalThis==='object')globalThis.CMMMAxialRenderer010y=R;
})(function(V){
'use strict';
const TAU=2*Math.PI;
function stroke(ctx,pts,color,width=1,alpha=1,blur=0,dash=[]){
 if(pts.length<2)return;
 ctx.save();ctx.globalAlpha=alpha;ctx.strokeStyle=color;ctx.lineWidth=width;
 ctx.lineJoin='round';ctx.lineCap='round';ctx.setLineDash(dash);
 if(blur){ctx.shadowColor=color;ctx.shadowBlur=blur;}
 ctx.beginPath();pts.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]));ctx.stroke();ctx.restore();
}
function glow(ctx,x,y,r,color,blur=0,alpha=1){
 ctx.save();ctx.globalAlpha=alpha;ctx.fillStyle=color;ctx.shadowColor=color;ctx.shadowBlur=blur;
 ctx.beginPath();ctx.arc(x,y,r,0,TAU);ctx.fill();ctx.restore();
}
function label(ctx,content,x,y,size=11,color='#b8d7d7',align='left',serif=false){
 ctx.save();ctx.font=serif?`${size}px Georgia,serif`:`${size}px ui-monospace,monospace`;
 ctx.textAlign=align;ctx.fillStyle=color;ctx.fillText(content,x,y);ctx.restore();
}
function draw(ctx,params){
 const {width:W,height:H,sourceRead,siteLattice,theta,side,v,phaseTime,lens=1,step=0}=params;
 const cam=V.camera(W,H,lens),{cx,cy}=cam,axisSign=side==='inside'?1:-1;
 const visualTheta=axisSign*theta;
 const now=phaseTime>=0?phaseTime/4700:0;
 ctx.clearRect(0,0,W,H);ctx.fillStyle='#02080e';ctx.fillRect(0,0,W,H);
 let bg=ctx.createRadialGradient(cx,cy,11,cx,cy,Math.max(W,H)*.8);
 bg.addColorStop(0,'#081c2c');bg.addColorStop(.12,'#051826');bg.addColorStop(.45,'#061420');bg.addColorStop(1,'#02070d');ctx.fillStyle=bg;ctx.fillRect(0,0,W,H);
 const core=ctx.createRadialGradient(cx,cy,0,cx,cy,Math.min(W,H)*.66);
 core.addColorStop(0,'rgba(18,56,64,.30)');core.addColorStop(.30,'rgba(12,29,42,.18)');core.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=core;ctx.fillRect(0,0,W,H);
 // Depth-ruler rings and perspective generators. Every curve is obtained
 // by projecting a 3D viewing-chart circle, not by bending g itself.
 const rings=[8.4,6.7,5.3,3.85,2.9,2.15,1.55,1.1];
 rings.forEach((z,i)=>{
  const radius=z>=cam.gate?.87:.86+.065*(cam.gate-z);
  stroke(ctx,V.ring(cam,z,radius,98),i===3?'#668f9e':'#315a72',i===3?1.1:1,.12+(i===3?.20:.045*i));
 });
 for(let j=0;j<28;j++){
  const a=TAU*j/28;
  const far=V.project([.53*Math.cos(a),.53*Math.sin(a),cam.far],cam);
  const near=V.project([.93*Math.cos(a),.93*Math.sin(a),cam.near],cam);
  stroke(ctx,[far,near],'#37677b',.75,.11+(j%7===0?.1:0),0,[3,10]);
 }
 // A translucent tunnel wall makes near-screen rays read as approaching
 // the viewer, with no fictitious physical intensity inserted.
 const radial=ctx.createRadialGradient(cx,cy,Math.min(W,H)*.10,cx,cy,Math.max(W,H)*.6);
 radial.addColorStop(0,'rgba(0,0,0,0)');radial.addColorStop(.60,'rgba(18,43,65,.03)');radial.addColorStop(1,'rgba(2,8,16,.65)');
 ctx.fillStyle=radial;ctx.fillRect(0,0,W,H);
 // Exact π-site filaments. Draw behind-to-front to respect the chosen
 // camera's occlusion order. Higher edge weight changes brightness/width.
 const ordered=siteLattice.sites.slice().sort((a,b)=>a.slot-b.slot);
 ctx.save();ctx.globalCompositeOperation='screen';
 for(const site of ordered){
  const weight=site.weight, strength=Math.sqrt(weight),points=V.path(site,visualTheta,cam,54);
  const active=step>=29&&step<=34&&site.ell===step-28;
  const bright=Math.min(1,strength*5.2);
  const pts=points.map(p=>p.screen);
  // Dim distant pre-puncture carriage then brighter emerging front.
  const gateI=points.findIndex(p=>p.z<=cam.gate),past=pts.slice(0,gateI+1),future=pts.slice(gateI);
  stroke(ctx,past,site.color,1.1+strength*4,.12+.32*bright,7);
  stroke(ctx,future,site.color,1.0+strength*7+(active?1.3:0),.19+.62*bright,7+strength*18);
  if(strength>.035){
   const speed=now+(site.ell*0.067)+(site.slot*.145);
   for(let k=0;k<2;k++){
    const t=((speed+k*.48)%1+1)%1;
    const z=side==='inside'?cam.far-(cam.far-cam.near)*t:cam.near+(cam.far-cam.near)*t;
    const [x,y]=V.project(V.location(site,visualTheta,z),cam);
    const nearFactor=(cam.far-z)/(cam.far-cam.near);
    glow(ctx,x,y,(1.2+3.0*bright)*(0.35+.7*nearFactor),site.color,12+15*bright,.38+.48*bright);
   }
  }
 }
 ctx.restore();
 // Clear, transparent puncture center: the center has no privileged glyph.
 const irisPx=cam.focal*.355/cam.gate;
 const hole=ctx.createRadialGradient(cx,cy,0,cx,cy,irisPx*1.9);
 hole.addColorStop(0,'rgba(0,4,10,.97)');hole.addColorStop(.52,'rgba(1,10,21,.93)');
 hole.addColorStop(.77,'rgba(4,23,34,.46)');hole.addColorStop(1,'rgba(0,0,0,0)');
 ctx.fillStyle=hole;ctx.beginPath();ctx.arc(cx,cy,irisPx*1.9,0,TAU);ctx.fill();
 stroke(ctx,V.ring(cam,cam.gate,.36,110),'#b6d6d7',1.3,.55,9);
 stroke(ctx,V.ring(cam,cam.gate,.83,110),'#8cb3c2',1,.40,13);
 stroke(ctx,V.ring(cam,cam.gate,.89,110),'#b6dcca',.65,.25,6,[4,8]);
 // Exact 28 lattice contacts. No interpolation changes the stored edge.
 // Small luminous squares are one logical π-site each, 7 x 4.
 for(const site of siteLattice.sites){
  const p=V.project(V.location(site,visualTheta,cam.gate),cam);
  const strength=Math.sqrt(site.weight),sel=step>=29&&step<=34&&site.ell===step-28;
  ctx.save();ctx.globalAlpha=.33+Math.min(.67,strength*2.3);
  ctx.fillStyle=site.color;ctx.shadowColor=site.color;ctx.shadowBlur=sel?16:7;
  const sz=3.0+Math.min(4.7,strength*13)+(sel?1.8:0);
  ctx.fillRect(p[0]-sz/2,p[1]-sz/2,sz,sz);ctx.restore();
 }
 // Retained center has a small title at its *aperture address*, with the
 // 28 sites uniformly marked around it. This is a reader annotation.
 label(ctx,'π · 28 SITES',cx,cy-8,Math.max(9,Math.min(13,W*.02)),'#c5e8e0','center');
 label(ctx,'Φ(π) · SILENCE',cx,cy+11,Math.max(8,Math.min(10,W*.017)),'#8bb2bd','center');
 const gateRadius=cam.focal*.89/cam.gate;
 label(ctx,'Π / FIXED COFRAME',cx+gateRadius+13,cy-16,10,'#a9d0d8');
 label(ctx,'7 × 4 · K₈',cx+gateRadius+13,cy-2,10,'#83a8b4');
 // Exterior receiving marks: intentionally at the near *camera* edge.
 const pupilOffset=Math.min(W*.12,150),pupilY=H-50;
 for(const x of [cx-pupilOffset,cx+pupilOffset]){
  ctx.save();ctx.beginPath();ctx.ellipse(x,pupilY,16,6,0,0,TAU);ctx.strokeStyle='#69a9b8';ctx.globalAlpha=.38;ctx.lineWidth=1;ctx.stroke();ctx.restore();
  glow(ctx,x,pupilY,1.7,'#8be5d0',4,.60);
 }
 label(ctx,'VIEWER / PUPIL RECEIVE PLANE',cx,H-26,Math.min(11,Math.max(8,W*.018)),'#8ebdc8','center');
 label(ctx,side==='inside'?'FLOW   DEPTH → EYE':'FLOW   EYE → DEPTH',Math.min(22,W*.03),H-24,Math.min(11,Math.max(8,W*.016)),'#a7dbd6','left');
 label(ctx,'√5 AXIS · Π FIXED',W-17,H-24,Math.min(10,Math.max(7,W*.014)),'#9fc7cc','right');
 // Angle indicator inherits the wheel stage; it doesn't impose a new
 // physical time or change the append-only occurrence record.
 label(ctx,`U(θ) · ${(theta/Math.PI).toFixed(3)}π`,cx,24,12,'#e6cca4','center');
 label(ctx,`g(x,x)=${params.metric.toFixed(5)}   f(x,t)=${params.flux<0?'−':'+'}${Math.abs(params.flux).toFixed(5)}`,
   cx,H-10,Math.min(10,Math.max(8,W*.015)),'#b8c9cb','center');
 return {camera:cam,piSites:siteLattice.sites.length,total:siteLattice.total,
   bandSums:siteLattice.bandSums.slice(),side,firstSite:siteLattice.sites[0].site};
}
return {draw,stroke,glow,label};
});
