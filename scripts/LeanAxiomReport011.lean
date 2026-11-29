import Lean
import Lean.Util.CollectAxioms
import proofs.RootToPhysicsManifest011j
import proofs.SutureS02Unconditional011e

open Lean Elab Command

namespace LeanAxiomReport011

private def targets : List Name := [
  `RootFieldLift011a.finiteSeed_carries_root,
  `RootFieldLift011a.finiteSeed_regular,
  `RootFieldLift011a.compose_preserves_origins,
  `RootFieldLift011a.imported_is_not_root_only,
  `FunctionalClosure010o.six_secondary_brackets,
  `SutureS02Unconditional011e.sd5_regular_branch_unconditional,
  `SutureS02Unconditional011e.s02_regular_branch_open_of_completion,
  `GaugeMatterTrunk011f.standard_model_trunk_exact,
  `GaugeMatterTrunk011f.root_and_trunk_provenance,
  `GaugeMatterTrunk011f.trunk_is_not_root_only,
  `QuantumStateBoundary011g.spectral_independence_exact,
  `QuantumStateBoundary011g.gauss_algebra_does_not_select_gap,
  `ObservableExposure011h.pass_has_complete_external_record,
  `ObservableExposure011h.observable_exposure_exact,
  `GlobalCoverage011i.global_coverage_ledger_exact,
  `RootToPhysicsManifest011j.root_to_physics_statement_exact,
  `RootToPhysicsManifest011j.manifest_retains_remaining_offices
]

private def quote (s : String) : String :=
  "\"" ++ (s.replace "\\" "\\\\").replace "\"" "\\\"" ++ "\""

elab "#write_axiom_report " path:str : command => do
  let rows â targets.mapM fun target => do
    let axioms â Lean.collectAxioms target
    let entries := (axioms.toList.map (fun name => name.toString)).mergeSort (Â· < Â·)
    pure <| "  {\"theorem\":" ++ quote target.toString ++
      ",\"axioms\":[" ++ String.intercalate "," (entries.map quote) ++ "]}"
  let body := "{\n\"schema\":\"coppalini/lean-collect-axioms/v0.1\",\n\"entries\":[\n" ++
    String.intercalate ",\n" rows ++ "\n]\n}\n"
  liftIO <| IO.FS.writeFile path.getString body

#write_axiom_report "build/011-axioms.json"

end LeanAxiomReport011
