import proofs.SutureActualMinor011c
import proofs.FunctionalClosure010o

/-!
# 011d / S-02 — regular Suture to conditional classical closure

This composition record joins the SD.5 regular-branch carrier to the existing
010o six-bracket theorem without treating either the smooth functional
completion or the Einstein--Maxwell action as root-derived.  Every such input
remains an explicit field of the record.
-/

set_option autoImplicit false

namespace SutureClassical011d

open SutureOpenBranch011c SutureActualMinor011c SutureRegular011c
open FunctionalClosure010o SmoothTransport010o SinglePoisson010o CotangentLift010o

structure S02Inputs where
  FG : Type
  FE : Type
  V : Type
  F : Type
  comm : V → V → V
  /-- Exact SD.4 value attachment at the retained regular coframe. -/
  minorAgreement : actualMinor SutureOpenBranch011c.piStar =
    (regularMinorDeterminant : ℝ)
  /-- The separately scoped smooth functional/ADM completion. -/
  completion : SmoothCompletion FG FE V F comm

def regularBranchOf (I : S02Inputs) : Set CoframeCoordinates :=
  regularBranch (actualMinorBridge I.minorAgreement)

theorem s02_regular_branch_open (I : S02Inputs) :
    IsOpen (regularBranchOf I) ∧
      SutureOpenBranch011c.piStar ∈ regularBranchOf I :=
  actualMinor_open_regular_branch I.minorAgreement

theorem s02_six_secondary_brackets (I : S02Inputs) :
    (∀ a b : I.F, bracketGG I.completion a b = 0) ∧
    (∀ a N : I.F, bracketGH I.completion a N = 0) ∧
    (∀ v : I.V, ∀ a : I.F,
      bracketDG I.completion v a =
        Gc I.completion (lieScalar I.completion.smooth
          (I.completion.descriptor v) a)) ∧
    (∀ u v : I.V, bracketDD I.completion u v =
      D I.completion (I.comm u v)) ∧
    (∀ v : I.V, ∀ N : I.F,
      bracketDH I.completion v N =
        H I.completion (lieScalar I.completion.smooth
          (I.completion.descriptor v) N)) ∧
    (∀ N M : I.F, bracketHH I.completion N M =
      D I.completion (I.completion.metricShift N M) -
      G I.completion.canon.electromagnetic
        (I.completion.gaugeCorrection N M) I.completion.E) :=
  six_secondary_brackets I.completion

def s02Source011d : RootFieldLift011a.SourceRef :=
  ⟨"Suture Field Dynamics v0.1 + FunctionalClosure010o",
   "SD.15--SD.22 regular multiplier reduction and the explicitly conditional smooth six-bracket completion"⟩

/-!
S-02 is a composition theorem. `minorAgreement` is the remaining 011c.4
finite point-value attachment; `completion` retains all seven `SmoothCompletion`
premises from 010o. Neither premise is promoted by this record.
-/

#print axioms s02_regular_branch_open
#print axioms s02_six_secondary_brackets

end SutureClassical011d
