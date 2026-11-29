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

#print axioms sd5_regular_branch_unconditional
#print axioms s02_regular_branch_open_of_completion

end
end SutureS02Unconditional011e
