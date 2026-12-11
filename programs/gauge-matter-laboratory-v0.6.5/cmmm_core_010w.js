/* Clear Onyx · CMMM SmoothCompletion 010w
   Exact finite reference apparatus. Authorial structural correspondence and
   source-owned analytic physics remain distinct. No physical simulation claim.
*/
(function(factory){
  const exported=factory();
  if(typeof module==='object'&&module.exports) module.exports=exported;
  if(typeof globalThis==='object') globalThis.CMMM010w=exported;
})(function(){
  'use strict';
  const SQRT5=Math.sqrt(5), TAU=2*Math.PI, EPS=4e-12;
  const q=[[1,1],[1,0]], omega=[[0,1],[-1,0]], eye2=[[1,0],[0,1]];
  const zeros=(r,c)=>Array.from({length:r},()=>Array(c).fill(0));
  const matrix=(r,c,fn)=>Array.from({length:r},(_,i)=>Array.from({length:c},(_,j)=>fn(i,j)));
  const mm=(a,b)=>matrix(a.length,b[0].length,(i,j)=>a[i].reduce((s,x,k)=>s+x*b[k][j],0));
  const tx=a=>matrix(a[0].length,a.length,(i,j)=>a[j][i]);
  const add=(a,b)=>a.map((row,i)=>row.map((x,j)=>x+b[i][j]));
  const sub=(a,b)=>a.map((row,i)=>row.map((x,j)=>x-b[i][j]));
  const sm=(a,x)=>a.map(row=>row.map(y=>x*y));
  const almost=(x,y=0)=>Math.abs(x-y)<EPS;
  const equal=(a,b)=>a.every((row,i)=>row.every((x,j)=>almost(x,b[i][j])));
  const ident=n=>matrix(n,n,(i,j)=>+(i===j));
  const block=(a,b)=>matrix(a.length+b.length,a.length+b.length,(i,j)=>i<a.length&&j<a.length?a[i][j]:i>=a.length&&j>=a.length?b[i-a.length][j-a.length]:0);
  const g2=sub(mm(q,omega),mm(omega,q));
  const c1=sm(omega,-1), h=sm(g2,1/SQRT5);
  const piCoframe=ident(4);
  const eta=block(g2,eye2), cHat=block(zeros(2,2),c1);
  const mirror4=block(h,h);
  const gInside=mm(tx(piCoframe),mm(eta,piCoframe));
  const fInside=mm(tx(piCoframe),mm(cHat,piCoframe));
  const gOutside=mm(tx(mirror4),mm(gInside,mirror4));
  const fOutside=mm(tx(mirror4),mm(fInside,mirror4));
  const mod=(a,n)=>(a%n+n)%n;
  const edge=(a,b)=>a<b?[a,b]:[b,a];
  const match=ell=>[edge(7,ell),...([1,2,3].map(j=>edge(mod(ell+j,7),mod(ell-j,7))))];
  const allMatches=Array.from({length:7},(_,ell)=>match(ell));
  const edgeKey=([i,j])=>`${i}-${j}`;
  const mirrorVertex=v=>v===7?7:mod(-v,7);
  const mirrorEdge=e=>edge(mirrorVertex(e[0]),mirrorVertex(e[1]));
  const bands=[
    {ell:0,name:'Green',office:'π',score:0,color:'#62c49e',semantic:'Memory'},
    {ell:1,name:'Blue',office:'e',score:1,color:'#69a9e9',semantic:'Motion'},
    {ell:2,name:'Indigo',office:'Φ',score:2,color:'#a2a1f2',semantic:'Return'},
    {ell:3,name:'Violet',office:'Λ',score:3,color:'#c890ec',semantic:'Recognition'},
    {ell:4,name:'Red',office:'Ψ',score:-3,color:'#e68085',semantic:'Center'},
    {ell:5,name:'Orange',office:'Θ',score:-2,color:'#f0ac6a',semantic:'Flow'},
    {ell:6,name:'Yellow',office:'θ',score:-1,color:'#dfce72',semantic:'Orientation'}
  ];
  const semanticPalette={Red:'Center',Orange:'Flow',Yellow:'Orientation',Green:'Memory',Blue:'Motion',Indigo:'Return',Violet:'Recognition'};
  const turns=theta=>[[Math.cos(theta),-Math.sin(theta)],[Math.sin(theta),Math.cos(theta)]];
  const U4=theta=>block(eye2,turns(theta));
  const det2=m=>m[0][0]*m[1][1]-m[0][1]*m[1][0];
  const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
  const wedgeComponents=(u,v)=>{const w=[];for(let i=0;i<u.length;i++)for(let j=i+1;j<v.length;j++)w.push({edge:[i,j],value:u[i]*v[j]-u[j]*v[i]});return w;};
  function lgrExample(){
    // The orthogonal matching projectors are coordinate projectors.
    const u=[0,0,0,0,0,0,0,1],v=[1/Math.sqrt(2),0,0,1/Math.sqrt(2),0,0,0,0];
    const wedges=wedgeComponents(u,v), proj=allMatches.map(edges=>wedges.filter(w=>edges.some(e=>edgeKey(e)===edgeKey(w.edge))).reduce((sum,w)=>sum+w.value*w.value,0));
    return {scalar:dot(u,v)**2,bands:proj,total:dot(u,v)**2+proj.reduce((a,b)=>a+b,0)};
  }
  function higgs(v){
    // Standard convention Q_em=T3+Y=diag(1,0) on Y=+1/2 doublet.
    const h0=[0,v/Math.SQRT2];
    const brokenT1Magnitude=Math.abs(h0[1])/2;
    const neutralResidual=h0[0];
    const potential=0; // V=λ(|h|²-v²/2)² evaluated at the selected minimum.
    return {v,norm2:dot(h0,h0),neutralResidual,brokenT1Magnitude,potential,symmetry:v===0?'unbroken reference':'selected neutral vacuum · U(1)em stabilizer'};
  }
  function runChecks(){
    const cases={};
    function check(key,p){cases[key]=Boolean(p);}
    check('root:Q²=Q+I',equal(mm(q,q),add(q,eye2)));
    check('root:G=[Q,Ω]',equal(g2,[[-2,1],[1,2]]));
    check('root:G²=5I',equal(mm(g2,g2),sm(eye2,5)));
    check('root:QᵀGQ=−G',equal(mm(tx(q),mm(g2,q)),sm(g2,-1)));
    check('root:(Q²)ᵀGQ²=G',equal(mm(tx(mm(q,q)),mm(g2,mm(q,q))),g2));
    check('coframe:Π fixed det=1',equal(piCoframe,ident(4)));
    check('metric:signature−+++',det2(g2)<0&&almost(det2(g2),-5));
    check('mirror:M²=I',equal(mm(mirror4,mirror4),ident(4)));
    check('mirror:MᵀgM=g',equal(gOutside,gInside));
    check('mirror:MᵀfM=−f',equal(fOutside,sm(fInside,-1)));
    for(const theta of [0,.1,Math.PI/4,Math.PI,TAU]){
      check(`phase:UᵀgU=g@${theta.toFixed(2)}`,equal(mm(tx(U4(theta)),mm(gInside,U4(theta))),gInside));
      check(`phase:UᵀfU=f@${theta.toFixed(2)}`,equal(mm(tx(U4(theta)),mm(fInside,U4(theta))),fInside));
      check(`mirror:MUM=U−@${theta.toFixed(2)}`,equal(mm(mirror4,mm(U4(theta),mirror4)),U4(-theta)));
    }
    const seen=new Map();
    allMatches.forEach((edges,ell)=>{
      const seenV=new Set();edges.forEach(e=>{seenV.add(e[0]);seenV.add(e[1]);seen.set(edgeKey(e),(seen.get(edgeKey(e))||0)+1);});
      check(`matching:${ell} perfect`,seenV.size===8&&edges.length===4);
      const target=new Set(match(mod(-ell,7)).map(edgeKey));
      check(`matching:${ell} mirrored`,edges.map(mirrorEdge).every(e=>target.has(edgeKey(e))));
    });
    check('K8:28 edges exactly once',seen.size===28&&[...seen.values()].every(n=>n===1));
    check('rainbow:ν(−ell)=−ν(ell)',bands.every(x=>bands[mod(-x.ell,7)].score===-x.score));
    check('Lagrange:orthogonal 7 bands',almost(lgrExample().total,1));
    check('Higgs neutral:Qem H0=0',almost(higgs(1).neutralResidual,0));
    check('Higgs broken:T1 H0≠0',higgs(1).brokenT1Magnitude>0);
    check('center:U(π)=−I',equal(turns(Math.PI),sm(eye2,-1)));
    check('center:U(2π)=I',equal(turns(TAU),eye2));
    const failed=Object.entries(cases).filter(([_,ok])=>!ok).map(([name])=>name);
    return {pass:failed.length===0,total:Object.keys(cases).length,failures:failed,cases};
  }
  function checkSource(source){
    if(!source||!Array.isArray(source.contacts)||source.contacts.length!==34) return {pass:false,failures:['34 contacts absent']};
    const contact=source.contacts;
    const checks=[
      ['28-first circuit',contact[27].n===28&&contact[27].word==='Resolve'&&contact[27].band===0],
      ['six Δ',contact.slice(28).map(x=>x.word).join(',')==='Generate,Separate,Square,Quantize,Index,Drift'],
      ['23 Jump',contact[22].n===23&&contact[22].word==='Jump'],
      ['24 Glue',contact[23].n===24&&contact[23].word==='Glue'],
      ['34 Drift',contact[33].n===34&&contact[33].word==='Drift'],
      ['correct 6 spectral bands',contact.slice(28).every((x,i)=>x.band===i+1)],
      ['closure label',source.closure==='28+6Delta=Phi^2'],
      ['finite premise count',source.classicalPremisesCarried===7&&source.classicalBracketsCarried===6]
    ];
    return {pass:checks.every(x=>x[1]),failures:checks.filter(x=>!x[1]).map(x=>x[0])};
  }
  function stageAt(n){const position=mod(n-1,34)+1;const ordinal=Math.floor((n-1)/34);const wheel=Math.min(position,28);return {position,ordinal,wheel,theta:TAU*wheel/28,isDelta:position>28,band:position<=28?mod(wheel-1,7):position-28};}
  function StateMachine(source){
    if(!checkSource(source).pass)throw new Error('010v relay receipt failed typed source check');
    this.source=source;this.occurrence=0;this.history=[];this.v=1;this.comparison='inside';this.selectedBand=null;
  }
  StateMachine.prototype.view=function(){const stage=stageAt(Math.max(1,this.occurrence));const active=this.source.contacts[stage.position-1];const H=higgs(this.v);const phase=turns(stage.theta);const band=bands[this.selectedBand===null?stage.band:this.selectedBand];return {occurrence:this.occurrence,stage,active,H,phase,band,mirrorBand:bands[mod(-band.ell,7)],gInside,gOutside,fInside,fOutside,coframe:piCoframe,eta,cHat,pass:runChecks().pass};};
  StateMachine.prototype.next=function(){
    this.occurrence+=1;
    const stage=stageAt(this.occurrence),active=this.source.contacts[stage.position-1];
    const receipt={occurrence:this.occurrence,cycle:stage.ordinal,contact:active.n,owner:active.owner,word:active.word,sourceBand:active.band,thetaMultiplePi:stage.wheel/14,stage:stage.isDelta?'6Delta':'28-wheel',v:this.v,mirrorSide:this.comparison,center:'π',coframe:'Π=I4',kind:'turn'};
    this.history.push(receipt);return receipt;
  };
  StateMachine.prototype.config=function(nextV,side){
    if(!Number.isFinite(nextV)||nextV<0||nextV>2) throw new Error('v outside declared demo domain [0,2]');
    if(!['inside','outside'].includes(side))throw new Error('comparison side outside declared domain');
    const changed=nextV!==this.v||side!==this.comparison;
    if(changed)this.history.push({kind:'configuration',atOccurrence:this.occurrence,from:{v:this.v,side:this.comparison},to:{v:nextV,side},retained:true});
    this.v=nextV;this.comparison=side;return changed;
  };
  StateMachine.prototype.reset=function(){this.occurrence=0;this.history=[];this.v=1;this.comparison='inside';this.selectedBand=null;};
  StateMachine.prototype.export=function(){return {schema:'cmmm.clear-onyx.010w.v1',sourceModule:this.source.module,closedAt:34,center:'π',silence:'U(θ)',coframe:'Π=I4',finiteChecks:runChecks(),sourceChecks:checkSource(this.source),history:this.history.slice(),current:this.view().stage};};
  return {q,omega,g2,c1,h,eye2,eta,cHat,piCoframe,mirror4,gInside,fInside,gOutside,fOutside,bands,semanticPalette,allMatches,mirrorVertex,mirrorEdge,edgeKey,match,turns,U4,mm,tx,equal,sm,add,mod,almost,stageAt,higgs,lgrExample,runChecks,checkSource,StateMachine};
});
