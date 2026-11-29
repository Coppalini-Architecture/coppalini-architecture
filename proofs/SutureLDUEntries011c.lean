import proofs.SutureLDUWitness011c

/-!
# 011c / SD.5 — entrywise evaluation of the real SD.4 minor at `Pi_star`

STATUS.  Elaborated in the same partial-build harness as
`SutureLDUWitness011c.lean` (about 2 minutes for the 256-entry case split).
This is the one real-analytic bookkeeping step of the LDU route: it identifies
the real matrix `actualMinorMatrix piStar`, defined from `eta`, `chat`,
`symMu`, ..., `piStar` in `SutureActualMinor011c.lean`, with the integer table
certified in `SutureLDUCertificate011c.lean`.  The integer re-evaluation was
also done independently in Python (`reproduce_ldu_011.py`: all 256 entries
agree).

`actualMinor_agreement` supplies the `agreement`
premise of `SutureActualMinor011c.actualMinor_open_regular_branch`.
-/

set_option autoImplicit false
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option linter.unusedSimpArgs false

namespace SutureLDUEntries011c

open SutureActualMinor011c SutureLDUWitness011c SutureLDUCertificate011c

noncomputable section

theorem entries_identified : EntriesIdentified := by
  unfold EntriesIdentified
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp (config := {decide := true}) [selectedR, Aat, SutureLDUCertificate011c.A, actualMinorMatrix,
      selectedRow, selectedColumn, sutureDifferentialEntry, dSym, dAnti,
      symMu, symNu, antiMu, antiNu, columnA, columnMu, eta, chat,
      SutureOpenBranch011c.piStar, Fin.sum_univ_eight] <;> norm_num

theorem actualMinor_piStar_eq_368640 :
    actualMinor SutureOpenBranch011c.piStar = 368640 :=
  actualMinor_piStar_value entries_identified

/-- Discharges the `agreement` premise of `actualMinor_open_regular_branch`. -/
theorem actualMinor_open_regular_branch_unconditional :
    IsOpen (SutureOpenBranch011c.regularBranch
      (actualMinorBridge (actualMinor_agreement entries_identified))) ∧
    SutureOpenBranch011c.piStar ∈ SutureOpenBranch011c.regularBranch
      (actualMinorBridge (actualMinor_agreement entries_identified)) :=
  actualMinor_open_regular_branch (actualMinor_agreement entries_identified)

#print axioms entries_identified
#print axioms actualMinor_piStar_eq_368640
#print axioms actualMinor_open_regular_branch_unconditional

end
end SutureLDUEntries011c
