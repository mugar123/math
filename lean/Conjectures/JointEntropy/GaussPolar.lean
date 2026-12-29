import Conjectures.JointEntropy.HighPolar
import Mathlib.Analysis.SpecialFunctions.PolarCoord
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals

/-!
# Squared radius and angle under the vacuum Gaussian

The law of (x²+p², arg(x+ip)) is the product of the rate-one
exponential distribution and normalized Lebesgue measure on (-π,π].
The endpoint convention agrees with the principal argument.
-/

open MeasureTheory Real Set
open scoped ENNReal
noncomputable section
namespace JointEntropy.GaussPolar
open High (R angle R_nonneg)

def vacuumLaw : Measure (ℝ × ℝ) :=
  volume.withDensity (fun z => ENNReal.ofReal (gauss z))

def radialLaw : Measure ℝ :=
  (volume.restrict (Ioi 0)).withDensity (fun r => ENNReal.ofReal (exp (-r)))

def angleLaw : Measure ℝ :=
  ENNReal.ofReal ((2*π)⁻¹) • (volume.restrict (Ioc (-π) π))

instance vacuum_probability : IsProbabilityMeasure vacuumLaw where
  measure_univ := by
    rw [vacuumLaw, withDensity_apply _ MeasurableSet.univ, Measure.restrict_univ,
      ← ofReal_integral_eq_lintegral_ofReal gauss_integrable (ae_of_all _ fun z => (gauss_pos z).le),
      gauss_integral, ENNReal.ofReal_one]

instance radial_probability : IsProbabilityMeasure radialLaw where
  measure_univ := by
    rw [radialLaw, withDensity_apply _ MeasurableSet.univ, Measure.restrict_univ,
      ← ofReal_integral_eq_lintegral_ofReal (integrableOn_exp_neg_Ioi 0)
        (ae_of_all _ fun r => (exp_pos (-r)).le), integral_exp_neg_Ioi_zero, ENNReal.ofReal_one]

instance angle_probability : IsProbabilityMeasure angleLaw where
  measure_univ := by
    rw [angleLaw, Measure.smul_apply, Measure.restrict_apply_univ, smul_eq_mul, volume_Ioc,
      show π - -π = 2*π by ring, ← ENNReal.ofReal_mul (by positivity),
      inv_mul_cancel₀ (by positivity), ENNReal.ofReal_one]

theorem measurable_R : Measurable R := by unfold R; fun_prop

theorem measurable_angle : Measurable angle :=
  Complex.measurable_arg.comp (show Measurable (fun z : ℝ × ℝ =>
    (z.1 : ℂ) + Complex.I*z.2) by fun_prop)

theorem measurable_pair : Measurable (fun z => (R z, angle z)) :=
  measurable_R.prodMk measurable_angle

theorem vacuum_integral (F : ℝ × ℝ → ℝ) :
    (∫ z, F z ∂vacuumLaw) = ∫ z, gauss z * F z := by
  rw [vacuumLaw, integral_withDensity_eq_integral_toReal_smul (by unfold gauss; fun_prop)
    (ae_of_all _ fun _ => ENNReal.ofReal_lt_top)]
  simp only [ENNReal.toReal_ofReal (gauss_pos _).le, smul_eq_mul]

theorem radial_integral (F : ℝ → ℝ) :
    (∫ r, F r ∂radialLaw) = ∫ r in Ioi (0 : ℝ), exp (-r) * F r := by
  rw [radialLaw, integral_withDensity_eq_integral_toReal_smul (by fun_prop)
    (ae_of_all _ fun _ => ENNReal.ofReal_lt_top)]
  simp only [ENNReal.toReal_ofReal (exp_pos _).le, smul_eq_mul]

theorem angle_integral (F : ℝ → ℝ) :
    (∫ θ, F θ ∂angleLaw) = (2*π)⁻¹ * ∫ θ in -π..π, F θ := by
  rw [angleLaw, integral_smul_measure, ENNReal.toReal_ofReal (by positivity), smul_eq_mul,
    intervalIntegral.integral_of_le (by linarith [pi_pos] : -π ≤ π)]

theorem polar_fst (z : ℝ × ℝ) : (polarCoord z).1^2 = R z :=
  sq_sqrt (R_nonneg _)

theorem polar_snd (z : ℝ × ℝ) : (polarCoord z).2 = angle z := by
  change Complex.arg (Complex.equivRealProd.symm z) = _
  rw [Complex.equivRealProd_symm_apply, mul_comm, angle]

theorem R_symm {q : ℝ × ℝ} (hq : q ∈ polarCoord.target) :
    R (polarCoord.symm q) = q.1^2 := by
  rw [← polar_fst, polarCoord.right_inv hq]

theorem angle_symm {q : ℝ × ℝ} (hq : q ∈ polarCoord.target) :
    angle (polarCoord.symm q) = q.2 := by
  rw [← polar_snd, polarCoord.right_inv hq]

private theorem radial_substitution (F : ℝ → ℝ) :
    (∫ r in Ioi (0 : ℝ), (2*r) * (exp (-(r^2)) * F (r^2))) =
      ∫ y in Ioi (0 : ℝ), exp (-y) * F y := by
  simpa only [show (2:ℝ)-1 = 1 by norm_num, rpow_one, rpow_two, smul_eq_mul] using
    (integral_comp_rpow_Ioi_of_pos (g := fun y => exp (-y) * F y) (by norm_num : (0:ℝ) < 2))

/-- The polar Jacobian is r. The substitution R = r² accounts for the
factor of two in the angular normalization. -/
theorem expectation (F G : ℝ → ℝ) :
    (∫ z, F (R z) * G (angle z) ∂vacuumLaw) =
      (∫ r, F r ∂radialLaw) * (∫ θ, G θ ∂angleLaw) := by
  rw [vacuum_integral, radial_integral, angle_integral, ← radial_substitution,
    intervalIntegral.integral_of_le (by linarith [pi_pos] : -π ≤ π), integral_Ioc_eq_integral_Ioo,
    ← integral_const_mul, ← setIntegral_prod_mul, ← integral_comp_polarCoord_symm]
  rw [Measure.volume_eq_prod]
  apply setIntegral_congr_fun polarCoord.open_target.measurableSet
  intro q hq
  change q.1 • (exp (-(R (polarCoord.symm q))) / π *
    (F (R (polarCoord.symm q)) * G (angle (polarCoord.symm q)))) = _
  rw [R_symm hq, angle_symm hq, smul_eq_mul]
  field_simp

theorem rectangle {s t : Set ℝ} (hs : MeasurableSet s) (ht : MeasurableSet t) :
    vacuumLaw (R ⁻¹' s ∩ angle ⁻¹' t) = radialLaw s * angleLaw t := by
  have ha := expectation (s.indicator 1) (t.indicator 1)
  have he : (fun z => s.indicator (1 : ℝ → ℝ) (R z) * t.indicator (1 : ℝ → ℝ) (angle z)) =
      (R ⁻¹' s ∩ angle ⁻¹' t).indicator 1 := by
    funext z
    by_cases h₁ : R z ∈ s <;> by_cases h₂ : angle z ∈ t <;> simp [h₁,h₂]
  rw [he, integral_indicator_one ((measurable_R hs).inter (measurable_angle ht)),
    integral_indicator_one hs, integral_indicator_one ht] at ha
  apply (ENNReal.toReal_eq_toReal_iff' (measure_ne_top _ _) (by finiteness)).mp
  rw [ENNReal.toReal_mul]
  exact ha

/-- Full equality of probability measures on the radial-angular plane. -/
theorem joint_law : vacuumLaw.map (fun z => (R z, angle z)) = radialLaw.prod angleLaw := by
  symm
  apply Measure.prod_eq
  intro s t hs ht
  rw [Measure.map_apply measurable_pair (hs.prod ht)]
  exact rectangle hs ht

theorem radial_law : vacuumLaw.map R = radialLaw := by
  have h := congrArg (Measure.map Prod.fst) joint_law
  rw [Measure.map_map measurable_fst measurable_pair, Measure.map_fst_prod,
    measure_univ, one_smul] at h
  exact h

theorem angular_law : vacuumLaw.map angle = angleLaw := by
  have h := congrArg (Measure.map Prod.snd) joint_law
  rw [Measure.map_map measurable_snd measurable_pair, Measure.map_snd_prod,
    measure_univ, one_smul] at h
  exact h

/-- Event formulation of independence for all Borel sets. -/
theorem independent {s t : Set ℝ} (hs : MeasurableSet s) (ht : MeasurableSet t) :
    vacuumLaw (R ⁻¹' s ∩ angle ⁻¹' t) = vacuumLaw (R ⁻¹' s) * vacuumLaw (angle ⁻¹' t) := by
  rw [rectangle hs ht, ← Measure.map_apply measurable_R hs,
    ← Measure.map_apply measurable_angle ht, radial_law, angular_law]

theorem independent_map : vacuumLaw.map (fun z => (R z, angle z)) =
    (vacuumLaw.map R).prod (vacuumLaw.map angle) := by
  rw [joint_law, radial_law, angular_law]











end JointEntropy.GaussPolar
