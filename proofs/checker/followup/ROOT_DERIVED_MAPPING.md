# Audit A2: `rootDerived` mapping

Date: 2026-11-29. Source reviewed:
`7737212b27eb4d1d36d2bd6644a7541a3ebe0883`.

**Disposition: MAPPED. The existing Lean constructor names are retained.**
The display meaning is **root-certificate provenance**. Term-level root usage
is recorded separately by `scripts/report_root_usage_011.py`.

## The witnessed audit point

The retained outside audit says:

> I returned five corrections plus a naming fix (S-02, S-03, S-04, "rootDerived", receipt).

Source: `EXTERNAL_AUDIT_2026-11-29.md`, SHA-256
`8d67951e74176422fe23071dce4a9b14943f911e583a7da28e2c64a18ed8f0c7`.

That retained text names the item and supplies no replacement identifier or
more specific requested wording. The mapping below records the current
meaning and the reason the operative namespace is preserved. It does not
record acceptance by the outside reader.

## Exact referents

| Referent | Source | Meaning and enforcement |
|---|---|---|
| `RootFieldLift011a.OriginTag.rootDerived` | `proofs/RootFieldLift011a.lean` | A member of the certificate's provenance list. |
| `RootFieldLift011a.RootCertificate P` | same | A closed, proof-carrying family for four displayed finite propositions. |
| `RootFieldLift011a.Certified.root` | same | Introduces `Certified [.rootDerived] P` from a `RootCertificate P`. |
| `RootFieldLift011a.RootCertificate.proof` | same | Returns the established theorem corresponding to the supplied constructor. |
| `RootFieldLift011a.Certified.compose` | same | Concatenates the two origin lists while composing certified implication and premise. |
| `RootFieldLift011a.CoefficientOrigin.rootDerived` and `CoefficientSupport.rootDerived` | same | Coefficient provenance and its proof-bearing support constructor; the support also requires `RootCertificate P`. |
| `RootFieldLift011a.RootOnly` | same | The exact list test `xs = [.rootDerived]`. |

The four `RootCertificate` constructors and their proof eliminations are:

| Constructor | Proposition carried | Proof returned |
|---|---|---|
| `finiteCarrier` | `CarriesRoot finiteSeed` | `finiteSeed_carries_root` |
| `finiteRegular` | `RegularAt finiteSeed` | `finiteSeed_regular` |
| `metricSquare` | `RootCarrier.mmul RootCarrier.G2 RootCarrier.G2 2 = RootCarrier.mscale 5 (RootCarrier.idMat 2)` | `root_metric_square` |
| `quarterTurnSquare` | `ProjectiveReturn.mul RootProjectiveAdapters.C RootProjectiveAdapters.C = ProjectiveReturn.matNeg ProjectiveReturn.I` | `root_quarter_turn_square` |

`RootCertificate` fixes the available introductions. A new proposition requires
an explicit constructor and theorem in that family. The tag alone supplies no
constructor for an arbitrary proposition.

## Composite certificates keep their full origin lists

`SutureSignature011b.finiteSignatureBinding` has the exact type

```lean
Certified [.consistencyFixed, .rootDerived]
  (finiteRootSutureSignature.etaHat = sutureEta ∧
   finiteRootSutureSignature.cHat = sutureChat)
```

It composes the declared Suture coordinate relation with the finite carrier
certificate. The additional source office stays visible in the list.

`GaugeMatterTrunk011f.rootAndTrunkCertificate` has the exact type

```lean
Certified [.consistencyFixed, .rootDerived] RootAndStandardModelTrunk
```

Here `RootAndStandardModelTrunk` is the conjunction
`CarriesRoot finiteSeed ∧ StandardModelTrunkStatement`. The construction pairs
the root certificate with `standard_model_trunk_exact` under
`standardModelGaugeSource`. Its origin list records this composition; it does
not establish that the Standard Model trunk theorem requires the root matrix.
The individual theorem receives its own dependency row in the root-usage
report.

The source already exposes
`finiteSignatureBinding_is_not_root_only`, `trunk_is_not_root_only`, and
`imported_is_not_root_only`. These are exact statements about origin lists.
Their types do not substitute for a term-dependency calculation.

## Reason for retaining the constructor name

The existing type enforces a bounded provenance meaning, and downstream
certificates, claim records, and proofs use that established namespace. No
replacement name is supplied by the retained audit text. This update therefore
makes the display meaning explicit while preserving the operative definitions:

- **`rootDerived`: root-certificate provenance**, owned by the closed
  `RootCertificate` family.
- **Root usage:** named definitions reachable from each compiled headline
  theorem's statement and proof, reported by the separate inspection tool.
- **Root necessity:** a stronger counterfactual claim about replacement
  carriers. The dependency report does not supply that result.
- **Paper `Derived`:** the paper's own register predicate; this Lean
  constructor is not a verdict for that predicate.

The root-usage report includes an explicit inventory. It distinguishes root
matrix values, finite/smooth lifts, separately encoded matrices, and arithmetic
support. Statement and proof references, shortest dependency paths, and extra
inductive-family references are retained separately. Provenance lists are
copied from the pinned public 20-claim ledger and keep their declared status.

This resolves the missing mapping in HANDLE A2/O2. A more specific naming
request from the outside reader can be attached as a new receipt when its
wording is available.
