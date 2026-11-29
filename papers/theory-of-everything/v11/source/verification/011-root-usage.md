# 011 root-usage report

Checker source: `7737212b27eb4d1d36d2bd6644a7541a3ebe0883`. Report checkout: `1967ba1d71e05eaedf7fd88a0dbe689746fbc1cd`.

Coverage: **20 headline claims; 68 distinct theorems; 99 named inventory definitions**.

## Reading the report

Statement and proof columns start from the compiled theorem's type and proof value respectively. They traverse the actual constant names in each referenced declaration's type and value, including opaque proof values. A proof term includes type annotations, so a proof-column reference alone does not establish indispensable use of a root value.

Inductive-family expansion is reported separately: it also visits constructors and recursor families, following Lean 4.33.0's `ConstantInfo.getUsedConstantsAsSet`. It can reach a root certificate through a type's available constructors even when the particular theorem has no such expression reference. The JSON retains a shortest reference path to each reported inventory definition, and the complete inspected dependency graph is retained as `011-root-usage-graph.json`.

These are unnormalised syntactic dependencies. They do not establish minimal hypotheses, root necessity under substitution, an empirical derivation, or dependence on an undeclared Q/Omega generator. Equal literal matrices in different modules remain separately named encodings. Provenance tags remain in their own column.

The receipt pins source and compiled-object hashes before inspection and checks that both remain stable afterward. Their build correspondence comes from the preceding clean compilation step.

## Matrix and signature references by claim

This summary shows root matrix values and separately encoded signatures. The per-theorem section and JSON include finite/smooth lifts and arithmetic support.

| Claim | Declared provenance | Statement matrix/signature references | Proof matrix/signature references |
|---|---|---|---|
| `s01-root-finite-seed` | `rootDerived` | `RootCarrier.C2`, `RootCarrier.G2` | `RootCarrier.C2`, `RootCarrier.G2` |
| `s01-provenance-kernel` | no Certified tag list | none in this inventory | none in this inventory |
| `s01-signature-binding` | `consistencyFixed`, `rootDerived` | `RootCarrier.C2`, `RootCarrier.G2`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta` | `RootCarrier.C2`, `RootCarrier.G2`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta` |
| `s01-smooth-local-witness` | no Certified tag list | `RootCarrier.C2`, `RootCarrier.G2`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta` | `RootCarrier.C2`, `RootCarrier.G2`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta` |
| `s01-finite-covariance` | no Certified tag list | `SutureCovariance011c.cHat`, `SutureCovariance011c.etaHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mG`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror` | `SutureCovariance011c.cHat`, `SutureCovariance011c.etaHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mG`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror` |
| `s01-sd5-minor-certificate` | `consistencyFixed` | none in this inventory | none in this inventory |
| `s01-open-branch-composition` | no Certified tag list | none in this inventory | none in this inventory |
| `s01-sd4-actual-minor-continuity` | no Certified tag list | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` |
| `s01-ldu-rational-factorization` | no Certified tag list | none in this inventory | none in this inventory |
| `s01-sd4-actual-minor-value` | no Certified tag list | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` |
| `s01-sd5-open-regular-branch` | no Certified tag list | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` |
| `s02-conditional-six-brackets` | no Certified tag list | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` | `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` |
| `s02-obligation-type` | no Certified tag list | none in this inventory | none in this inventory |
| `s03-standard-model-trunk` | `consistencyFixed`, `rootDerived` | `RootCarrier.C2`, `RootCarrier.G2` | `RootCarrier.C2`, `RootCarrier.G2` |
| `s03-selector-completeness` | no Certified tag list | none in this inventory | none in this inventory |
| `s04-commutator-profile` | no Certified tag list | none in this inventory | none in this inventory |
| `s04-boundary-with-trunk` | `consistencyFixed`, `rootDerived` | `RootCarrier.C2`, `RootCarrier.G2` | `RootCarrier.C2`, `RootCarrier.G2` |
| `s05-receipt-contract` | no Certified tag list | `RootCarrier.C2`, `RootCarrier.G2` | `RootCarrier.C2`, `RootCarrier.G2` |
| `s06-coverage-status-ledger` | no Certified tag list | `RootCarrier.C2`, `RootCarrier.G2` | `RootCarrier.C2`, `RootCarrier.G2` |
| `s07-manifest-composition` | no Certified tag list | `RootCarrier.C2`, `RootCarrier.G2`, `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` | `RootCarrier.C2`, `RootCarrier.G2`, `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta` |

## Per-theorem inventory references

### `GaugeMatterTrunk011f.parameter_register_scope_exact`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GaugeMatterTrunk011f.repeated_selector_never_complete`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GaugeMatterTrunk011f.root_and_trunk_provenance`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Additional inductive-family references (statement / proof):** `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.RegularAt`, `RootProjectiveAdapters.C` / `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.RegularAt`, `RootProjectiveAdapters.C`.

### `GaugeMatterTrunk011f.s03_obligations_complete`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GaugeMatterTrunk011f.selector_complete_length`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GaugeMatterTrunk011f.selector_complete_selects_every_coordinate`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GaugeMatterTrunk011f.standard_model_trunk_exact`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GaugeMatterTrunk011f.trunk_is_not_root_only`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Additional inductive-family references (statement / proof):** `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.RegularAt`, `RootProjectiveAdapters.C` / `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.RegularAt`, `RootProjectiveAdapters.C`.

### `GlobalCoverage011i.coverage_ledger_lists_each_sector_once`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GlobalCoverage011i.global_coverage_ledger_exact`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `GlobalCoverage011i.s06_obligations_exact`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `ObservableExposure011h.edited_declaration_voids_receipt`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `ObservableExposure011h.freeze_identity_determines_declaration`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `ObservableExposure011h.observable_exposure_exact`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `ObservableExposure011h.pass_means_bound_complete_within_tolerance`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `ObservableExposure011h.s05_obligations_complete`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `ObservableExposure011h.void_marks_unbound_or_incomplete`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `QuantumStateBoundary011g.commutator_profile_boundary_exact`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `QuantumStateBoundary011g.commutator_profile_exact`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `QuantumStateBoundary011g.s04_obligations_complete`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `RootFieldLift011a.compose_preserves_origins`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `RootProjectiveAdapters.C` / `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `RootProjectiveAdapters.C`.

### `RootFieldLift011a.finiteSeed_carries_root`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.finiteSeed`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `RootFieldLift011a.finiteSeed_regular`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `RootFieldLift011a.imported_is_not_root_only`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `RootProjectiveAdapters.C` / `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `RootProjectiveAdapters.C`.

### `RootToPhysicsManifest011j.manifest_retains_remaining_offices`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`, `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`, `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `RootToPhysicsManifest011j.remaining_offices_exact_composition`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `RootToPhysicsManifest011j.reported_offices_exact`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `RootToPhysicsManifest011j.root_to_physics_statement_exact`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`, `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.finiteSeed`, `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SmoothSuture011c.euclideanManifold_witness`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SmoothSuture011c.localFluxAttachment_witness`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SmoothSuture011c.localFlux`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SmoothSuture011c.localFlux`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SmoothSuture011c.localMetricAttachment_witness`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SmoothSuture011c.localMetric`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SmoothSuture011c.localMetric`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SmoothSuture011c.rootCoframe_has_left_inverse`

**Statement:** `SmoothSuture011c.rootCoframe`, `SmoothSuture011c.rootRetract`.

**Proof:** `SmoothSuture011c.rootCoframe`, `SmoothSuture011c.rootRetract`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SmoothSuture011c.smoothSplitCoframe_witness`

**Statement:** `SmoothSuture011c.rootCoframe`, `SmoothSuture011c.rootCoframeCoordinates`, `SmoothSuture011c.rootCoframeField`, `SmoothSuture011c.rootRetract`.

**Proof:** `SmoothSuture011c.rootCoframe`, `SmoothSuture011c.rootCoframeCoordinates`, `SmoothSuture011c.rootCoframeField`, `SmoothSuture011c.rootRetract`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureActualMinor011c.actualMinor_continuous`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureActualMinor011c.actualMinor_open_regular_branch`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureActualMinor011c.entry_continuous`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.cyclicFourierCovariance_witness`

**Statement:** `SutureCovariance011c.cHat`, `SutureCovariance011c.etaHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mG`.

**Proof:** `SutureCovariance011c.cHat`, `SutureCovariance011c.etaHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mG`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.mirrorFourierCovariance_witness`

**Statement:** `SutureCovariance011c.cHat`, `SutureCovariance011c.etaHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mG`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Proof:** `SutureCovariance011c.cHat`, `SutureCovariance011c.etaHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mG`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.mirror_conjugates_rho_tau`

**Statement:** `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Proof:** `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.mirror_preserves_eta`

**Statement:** `SutureCovariance011c.etaHat`, `SutureCovariance011c.mG`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Proof:** `SutureCovariance011c.etaHat`, `SutureCovariance011c.mG`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.mirror_reverses_chat`

**Statement:** `SutureCovariance011c.cHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Proof:** `SutureCovariance011c.cHat`, `SutureCovariance011c.mC`, `SutureCovariance011c.mH`, `SutureCovariance011c.mirror`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.rho_tau_pow_seven`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.rho_tau_preserves_chat`

**Statement:** `SutureCovariance011c.cHat`, `SutureCovariance011c.mC`.

**Proof:** `SutureCovariance011c.cHat`, `SutureCovariance011c.mC`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureCovariance011c.rho_tau_preserves_eta`

**Statement:** `SutureCovariance011c.etaHat`, `SutureCovariance011c.mG`.

**Proof:** `SutureCovariance011c.etaHat`, `SutureCovariance011c.mG`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUEntries011c.actualMinor_open_regular_branch_unconditional`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUEntries011c.actualMinor_piStar_eq_368640`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUEntries011c.entries_identified`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUWitness011c.actualMinor_piStar_value`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUWitness011c.lowerQ_mul_upperQ`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUWitness011c.lowerR_det`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUWitness011c.lowerR_mul_upperR`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureLDUWitness011c.upperR_det`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureOpenBranch011c.certifiedMinor_real`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureOpenBranch011c.piStar_regular`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureOpenBranch011c.regularBranch_isOpen`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureOpenBranch011c.smooth_regular_branch`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureRegular011c.regularMinor_determinant`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureRegular011c.regularMinor_nonzero`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureS02Unconditional011e.s02_conditional_exact`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureS02Unconditional011e.s02_obligations_complete`

**Statement:** none in this inventory.

**Proof:** none in this inventory.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureS02Unconditional011e.s02_regular_branch_open_of_completion`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureS02Unconditional011e.sd5_regular_branch_unconditional`

**Statement:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureS02Unconditional011e.six_brackets_of_completion`

**Statement:** none in this inventory.

**Proof:** `SutureActualMinor011c.chat`, `SutureActualMinor011c.eta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureSignature011b.finiteSignatureBinding_is_not_root_only`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.CarriesRoot`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Additional inductive-family references (statement / proof):** `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootProjectiveAdapters.C` / `ProjectiveReturn.I`, `ProjectiveReturn.matNeg`, `ProjectiveReturn.mul`, `RootProjectiveAdapters.C`.

### `SutureSignature011b.finite_flux_alternating`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dot`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.tr`, `RootCarrier.zerosMat`, `RootFieldLift011a.finiteSeed`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dot`, `RootCarrier.eta`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.tr`, `RootCarrier.zerosMat`, `RootFieldLift011a.finiteSeed`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureSignature011b.finite_scaled_derivative_certificate`

**Statement:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Proof:** `RootCarrier.C2`, `RootCarrier.Chat`, `RootCarrier.G2`, `RootCarrier.Pi0`, `RootCarrier.T`, `RootCarrier.Tadj`, `RootCarrier.blk`, `RootCarrier.col`, `RootCarrier.dS`, `RootCarrier.dot`, `RootCarrier.entriesStrict`, `RootCarrier.entriesUpper`, `RootCarrier.eta`, `RootCarrier.h`, `RootCarrier.idMat`, `RootCarrier.madd`, `RootCarrier.mmul`, `RootCarrier.mscale`, `RootCarrier.preimages`, `RootCarrier.tr`, `RootCarrier.unitScaled`, `RootCarrier.zerosMat`, `RootFieldLift011a.RegularAt`, `RootFieldLift011a.finiteSeed`, `SutureSignature011b.finiteRootSutureSignature`, `SutureSignature011b.sutureChat`, `SutureSignature011b.sutureEta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureSignature011b.pi0_has_left_inverse`

**Statement:** `RootCarrier.Pi0`, `RootCarrier.col`, `RootCarrier.dot`, `RootCarrier.idMat`, `RootCarrier.mmul`.

**Proof:** `RootCarrier.Pi0`, `RootCarrier.col`, `RootCarrier.dot`, `RootCarrier.idMat`, `RootCarrier.mmul`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

### `SutureSignature011b.root_eta_matches_SF7`

**Statement:** `RootCarrier.G2`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `SutureSignature011b.sutureEta`.

**Proof:** `RootCarrier.G2`, `RootCarrier.blk`, `RootCarrier.eta`, `RootCarrier.idMat`, `SutureSignature011b.sutureEta`.

**Additional inductive-family references (statement / proof):** none in this inventory / none in this inventory.

## Inventory

All top-level def declarations in RootCarrier, RootProjectiveAdapters and ProjectiveReturn, plus listed finite/smooth lifts and separately encoded matrices in 011b/011c. The categories preserve the difference between root matrix values, lifts, and generic support operations. Q and Omega are not declared root generators in this checked source inventory; no syntactic dependence on them is inferred from equal numerical values.

| Definition | Category | Source |
|---|---|---|
| `RootCarrier.col` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.dot` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.tr` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.mmul` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.madd` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.mscale` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.idMat` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.zerosMat` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.blk` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.G2` | root_matrix | `proofs/RootCarrier.lean` |
| `RootCarrier.C2` | root_matrix | `proofs/RootCarrier.lean` |
| `RootCarrier.eta` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.Chat` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.Pi0` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.h` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.det2` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.T` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.Tadj` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.entriesUpper` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.entriesStrict` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.dS` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.unitScaled` | arithmetic_or_adapter_support | `proofs/RootCarrier.lean` |
| `RootCarrier.preimages` | finite_lift | `proofs/RootCarrier.lean` |
| `RootCarrier.Xw` | finite_lift | `proofs/RootCarrier.lean` |
| `RootProjectiveAdapters.z5OfInt` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.z5Add` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.z5Mul` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.z5MatMul` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.z5MatScale` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.z5Lift` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.zI` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.zM` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.zG` | root_matrix | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.zSqrt5` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.zP` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qZero` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qOne` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qSqrt5` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qInvSqrt5` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qOfInt` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qAdd` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qNeg` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qSub` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qMul` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qMatMul` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qMatScale` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qDeterminant` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qLiftIntMat` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qI` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qM` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.GInt` | root_matrix | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qG` | root_matrix | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.qH` | root_matrix | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.P` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.PInv` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.C` | root_matrix | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.gC` | root_matrix | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.Z` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `RootProjectiveAdapters.ZInv` | arithmetic_or_adapter_support | `proofs/RootProjectiveAdapters.lean` |
| `ProjectiveReturn.mul` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.act` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.scale` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.infinity` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.zero` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.one` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.two` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.M` | root_matrix | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.I` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.SameProjective` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.ProjectiveTriple` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.determinant` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.zeroMatrix` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.matAdd` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.matNeg` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.gMul` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.gI` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.gNegI` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.iM` | root_matrix | `proofs/ProjectiveReturn.lean` |
| `ProjectiveReturn.occurrenceStep` | arithmetic_or_adapter_support | `proofs/ProjectiveReturn.lean` |
| `RootFieldLift011a.finiteSeed` | finite_lift | `proofs/RootFieldLift011a.lean` |
| `RootFieldLift011a.CarriesRoot` | finite_lift | `proofs/RootFieldLift011a.lean` |
| `RootFieldLift011a.RegularAt` | finite_lift | `proofs/RootFieldLift011a.lean` |
| `SutureSignature011b.sutureEta` | separate_signature_encoding | `proofs/SutureSignature011b.lean` |
| `SutureSignature011b.sutureChat` | separate_signature_encoding | `proofs/SutureSignature011b.lean` |
| `SutureSignature011b.finiteRootSutureSignature` | finite_lift | `proofs/SutureSignature011b.lean` |
| `SmoothSuture011c.rootCoframe` | smooth_lift | `proofs/SmoothSuture011c.lean` |
| `SmoothSuture011c.rootRetract` | smooth_lift | `proofs/SmoothSuture011c.lean` |
| `SmoothSuture011c.rootCoframeCoordinates` | smooth_lift | `proofs/SmoothSuture011c.lean` |
| `SmoothSuture011c.rootCoframeField` | smooth_lift | `proofs/SmoothSuture011c.lean` |
| `SmoothSuture011c.localMetric` | smooth_lift | `proofs/SmoothSuture011c.lean` |
| `SmoothSuture011c.localFlux` | smooth_lift | `proofs/SmoothSuture011c.lean` |
| `SutureCovariance011c.mC` | separate_root_matrix_encoding | `proofs/SutureCovariance011c.lean` |
| `SutureCovariance011c.mG` | separate_root_matrix_encoding | `proofs/SutureCovariance011c.lean` |
| `SutureCovariance011c.mH` | separate_root_matrix_encoding | `proofs/SutureCovariance011c.lean` |
| `SutureCovariance011c.etaHat` | separate_signature_encoding | `proofs/SutureCovariance011c.lean` |
| `SutureCovariance011c.cHat` | separate_signature_encoding | `proofs/SutureCovariance011c.lean` |
| `SutureCovariance011c.mirror` | separate_signature_encoding | `proofs/SutureCovariance011c.lean` |
| `SutureActualMinor011c.eta` | separate_signature_encoding | `proofs/SutureActualMinor011c.lean` |
| `SutureActualMinor011c.chat` | separate_signature_encoding | `proofs/SutureActualMinor011c.lean` |
