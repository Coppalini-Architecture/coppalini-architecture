# 011 · Root-to-Physics Composition Continuation

## Scope

The 011 series continues the public 010a–010u source chain without revising
any of its pinned source files.  Its final target is one audited dependency
line

\[
\mathcal R\longrightarrow\mathcal F_{\mathcal R,J}
\longrightarrow\mathcal P\longrightarrow\mathcal O.
\]

[`compile_lean_011.py`](../scripts/compile_lean_011.py) is the integrated
compiler manifest: it elaborates the root/011 import closure and invokes the
existing 010a--010u transitive source compiler in the same receipt. It
preserves original 010 source hashes; the new series only adds named
composition witnesses.

The corresponding [Lean 4.33 CI workflow](../.github/workflows/lean-root-to-physics-011.yml)
verifies archive integrity, restores the pinned Mathlib smooth-manifold
dependency, elaborates that integrated sequence, audits the 011 import closure
and its axiom log, and reports the S-01a/S-01c provenance receipt on every
matching repository change.

## Stages

| Stage | Closure record | Current source status |
|---|---|---|
| 011a / S-01a | Root field lift, finite root seed, coefficient provenance | [`RootFieldLift011a.lean`](./RootFieldLift011a.lean) source present |
| 011b / S-01b | Root-to-Suture finite signature binding | [`SutureSignature011b.lean`](./SutureSignature011b.lean) source present |
| 011c.0 / S-01c | Euclidean local smooth Suture witness attachment | [`SmoothSuture011c.lean`](./SmoothSuture011c.lean) source present |
| 011c.1 / S-01c | Finite Fourier-generator and mirror covariance attachment | [`SutureCovariance011c.lean`](./SutureCovariance011c.lean) source present |
| 011c.2 / S-01c | SD.5 full-target regular-minor certificate | [`SutureRegular011c.lean`](./SutureRegular011c.lean) source present |
| 011c.3 / S-01c | Conditional smooth open-regular-branch composition | [`SutureOpenBranch011c.lean`](./SutureOpenBranch011c.lean) source present |
| 011c.4 / S-01c | Actual continuous real SD.4 selected minor | [`SutureActualMinor011c.lean`](./SutureActualMinor011c.lean) source present |
| 011c.5 / S-01c | Rational LDU determinant carrier | [`SutureLDU011c.lean`](./SutureLDU011c.lean) source present |
| 011c.6 / S-01c | Exact rational LU certificate of the selected SD.4 minor | [`SutureLDUCertificate011c.lean`](./SutureLDUCertificate011c.lean) core Lean source present |
| 011c.7 / S-01c | Certificate-to-`LDUWitness` transport; actual-minor value given entry identification | [`SutureLDUWitness011c.lean`](./SutureLDUWitness011c.lean) source present |
| 011c.8 / S-01c | Entrywise actual-minor identity at \(\Pi_\star\); SD.5 point-value premise discharged | [`SutureLDUEntries011c.lean`](./SutureLDUEntries011c.lean) source present |
| 011d / S-02 | Regular Suture to conditional classical six-bracket composition | [`SutureClassical011d.lean`](./SutureClassical011d.lean) source present |
| 011e / S-02 | S-02 input built from `SmoothCompletion` alone; SD.5 value supplied | [`SutureS02Unconditional011e.lean`](./SutureS02Unconditional011e.lean) source present |
| 011f / S-03 | Root-aware gauge/matter trunk, exact Higgs carrier, and parameter-selector boundary | [`GaugeMatterTrunk011f.lean`](./GaugeMatterTrunk011f.lean) source present |
| 011g / S-04 | Finite commutator and denominator-profile boundary, with its construction-obligation ledger | [`QuantumStateBoundary011g.lean`](./QuantumStateBoundary011g.lean) source present |
| 011h / S-05 | Observable exposure and frozen-declaration receipt contract | [`ObservableExposure011h.lean`](./ObservableExposure011h.lean) source present |
| 011i / S-06 | Global coverage-status ledger | [`GlobalCoverage011i.lean`](./GlobalCoverage011i.lean) source present |
| 011j | Root-to-physics composition manifest | [`RootToPhysicsManifest011j.lean`](./RootToPhysicsManifest011j.lean) source present |

## 011a scope

[`RootFieldLift011a.lean`](./RootFieldLift011a.lean) records an exact finite
root seed and a proof-carrying ownership kernel; it does not claim a smooth
spacetime field lift or a physical action derivation.

The finite certified seed is

\[
(\widehat\eta,\widehat C,\Pi_0)
=
(\texttt{RootCarrier.eta},\texttt{RootCarrier.Chat},\texttt{RootCarrier.Pi0}),
\]

with the existing scaled 16-coordinate regularity witness.  The module also
records source ownership for the field/action offices:

| Office | Present status |
|---|---|
| \(\widehat\eta,\widehat C\) finite seed | root-derived certificate |
| spacetime coframe and density | named S-01 obligation |
| Einstein--Hilbert and Maxwell densities | imported from the stated suture action |
| \(G_N,c,\mu_0,\Lambda\) | imported physical coefficients |
| \(\chi\) | empirically calibrated coefficient |

`Certified` concatenates source-origin tags under composition.  A
`rootDerived` certificate accepts only a `RootCertificate`, so a downstream
result cannot relabel an imported or calibrated premise as root-only.

Every later 011 theorem uses the same `ClosureRecord` interface: carrier,
premises, root inputs, imports, derived outputs, coverage, exclusions, and a
proof-carrying witness for every listed output.

## Compilation

The target is Lean 4.33.0.  The finite chain remains Core Lean; the 011c
Euclidean smooth witness and covariance extension use Mathlib `v4.33.0`, pinned by
[`lean-toolchain`](../lean-toolchain), [`lakefile.lean`](../lakefile.lean), and
[`lake-manifest.json`](../lake-manifest.json).  The command compiles the root
seed, the complete 010a--010u chain, then every available 011 composition
stage:

```bash
python3 scripts/compile_lean_011.py
```

The local compiler is a required external witness.  A source-only checkout
may run the structural import check instead:

```bash
python3 scripts/compile_lean_011.py --dry-run
```

## 011b scope

[`SutureSignature011b.lean`](./SutureSignature011b.lean) proves the exact
finite binding to the Suture signature in SF.0, SF.7, SF.15, SF.29 and the
finite Suture-map coordinate in SD.0, SD.3, SD.5:

\[
(\widehat\eta,\widehat C,\Pi_0)
\longmapsto
\bigl(\Pi_0^{\mathsf T}\widehat\eta\Pi_0,
      \Pi_0^{\mathsf T}\widehat C\Pi_0\bigr).
\]

It certifies the stated internal-form match, a split coframe witness, the
Lorentzian congruence witness, the exact alternating flux matrix, and the
scaled sixteen-coordinate derivative certificate at \(\Pi_0\).  That finite
certificate is distinct from SD.5's smooth regular branch; S-01c supplies the
bridge required to relate a real smooth construction to both.  The mapping to
the Suture source carries a consistency-fixed source coordinate in addition to
the root-derived finite seed.

## 011c.0 scope

[`SmoothSuture011c.lean`](./SmoothSuture011c.lean) supplies the concrete local
carrier

\[
M=\mathbb R^4,\qquad E=M\times\mathbb R^8,\qquad \Pi(x)=\Pi_0.
\]

It machine-checks the standard Euclidean smooth structure, smoothness of the
constant coframe coordinate field, and the pointwise split left inverse that
certifies its rank-four image.  It records the exact finite metric/flux,
Lorentz-congruence, and alternating-flux evidence from 011b beside the real
coordinate lift.  The carrier is deliberately distinct from SD.5's separate
regular-branch witness \(\Pi_\star\).

The base local witness leaves cyclic/mirror covariance for the adjacent 011c.1
module.  The SD.5 smooth regular-image theorem, field density, calibration
\(\chi\), and boundary completion remain OPEN. Their ownership is unchanged;
the Einstein--Hilbert/Maxwell action and physical constants remain imported or
calibrated exactly as in 011a--011b.

## 011c.1 scope

[`SutureCovariance011c.lean`](./SutureCovariance011c.lean) attaches the source
Fourier generator to that same eight-address internal carrier. It proves the
finite cyclic presentation

\[
\rho(\tau)^7=I,
\qquad
\rho(\tau)^{\mathsf T}\widehat\eta\rho(\tau)=\widehat\eta,
\qquad
\rho(\tau)^{\mathsf T}\widehat C\rho(\tau)=\widehat C,
\]

with Fourier weights \(0,1,2,3\), together with the exact mirror laws

\[
H^{\mathsf T}\widehat\eta H=\widehat\eta,
\qquad
H^{\mathsf T}\widehat C H=-\widehat C,
\qquad
H\rho(\tau)H=\rho(\tau)^{-1}.
\]

This is a generator-level finite covariance certificate, with the source
reference carried as a consistency-fixed premise. It supplies neither a global
bundle action nor SD.5's separate smooth regular-image theorem. The latter,
field density, calibration \(\chi\), and boundary completion retain their
existing open offices.

## 011c.2 scope

[`SutureRegular011c.lean`](./SutureRegular011c.lean) retains the source's
explicit SD.6 coframe \(\Pi_\star\), the selected rows and columns of its SD.4
pointwise differential, and a fraction-free exact-integer elimination trace.
The kernel checks

\[
\det D\mathscr S_{\Pi_\star}[I,J]=368640\ne0,
\]

for the stated sixteen rows \(I\) and columns \(J\). This is a full-target
minor certificate: it establishes the finite nondegeneracy datum used by the
source's rank-sixteen claim. Its ownership is consistency-fixed to *Suture
Field Dynamics* SD.4--SD.8; it is neither relabelled as a root-only result nor
silently identified with the smooth theorem.

The analytic point-value and open-branch transport are supplied below.
Field density, calibration \(\chi\), boundary completion, and global coverage
retain their separate open offices.

## 011c.3 scope

[`SutureOpenBranch011c.lean`](./SutureOpenBranch011c.lean) supplies the
mathematical open-branch theorem. Its explicit interface consumes exactly a
real selected-minor function, its continuity, and its agreement at
\(\Pi_\star\) with the preceding exact determinant certificate. From these
visible premises Lean proves

\[
\operatorname{IsOpen}\{\Pi\mid m(\Pi)\ne0\},
\qquad
\Pi_\star\in\{\Pi\mid m(\Pi)\ne0\}.
\]

The actual continuous polynomial minor is supplied in 011c.4, and its
point-value equality in 011c.8. No field density, calibration, action, or
global-coverage result enters this theorem.

## 011c.4 scope

[`SutureActualMinor011c.lean`](./SutureActualMinor011c.lean) removes the
abstract-function placeholder from 011c.3. It defines the selected SD.4
differential entries directly on

\[
\operatorname{Hom}(\mathbb R^4,\mathbb R^8)
\cong (\operatorname{Fin}8\to\operatorname{Fin}4\to\mathbb R),
\]

constructs the stated \(16\times16\) real minor, and proves its continuity
by finite sums, products, and the determinant expansion. Thus the continuity
premise of 011c.3 is discharged by Lean. The point-value attachment is

\[
m(\Pi_\star)=368640,
\]

linking the actual real determinant at the retained coframe to the
kernel-checked exact-integer certificate of 011c.2. It is a named point-value
calculation, not a physical or root-origin claim.

## 011c.5 scope

[`SutureLDU011c.lean`](./SutureLDU011c.lean) closes the rational pivot
arithmetic:

\[
8\cdot4\cdot4\cdot4\cdot\frac{75}{8}\cdots\left(-\frac{16}{33}\right)
=368640.
\]

It also proves the generic determinant conclusion for an explicit `LDUWitness`:
factorization together with the lower and upper determinant receipts yields
the stated determinant value. The concrete transport and entrywise
identification are supplied in 011c.7--011c.8.

## 011c.6--011c.8 scope

[`SutureLDUCertificate011c.lean`](./SutureLDUCertificate011c.lean)
kernel-checks the exact rational sparse LU certificate.
[`SutureLDUWitness011c.lean`](./SutureLDUWitness011c.lean) transports that
certificate to Mathlib matrices and supplies the determinant receipts.
[`SutureLDUEntries011c.lean`](./SutureLDUEntries011c.lean) proves the
256-entry equality

\[
\operatorname{actualMinorMatrix}(\Pi_\star)=\operatorname{selectedR}
\]

and therefore

\[
\operatorname{actualMinor}(\Pi_\star)=368640,
\]

with the open nonzero-minor branch at \(\Pi_\star\). This closes the SD.5
finite point-value transport in the declared real-coordinate carrier. It does
not introduce an action, density, calibration, boundary completion, global
coverage, or a root-origin claim.

## 011d / S-02 scope

[`SutureClassical011d.lean`](./SutureClassical011d.lean) packages the regular
branch and the existing conditional six-bracket theorem into one explicit
composition record. `SutureS02Unconditional011e.lean` supplies the SD.5
point-value field from the 011c.8 theorem, so the remaining input is
`FunctionalClosure010o.SmoothCompletion`, whose seven smooth functional
premises remain visible. Given that completion, Lean proves both the open
regular branch at \(\Pi_\star\) and all six stated secondary brackets. This
is a conditional composition theorem; it preserves the imported action and
smooth-completion offices exactly.

## 011f / S-03 scope

[`GaugeMatterTrunk011f.lean`](./GaugeMatterTrunk011f.lean) places the
available gauge/matter trunk beside the root certificate while preserving both
offices. It kernel-checks the finite ledger

\[
8+3+1=12,\qquad \binom{12}{2}=66,\qquad
66-11=55,\qquad \binom82=28,
\]

and imports the already exact polynomial Higgs mass carrier: its Gram form,
massless photon direction, massive neutral direction, and nonzero colour
minor. It also checks the \(3+2+9+4+1=19\) parameter ledger for the
massless-neutrino Standard Model scope; neutrino masses and mixing remain
outside this ledger.

The gauge representation package, bracket-image reading, hypercharge
normalization, and parameter conventions retain a consistency-fixed source
office. The root-and-trunk certificate therefore carries
\(\mathsf{consistencyFixed}\) together with \(\mathsf{rootDerived}\), rather
than relabelling the Standard-Model package as root-only. Each parameter
office carries a visible selector obligation: a future selector supplies a
scheme, scale, coordinate, derivation reference, and comparison reference.

## 011g / S-04 scope

[`QuantumStateBoundary011g.lean`](./QuantumStateBoundary011g.lean) is a finite
commutator and denominator-profile boundary. Its theorem content is the spin-1
\(3\times3\) non-abelian Gauss commutator identities of 010q and two
natural-number denominator profiles of 010r, one with a positive rational
lower bound and one without. It constructs no Hamiltonian, Hilbert space,
physical inner product, constraint quotient, evolution, or Yang–Mills spectral
theorem; the analytic realization in the 010r docstring is prose and is not
formalized.

The S-04 record enumerates seven construction offices as `S04Obligation`s:
state carrier, physical constraint, positive inner product, unitary evolution,
classical limit, ultraviolet completion, and finite helicity overlap. None is
discharged.

## 011h / S-05 scope

[`ObservableExposure011h.lean`](./ObservableExposure011h.lean) supplies
the formal contract for a root-to-record prediction. The prediction is computed
from a `ForwardBinding` (forward model, root state, parameter, parameter-origin
record), not supplied as a free number. A `Receipt` carries a
`DeclarationRecord` and a `freezeId`; it is bound only if the declaration names
the binding's model and parameter record and `freezeId` equals the digest of
the declaration.

PASS means receipt-complete and within the declared tolerance:
bound, apparatus, calibration and held-out records present, parameter origins
present, and the computed prediction within the tolerance frozen in the
declaration. PASS does not assert that the underlying physics is correct.
FAIL and VOID remain distinct verdicts; VOID marks an unbound or incomplete
record. Under an injective digest (an explicit hypothesis), bound receipts with
equal freeze identities have equal declarations, and editing a frozen
declaration voids the receipt.

The record keeps seven offices visible as `S05Obligation`s: forward model,
parameter origins, uncertainty propagation, apparatus, calibration, held-out
measurement, and the frozen decision. A physical prediction fills this contract
with its units, model, uncertainty calculation, and independently retained
experimental receipt.

## 011i / S-06 scope

[`GlobalCoverage011i.lean`](./GlobalCoverage011i.lean) is a coverage-status
ledger, not a global theorem. It lists each of eight sectors exactly once. Only
the local real-coordinate regular branch is `coveredAtCarrier`, at its declared
carrier. Global coframe gluing, nontrivial \(U(1)\) sectors, internal
\(\mathbb Z_7\) sectors, mirror-twisted sectors, regular-branch boundaries,
degenerate/singular strata, and cosmological carriers are `open`; each open
sector is an `S06Obligation`.

## 011j manifest

[`RootToPhysicsManifest011j.lean`](./RootToPhysicsManifest011j.lean)
is one theorem-bearing conjunction over the stages: the SD.5 value and open
branch, the conditional S-02 composition (for every `SmoothCompletion`, the open
branch and the six brackets; no completion is asserted to exist), the S-03
trunk, the S-04 finite commutator/profile statement, the S-05 receipt contract,
and the S-06 coverage-status ledger.

The remaining-office ledger is defined as the concatenation of the stages' own
obligation lists (`S02Obligation`, `S03Obligation`, `S04Obligation`,
`S05Obligation`, `S06Obligation`), and `remaining_offices_exact_composition`
recovers each list by projection. `reported_offices_exact` maps the ledger onto
the six reporting names: smooth completion, action density and coefficients,
matter selector, physical-state construction, empirical instantiation, and
global extension.

## Receipt authority

A local replay is a reproduction, not the receipt. The authoritative compiler
receipt is a clean CI replay of `.github/workflows/lean-root-to-physics-011.yml`
on the committed tree; `build/011-lean.log` is evidence only for the tree and
toolchain that produced it, and it carries no claim about an unstaged or
dirty worktree.

## Next composition

S-01 now carries the finite root/signature bindings, local smooth witness,
covariance witness, actual continuous SD.4 minor, exact LU transport, and its
open regular branch. S-02 carries that branch into the existing classical
six-bracket composition under the seven visible `SmoothCompletion` premises.
The S-01 through S-06 interfaces are now composed in 011j. The next work is
to replace named offices with their specific witnesses: first a concrete
SmoothCompletion, then a matter selector, physical-state construction,
root-derived prediction, and global/cosmological extension.
