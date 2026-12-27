import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Data.Nat.Prime.Defs
import Mathlib.NumberTheory.AbelSummation

/-!
# Erdős 688 · B-245, sumación de Abel entre dos extremos reales

La masa de recíprocos en (x,y] se compara con log log y − log log x.
Solo interviene la oscilación del error de la suma ponderada en [x,y].
-/

open MeasureTheory
namespace Erdos688.AbelPrime

/-- Suma de log p / p hasta el extremo real incluido. -/
noncomputable def weightedSum (X : ℝ) : ℝ :=
  ∑ p ∈ (Finset.Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)

private noncomputable def weight (p : ℕ) : ℝ :=
  if p.Prime then Real.log p / (p : ℝ) else 0

private theorem sum_weight (t : ℝ) :
    ∑ p ∈ Finset.Icc 0 ⌊t⌋₊, weight p = weightedSum t := by
  unfold weight weightedSum
  rw [← Finset.sum_filter]
  refine Finset.sum_congr ?_ fun _ _ => rfl
  ext p
  simp only [Finset.mem_filter, Finset.mem_Icc]
  exact ⟨fun ⟨⟨_, h⟩, hp⟩ => ⟨⟨hp.one_le, h⟩, hp⟩,
    fun ⟨⟨_, h⟩, hp⟩ => ⟨⟨Nat.zero_le p, h⟩, hp⟩⟩

private theorem integrable_kernel {x y : ℝ} (hx : 1 < x) :
    IntegrableOn (fun t : ℝ => t⁻¹ / Real.log t ^ 2) (Set.Icc x y) := by
  refine ContinuousOn.integrableOn_Icc fun t ht => ContinuousAt.continuousWithinAt ?_
  have ht0 := (zero_lt_one.trans (hx.trans_le ht.1)).ne'
  have hl := pow_ne_zero 2 (Real.log_pos (hx.trans_le ht.1)).ne'
  fun_prop

/-- Fórmula exacta de Abel con los dos términos de borde y el núcleo positivo. -/
theorem sum_inv_eq {x y : ℝ} (hx : 1 < x) (hxy : x ≤ y) :
    ∑ p ∈ (Finset.Ioc ⌊x⌋₊ ⌊y⌋₊).filter Nat.Prime, (p : ℝ)⁻¹ =
      (Real.log y)⁻¹ * weightedSum y - (Real.log x)⁻¹ * weightedSum x +
        ∫ t in Set.Ioc x y, t⁻¹ / Real.log t ^ 2 * weightedSum t := by
  trans ∑ p ∈ Finset.Ioc ⌊x⌋₊ ⌊y⌋₊, (Real.log p)⁻¹ * weight p
  · rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun p _ => ?_
    unfold weight
    split_ifs with hp
    · have hp' : 1 < (p : ℝ) := by exact_mod_cast hp.one_lt
      rw [← mul_div_assoc, inv_mul_cancel₀ (Real.log_pos hp').ne', one_div]
    · rw [mul_zero]
  · have hd : ∀ t ∈ Set.Icc x y, DifferentiableAt ℝ (fun t => (Real.log t)⁻¹) t :=
      fun t ht => Real.differentiableOn_inv_log.differentiableAt
        (Ioi_mem_nhds (hx.trans_le ht.1))
    have hi : IntegrableOn (deriv (fun t => (Real.log t)⁻¹)) (Set.Icc x y) := by
      simp only [Real.deriv_inv_log, neg_div]
      exact (integrable_kernel hx).neg
    rw [sum_mul_eq_sub_sub_integral_mul weight (zero_lt_one.trans hx).le hxy hd hi]
    simp only [sum_weight, Real.deriv_inv_log, neg_div, neg_mul, integral_neg, sub_neg_eq_add]

private theorem kernel_mul_log (t : ℝ) :
    t⁻¹ / Real.log t ^ 2 * Real.log t = t⁻¹ / Real.log t := by
  by_cases h : Real.log t = 0
  · simp [h]
  rw [pow_two, ← div_div, div_mul_cancel₀ _ h]

private theorem integral_shift {x y : ℝ} (hx : 1 < x) (hxy : x ≤ y) (d : ℝ) :
    IntegrableOn (fun t : ℝ => t⁻¹ / Real.log t ^ 2 * (Real.log t + d)) (Set.Ioc x y) ∧
    (∫ t in Set.Ioc x y, t⁻¹ / Real.log t ^ 2 * (Real.log t + d)) =
      (Real.log (Real.log y) - Real.log (Real.log x)) +
        ((Real.log x)⁻¹ - (Real.log y)⁻¹) * d := by
  have hk := ((integrable_kernel (y := y) hx).mono_set Set.Ioc_subset_Icc_self).mul_const d
  have hl : IntegrableOn (fun t : ℝ => t⁻¹ / Real.log t) (Set.Ioc x y) := by
    apply IntegrableOn.mono_set _ Set.Ioc_subset_Icc_self
    refine ContinuousOn.integrableOn_Icc fun t ht => ContinuousAt.continuousWithinAt ?_
    have ht0 := (zero_lt_one.trans (hx.trans_le ht.1)).ne'
    have hlog := (Real.log_pos (hx.trans_le ht.1)).ne'
    fun_prop
  simp_rw [mul_add, kernel_mul_log]
  refine ⟨hl.add hk, ?_⟩
  rw [integral_add hl hk, integral_mul_const, ← intervalIntegral.integral_of_le hxy,
    integral_inv_div_log hx (hx.trans_le hxy), ← intervalIntegral.integral_of_le hxy,
    integral_inv_div_log_sq hx (hx.trans_le hxy)]

/-- Si el resto de la suma ponderada se mantiene entre a y b, la anchura b − a
basta para controlar ambos signos del error. -/
theorem abs_sum_inv_sub_log_log_le_of_bounds {x y a b : ℝ} (hx : 1 < x) (hxy : x ≤ y)
    (h : ∀ t ∈ Set.Icc x y, weightedSum t - Real.log t ∈ Set.Icc a b) :
    |(∑ p ∈ (Finset.Ioc ⌊x⌋₊ ⌊y⌋₊).filter Nat.Prime, (p : ℝ)⁻¹) -
      (Real.log (Real.log y) - Real.log (Real.log x))| ≤ (b - a) / Real.log x := by
  have hsum (t : ℝ) (ht : t ∈ Set.Icc x y) :
      Real.log t + a ≤ weightedSum t ∧ weightedSum t ≤ Real.log t + b := by
    obtain ⟨hl, hu⟩ := h t ht
    constructor <;> linarith only [hl, hu]
  have hedge (t : ℝ) (ht : t ∈ Set.Icc x y) :
      1 + (Real.log t)⁻¹ * a ≤ (Real.log t)⁻¹ * weightedSum t ∧
      (Real.log t)⁻¹ * weightedSum t ≤ 1 + (Real.log t)⁻¹ * b := by
    have hl := Real.log_pos (hx.trans_le ht.1)
    have hpos := (inv_pos.mpr hl).le
    obtain ⟨h₁, h₂⟩ := hsum t ht
    simpa only [mul_add, inv_mul_cancel₀ hl.ne'] using
      And.intro (mul_le_mul_of_nonneg_left h₁ hpos) (mul_le_mul_of_nonneg_left h₂ hpos)
  have hi := (integrableOn_mul_sum_Icc weight (m := 0) (zero_lt_one.trans hx).le
    (integrable_kernel (y := y) hx)).mono_set Set.Ioc_subset_Icc_self
  simp only [sum_weight] at hi
  have hpos (t : ℝ) (ht : t ∈ Set.Ioc x y) : 0 ≤ t⁻¹ / Real.log t ^ 2 :=
    div_nonneg (inv_nonneg.mpr (zero_lt_one.trans (hx.trans ht.1)).le) (sq_nonneg _)
  obtain ⟨ha, ha'⟩ := integral_shift hx hxy a
  obtain ⟨hb, hb'⟩ := integral_shift hx hxy b
  have hl := setIntegral_mono_on ha hi measurableSet_Ioc fun t ht =>
    mul_le_mul_of_nonneg_left (hsum t (Set.Ioc_subset_Icc_self ht)).1 (hpos t ht)
  have hu := setIntegral_mono_on hi hb measurableSet_Ioc fun t ht =>
    mul_le_mul_of_nonneg_left (hsum t (Set.Ioc_subset_Icc_self ht)).2 (hpos t ht)
  rw [ha'] at hl
  rw [hb'] at hu
  obtain ⟨hxl, hxu⟩ := hedge x ⟨le_rfl, hxy⟩
  obtain ⟨hyl, hyu⟩ := hedge y ⟨hxy, le_rfl⟩
  rw [div_eq_mul_inv, sum_inv_eq hx hxy, abs_le]
  constructor
  · linarith only [hyl, hxu, hl]
  · linarith only [hyu, hxl, hu]

/-- Error uniforme en la masa de recíprocos de una franja móvil de primos. -/
theorem abs_sum_inv_sub_log_log_le {x y C : ℝ} (hx : 1 < x) (hxy : x ≤ y) (_hC : 0 ≤ C)
    (h : ∀ X ∈ Set.Icc x y,
      |(∑ p ∈ (Finset.Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X| ≤ C) :
    |(∑ p ∈ (Finset.Ioc ⌊x⌋₊ ⌊y⌋₊).filter Nat.Prime, (p : ℝ)⁻¹) -
      (Real.log (Real.log y) - Real.log (Real.log x))| ≤ 2 * C / Real.log x := by
  rw [two_mul, ← sub_neg_eq_add]
  exact abs_sum_inv_sub_log_log_le_of_bounds hx hxy fun t ht => abs_le.mp (h t ht)

#print axioms sum_inv_eq
#print axioms abs_sum_inv_sub_log_log_le_of_bounds
#print axioms abs_sum_inv_sub_log_log_le
end Erdos688.AbelPrime
