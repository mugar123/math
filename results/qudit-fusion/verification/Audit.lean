import Conjectures.FusionGap.Gap
import Conjectures.FusionGap.Marked
import Lean.Util.CollectAxioms
import Lean.PrivateName
import Lean.Elab.Print

set_option pp.privateNames true
#print FusionGap.CapLaw
#print FusionGap.Slice
#print FusionGap.Plane
#print FusionGap.Plane.Bounds
#print FusionGap.Groups
#print FusionGap.Cover
#check @FusionGap.Slice.band_bound
#check @FusionGap.Slice.split_mass
#check @FusionGap.terminal
#check @FusionGap.uniform_gap
#check @FusionGap.probability_bound
#check @FusionGap.Plane.bad_mass
#check @FusionGap.Plane.bad_transfer_step
#check @FusionGap.Plane.bad_transfer
#check @FusionGap.Groups.threshold
#check @FusionGap.Groups.total
#check @FusionGap.Cover.bound
#print FusionGap.angle
#print FusionGap.cutoff
#check @FusionGap.cover_deficit
#check @FusionGap.plane_ceiling
#print FusionGap.Marked
#print FusionGap.Marked.miss
#print FusionGap.Marked.kept
#check @FusionGap.Marked.split
#check @FusionGap.Marked.miss_bound
#check @FusionGap.Marked.total_mass
#check @FusionGap.Marked.retained
#print FusionGap.Marked.cover
#print FusionGap.Marked.probability

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let expected : Array Name := #[`Conjectures.FusionGap.Caps, `Conjectures.FusionGap.Split,
    `Conjectures.FusionGap.Bands, `Conjectures.FusionGap.Terminal, `Conjectures.FusionGap.Gap,
    `Conjectures.FusionGap.Plane, `Conjectures.FusionGap.Cluster, `Conjectures.FusionGap.Ceiling, `Conjectures.FusionGap.Marked]
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  let mut theorems : Array Name := #[]
  let mut checked : Array Name := #[]
  for mod in expected do
    let some idx := env.getModuleIdx? mod | throwError "missing module {mod}"
    let some data := env.header.moduleData[idx]? | throwError "missing module data {mod}"
    let mut numthms := 0
    for info in data.constants do
      let name := info.name
      if let .axiomInfo _ := info then throwError "project axiom {name}"
      unless (env.getModuleIdxFor? name == some idx) do throwError "wrong owner for {name}"
      if checked.contains name then throwError "duplicate name {name}"
      checked := checked.push name
      if info.isTheorem then
        theorems := theorems.push name
        numthms := numthms + 1
      let axs ← collectAxioms name
      for axm in axs do
        unless allowed.contains axm do throwError "unapproved axiom {axm} in {name}"
      logInfo m!"Dependency {mod} {name} {axs}"
    logInfo m!"Counts {mod} {numthms} {data.constants.size - numthms} {data.constants.size}"
  for (name, _) in env.constants.toList do
    let some mod := env.getModuleIdxFor? name |>.bind (env.header.modules[·]?) | continue
    if (`Conjectures).isPrefixOf mod.module || (`FusionGap).isPrefixOf (privateToUserName name) then
      unless expected.contains mod.module do throwError "unexpected module {mod.module}"
      unless checked.contains name do throwError "missed {name}"
  for name in theorems.qsort Name.lt do
    let cmd ← `(#print axioms $(mkIdent name))
    elabCommand cmd
  logInfo m!"PASS {theorems.size} theorems and {checked.size - theorems.size} other declarations inspected"
