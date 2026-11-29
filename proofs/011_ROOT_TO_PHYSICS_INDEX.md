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
compiler manifest: it compiles the root certificates first, the existing
010a--010u transitive source chain second, and each available 011 composition
stage thereafter. It preserves original 010 source hashes; the new series only
adds named composition witnesses.

The corresponding [Lean 4.33 CI workflow](../.github/workflows/lean-root-to-physics-011.yml)
verifies archive integrity, elaborates that integrated sequence, and reports
the 011a axiom/provenance receipt on every matching repository change.

## Stages

| Stage | Closure record | Current source status |
|---|---|---|
| 011a / S-01 | Root field lift, finite root seed, coefficient provenance | [`RootFieldLift011a.lean`](./RootFieldLift011a.lean) source present |
| 011b / S-02 | Root-to-classical suture / Einstein–Maxwell composition | named next module |
| 011c / S-03 | Root selection of gauge and matter | named next module |
| 011d / S-04 | Root-to-quantum physical-state composition | named next module |
| 011e / S-05 | Root-to-observable prediction receipt | named next module |
| 011f / S-06 | Global/cosmological extension | named next module |
| 011g | Universal root-to-physics closure manifest | final composition target |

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

## Next composition

An instance of `WitnessedFieldLift` is the 011a / S-01 closure target.  It must
provide the field carrier, coframe, induced metric and flux, density,
covariance, and boundary-law states; S-02 then composes that instance with the
regular suture reduction and the separately witnessed smooth completion.
