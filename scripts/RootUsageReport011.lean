import Lean

/-!
Inspection executable for the compiled 011 headline declarations.

This file is not imported by the proof chain and adds no theorem to it.
It emits the actual ConstantInfo dependency graph loaded from the compiled
module. Python computes type/proof reachability on that graph. Declaration
edges include the type, the value (including opaque proof values), inductive
constructors, and recursor families as defined by Lean 4.33.0's
ConstantInfo.getUsedConstantsAsSet. This is syntactic dependency evidence.
-/

open Lean

structure RootUsageInput where
  moduleName : String
  targets : Array String
  roots : Array String
  deriving FromJson

structure RootUsageNode where
  name : String
  moduleName : String
  kind : String
  typeConstants : Array String
  valueConstants : Array String
  dependencies : Array String
  deriving ToJson

private def readExcept {α : Type} (x : Except String α) : IO α :=
  match x with
  | .ok a => pure a
  | .error e => throw <| IO.userError e

private def constantKind : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "definition"
  | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quotient"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor"

private def sortedNames (names : Array Name) : Array String :=
  (names.qsort Name.lt).map Name.toString

private def moduleFor (env : Environment) (name : Name) : String :=
  match env.getModuleIdxFor? name with
  | some i => (env.header.moduleNames[i.toNat]!).toString
  | none => env.mainModule.toString

private def inspectGraph (env : Environment) (input : RootUsageInput) : IO Json := do
  let mut pending : Array Name := (input.targets ++ input.roots).map String.toName
  let mut seen : NameHashSet := {}
  let mut nodes : Array RootUsageNode := #[]
  while !pending.isEmpty do
    let name := pending.back!
    pending := pending.pop
    if seen.contains name then continue
    seen := seen.insert name
    let some ci := env.find? name
      | throw <| IO.userError s!"dependency absent from imported environment: {name}"
    let ty := ci.type.getUsedConstants
    let value := match ci.value? (allowOpaque := true) with
      | some e => e.getUsedConstants
      | none => #[]
    let dependencies := ci.getUsedConstantsAsSet.toArray.qsort Name.lt
    nodes := nodes.push {
      name := name.toString
      moduleName := moduleFor env name
      kind := constantKind ci
      typeConstants := sortedNames ty
      valueConstants := sortedNames value
      dependencies := dependencies.map Name.toString
    }
    pending := pending ++ dependencies
  let orderedNodes := nodes.qsort (fun a b => a.name < b.name)
  return Json.mkObj [
    ("schema", toJson "CoppaliniArchitecture.RootUsageGraph/v1"),
    ("target_module", toJson input.moduleName),
    ("nodes", toJson orderedNodes)
  ]

unsafe def main (args : List String) : IO UInt32 := do
  match args with
  | [inputPath, outputPath] =>
    let json ← readExcept <| Json.parse (← IO.FS.readFile inputPath)
    let input : RootUsageInput ← readExcept <| fromJson? json
    initSearchPath (← findSysroot)
    withImportModules #[{module := input.moduleName.toName}] {} fun env => do
      for target in input.targets do
        let some ci := env.find? target.toName
          | throw <| IO.userError s!"headline theorem not found: {target}"
        unless ci matches .thmInfo _ do
          throw <| IO.userError s!"headline target is not a theorem: {target}"
      for root in input.roots do
        let some ci := env.find? root.toName
          | throw <| IO.userError s!"root inventory definition not found: {root}"
        unless ci matches .defnInfo _ do
          throw <| IO.userError s!"root inventory target is not a definition: {root}"
      let result ← inspectGraph env input
      IO.FS.writeFile outputPath (result.compress ++ "\n")
      IO.println s!"ROOT-USAGE GRAPH PASS: {input.targets.size} headline theorems; {input.roots.size} inventory definitions"
      return 0
  | _ =>
    IO.eprintln "usage: lean --run scripts/RootUsageReport011.lean INPUT.json OUTPUT.json"
    return 2
