import AuditPL
import Lean.Util.CollectAxioms
import Lean.DeclarationRange

open Lean in
set_option maxHeartbeats 0 in
run_cmd do
  let env ← getEnv
  let names := env.header.moduleNames
  let modules := ((← IO.FS.readFile "modules.txt").splitOn "\n").filter (· != "")
  let mut count := 0
  let mut keys : NameSet := {}
  let mut shared : NameSet := {}
  for i in [:names.size] do
    if modules.contains names[i]!.toString then
      for n in env.header.moduleData[i]!.constNames do
        if keys.contains n then shared := shared.insert n
        keys := keys.insert n
  for i in [:names.size] do
    let modName := names[i]!.toString
    if !modules.contains modName then continue
    count := count + 1
    let data := env.header.moduleData[i]!
    IO.println s!"MODULE\t{modName}\t{data.constants.size}"
    for ci in data.constants do
      let kind := match ci with
        | .axiomInfo _ => "axiom"
        | .inductInfo _ => "inductive"
        | .ctorInfo _ => "constructor"
        | .recInfo _ => "recursor"
        | .defnInfo _ => "definition"
        | .thmInfo _ => "theorem"
        | .opaqueInfo _ => "opaque"
        | .quotInfo _ => "quotient"
      let n := ci.name
      let ax ← collectAxioms n
      if shared.contains n then
        let mut deps : NameSet := {}
        for child in ci.getUsedConstantsAsSet.toArray do
          for a in (← collectAxioms child) do
            deps := deps.insert a
        unless deps.toArray.qsort Name.lt == ax.qsort Name.lt do
          throwError "Axiom mismatch on repeated name {modName} / {n}"
        IO.println s!"CHECKED\t{modName}\t{n}"
      let used := String.intercalate "," ((ax.map (·.toString)).toList.mergeSort)
      let pos := (← findDeclarationRanges? n).map (·.selectionRange.pos.line) |>.getD 0
      IO.println s!"DECL\t{modName}\t{pos}\t{kind}\t{n}\t{used}"
      if kind == "axiom" || ax.any (fun a => ! ([`propext, `Classical.choice, `Quot.sound].contains a)) then
        throwError "Unexpected axiom for {n}: {ax}"
  unless count == modules.length do
    throwError "Found {count} of {modules.length} requested modules"
