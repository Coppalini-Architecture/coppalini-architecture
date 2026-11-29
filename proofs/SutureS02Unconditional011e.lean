import proofs.SutureClassical011d
import proofs.SutureLDUEntries011c

/-!
# 011e / S-02 — SD.5 point-value premise discharged

`SutureClassical011d.S02Inputs` carries `minorAgreement` as an explicit field.
After `SutureLDUEntries011c`, that field is a theorem, so `S02Inputs` is built
from a `SmoothCompletion` alone.  The seven `SmoothCompletion` premises, imported
action terms and constants, density, calibration, and boundary completion keep
their existing offices; nothing about them is changed here.
-/

set_option autoImplicit false

namespace SutureS02Unconditional011e

open SutureActualMinor011c SutureLDUWitness011c SutureLDUEntries011c
  SutureClassical011d FunctionalClosure010o

noncomputable section

/-- `S02Inputs` with the SD.5 point-value field supplied by the LDU certificate. -/
def s02InputsOfCompletion {FG FE V F : Type} {comm : V → V → V}
    (completion : SmoothCompletion FG FE V F comm) : S02Inputs where
  FG := FG
  FE := FE
  V := V
  F := F
  comm := comm
  minorAgreement := actualMinor_agreement entries_identified
  completion := completion

theorem sd5_regular_branch_unconditional :
    IsOpen (SutureOpenBranch011c.regularBranch
      (actualMinorBridge (actualMinor_agreement entries_identified))) ∧
    SutureOpenBranch011c.piStar ∈ SutureOpenBranch011c.regularBranch
      (actualMinorBridge (actualMinor_agreement entries_identified)) :=
  actualMinor_open_regular_branch (actualMinor_agreement entries_identified)

theorem s02_regular_branch_open_of_completion {FG FE V F : Type} {comm : V → V → V}
    (completion : SmoothCompletion FG FE V F comm) :
    IsOpen (regularBranchOf (s02InputsOfCompletion completion)) ∧
      SutureOpenBranch011c.piStar ∈ regularBranchOf (s02InputsOfCompletion completion) :=
  s02_regular_branch_open (s02InputsOfCompletion completion)

/-- The six secondary brackets of a `SmoothCompletion`, stated at the completion itself. -/
def SixBracketStatement {FG FE V F : Type} {comm : V → V → V}
    (C : SmoothCompletion FG FE V F comm) : Prop :=
  (∀ a b : F, bracketGG C a b = 0) ∧
  (∀ a N : F, bracketGH C a N = 0) ∧
  (∀ v : V, ∀ a : F,
    bracketDG C v a = Gc C (SmoothTransport010o.lieScalar C.smooth (C.descriptor v) a)) ∧
  (∀ u v : V, bracketDD C u v = D C (comm u v)) ∧
  (∀ v : V, ∀ N : F,
    bracketDH C v N = H C (SmoothTransport010o.lieScalar C.smooth (C.descriptor v) N)) ∧
  (∀ N M : F, bracketHH C N M =
    D C (C.metricShift N M) - CotangentLift010o.G C.canon.electromagnetic (C.gaugeCorrection N M) C.E)

theorem six_brackets_of_completion {FG FE V F : Type} {comm : V → V → V}
    (C : SmoothCompletion FG FE V F comm) : SixBracketStatement C :=
  s02_six_secondary_brackets (s02InputsOfCompletion C)

/--
The S-02 composition, conditional on a `SmoothCompletion`: for every completion,
the SD.5 regular branch is open and contains `piStar`, and the six brackets hold.
The quantifier over completions is the premise office; this statement does not
assert that a completion exists.
-/
def S02ConditionalStatement : Prop :=
  ∀ {FG FE V F : Type} {comm : V → V → V}
    (C : SmoothCompletion FG FE V F comm),
    IsOpen (regularBranchOf (s02InputsOfCompletion C)) ∧
    SutureOpenBranch011c.piStar ∈ regularBranchOf (s02InputsOfCompletion C) ∧
    SixBracketStatement C

theorem s02_conditional_exact : S02ConditionalStatement := by
  intro FG FE V F comm C
  exact ⟨(s02_regular_branch_open_of_completion C).1,
    (s02_regular_branch_open_of_completion C).2, six_brackets_of_completion C⟩

/-- Offices that remain outside S-02 after the point-value premise is discharged. -/
inductive S02Obligation where
  | smoothCompletionPremises
  | importedActionTerms
  | fieldDensity
  | calibration
  | boundaryCompletion
  deriving DecidableEq, Repr

def s02Obligations : List S02Obligation :=
  [.smoothCompletionPremises, .importedActionTerms, .fieldDensity,
    .calibration, .boundaryCompletion]

theorem s02_obligations_complete : ∀ o : S02Obligation, o ∈ s02Obligations := by
  intro o; cases o <;> decide

#print axioms sd5_regular_branch_unconditional
#print axioms s02_regular_branch_open_of_completion
#print axioms six_brackets_of_completion
#print axioms s02_conditional_exact
#print axioms s02_obligations_complete

end
end SutureS02Unconditional011e
