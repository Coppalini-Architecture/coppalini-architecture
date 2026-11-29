import proofs.ObservableExposure011h

/-!
# 011i / S-06 — Global coverage and branch-boundary ledger

This module turns the final global/cosmological request into a finite,
machine-visible coverage ledger. The local real-coordinate regular-minor
carrier is recorded as established: 011c.8 proves an open set containing
Pi_star. Global bundle sectors, mirror/Z7 gluing, branch boundaries, singular
strata, and cosmology retain the status their witnesses presently support.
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

inductive CoverageStatus where
  | regularMinorEstablished
  | explicitlyExcluded
  | open
  deriving DecidableEq, Repr

structure CoverageEntry where
  sector : GlobalSector
  status : CoverageStatus
  reference : String

def coverageLedger : List CoverageEntry :=
  [ ⟨.localRegularCoordinateBranch, .regularMinorEstablished,
      "011c.8 exact open nonzero-minor branch containing Pi_star in the declared real-coordinate carrier"⟩,
    ⟨.globalCoframeGluing, .open, "S-06 global gluing witness"⟩,
    ⟨.nontrivialU1Bundles, .open, "S-06 U(1) sector witness"⟩,
    ⟨.internalZ7Sectors, .open, "S-06 internal Z7 sector witness"⟩,
    ⟨.mirrorTwistedSectors, .open, "S-06 mirror-sector witness"⟩,
    ⟨.regularBranchBoundary, .open, "S-06 branch-boundary classification"⟩,
    ⟨.degenerateOrSingularStrata, .open, "S-06 singular-stratum classification"⟩,
    ⟨.cosmologicalCarrier, .open, "S-06 cosmological solution and observable map"⟩ ]

def lookupStatus (sector : GlobalSector) : CoverageStatus :=
  match coverageLedger.find? (fun entry => entry.sector == sector) with
  | some entry => entry.status
  | none => .open

theorem local_regular_branch_is_covered :
    lookupStatus .localRegularCoordinateBranch = .regularMinorEstablished := by decide

theorem global_bundle_sector_is_visible :
    lookupStatus .nontrivialU1Bundles = .open := by decide

theorem cosmological_sector_is_visible :
    lookupStatus .cosmologicalCarrier = .open := by decide

def GlobalCoverageStatement : Prop :=
  ObservableExposureStatement ∧
  lookupStatus .localRegularCoordinateBranch = .regularMinorEstablished ∧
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
  ledger_exact : ledger = coverageLedger

def s06GlobalRecord : S06GlobalRecord where
  statement := global_coverage_ledger_exact
  ledger := coverageLedger
  ledger_exact := rfl

theorem s06_record_preserves_global_statuses :
    s06GlobalRecord.ledger = coverageLedger :=
  s06GlobalRecord.ledger_exact

#print axioms local_regular_branch_is_covered
#print axioms global_bundle_sector_is_visible
#print axioms cosmological_sector_is_visible
#print axioms global_coverage_ledger_exact
#print axioms s06_record_preserves_global_statuses

end GlobalCoverage011i
