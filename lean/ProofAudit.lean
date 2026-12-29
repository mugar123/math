import Solitaire
import Conjectures
import Lean.Util.CollectAxioms
import Lean.PrivateName

/-! Fail the build if any project declaration uses an axiom beyond Lean's standard
logical axioms. In particular this rejects sorryAx, native_decide, and any
project-specific axiom, transitively through all imported proof dependencies.
Definitions count too: an equivalence or a subtype value can carry a proof, and
the build only warns when one contains sorry. -/
open Lean Elab Command in
run_cmd do
  let required : Array Name := #[
    `Conjectures.Smoke.distribute,
    `Samberg.exact_max, `Samberg.refutation, `Samberg.three_refutation,
    `Samberg.Raw.correspondence, `Samberg.Raw.raw_max, `Samberg.Raw.binaryFiveLegal,
    `Samberg.Raw.sideFourLegal, `Samberg.Raw.alternateLegal,
    `KahleChecks.witness3, `KahleChecks.witness4, `KahleChecks.witness5,
    `KahleChecks.m6_surplus, `KahleChecks.unnormalized6, `KahleChecks.source_corrected,
    `Paw.odd_step, `Paw.odd_tie, `Paw.even_tie, `Paw.interior,
    `Paw.split_tie, `Paw.wins_iff, `Paw.family_iff,
    `JointEntropy.example_rank, `JointEntropy.simultaneous_violation,
    `JointEntropy.Quantum.witness_position, `JointEntropy.Quantum.witness_momentum,
    `JointEntropy.Cov.fixed_covariance_above, `JointEntropy.Cov.exact_energy,
    `JointEntropy.Cov.state_after_common_unitary, `JointEntropy.Cov.fixed_covariance_measured,
    `JointEntropy.Cov.exact_energy_measured, `JointEntropy.Quantum.witness_op,
    `JointEntropy.Quantum.canonical_commutator, `JointEntropy.Quantum.paper_covariance,
    `JointEntropy.Quantum.simultaneous_measured, `JointEntropy.Quantum.witness_symXP,
    `JointEntropy.tendsto_mixed_seed_deficit, `JointEntropy.entropy_comparison]
  for name in required do
    let _ ← getConstInfo name
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  let prefixes := #["Conjectures.Smoke.", "Samberg.", "KahleChecks.", "Paw.", "JointEntropy."]
  let env ← getEnv
  let mut theorems : Nat := 0
  let mut others : Nat := 0
  for (name, info) in env.constants.toList do
    let projectModule := match env.getModuleIdxFor? name |>.bind (env.header.modules[·]?) with
      | some mod =>
        let moduleName := mod.module.toString
        moduleName == "Solitaire" || moduleName.startsWith "Solitaire." ||
          moduleName == "Conjectures" || moduleName.startsWith "Conjectures."
      | none => false
    if projectModule || prefixes.any (fun p => (privateToUserName name).toString.startsWith p) then
      if let .axiomInfo _ := info then
        unless allowed.contains name do
          throwError "Unapproved project axiom {name}"
      if info.isTheorem then
        theorems := theorems + 1
      else
        others := others + 1
      for axiomName in ← collectAxioms name do
        unless allowed.contains axiomName do
          throwError "Unapproved axiom {axiomName} in {name}"
  logInfo m!"PASS: {theorems} project theorems and {others} other declarations use only propext, Classical.choice, Quot.sound"
