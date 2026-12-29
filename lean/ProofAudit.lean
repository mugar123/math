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
    `Kahle.finite_cutoffs, `Kahle.uniform_finite, `Kahle.normalized_finite, `Kahle.ratio_finite,
    `Kahle.literal_finite, `Kahle.blocks_bound, `Kahle.blocks_decay,
    `Kahle.normalized_sharp, `Kahle.normalized_upper, `Kahle.normalized_lower,
    `Kahle.ratio_sharp, `Kahle.ratio_upper, `Kahle.ratio_lower, `Kahle.ratio_deletion,
    `Kahle.ratio_strict,
    `Kahle.literal_sharp, `Kahle.literal_upper, `Kahle.literal_lower, `Kahle.literal_five_fails,
    `Kahle.equation31_eq, `Kahle.intensity_eq, `Kahle.intensity_cancel,
    `Kahle.ratio_eq_intensities,
    `Kahle.exp_intensity, `Kahle.printedBeta_eq, `Kahle.betaCutoff_iff,
    `Kahle.normalized_beta_iff, `Kahle.literal_beta_iff, `Kahle.beta_finite,
    `Kahle.normalized_beta_sharp, `Kahle.literal_beta_sharp,
    `Kahle.P_two, `Kahle.P_pair, `Kahle.value_printed, `Kahle.value_ratio, `Kahle.Z_explicit,
    `Kahle.Z_prod, `Kahle.prod_P_erase, `Kahle.P_pow_le_prod_erase,
    `Kahle.Printed.estimate_roots, `Kahle.Printed.thresholds, `Kahle.Printed.six_surplus,
    `Kahle.manuscript_deletion, `Kahle.manuscript_local,
    `Kahle.symmetric_printed, `Kahle.symmetric_ratio, `Kahle.scalar_num, `Kahle.scalar_unnum,
    `Kahle.normalized_real, `Kahle.literal_real,
    `Kahle.normalized_witness, `Kahle.ratio_witness, `Kahle.six_witness, `Kahle.seven_witness,
    `Kahle.triple_distinction, `Kahle.normalized_table, `Kahle.literal_table,
    `Kahle.support_det, `Kahle.support_isUnit, `Kahle.coordinates_support, `Kahle.coordinates_off,
    `Kahle.coordinates_solve, `Kahle.backCoefficient_sq, `Kahle.information_isUnit,
    `Kahle.sensitivity_sum, `Kahle.sensitivity_support, `Kahle.sensitivity_off,
    `Kahle.sensitivity_iff, `Kahle.sensitivity_test, `Kahle.sensitivity_triples,
    `Kahle.Optimal.det_le_one_of_trace_le, `Kahle.Optimal.det_le_of_trace_le,
    `Kahle.Optimal.trace_le_of_max,
    `Kahle.Optimal.compact_weights, `Kahle.Optimal.compact_hull,
    `Kahle.Optimal.feasible_psd, `Kahle.Optimal.det_pos, `Kahle.Optimal.DMax.isUnit,
    `Kahle.Optimal.dispersion_le, `Kahle.Optimal.dispersion_self, `Kahle.Optimal.kieferWolfowitz,
    `Kahle.Optimal.kieferWolfowitz_all, `Kahle.Optimal.worst_greatest,
    `Kahle.Optimal.card_le_worst, `Kahle.Optimal.exists_DMax, `Kahle.Optimal.dMax_iff_worst,
    `Kahle.Optimal.kieferWolfowitz_G, `Kahle.Optimal.kieferWolfowitz_G_all,
    `Kahle.Optimal.info_mem, `Kahle.Optimal.feasible_iff, `Kahle.Optimal.dOptimal_iff,
    `Kahle.Optimal.gOptimal_iff, `Kahle.Optimal.dispersion_mean,
    `Kahle.Optimal.finite_kieferWolfowitz, `Kahle.Optimal.finite_equivalence,
    `Kahle.Optimal.equality_on_support, `Kahle.Optimal.exists_finite_optimum,
    `Kahle.Optimal.convex_achievable, `Kahle.Optimal.achievable_eq, `Kahle.Optimal.mem_achievable,
    `Kahle.Optimal.achievable_eq_of_continuous,
    `Kahle.Optimal.feasible_measure_iff, `Kahle.Optimal.dOptimalMeasure_iff,
    `Kahle.Optimal.gOptimalMeasure_iff, `Kahle.Optimal.measure_kieferWolfowitz,
    `Kahle.Optimal.exists_measure_optimum, `Kahle.Optimal.equality_on_measure_support,
    `Kahle.Optimal.pointInfo_psd, `Kahle.Optimal.continuous_pointInfo,
    `Kahle.Optimal.dispersion_pointInfo, `Kahle.Optimal.regression_kieferWolfowitz,
    `Kahle.Optimal.finite_regression, `Kahle.Optimal.compact_regression,
    `Kahle.Design.incidence_det, `Kahle.Design.sum_index, `Kahle.Design.dimension_pos,
    `Kahle.Design.matrix_isUnit, `Kahle.Design.leverage_sum, `Kahle.Design.leverage_on,
    `Kahle.Design.interval_sum,
    `Kahle.Design.mass_mem, `Kahle.Design.fisher_eq, `Kahle.Design.fisher_mass,
    `Kahle.Design.corner_iff, `Kahle.Design.fisher_isUnit, `Kahle.Design.corner_iff_leverage,
    `Kahle.Design.corner_iff_G, `Kahle.Design.back_solve, `Kahle.Design.leverage_off,
    `Kahle.Design.corner_iff_ratios,
    `Kahle.poisson_eq, `Kahle.intensity_pos, `Kahle.leverage_ratio, `Kahle.dOptimal_iff_ratio,
    `Kahle.poisson_dOptimal_iff, `Kahle.corner_information, `Kahle.dOptimal_iff_sensitivity,
    `Kahle.dOptimal_iff_triple_sensitivity, `Kahle.dOptimal_iff_triples,
    `Kahle.poisson_dOptimal_triples, `Kahle.dCutoff_iff, `Kahle.strictDCutoff_iff,
    `Kahle.dOptimal_finite, `Kahle.dOptimal_sharp, `Kahle.printed_passes_but_suboptimal,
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
  let prefixes := #["Conjectures.Smoke.", "Samberg.", "KahleChecks.", "Kahle.", "Paw.", "JointEntropy."]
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
