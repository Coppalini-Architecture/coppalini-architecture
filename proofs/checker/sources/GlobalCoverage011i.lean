import proofs.ObservableExposure011h

/-!
# 011i / S-06 — Global coverage-status ledger

This module is a coverage-status ledger over eight global sectors. It records
which sector each existing witness covers and at what carrier; it is not a
global theorem. The only sector marked `coveredAtCarrier` is the local
real-coordinate regular branch, at the declared real-coordinate carrier of
011c.8. Every other sector is `open`: no gluing, bundle, mirror, singular
stratum, boundary or cosmological witness exists in the 011 chain.

The ledger lists each sector exactly once, so a sector cannot be omitted
without a failing theorem.
-/

set_option autoImplicit false

namespace GlobalCoverage011i

open ObservableExposure011h

inductive GlobalSector where
  | localRegularCoordinateBranch
  | globalCoframeGluing
  | nontrivialU1Bundles
  | internalZ7Sectors
  | mirrorTwistedSectors
  | regularBranchBoundary
  | degenerateOrSingularStrata
  | cosmologicalCarrier
  deriving DecidableEq, Repr

def allSectors : List GlobalSector :=
  [.localRegularCoordinateBranch, .globalCoframeGluing, .nontrivialU1Bundles,
    .internalZ7Sectors, .mirrorTwistedSectors, .regularBranchBoundary,
    .degenerateOrSingularStrata, .cosmologicalCarrier]

theorem all_sectors_complete : ∀ s : GlobalSector, s ∈ allSectors := by
  intro s; cases s <;> decide

inductive CoverageStatus where
  | coveredAtCarrier
  | explicitlyExcluded
  | open
  deriving DecidableEq, Repr

structure CoverageEntry where
  sector : GlobalSector
  status : CoverageStatus
  reference : String

def coverageLedger : List CoverageEntry :=
  [ ⟨.localRegularCoordinateBranch, .coveredAtCarrier,
      "011c.8 exact open nonzero-minor branch in the declared real-coordinate carrier"⟩,
    ⟨.globalCoframeGluing, .open, "S-06 global gluing witness"⟩,
    ⟨.nontrivialU1Bundles, .open, "S-06 U(1) sector witness"⟩,
    ⟨.internalZ7Sectors, .open, "S-06 internal Z7 sector witness"⟩,
    ⟨.mirrorTwistedSectors, .open, "S-06 mirror-sector witness"⟩,
    ⟨.regularBranchBoundary, .open, "S-06 branch-boundary classification"⟩,
    ⟨.degenerateOrSingularStrata, .open, "S-06 singular-stratum classification"⟩,
    ⟨.cosmologicalCarrier, .open, "S-06 cosmological solution and observable map"⟩ ]

theorem coverage_ledger_lists_each_sector_once :
    coverageLedger.map CoverageEntry.sector = allSectors := by decide

def lookupStatus (sector : GlobalSector) : CoverageStatus :=
  match coverageLedger.find? (fun entry => entry.sector == sector) with
  | some entry => entry.status
  | none => .open

theorem local_regular_branch_is_covered_at_carrier :
    lookupStatus .localRegularCoordinateBranch = .coveredAtCarrier := by decide

theorem global_bundle_sector_is_visible :
    lookupStatus .nontrivialU1Bundles = .open := by decide

theorem cosmological_sector_is_visible :
    lookupStatus .cosmologicalCarrier = .open := by decide

/-- S-06's own obligation type: one witness per sector not covered at its carrier. -/
inductive S06Obligation where
  | sectorWitness (sector : GlobalSector)
  deriving DecidableEq, Repr

def S06Obligation.sector : S06Obligation → GlobalSector
  | .sectorWitness s => s

def s06Obligations : List S06Obligation :=
  (coverageLedger.filter (fun e => e.status != .coveredAtCarrier)).map
    (fun e => S06Obligation.sectorWitness e.sector)

theorem s06_obligations_exact :
    s06Obligations.map S06Obligation.sector =
      allSectors.filter (fun s => lookupStatus s != .coveredAtCarrier) := by decide

theorem s06_obligation_count : s06Obligations.length = 7 := by decide

def GlobalCoverageStatement : Prop :=
  ObservableExposureStatement ∧
  lookupStatus .localRegularCoordinateBranch = .coveredAtCarrier ∧
  lookupStatus .globalCoframeGluing = .open ∧
  lookupStatus .nontrivialU1Bundles = .open ∧
  lookupStatus .internalZ7Sectors = .open ∧
  lookupStatus .mirrorTwistedSectors = .open ∧
  lookupStatus .regularBranchBoundary = .open ∧
  lookupStatus .degenerateOrSingularStrata = .open ∧
  lookupStatus .cosmologicalCarrier = .open

theorem global_coverage_ledger_exact : GlobalCoverageStatement := by
  exact ⟨observable_exposure_exact, by decide, by decide, by decide, by decide,
    by decide, by decide, by decide, by decide⟩

structure S06GlobalRecord where
  statement : GlobalCoverageStatement
  ledger : List CoverageEntry
  obligations : List S06Obligation
  ledger_exact : ledger = coverageLedger
  obligations_exact : obligations = s06Obligations

def s06GlobalRecord : S06GlobalRecord where
  statement := global_coverage_ledger_exact
  ledger := coverageLedger
  obligations := s06Obligations
  ledger_exact := rfl
  obligations_exact := rfl

theorem s06_record_preserves_global_statuses :
    s06GlobalRecord.ledger = coverageLedger :=
  s06GlobalRecord.ledger_exact

#print axioms all_sectors_complete
#print axioms coverage_ledger_lists_each_sector_once
#print axioms local_regular_branch_is_covered_at_carrier
#print axioms global_bundle_sector_is_visible
#print axioms cosmological_sector_is_visible
#print axioms s06_obligations_exact
#print axioms global_coverage_ledger_exact
#print axioms s06_record_preserves_global_statuses

end GlobalCoverage011i
