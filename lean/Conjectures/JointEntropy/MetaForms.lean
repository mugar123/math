import Conjectures.JointEntropy.MetaCCR

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Transformation of the quadratic moments. -/
variable {a : ℝ} (ha : 0 < a) (b : ℝ)
variable {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain)

theorem lift_formXX :
    formXX (lift ha b u) (fun i => lift_domain ha b (h i)) =
      a⁻¹^2 * formXX u h := by
  unfold formXX
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  unfold lift
  rw [lift_xKet ha b (h i), LinearIsometryEquiv.norm_map, norm_smul, Complex.norm_real,
    Real.norm_eq_abs, mul_pow, sq_abs]

theorem lift_formPP :
    formPP (lift ha b u) (fun i => lift_domain ha b (h i)) =
      b^2 * formXX u h + 2*a*b * u.symMoment h + a^2 * formPP u h := by
  simp only [formPP, formXX, Ensemble.symMoment, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  unfold lift
  rw [lift_pKet ha b (h i), LinearIsometryEquiv.norm_map, norm_add_sq (𝕜 := ℂ),
    norm_smul, norm_smul, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
    Real.norm_eq_abs, mul_pow, mul_pow, sq_abs, sq_abs, inner_smul_left,
    inner_smul_right, Complex.conj_ofReal, RCLike.re_to_complex,
    Complex.re_ofReal_mul, Complex.re_ofReal_mul]
  ring


theorem lift_formXP :
    (lift ha b u).symMoment (fun i => lift_domain ha b (h i)) =
      a⁻¹*b * formXX u h + u.symMoment h := by
  simp only [formXX, Ensemble.symMoment, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  unfold lift
  rw [lift_xKet ha b (h i), lift_pKet ha b (h i), LinearIsometryEquiv.inner_map_map,
    inner_smul_left, inner_add_right, inner_smul_right, inner_smul_right, Complex.conj_ofReal,
    Complex.re_ofReal_mul, Complex.add_re, Complex.re_ofReal_mul, Complex.re_ofReal_mul]
  have he : (⟪(h i).xKet,(h i).xKet⟫_ℂ).re = ‖(h i).xKet‖^2 :=
    inner_self_eq_norm_sq (𝕜 := ℂ) _
  rw [he, mul_add, inv_mul_cancel_left₀ ha.ne', mul_assoc]

theorem oscillator_lift (ht : u.tr = 1) :
    oscillatorLoss (lift ha b u) (fun i => lift_domain ha b (h i)) =
      a⁻¹^2 * formXX u h + (b^2 * formXX u h + 2*a*b * u.symMoment h + a^2 * formPP u h) - 1 := by
  erw [oscillator_sum _ _ ((lift_trace ha b u).trans ht), lift_formXX ha b u h, lift_formPP ha b u h]

/-- A trace-one ensemble cannot have zero mean-square position. -/
theorem formXX_pos (ht : u.tr = 1) : 0 < formXX u h := by
  have hn : 0 ≤ formXX u h := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have hp : 0 ≤ formPP u h := Finset.sum_nonneg fun _ _ => sq_nonneg _
  by_contra! hle
  have hz := le_antisymm hle hn
  let c := √((formPP u h + 1)⁻¹)
  have hc : 0 < c := by unfold c; positivity
  have hh := oscillator_nonneg (lift hc 0 u) (fun i => lift_domain hc 0 (h i))
  have hs : c^2 = (formPP u h + 1)⁻¹ := Real.sq_sqrt (by positivity)
  rw [oscillator_lift hc 0 u h ht, hz, hs] at hh
  have hp' : 0 < formPP u h + 1 := by positivity
  simp only [zero_mul, mul_zero, zero_add] at hh
  field_simp at hh
  linarith

def formDet := formXX u h * formPP u h - (u.symMoment h)^2

/-- Choose the scaling and shear so that X has variance 1/2 and the
mixed quadratic moment vanishes. The excess is exactly 2(d - 1/4). -/
theorem oscillator_reduce (ht : u.tr = 1) :
    ∃ (c d : ℝ) (hc : 0 < c),
      oscillatorLoss (lift hc d u) (fun i => lift_domain hc d (h i)) =
        2*(formDet u h - 1/4) := by
  have hx := formXX_pos u h ht
  let c := √(2*formXX u h)
  let d := -c * u.symMoment h / formXX u h
  have hc : 0 < c := by unfold c; positivity
  have hc2 : c^2 = 2*formXX u h := Real.sq_sqrt (by positivity)
  refine ⟨c,d,hc,?_⟩
  rw [oscillator_lift hc d u h ht]
  have h₁ : c⁻¹^2 * formXX u h = 1/2 := by rw [inv_pow,hc2]; field_simp
  have h₂ : d^2 * formXX u h + 2*c*d*u.symMoment h = -2*(u.symMoment h)^2 := by
    unfold d
    field_simp
    linear_combination -(u.symMoment h)^2 * hc2
  rw [h₁,h₂,hc2,formDet]
  ring

/-- Schrödinger–Robertson for the two uncentered quadratic forms.
To evaluate centered moments first translate the ensemble. -/
theorem form_determinant_bound (ht : u.tr = 1) : 1/4 ≤ formDet u h := by
  obtain ⟨c,d,hc,he⟩ := oscillator_reduce u h ht
  have hn := oscillator_nonneg (lift hc d u) (fun i => lift_domain hc d (h i))
  rw [he] at hn
  linarith

end JointEntropy.Cov
