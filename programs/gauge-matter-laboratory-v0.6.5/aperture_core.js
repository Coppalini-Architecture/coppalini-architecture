/* Clear Onyx · CMMM 010x · Signal Frame Aperture
 * Typed adapters above preserved CMMM010w.  R8 source = declared UTF-8 code
 * reader, Π=I4 is the fixed 4D coframe, and the K8 rainbow projects the
 * exterior-square record. Numerical fields here are finite displays, not
 * a solution of Einstein–Maxwell, Higgs or Yang–Mills field dynamics.
 */
(function (factory) {
  const K = typeof module === 'object' && module.exports ? require('./cmmm_core_010w.js') : globalThis.CMMM010w;
  const exported = factory(K);
  if (typeof module === 'object' && module.exports) module.exports = exported;
  if (typeof globalThis === 'object') globalThis.CMMMAperture010x = exported;
})(function (K) {
  'use strict';
  const TAU = 2 * Math.PI;
  const GOLDEN = (1 + Math.sqrt(5)) / 2;
  const EPS = 2e-10;
  const freq = [1, 2, 3, 4];
  const norm = x => Math.sqrt(x.reduce((s, n) => s + n * n, 0));
  const dot = (a, b) => a.reduce((s, n, i) => s + n * b[i], 0);
  const matvec = (a, x) => a.map(row => dot(row, x));
  const quad = (a, x, y = x) => dot(x, matvec(a, y));
  const signed = x => Math.abs(x) < 1e-12 ? 0 : x;
  const close = (a, b = 0, eps = EPS) => Math.abs(a - b) <= eps;
  const sourceDigest = bytes => {
    // FNV-1a 32-bit: a repeatable *source address*, not a cryptographic hash.
    let h = 2166136261 >>> 0;
    for (const b of bytes) { h ^= b; h = Math.imul(h, 16777619) >>> 0; }
    return h.toString(16).padStart(8, '0');
  };
  function sourcePacket(text) {
    if (typeof text !== 'string' || !text.length) return {valid: false, reason: 'Source text is empty'};
    const bytes = Array.from(new TextEncoder().encode(text));
    if (bytes.length > 384) return {valid: false, reason: 'Source exceeds the declared 384-byte limit'};
    // Every byte enters *both* finite length-normalized Fourier source readers.
    // The baseline components prevent singular seed vectors for short inputs.
    const m = [], q = [];
    for (let j = 0; j < 8; j++) {
      let a = 0.62 * Math.sin((j + 1) * 0.72);
      let b = 0.61 * Math.cos((j + 1) * 0.91);
      bytes.forEach((code, k) => {
        const z = (code - 127.5) / 127.5;
        const arg = TAU * (j + 1) * (k + 1) / (bytes.length + 11);
        a += z * Math.cos(arg) / bytes.length;
        b += z * Math.sin(arg) / bytes.length;
      });
      m.push(a); q.push(b);
    }
    const mNorm = norm(m), qNorm = norm(q);
    if (mNorm < 1e-9 || qNorm < 1e-9) return {valid: false, reason: 'Degenerate source vector'};
    return {valid: true, text, byteLength: bytes.length,
      bytePreview: bytes.slice(0, 12), hash: sourceDigest(bytes),
      m0: m.map(x => x / mNorm), q0: q.map(x => x / qNorm)};
  }
  function rotate8(v, theta) {
    const w = v.slice();
    for (let j = 0; j < 4; j++) {
      const c = Math.cos(freq[j] * theta), s = Math.sin(freq[j] * theta);
      w[2*j] = c * v[2*j] - s * v[2*j+1];
      w[2*j+1] = s * v[2*j] + c * v[2*j+1];
    }
    return w;
  }
  // A coordinate permutation involution: μ(∞)=∞, μ(a)=-a mod7.
  function mirror8(v) { return v.map((_, i) => v[K.mirrorVertex(i)]); }
  function bandProjection(m, q) {
    const values = K.bands.map(b => {
      const edges = K.match(b.ell);
      const signedEdges = edges.map(([i,j]) => ({edge:[i,j], value: m[i]*q[j]-m[j]*q[i]}));
      const weight = signedEdges.reduce((sum, v) => sum + v.value*v.value, 0);
      return {...b, weight, signedEdges};
    });
    const inner = dot(m, q), total = inner*inner + values.reduce((s,x) => s + x.weight, 0);
    const moment = values.reduce((s,b) => s + b.score*b.weight, 0);
    return {values, inner, total, moment};
  }
  function signalRead(packet, theta, side = 'inside') {
    if (!packet.valid) throw new Error(packet.reason);
    const mr = rotate8(packet.m0, theta), qr = rotate8(packet.q0, theta);
    const m = side === 'outside' ? mirror8(mr) : mr;
    const q = side === 'outside' ? mirror8(qr) : qr;
    const result = bandProjection(m, q);
    return {...result, sourceHash: packet.hash, side, theta, m, q};
  }
  function punctureRead(theta, v = 1, side = 'inside') {
    // A declared readout adapter from the standard neutral Higgs vacuum scale
    // to the fixed coframe transverse signal A=v/sqrt(2).  This is a sample
    // field *representation*, not a dynamical Higgs-to-Maxwell derivation.
    const a = v / Math.SQRT2;
    const x0 = [GOLDEN, 1, a, 0];
    const tangent0 = [0, 0, 0, -a];
    const x1 = matvec(K.U4(theta), x0), tangent1 = matvec(K.U4(theta), tangent0);
    const x = side === 'outside' ? matvec(K.mirror4,x1) : x1;
    const t = side === 'outside' ? matvec(K.mirror4,tangent1) : tangent1;
    const metric = quad(K.gInside,x), f = quad(K.fInside,x,t), rootNull = quad(K.g2,[GOLDEN,1]);
    const h = K.higgs(v);
    return {x,t,theta,side,v,amplitude:a,metric:signed(metric),flux:signed(f),rootNull:signed(rootNull),
      expectedFlux:(side === 'inside' ? +1 : -1)*a*a,
      neutralResidual:h.neutralResidual,brokenDirection:h.brokenT1Magnitude,
      metricResidual:metric-a*a,fluxResidual:f-(side==='inside'?1:-1)*a*a};
  }

  // 010aa: witnessed source-to-coframe preparation.  The first real R8
  // rotation plane is an exact U2(theta)-intertwiner for the transverse
  // component of the fixed 4D coframe.  It is a declared projection of
  // the finite source packet, not a general R8->Dirac-spinor identification.
  function sourceCoframeRead(packet,theta,v=1,side='inside') {
    if(!packet?.valid||!Number.isFinite(theta))throw Error('Source/coframe preparation requires a typed packet and finite phase');
    if(!Number.isFinite(v)||v<0||v>2)throw Error('Coframe vacuum scale outside [0,2]');
    if(side!=='inside'&&side!=='outside')throw Error('Coframe side outside declared mirror domain');
    const a=v/Math.SQRT2;
    const u=packet.m0.slice(0,2);
    const norm2=u[0]*u[0]+u[1]*u[1];
    const x0=[GOLDEN,1,a*u[0],a*u[1]];
    const tangent0=[0,0,a*u[1],-a*u[0]];
    const U=K.U4(theta);
    const insideX=matvec(U,x0),insideT=matvec(U,tangent0);
    const x=side==='outside'?matvec(K.mirror4,insideX):insideX;
    const t=side==='outside'?matvec(K.mirror4,insideT):insideT;
    const rotatedSource=rotate8(packet.m0,theta);
    // Exact selected adapter identity: P12 R8(theta) = U2(theta) P12.
    const intertwinerResidual=Math.hypot(insideX[2]-a*rotatedSource[0],insideX[3]-a*rotatedSource[1]);
    const metric=quad(K.gInside,x),flux=quad(K.fInside,x,t);
    const expected=a*a*norm2;
    const h=K.higgs(v);
    return {x,t,theta,side,v,amplitude:a,sourcePlane:[...u],sourceNorm2:norm2,
      sourceHash:packet.hash,sourceCarrier:'first real R8 rotation plane',
      metric:signed(metric),flux:signed(flux),rootNull:signed(quad(K.g2,[GOLDEN,1])),
      expectedMetric:expected,expectedFlux:(side==='inside'?expected:-expected),
      neutralResidual:h.neutralResidual,brokenDirection:h.brokenT1Magnitude,
      intertwinerResidual,metricResidual:metric-expected,
      fluxResidual:flux-(side==='inside'?expected:-expected)};
  }
  function spectralMirrorTest(packet, theta) {
    const a=signalRead(packet,theta,'inside'), b=signalRead(packet,theta,'outside');
    const errors=a.values.map((v,i)=>b.values[K.mod(-i,7)].weight-v.weight);
    return {maxBandResidual:Math.max(...errors.map(Math.abs)),
      normResidual:Math.max(Math.abs(a.total-1),Math.abs(b.total-1)),
      mirrorMomentResidual:a.moment+b.moment,
      insideMoment:a.moment,outsideMoment:b.moment};
  }
  function preflight() {
    const checks={};const test=(k,v)=>checks[k]=!!v;
    const base=K.runChecks();test('010w predecessor 46',base.pass&&base.total===46);
    const input=['π','Color Meaning Memory Motion','Higgs · Φ(π) ζ Ξ'];
    for (const text of input) {
      const p=sourcePacket(text);
      test(`packet valid ${text.slice(0,4)}`,p.valid);
      test(`packet all bytes UTF8 ${text.slice(0,4)}`,p.byteLength===new TextEncoder().encode(text).length);
      test(`normalized ${text.slice(0,4)}`,close(norm(p.m0),1)&&close(norm(p.q0),1));
      for (const theta of [0,Math.PI/7,Math.PI/2,Math.PI,TAU]) {
        const a=signalRead(p,theta,'inside'),b=signalRead(p,theta,'outside'),d=spectralMirrorTest(p,theta);
        test(`Lagrange ${p.hash}@${theta.toFixed(3)}`,close(a.total,1)&&close(b.total,1));
        test(`seven exact bands ${p.hash}@${theta.toFixed(3)}`,a.values.length===7&&a.values.every(x=>x.weight>=0));
        test(`spectral mirror ${p.hash}@${theta.toFixed(3)}`,d.maxBandResidual<EPS && Math.abs(d.mirrorMomentResidual)<EPS);
      }
      test(`360 degree return ${p.hash}`,close(dot(rotate8(p.m0,TAU),p.m0),1)&&close(dot(rotate8(p.q0,TAU),p.q0),1));
      test(`mirror²=${p.hash}`,mirror8(mirror8(p.m0)).every((x,i)=>close(x,p.m0[i])));
    }
    for (const v of [0,.25,1,2]) for(const th of [0,Math.PI/3,Math.PI,TAU]){
      const a=punctureRead(th,v,'inside'),b=punctureRead(th,v,'outside');
      test(`Π metric ${v}/${th.toFixed(2)}`,close(a.metric,v*v/2)&&close(b.metric,a.metric)&&close(a.rootNull));
      test(`Π antisymmetric flux ${v}/${th.toFixed(2)}`,close(a.flux,v*v/2)&&close(b.flux,-a.flux));
      test(`Higgs neutral ${v}/${th.toFixed(2)}`,close(a.neutralResidual));
    }
    const failures=Object.entries(checks).filter(([,v])=>!v).map(([k])=>k);
    return {pass:failures.length===0,total:Object.keys(checks).length,failures,
      predecessor: {pass:base.pass,total:base.total}};
  }
  const semantics=['Center','Flow','Orientation','Memory','Motion','Return','Recognition'];
  class ApertureMachine {
    constructor(source){
      this.base=new K.StateMachine(source);this.packet=sourcePacket('π');
      this.meaning='Recognition';this.runSeq=0;
    }
    get occurrence(){return this.base.occurrence;}
    get side(){return this.base.comparison;}
    get v(){return this.base.v;}
    stage(){return this.occurrence?K.stageAt(this.occurrence):{position:0,ordinal:0,wheel:0,theta:0,isDelta:false,band:0};}
    read(){const stage=this.stage(),r=signalRead(this.packet,stage.theta,this.side);
      const paired=signalRead(this.packet,stage.theta,this.side==='inside'?'outside':'inside');
      const contact=sourceCoframeRead(this.packet,stage.theta,this.v,this.side);
      return {stage,read:r,mirror:paired,contact,meaning:this.meaning,source:this.packet,
        closedAt:34,active:this.occurrence?this.base.source.contacts[stage.position-1]:null,
        mirrorTest:spectralMirrorTest(this.packet,stage.theta)};
    }
    next(){const r=this.base.next(),s=this.read();
      Object.assign(r,{sourceHash:this.packet.hash,readerOffice:this.meaning,
        projectorWeights:s.read.values.map(b=>+b.weight.toFixed(12)),
        spectralMoment:+s.read.moment.toFixed(12),
        metricNorm:+s.contact.metric.toFixed(12),
        twoForm:+s.contact.flux.toFixed(12),
        sourcePlaneNorm2:+s.contact.sourceNorm2.toFixed(12),
        coframeIntertwinerResidual:+s.contact.intertwinerResidual.toFixed(12),
        closureResidual:+(s.read.total-1).toFixed(12)});
      // Non-cryptographic checksum of the declared finite state at this contact.
      // Includes n, registered phase, source, seven weights, g and f.
      const sample=[r.occurrence,r.thetaMultiplePi,r.sourceHash,...r.projectorWeights,
        r.metricNorm,r.twoForm].map(x=>String(x)).join('|');
      r.stateChecksumFNV32=sourceDigest(new TextEncoder().encode(sample));
      return r;
    }
    source(text){const p=sourcePacket(text);if(!p.valid) return p;
      if(p.text!==this.packet.text){this.base.history.push({kind:'source',atOccurrence:this.occurrence,
        fromHash:this.packet.hash,toHash:p.hash,sourceBytes:p.byteLength});this.packet=p;}
      return p;
    }
    office(role){if(!semantics.includes(role))throw new Error('Office outside declared codebook');
      if(role!==this.meaning){this.base.history.push({kind:'reader-office',atOccurrence:this.occurrence,from:this.meaning,to:role});this.meaning=role;}
    }
    config(v,side){return this.base.config(v,side);}
    reset(){this.base.reset();this.packet=sourcePacket('π');this.meaning='Recognition';}
    export(){const view=this.read();return {...this.base.export(),schema:'cmmm.clear-onyx.signal-aperture.010x.v1',
      apparatus:'clear-scope',source:{text:this.packet.text,utf8bytes:this.packet.byteLength,
      fnv1a32:this.packet.hash},semanticOffice:this.meaning,
      phase:{wheel:view.stage.wheel,angle:view.stage.theta},
      signal:{total:view.read.total,moment:view.read.moment,bandWeights:view.read.values.map(({ell,color,weight})=>({ell,color,weight}))},
      puncture:{g:view.contact.metric,f:view.contact.flux,rootNull:view.contact.rootNull,
        sourceProjection:view.contact.sourcePlane,sourceProjectionNorm2:view.contact.sourceNorm2,
        intertwinerResidual:view.contact.intertwinerResidual},
      spectralMirror:view.mirrorTest,preflight:preflight()};}
  }
  return {TAU,GOLDEN,EPS,freq,norm,dot,matvec,quad,close,sourcePacket,sourceDigest,rotate8,mirror8,
    bandProjection,signalRead,punctureRead,sourceCoframeRead,spectralMirrorTest,preflight,semantics,ApertureMachine};
});
