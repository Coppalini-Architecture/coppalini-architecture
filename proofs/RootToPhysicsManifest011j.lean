import proofs.GlobalCoverage011i
import proofs.SutureS02Unconditional011e
import proofs.SutureLDUEntries011c
import proofs.SutureLDUWitness011c

/-!
# 011j — Root-to-physics composition manifest

The manifest is one audited conjunction over the 011 stages: the SD.5 regular
branch, the conditional S-02 composition (every `SmoothCompletion` yields the
open branch and the six brackets; it asserts no completion exists), the S-03
trunk, the S-04 finite commutator/profile statement, the S-05 receipt
contract, and the S-06 coverage-status ledger. The remaining-office ledger is
defined as the concatenation of the stages' own obligation lists, and
`remaining_offices_exact_composition` recovers each list by projection.

It is a dependency manifest, not a replacement for the construction witnesses
named in its components.
-/

set_option autoImplicit false

namespace RootToPhysicsManifest011j

open SutureActualMinor011c SutureLDUEntries011c SutureS02Unconditional011e
open GaugeMatterTrunk011f QuantumStateBoundary011g ObservableExposure011h
open GlobalCoverage011i

/-- A remaining office is exactly one stage's own obligation. -/
inductive RemainingOffice where
  | s02 : S02Obligation → RemainingOffice
  | s03 : S03Obligation → RemainingOffice
  | s04 : S04Obligation → RemainingOffice
  | s05 : S05Obligation → RemainingOffice
  | s06 : S06Obligation → RemainingOffice
  deriving DecidableEq, Repr

/-- The ledger is defined as the concatenation of the stage obligation lists. -/
def remainingOffices : List RemainingOffice :=
  s02Obligations.map .s02 ++ s03Obligations.map .s03 ++ s04Obligations.map .s04 ++
    s05Obligations.map .s05 ++ s06Obligations.map .s06

def RemainingOffice.s02? : RemainingOffice → Option S02Obligation
  | .s02 o => some o | _ => none
def RemainingOffice.s03? : RemainingOffice → Option S03Obligation
  | .s03 o => some o | _ => none
def RemainingOffice.s04? : RemainingOffice → Option S04Obligation
  | .s04 o => some o | _ => none
def RemainingOffice.s05? : RemainingOffice → Option S05Obligation
  | .s05 o => some o | _ => none
def RemainingOffice.s06? : RemainingOffice → Option S06Obligation
  | .s06 o => some o | _ => none

/-- Exact composition: projecting the manifest ledger recovers each stage list. -/
theorem remaining_offices_exact_composition :
    remainingOffices.filterMap RemainingOffice.s02? = s02Obligations ∧
    remainingOffices.filterMap RemainingOffice.s03? = s03Obligations ∧
    remainingOffices.filterMap RemainingOffice.s04? = s04Obligations ∧
    remainingOffices.filterMap RemainingOffice.s05? = s05Obligations ∧
    remainingOffices.filterMap RemainingOffice.s06? = s06Obligations := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> decide

theorem remaining_offices_count : remainingOffices.length = 5 + 5 + 7 + 7 + 7 := by decide

/-- The six-name view used in prose and receipts. -/
inductive ReportedOffice where
  | smoothCompletion
  | actionDensityAndCoefficients
  | matterSelector
  | physicalStateConstruction
  | empiricalInstantiation
  | globalExtension
  deriving DecidableEq, Repr

def RemainingOffice.reported : RemainingOffice → ReportedOffice
  | .s02 .smoothCompletionPremises => .smoothCompletion
  | .s02 _ => .actionDensityAndCoefficients
  | .s03 _ => .matterSelector
  | .s04 _ => .physicalStateConstruction
  | .s05 _ => .empiricalInstantiation
  | .s06 _ => .globalExtension

theorem reported_offices_exact :
    (remainingOffices.map RemainingOffice.reported).eraseDups =
      [.smoothCompletion, .actionDensityAndCoefficients, .matterSelector,
        .physicalStateConstruction, .empiricalInstantiation, .globalExtension] := by
  decide

def RootToPhysicsStatement : Prop :=
  actualMinor SutureOpenBranch011c.piStar = 368640 ∧
  (IsOpen (SutureOpenBranch011c.regularBranch
      (actualMinorBridge (SutureLDUWitness011c.actualMinor_agreement entries_identified))) ∧
    SutureOpenBranch011c.piStar ∈ SutureOpenBranch011c.regularBranch
      (actualMinorBridge (SutureLDUWitness011c.actualMinor_agreement entries_identified))) ∧
  S02ConditionalStatement ∧
  StandardModelTrunkStatement ∧
  CommutatorProfileStatement ∧
  ObservableExposureStatement ∧
  GlobalCoverageStatement

theorem root_to_physics_statement_exact : RootToPhysicsStatement := by
  exact ⟨actualMinor_piStar_eq_368640,
    actualMinor_open_regular_branch_unconditional,
    s02_conditional_exact,
    standard_model_trunk_exact,
    commutator_profile_exact,
    observable_exposure_exact,
    global_coverage_ledger_exact⟩

structure RootToPhysicsManifest where
  statement : RootToPhysicsStatement
  remaining : List RemainingOffice
  remaining_exact : remaining = remainingOffices

def rootToPhysicsManifest : RootToPhysicsManifest where
  statement := root_to_physics_statement_exact
  remaining := remainingOffices
  remaining_exact := rfl

theorem manifest_retains_remaining_offices :
    rootToPhysicsManifest.remaining = remainingOffices :=
  rootToPhysicsManifest.remaining_exact

#print axioms remaining_offices_exact_composition
#print axioms remaining_offices_count
#print axioms reported_offices_exact
#print axioms root_to_physics_statement_exact
#print axioms manifest_retains_remaining_offices

end RootToPhysicsManifest011j
