import proofs.GlobalCoverage011i
import proofs.SutureS02Unconditional011e
import proofs.SutureLDUEntries011c
import proofs.SutureLDUWitness011c

/-!
# 011j — Root-to-physics composition manifest

The manifest is one audited conjunction of the six 011 stages. It records
what the chain presently proves at its stated carriers and makes the remaining
field, selector, quantum, empirical, and global offices explicit.

It is a dependency manifest, not a replacement for the construction witnesses
named in its components.
-/

set_option autoImplicit false

namespace RootToPhysicsManifest011j

open SutureActualMinor011c SutureLDUEntries011c SutureS02Unconditional011e
open GaugeMatterTrunk011f QuantumStateBoundary011g ObservableExposure011h
open GlobalCoverage011i
open RootFieldLift011a SutureClassical011d FunctionalClosure010o

inductive RemainingOffice where
  | smoothCompletion
  | actionDensityAndCoefficients
  | matterSelector
  | physicalStateConstruction
  | empiricalInstantiation
  | globalExtension
  deriving DecidableEq, Repr

def remainingOffices : List RemainingOffice :=
  [.smoothCompletion, .actionDensityAndCoefficients, .matterSelector,
    .physicalStateConstruction, .empiricalInstantiation, .globalExtension]

/-- Each unresolved stage obligation has exactly one manifest office. -/
def remainingOfficeOfObligation : ClosureObligation → RemainingOffice
  | .fieldLift => .actionDensityAndCoefficients
  | .fieldDensity => .actionDensityAndCoefficients
  | .covariance => .actionDensityAndCoefficients
  | .boundaryTerms => .actionDensityAndCoefficients
  | .smoothCompletion => .smoothCompletion
  | .coefficientSelection => .actionDensityAndCoefficients
  | .matterSelection => .matterSelector
  | .physicalStateConstruction => .physicalStateConstruction
  | .empiricalInstantiation => .empiricalInstantiation
  | .globalExtension => .globalExtension

/-- The unresolved offices consumed by S-01 through S-06. -/
def stageObligations : List ClosureObligation :=
  [.smoothCompletion, .fieldDensity] ++ selectorObligations ++
    quantumObligations ++ observableObligations ++ [.globalExtension]

theorem stage_obligations_map_into_remaining_offices :
    ∀ obligation ∈ stageObligations,
      remainingOfficeOfObligation obligation ∈ remainingOffices := by
  decide

theorem every_remaining_office_has_a_stage_obligation :
    ∀ office ∈ remainingOffices,
      ∃ obligation ∈ stageObligations,
        remainingOfficeOfObligation obligation = office := by
  decide

def S02ConditionalStatement : Prop :=
  ∀ {FG FE V F : Type} {comm : V → V → V}
    (completion : SmoothCompletion FG FE V F comm),
    IsOpen (regularBranchOf (s02InputsOfCompletion completion)) ∧
      SutureOpenBranch011c.piStar ∈ regularBranchOf (s02InputsOfCompletion completion)

theorem s02_conditional_statement_exact : S02ConditionalStatement := by
  intro FG FE V F comm completion
  exact s02_regular_branch_open_of_completion completion

def RootToPhysicsStatement : Prop :=
  actualMinor SutureOpenBranch011c.piStar = 368640 ∧
  (IsOpen (SutureOpenBranch011c.regularBranch
      (actualMinorBridge (SutureLDUWitness011c.actualMinor_agreement entries_identified))) ∧
    SutureOpenBranch011c.piStar ∈ SutureOpenBranch011c.regularBranch
      (actualMinorBridge (SutureLDUWitness011c.actualMinor_agreement entries_identified))) ∧
  S02ConditionalStatement ∧
  StandardModelTrunkStatement ∧
  SpectralIndependenceStatement ∧
  ObservableExposureStatement ∧
  GlobalCoverageStatement

theorem root_to_physics_statement_exact : RootToPhysicsStatement := by
  exact ⟨actualMinor_piStar_eq_368640,
    actualMinor_open_regular_branch_unconditional,
    s02_conditional_statement_exact,
    standard_model_trunk_exact,
    spectral_independence_exact,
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

#print axioms root_to_physics_statement_exact
#print axioms manifest_retains_remaining_offices
#print axioms stage_obligations_map_into_remaining_offices
#print axioms every_remaining_office_has_a_stage_obligation

end RootToPhysicsManifest011j
