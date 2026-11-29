import Lake

open Lake DSL

/-!
Lean project boundary for the 011c smooth witness.

The established 010a--010u and 011a--011b sources remain Core-Lean modules.
Mathlib is introduced only for the standard real smooth-manifold carrier in
`proofs/SmoothSuture011c.lean`.
-/
package CoppaliniArchitecture where
  version := v!"0.1.0"

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "v4.33.0"

lean_lib CoppaliniProofs where
  roots := #[`proofs.SmoothSuture011c]
