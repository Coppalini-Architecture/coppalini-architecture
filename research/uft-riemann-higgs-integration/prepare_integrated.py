#!/usr/bin/env python3
"""Integrate the inherited kernel, R7 phase-Higgs adapter and Xi read in R8."""
from pathlib import Path
import hashlib,json,re,difflib
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
base=ROOT/'research/uft-structural-seams/Unified_Field_Theory_v5_1_R8_Seams_WORKING.tex'
original=base.read_text();text=original;edits=[]
def replace(id,old,new):
 global text
 assert text.count(old)==1,(id,text.count(old))
 text=text.replace(old,new);edits.append(id)
replace('working-label','Structural-seam clarifications, 7 December 2026','Integrated comparison and Riemann reader, 7 December 2026')
anchor='The retained real embedding is\n'
replace('golden-null-frame',anchor,r'''For $\lambda\in\{\Psi,\Phi\}$ put $u_\lambda=(\lambda,1)^{\mathsf T}/\sqrt{\lambda^2+1}$ and $B_{\rm eig}=(u_\Psi,u_\Phi)$. Then $B_{\rm eig}^{\mathsf T}GB_{\rm eig}=\sqrt5\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. Each golden eigenline is null; their cross-pairing carries the metric. The identities $\Psi\Phi=-1$ and $Q^{\mathsf T}GQ=-G$ give the one-step reversal and two-step preservation of that pairing.

The retained real embedding is
''')
replace('embedded-null-rays',r'It identifies the root metric with the restriction to its active comparison plane.',r'''For $v_\lambda=(\lambda,1)^{\mathsf T}$ it obeys $Ev_\Phi=\Phi\operatorname{vec}(I-C_1)/(2\sqrt2)$ and $Ev_\Psi=-\Psi\operatorname{vec}(I+C_1)/(2\sqrt2)$. These are the two null directions of the active comparison plane; the centered critical line below is its $C_1$ eigenline. The embedding identifies the root metric with the restriction to its active comparison plane.''')
# The integral follows 8.5, where xi's twice-standard normalization is defined.
marker=r'\subsect{8.6 Covariant continuum closure}'
if marker not in text:
 matches=re.findall(r'\\subsect\{8\.6[^\n]+',text);assert len(matches)==1;marker=matches[0]
section=r'''\subsect{8.5.1 Riemann weight and the charged Higgs-phase read}

The analytic reader already present in the earlier root construction composes directly with (5.6). Keep the normalization of §8.5: $\xi$ is twice the standard completed function. With $\psi(x)=\sum_{n\ge1}e^{-\pi n^2x}$, set
\[
\begin{aligned}
K_R(\lambda)
&=8e^{-\lambda/4}\frac{d}{d\lambda}
 \left(e^{3\lambda/2}\psi'(e^\lambda)\right),\\
\rho_t(\lambda)&=e^{t\lambda C_1/2},\qquad
\mathcal Z(t)=\int_0^\infty K_R(\lambda)\rho_t(\lambda)\,d\lambda
=A(t)I+B(t)C_1.
\end{aligned}
\]
Riemann's theta--Mellin representation, with $\lambda=\log x$, gives
\[
A(t)=\tfrac12\operatorname{tr}\mathcal Z(t)
=\xi\!\left(\tfrac12+it\right),\qquad
B(t)=\int_0^\infty K_R(\lambda)\sin(t\lambda/2)\,d\lambda.
\]
The theta terms and their polynomially weighted integrals converge superexponentially at $+\infty$, so the finite-dimensional linear maps below commute with integration. This is the attributed analytic kernel, with its normalization fixed; the root supplies the phase representation and golden carriage. Its terms are positive for $\lambda\ge0$, so $M_0=A(0)>0$ and $d\mu=K_R(\lambda)d\lambda/M_0$ is a specified probability weight. The normalized $\mathcal Z(t)/M_0$ is its represented phase average.

Write $\mathsf P=\Xi^2/100$, $\mathsf C=\Xi/10$ and $\mathsf P_{\rm e,o}=(\mathsf P\pm\mathsf C)/2$. On the active comparison plane,
\[
\mathsf P_{\rm e}\operatorname{vec}\mathcal Z(t)=A(t)\operatorname{vec}I,
\qquad
\mathsf P_{\rm o}\operatorname{vec}\mathcal Z(t)=B(t)\operatorname{vec}C_1.
\]
Thus $A$ is even and $B$ is odd; the scalar read at one $t$ omits the oriented sine component. At a zero of $A$, the full weighted phase is $B C_1$ and vanishes exactly when $B=0$ as well. The weighted operator is an integral of phase transports; its membership in a unitary group is not assumed.

The charged-coordinate adapter of §5.5 is $\rho_{\rm ph}(x,y)=x+iy$, $\iota_+(z)=(z,0)^{\mathsf T}$ and $U^H_\theta=\operatorname{diag}(e^{i\theta},1)$. Composing its exact intertwining law with the same kernel gives, for every $v\in\mathbb R^2$,
\[
\iota_+\rho_{\rm ph}(\mathcal Z(t)v)
=\int_0^\infty K_R(\lambda)\,
U^H_{t\lambda/2}\,\iota_+\rho_{\rm ph}(v)\,d\lambda.
\]
At $v=(1,0)^{\mathsf T}$, the first complex component on either side is $A(t)+iB(t)$. The completed-zeta function is therefore the real read of this specified theta-weighted charged-Higgs-coordinate winding. Each $U^H_\theta$ fixes the neutral vacuum; this charged-coordinate phase is distinct from the weak $SU(2)$ rotation of the full doublet. Its optical or electromagnetic holonomy realization retains the connection, loop, representation and comparison data of §5.5. The integral identity is a representation-level composition, with $t$ a spectral coordinate and $\lambda$ a logarithmic integration coordinate.

The root fixes $L_{\log\Phi}$ and its carriage period $T=2\log\Phi$. For $\lambda=kT+v$, $0\le v<T$, $k\in\mathbb Z_{\ge0}$, put $\mathcal H_t=e^{tTC_1/2}$. Then exactly
\[
\mathcal Z(t)=\sum_{k\ge0}\int_0^T K_R(v+kT)
\rho_t(v)\mathcal H_t^k\,dv.
\]
The cell coordinate, phase transport, integer cell address and occurrence record keep their separate roles. The increment $\mathcal D_t=\rho_t-I$ obeys $\mathcal D_t(\lambda+\mu)=\mathcal D_t(\lambda)+\mathcal D_t(\mu)+\mathcal D_t(\lambda)\mathcal D_t(\mu)$, the inherited composition law. The Euler dial $W(\Lambda)=e^{2\pi i\Lambda/T}$ returns under $\Lambda\mapsto\Lambda+T$ while the lifted address advances. On the axial quotient, the descended form $\bar\alpha_{\rm ret}$, with $p^*\bar\alpha_{\rm ret}=d\Lambda$, has core period $T$. The spectral phase separately accumulates $\mathcal H_t$ per cell.

The prime-number address is supplied by the same analytic function: for $\operatorname{Re}s>1$, $\zeta(s)=\sum_{n\ge1}n^{-s}=\prod_p(1-p^{-s})^{-1}$. The Gaussian integer sum supplies its theta kernel, and the Euler product supplies its prime factorization. The root-to-theta/zero-data selection remains R-04; the displayed composition uses the canonical analytic input without requiring a new derivation of it. The color bracket and its selected adapter retain §6.2 and Appendix A; the twenty-eight pair coordinates are not being identified with prime factors.

'''
replace('inherited-kernel-and-Higgs-composition',marker,section+marker)
# Add a visible pointer at the original phase-Higgs port.
old=r'The real turn $C_1$ winds the charged Higgs coordinate, fixes the neutral vacuum and the Higgs modulus, and rotates the degenerate charged-$W$ plane while commuting with the mass matrix.'
replace('phase-port-forward-address',old,old+' Its composition with the Riemann-weighted phase reader is §8.5.1.')
# One new result-index address, preserving E1--E30.
start=text.index('E30 & Structural-seam readback:');end=text.index('\n',start)
row=r'''E31 & Root carriage, comparison projections and the Riemann-weighted charged-Higgs-coordinate read; explicit theta kernel and golden cell decomposition & §8.5.1; \mk{HIGGS-\allowbreak{}RIEMANN-01}: 21 exact checks and 5 rejected compositions; \mk{HIGGS-\allowbreak{}PHASE-\allowbreak{}LEAN01}: 6 finite phase/read lemmas. Integral identity carried from Riemann; numerical replay separate. \\[0.15em]'''
text=text[:end+1]+row+'\n'+text[end+1:];edits.append('E31-index')
blocks=lambda t:re.findall(r'\\begin\{(?:equation\*?|align\*?)\}.*?\\end\{(?:equation\*?|align\*?)\}|(?<!\\)\\\[.*?(?<!\\)\\\]',t,re.S)
current=iter(blocks(text));assert all(any(old==new for new in current) for old in blocks(original))
out=HERE/'Unified_Field_Theory_v5_1_R8_Integrated_WORKING.tex';out.write_text(text)
(HERE/'R8_SEAMS_to_INTEGRATED.patch').write_text(''.join(difflib.unified_diff(original.splitlines(True),text.splitlines(True),fromfile=base.name,tofile=out.name)))
rec={'base_sha256':hashlib.sha256(base.read_bytes()).hexdigest(),'integrated_source_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'base_displays_preserved':len(blocks(original)),'added_displays':len(blocks(text))-len(blocks(original)),'edits':edits,'compiled_pdf':False,'status':'Working source; original published R7 and its proof tranche preserved.'}
(HERE/'SOURCE_RECEIPT.json').write_text(json.dumps(rec,indent=2)+'\n');print('PASS:',len(edits),'integrated edits;',rec['base_displays_preserved'],'inherited displays preserved;',rec['added_displays'],'added')
