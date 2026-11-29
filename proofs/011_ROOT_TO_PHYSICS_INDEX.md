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
verifies archive integrity, elaborates that integrated sequence, audits the
011 import closure and its axiom log, and reports the S-01a/S-01b provenance
receipt on every matching repository change.

## Stages

| Stage | Closure record | Current source status |
|---|---|---|
| 011a / S-01a | Root field lift, finite root seed, coefficient provenance | [`RootFieldLift011a.lean`](./RootFieldLift011a.lean) source present |
| 011b / S-01b | Root-to-Suture finite signature binding | [`SutureSignature011b.lean`](./SutureSignature011b.lean) source present |
| 011c / S-01c | Smooth Suture witness attachment | named next module |
| 011d / S-02 | Root-to-classical Suture / Einstein–Maxwell composition | named next module |
| 011e / S-03 | Root selection of gauge and matter | named next module |
| 011f / S-04 | Root-to-quantum physical-state composition | named next module |
| 011g / S-05 | Root-to-observable prediction receipt | named next module |
| 011h / S-06 | Global/cosmological extension | named next module |
| 011i | Universal root-to-physics closure manifest | final composition target |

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

The target is Lean 4.33.0, Core Lean only. The command compiles the root seed,
the complete 010a--010u chain, then the available 011 composition stage:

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

## Next composition

S-01c supplies an instance of the smooth Suture witness: a smooth
four-manifold, rank-eight internal bundle, constant-rank-four coframe,
cyclic/mirror covariance, the smooth regular-branch relation, field density,
and boundary completion.  The action terms and physical constants retain their
imported or calibrated offices.
S-02 then composes that witness with the regular Suture reduction and the
separately witnessed `SmoothCompletion` interface.
