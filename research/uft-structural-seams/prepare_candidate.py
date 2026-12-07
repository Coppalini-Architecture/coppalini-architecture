#!/usr/bin/env python3
"""Exact-anchor patch into a separately named working source; preserve R7 bytes."""
import difflib,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
source=ROOT/'papers/unified-field-theory/v5.1/Unified_Field_Theory_v5_1_Canonical_Edition_R7.tex'
original=source.read_text();base=json.loads((HERE/'RECEIPT.json').read_text())['source_sha256']
assert hashlib.sha256(source.read_bytes()).hexdigest()==base
text=original;edits=[]
def replace(id,old,new):
 global text
 assert text.count(old)==1,(id,text.count(old))
 text=text.replace(old,new);edits.append(id)
replace('working-edition-label',r'Version 5.1, canonical edition, revision 7\\6 December 2026',r'Version 5.1, revision 8 working draft\\Structural-seam clarifications, 7 December 2026')
replace('pin-projection-owner',r'Identifying them needs a Pin/Spin adapter, \emph{OPEN}.',r'''The local Pin representative of the coframe endpoint is already $b=\Gamma_0\Gamma_1=-S\otimes I_2$ (D.7): $b^2=I$ and $b\Gamma_ab^{-1}=K_a{}^c\Gamma_c$, with $K=(-I_2)\oplus I_2$. The spinor central sign $z=-I_4$ instead satisfies $z\Gamma_az^{-1}=\Gamma_a$. Thus their vector projections are respectively $K$ and $I_4$. An identification preserving that projection is obstructed; a central-mark adapter with its own preservation law remains L-07a. The retained comparison-tensor embedding obeys $E^\mathsf T\Xi E=G$ and $E(-v)=-E(v)$; this transports the coframe antipode to the active comparison plane, with the carrier retained.''')
replace('electromagnetic-extension',r'The integer minimum in §1.1 supplies a particular block, its numerical scale and a specified change of frame.',r'''The integer minimum in §1.1 supplies a particular block, its numerical scale and a specified change of frame.

\emph{Wider electromagnetic reference.} On the same metric reference set $\widehat C(a,b)=(aC_1)\oplus(bC_1)$ and $F=\Pi^{\mathsf T}\widehat C(a,b)\Pi$. Then $\tfrac12F_{\mu\nu}F^{\mu\nu}=b^2-a^2/5$, $F\wedge F=2ab\,\theta^0\wedge\theta^1\wedge\theta^2\wedge\theta^3$ and $\det\widehat C(a,b)=a^2b^2$. The original reference is $a=0,b=\chi$; $ab\ne0$ gives rank four. In an orthonormal coframe a nonzero null reference is $n(e^0+e^1)\wedge e^2$, $n\ne0$, with both invariants zero. These are algebraic carrier extensions with added amplitudes; Maxwell closure, field equations, smooth choices and global data retain their own hypotheses (EM4-01). The original image theorem imposes no staticity condition on $\Pi(x)$.''')
replace('hypercharge-owner',r'Hypercharge is therefore independent data, and $\tan\theta_W=g_1/g_2$ is not selected by the root; its value is \emph{measured input} (I5).',r'''The representations and gauging are I4; §4.2 derives the hypercharge ratio line from its stated Yukawa and anomaly conditions. The relative kinetic normalization remains independent, and $\tan\theta_W=g_1/g_2$ is \emph{measured input} (I5).''')
replace('color-generation-address',r'The five complementary color directions, the color connection and the matter representation enter as independent data.',r'''The complement has five real directions. With the root triple retained, one complementary seed suffices: $Z_5=2[Z_3,Z_4]$, $Z_7=2[Z_1,Z_4]$, $Z_6=2[Z_2,Z_4]$ and the displayed $[Z_4,Z_5]$ relation recovers $Z_8$. Thus $\operatorname{Lie}\langle Z_1,Z_2,Z_3,Z_4\rangle=\mathfrak{su}(3)$, the conditional generation already recorded in C.1, M-02. The seed choice, color connection and matter representation belong to COLOR-01.''')
replace('comparison-tensor-frame',r'\subsect{8.3 Carriers beyond the field action}',r'''\subsect{8.2.3 Comparison tensor and retained frame}

Write $D=\Omega G=2Q-I$ and use column vectorization of real $2\times2$ matrices. Then $\Xi\operatorname{vec}M=\operatorname{vec}(GMG^{\mathsf T}+DMD^{\mathsf T})$. The active plane is $W=\operatorname{vec}\operatorname{span}\{I,C_1\}$; the kernel is the traceless symmetric plane. On $W$, $\Xi\operatorname{vec}(uI+vC_1)=10\operatorname{vec}(uI-vC_1)$, so $\Xi/10$ is complex conjugation in that declared complex coordinate. For the eight minimizing roots use $D_A=2A-(\operatorname{tr}A)I=\Omega G_A$; all eight give the same $\Xi=G_A\otimes G_A+D_A\otimes D_A$.

The retained real embedding is
\[
E(x,y)=\operatorname{vec}\!\left(\frac{x+2y}{2\sqrt{10}}I-\frac{x}{2\sqrt2}C_1\right),\qquad E^{\mathsf T}\Xi E=G.
\]
It identifies the root metric with the restriction to its active comparison plane. Replacing $E$ by $EL$, $L^{\mathsf T}GL=G$, preserves that Gram read; the embedding retains a frame datum. The antipode obeys $E(-v)=-E(v)$. Its comparison-carrier action and the scalar spinor sign keep their separate vector projections (§9.3). A centered complex coordinate $\tau(s)=(\operatorname{Re}s-\tfrac12)I+\operatorname{Im}s\,C_1$ obeys $\tau(1-\bar s)=-(\Xi/10)\tau(s)$ under vectorization. This represents the reflection of §8.5; root-to-zeta zero data remain R-04.

\subsect{8.3 Carriers beyond the field action}''')
replace('metric-variation',"Its variation with respect to $g$ is Einstein's equation (I1).",r'''Its variation with respect to $g$ is Einstein's equation (I1).

The metric-sector coframe differential is $\delta g=\delta\Pi^{\mathsf T}\widehat\eta\Pi+\Pi^{\mathsf T}\widehat\eta\delta\Pi$. For every symmetric $h$, $\delta\Pi=\tfrac12\Pi g^{-1}h=\tfrac12\widehat\eta^{-1}\Pi^{-\mathsf T}h$ gives $\delta g=h$. Hence a metric variational tensor, under its boundary and matter-lift hypotheses, has the coframe equation $\widehat\eta\Pi\mathcal E=0$, equivalent to $\mathcal E=0$ by invertibility. This is the metric-sector chain rule; O-22 and O-25 retain their root-frame stress obligations. Constraining an independent Maxwell field to equal the coframe read during variation also varies $F$ and defines an additional constrained problem.''')
replace('stale-noether-witness',r'This closes the ordinary $g$-metric conservation interface. It does not close root-frame stress descent or a self-sourced solution (Appendix C.1).',r'''This closes the ordinary $g$-metric conservation interface. Root-frame stress descent retains O-22 and O-25; the coupled massless witness is §9.3.1, with the general source-update law retained in O-14 (Appendix C.1).''')
replace('stale-source-scope',r'Descent at a coframe other than the flat constant one is \emph{OPEN}, and the self-sourced Einstein–\allowbreak{}Maxwell–\allowbreak{}Dirac system is row O-14 (Appendix C.1).',r'''Descent at a coframe other than the flat constant one retains O-22. The self-sourced massless Einstein--Maxwell--Dirac witness is §9.3.1; its general record-to-source update remains O-14 (Appendix C.1).''')
replace('witness-component-basis',r'An explicit solution using the constructions of §3.6 and (7.1) is as follows.',r'''An explicit solution using the constructions of §3.6 and (7.1) is as follows. Its spinor components use the Dirac Hamiltonian basis $\beta=\operatorname{diag}(I_2,-I_2)$, $\alpha_i=\left(\begin{smallmatrix}0&\sigma_i\\\sigma_i&0\end{smallmatrix}\right)$, $\gamma^0=i\beta$, $\gamma^i=i\beta\alpha_i$ of §3.1. A change to the chiral display of §3.3 transports the spinor column jointly.''')
replace('pin-exit-object',r"\mk{PIN-THETA\allowbreak{}}: an adapter identifying the two $\mathbb Z_2$'s with its preservation law, without the position map.",r'''\mk{PIN-THETA\allowbreak{}}: a central-mark adapter with its preservation law, without the position map. Their vector projections differ (§9.3); identification over an unchanged Clifford/vector projection is obstructed.''')
replace('em4-remainder',r'\mk{EM4-01\allowbreak{}}: a rank-four carrier, action, Hodge read, duality convention and $F\wedge F$ receipt. §1.3 fixes the present rank-two simple-form boundary.',r'''\mk{EM4-01\allowbreak{}}: §1.3 supplies the two-amplitude rank-four reference, wedge square and invariant, plus a null reference. Its action, Hodge/duality convention, differential and global construction remain open; the original fixed-amplitude image theorem retains its boundary.''')
# Add a single provenance row, keeping every earlier E-address and C-address.
anchor='E29 & Fixed-block $L/R$ reader quotient:'
start=text.index(anchor);end=text.index('\n',start)
row=r'''E30 & Structural-seam readback: distinct Pin projections; wider electromagnetic reference; hypercharge ratio line; color seed generation; metric-sector variation and basis-explicit coupled witness & \mk{SEAM-01}: 61 exact symbolic checks and 6 rejected false closures; \mk{SEAM-LEAN01}: 7 additive Lean theorems, separate from the published 87. \\[0.15em]'''
text=text[:end+1]+row+'\n'+text[end+1:];edits.append('E30-index')
# These are working-source edits only: inherited display blocks remain in order.
import re
blocks=lambda t:re.findall(r'\\begin\{(?:equation\*?|align\*?)\}.*?\\end\{(?:equation\*?|align\*?)\}|(?<!\\)\\\[.*?(?<!\\)\\\]',t,re.S)
inherited=iter(blocks(text))
assert all(any(old==new for new in inherited) for old in blocks(original))
out=HERE/'Unified_Field_Theory_v5_1_R8_Seams_WORKING.tex';out.write_text(text)
patch=''.join(difflib.unified_diff(original.splitlines(True),text.splitlines(True),fromfile=source.name,tofile=out.name));(HERE/'R7_to_R8_SEAMS.patch').write_text(patch)
record={'source_sha256':base,'candidate_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'edits':edits,'inherited_display_blocks':len(blocks(original)),'inherited_display_blocks_unchanged':True,'added_display_blocks':len(blocks(text))-len(blocks(original)),'published_source_unchanged':hashlib.sha256(source.read_bytes()).hexdigest()==base,'compiled_pdf':False,'scope':'Working source; 113 inherited display blocks preserved and one comparison-embedding display added. No publication/deployment or closing of full EM4/physical-color/general-source obligations.'}
(HERE/'CANDIDATE_RECEIPT.json').write_text(json.dumps(record,indent=2)+'\n');print('PASS:',len(edits),'exact-anchor edits;',len(blocks(original)),'inherited display blocks unchanged')
