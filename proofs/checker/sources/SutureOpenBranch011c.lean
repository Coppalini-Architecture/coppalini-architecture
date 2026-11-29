import proofs.SutureRegular011c

/-!
# 011c / S-01c.3 — smooth open-regular-branch composition

The finite SD.5 minor certificate is carried into a smooth coframe-coordinate
statement without relabelling the source bridge as root-derived.  The theorem
below is mathematical: a continuous real minor that agrees with the certified
nonzero value at `Pi_star` has an open nonzero-minor branch containing
`Pi_star`.  Supplying the actual SD.4 minor and its continuity remains an
explicit source-to-Lean premise.
-/

set_option autoImplicit false

namespace SutureOpenBranch011c

open RootFieldLift011a SutureSignature011b SmoothSuture011c
  SutureCovariance011c SutureRegular011c Set

abbrev CoframeCoordinates := Fin 8 → Fin 4 → ℝ

def piStar : CoframeCoordinates := fun a mu =>
  match a.val, mu.val with
  | 0, 0 => -1 | 0, 1 => -2 | 0, 2 => 1
  | 1, 0 => 2 | 1, 1 => -1 | 1, 2 => 1
  | 2, 0 => -1 | 2, 1 => -2 | 2, 2 => 1 | 2, 3 => -2
  | 3, 0 => -1 | 3, 1 => 1 | 3, 2 => -1
  | 4, 0 => -1 | 4, 3 => -1
  | 5, 1 => 1 | 5, 2 => 1 | 5, 3 => -1
  | 6, 0 => 2 | 6, 1 => 2 | 6, 2 => 1 | 6, 3 => -2
  | 7, 0 => -1 | 7, 1 => -1 | 7, 3 => -1
  | _, _ => 0

/-- The externally supplied smooth SD.4 full-target minor. -/
structure SmoothMinorBridge where
  minor : CoframeCoordinates → ℝ
  continuousMinor : Continuous minor
  agreesAtPiStar : minor piStar = (regularMinorDeterminant : ℝ)

def regularBranch (bridge : SmoothMinorBridge) : Set CoframeCoordinates :=
  { pi | bridge.minor pi ≠ 0 }

theorem certifiedMinor_real : (regularMinorDeterminant : ℝ) = 368640 := by
  norm_num [regularMinor_determinant]

theorem piStar_regular (bridge : SmoothMinorBridge) :
    piStar ∈ regularBranch bridge := by
  rw [regularBranch, Set.mem_ofPred_eq, bridge.agreesAtPiStar, certifiedMinor_real]
  norm_num

theorem regularBranch_isOpen (bridge : SmoothMinorBridge) :
    IsOpen (regularBranch bridge) := by
  change IsOpen (bridge.minor ⁻¹' ({(0 : ℝ)} : Set ℝ)ᶜ)
  exact isClosed_singleton.isOpen_compl.preimage bridge.continuousMinor

theorem smooth_regular_branch (bridge : SmoothMinorBridge) :
    IsOpen (regularBranch bridge) ∧ piStar ∈ regularBranch bridge :=
  ⟨regularBranch_isOpen bridge, piStar_regular bridge⟩

def smoothBridgeSource011c : SourceRef :=
  ⟨"Suture Field Dynamics v0.1",
   "SD.3--SD.8: the actual smooth SD.4 selected-minor function and its continuity must be supplied at this interface; the finite Pi_star determinant is certified by SutureRegular011c.lean"⟩

/-!
The source interface has exactly two visible premises: identification of the
displayed exact minor with the real SD.4 derivative at `Pi_star`, and
continuity of that actual minor.  Given them, `smooth_regular_branch` proves
the open local nonzero-minor branch.  No field density, calibration, action,
or global coverage statement enters this module.
-/

#print axioms certifiedMinor_real
#print axioms piStar_regular
#print axioms regularBranch_isOpen
#print axioms smooth_regular_branch

end SutureOpenBranch011c
