# MoneyROOT v0.3 — Lean verification report

Verification date: 2026-12-10 (America/New_York)

## Source identity

The canonical source selected for verification is the v0.3 handoff archive tracked in `Coppalini-Architecture/coppalini-architecture`:

- Repository path: `downloads/moneyroot-v0.3-lean.zip`
- Repository commit used for the remote identity check: `4e5775bc9e3cc7f4eade494bdc48513af8b211fd`
- Git blob: `9b7290a865507950c0fd50e7f95785172774cd4f`
- Archive SHA-256: `b959ec1cf4f5aca4acb0623f4ee2b5175998ae01d1580c6d17e48b8a08a5b437`
- Canonical source inside the archive: `MoneyRoot_v0_3.lean`
- Source SHA-256: `4f2a8bf0d2754e9ceed87b339abbb678674355344cbc5200e28b91d9a0312c0c`

The same archive blob and SHA-256 were found in the clean linked Coppalini Architecture worktrees `checked-site`, `cd-site`, `cd-site-publish`, `uft4-site`, and `three-page-proof`, as well as in the preserved publication download copies. The older files `papers/theory-of-everything/{r27,earlier-formal-edition}/source/tools/MoneyRoot_Mirror_Algebra.lean` identify themselves as v0.1. They were not substituted for the v0.3 canonical handoff.

The archive's complete `HANDOFF_MANIFEST.sha256` passed before execution:

- `MoneyRoot_v0_3.lean`: OK
- `lean-toolchain`: OK
- `LEAN_RECEIPT_SUMMARY_v0_2.txt`: OK
- `CLAUDE_V0_3_HANDOFF.md`: OK

## Formal vocabulary

For arbitrary types and functions `R : X → C` and `D : X → A`:

- `EqKernel R x y := R x = R y`.
- `FiberRefines R D := ∀ {x y}, R x = R y → D x = D y`.
- `Collapses R := ∃ x y, R x = R y ∧ x ≠ y`.
- `DecisionCollision R D := ∃ x y, R x = R y ∧ D x ≠ D y`.
- `FactorsThroughRead R D := ∃ G : ReadQuot R → A, ∀ x, D x = G (qread R x)`.
- `SupplementSufficient R S D := FiberRefines (JointRead R S) D`.
- `ReadNoMoreInformative S T := ∀ {x y}, T x = T y → S x = S y`.

## Theorem statements and results

### T1 — read equality and injectivity

- `T1_injective_iff_read_equality_reflects_state`: `Function.Injective R ↔ (∀ {x y}, R x = R y → x = y)`.
- `T1_collision_refutes_injective`: `Collapses R → ¬ Function.Injective R`.

### T2 — sufficiency and quotient factorization

- `T2_factorization_iff_fiber_refinement`: `FactorsThroughRead R D ↔ FiberRefines R D`.
- `T2_eqkernel_inclusion_iff_fiber_refinement`: `(∀ {x y}, EqKernel R x y → EqKernel D x y) ↔ FiberRefines R D`.

### T3 — finite obstruction

- `T3_collision_refutes_factorization`: `DecisionCollision R D → ¬ FactorsThroughRead R D`.
- `T3_collision_refutes_coordinate_only_rule`: `DecisionCollision R D → ¬ (∃ g : C → A, ∀ x, D x = g (R x))`.

Thus one pair with the same read and different required decisions refutes every downstream rule using only that read.

### T4 — exact recovery

- `T4_left_inverse_implies_injective`: a left inverse `decode` of `R` implies `Function.Injective R`.
- `T4_collision_refutes_exact_decoder`: `Collapses R → ¬ (∃ decode, Function.LeftInverse decode R)`.

### T5 — reader/policy/controller path

- `T5_same_read_same_induced_action`: `R x = R y → InducedAction R κ x = InducedAction R κ y`.
- `T5_induced_action_fiber_refines`: every reader-only induced action is constant on `R`-fibers.
- `T5_closed_loop_unfold`: `ClosedLoop T R κ x = T x (κ (R x))`.

### Four finite schema witnesses

- `PriceSchema`: two cases both read as price `100` but require access decisions `true` and `false`; therefore no price-only access rule exists.
- `AbundanceSchema`: two cases both read as price `0` but have use reads `1` and `9`; therefore price does not determine the use read.
- `LivingSchema`: two cases both have `moneyRead = 0` but have continuation values `true` and `false`; therefore this `moneyRead` does not factor to `continuation`.
- `SettlementSchema`: states `(1,1)` and `(2,2)` both have net `0`, but gross totals `2` and `4`; therefore net does not determine gross exposure.

These are explicitly schema witnesses, not empirical economic or legal claims.

### T6 — supplemental reads

- `T6_supplement_sufficient_iff_joint_equalities`: `SupplementSufficient R S D` iff `R x = R y` and `S x = S y` together imply `D x = D y`.
- `T6_sufficient_supplement_separates_residual_pair`: if `R x = R y` but `D x ≠ D y`, every sufficient supplement has `S x ≠ S y`.
- `T6_decision_collision_forces_supplement_distinction`: a decision collision forces every sufficient supplement to preserve a nontrivial distinction inside the collided `R`-fiber.
- `T6_decision_read_is_sufficient_supplement`: `D` itself is always a sufficient, generally non-minimal supplement.
- `T6_trivial_supplement_iff_base_sufficient`: a constant `PUnit` supplement is sufficient iff the base read already fiber-refines `D`.
- `T6_info_refl` and `T6_info_trans`: `ReadNoMoreInformative` is reflexive and transitive.

### T7 — no least unrestricted Bool-valued supplement

On the three-state carrier `{a,b,c}`:

- the base read identifies `a` with `b` and separates `c`;
- the decision separates `a` from `b`;
- `leftSupp` identifies `a` with `c` and separates `b`;
- `rightSupp` identifies `b` with `c` and separates `a`.

The source proves:

- `left_sufficient` and `right_sufficient`;
- neither supplement is no-more-informative than the other;
- `no_common_sufficient_lower_bound`: no sufficient Bool-valued read lies below both in the information preorder;
- `T7_no_least_bool_sufficient_supplement`: no least Bool-valued sufficient supplement exists when every Bool-valued read is admitted.

The T7 jurisdiction is exact: it refutes a canonical least supplement in this unrestricted Bool-valued candidate class. It does not prove that every separately constrained, economically meaningful candidate class lacks a least element.

## Assumptions and dependency audit

- `set_option autoImplicit false`; no imports appear in the source.
- T1–T6 are generic statements about arbitrary types and functions. No economic, legal, or empirical premise is present.
- Applying T3 to an actual monetary system requires a separately established `DecisionCollision` witness: two actual states with the same monetary read and different continuation-relevant decisions.
- The concrete schema witnesses use finite inductive types, `Bool`/`Nat`/`Int`, `DecidableEq`, and `decide` only inside those examples.
- There are no `sorry` terms, proof `admit` terms, or user-written `axiom` declarations. The sole literal `admit` match is ordinary English in a comment at source line 445.
- Scratch-only `#print axioms` checks found no `Classical.choice` dependency and no excluded-middle dependency.
- The quotient factorization path (`T2_factorization_iff_fiber_refinement`, the factorization form of T3, and the Abundance/Living/Settlement factorization witnesses) reports the Lean core axiom `Quot.sound`.
- T7's finite proof chain reports the Lean core axiom `propext`. This is not a user-written axiom, but it is a real dependency and should remain visible in the receipt.
- All other audited headline theorems reported no axioms.

## Execution receipt

- Toolchain selector: `leanprover/lean4:v4.33.0`
- Lean executable: official Lean 4.33.0 Windows release
- Official toolchain archive SHA-256: `60d045a2ef45fca55a620b7d55be682e8439ec8d1fc9a8bcd2615da7dffba26a`
- Lean version: `Lean (version 4.33.0, x86_64-w64-windows-gnu, commit d8b18978322de05a8f3dba51ef03cf5461676c17, Release)`
- Command: `lean MoneyRoot_v0_3.lean`
- Started: `2026-12-10T00:54:39.7457610-05:00`
- Finished: `2026-12-10T00:55:21.5618818-05:00`
- Exit code: `0`
- Stdout: `0` bytes; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Stderr: `0` bytes; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Pre-run source SHA-256: `4f2a8bf0d2754e9ceed87b339abbb678674355344cbc5200e28b91d9a0312c0c`
- Post-run source SHA-256: `4f2a8bf0d2754e9ceed87b339abbb678674355344cbc5200e28b91d9a0312c0c`
- Repository worktree after verification: clean.

## Narrow certified result

`MoneyRoot v0.3 / T7 NO-LEAST-SUPPLEMENT COUNTEREXAMPLE = LEAN-ELABORATED (exit 0)`

The pure obstruction result is machine-verified under its pinned toolchain: if a read collapses states that a downstream continuation decision must distinguish, no rule depending only on that read can determine the decision, and any sufficient supplement must restore the residual distinction. The file also verifies that the unrestricted Bool-valued supplement class need not possess a least sufficient member.

This does not by itself prove the empirical premise that a real monetary system has the required continuation collision. The source deliberately leaves that application boundary to separately typed evidence.


