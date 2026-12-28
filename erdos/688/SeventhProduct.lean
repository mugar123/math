import SeventhCompletion
import PrimeMass
import AbelPrime

/-!
# Erdős 688 · Coste de los primos que faltan en una fila

La suma de 1/(q−1) es como mucho la masa de recíprocos más 1/k.
La suma telescópica y la fórmula de Abel dan una cota uniforme,
incluso si el extremo superior depende de la fila.
-/

namespace Erdos688.Seventh
open Finset Local

private theorem telescoping {k p : ℕ} (h : k ≤ p) :
    (∑ q ∈ Ioc k p, (((q:ℝ)-1)⁻¹ - (q:ℝ)⁻¹)) + (p:ℝ)⁻¹ = (k:ℝ)⁻¹ := by
  induction p, h using Nat.le_induction with
  | base => simp
  | succ p hp ih =>
    rw [sum_Ioc_succ_top hp, Nat.cast_add, Nat.cast_one, add_sub_cancel_right]
    linarith only [ih]

theorem toll_upper {k p : ℕ} (hk : 1 < k) (h : k ≤ p) :
    toll (mods p k) ≤ Real.log (Real.log p) - Real.log (Real.log k) + 7 / Real.log k := by
  have hk' : (1:ℝ) < k := by exact_mod_cast hk
  have hl := Real.log_pos hk'
  have ha := AbelPrime.abs_sum_inv_sub_log_log_le hk' (Nat.cast_le.mpr h)
    (show (0:ℝ) ≤ 3 by norm_num) (fun _ ht => PrimeMass.mertens_explicit (hk'.le.trans ht.1))
  rw [Nat.floor_natCast, Nat.floor_natCast] at ha
  have hu : (∑ q ∈ mods p k, (((q:ℝ)-1)⁻¹ - (q:ℝ)⁻¹)) ≤ (k:ℝ)⁻¹ := by
    refine (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) ?_).trans ?_
    · intro q hq _
      have hq' : (1:ℝ) < q := by exact_mod_cast (hk.trans (mem_Ioc.mp hq).1)
      apply sub_nonneg.mpr
      rw [← one_div, ← one_div]
      exact one_div_le_one_div_of_le (sub_pos.mpr hq') (by linarith)
    · exact (le_add_of_nonneg_right (by positivity : 0 ≤ (p:ℝ)⁻¹)).trans (telescoping h).le
  have hi : (k:ℝ)⁻¹ ≤ 1 / Real.log k := by
    rw [← one_div]
    refine one_div_le_one_div_of_le hl ?_
    linarith only [Real.log_le_sub_one_of_pos (zero_lt_one.trans hk')]
  rw [sum_sub_distrib] at hu
  unfold toll
  unfold mods at hu ⊢
  have he : 7 / Real.log k = 2*3 / Real.log k + 1 / Real.log k := by ring
  linarith only [hu, (abs_le.mp ha).2, hi, he]

noncomputable def eta : ℝ := 1/10000000
noncomputable def cap : ℝ := 6/7+1/1000000
noncomputable def ratio (S : ℝ) (p : ℕ) := max 1 (3 * Real.log p / (2*S))

theorem eta_pos : 0 < eta := by norm_num [eta]
theorem cap_pos : 0 < cap := by norm_num [cap]
theorem ratio_one (S : ℝ) (p : ℕ) : 1 ≤ ratio S p := le_max_left _ _

/-- El parámetro S será log n − log p. En el cubo m = N³ el corte es k = N². -/
theorem inverse_product {S : ℝ} {k : ℕ} (p : ℕ)
    (hk : 1 < k) (hs : 0 < S)
    (hb : 7 / Real.log k ≤ Real.log (1+eta))
    (hscale : 2*S ≤ 3 * Real.log k * (1+eta)) :
    Real.exp (toll (mods p k)) ≤ (1+eta)^2 * ratio S p := by
  have hk' : (1:ℝ) < k := by exact_mod_cast hk
  have hl := Real.log_pos hk'
  have he := eta_pos
  have hr := ratio_one S p
  rcases le_total k p with h | h
  · have hp' : (1:ℝ) < p := hk'.trans_le (Nat.cast_le.mpr h)
    have hu := (toll_upper hk h).trans (add_le_add_right hb _)
    have hm : Real.log p / Real.log k ≤ (1+eta) * ratio S p := by
      have hq : 3 * Real.log p / (2*S) ≤ ratio S p := le_max_right _ _
      have hq' := (div_le_iff₀ (by positivity : 0 < 2*S)).mp hq
      apply (div_le_iff₀ hl).mpr
      linarith only [hq', mul_le_mul_of_nonneg_left hscale
        (by linarith only [hr] : 0 ≤ ratio S p)]
    refine (Real.exp_le_exp.mpr hu).trans ?_
    rw [Real.exp_add, Real.exp_sub, Real.exp_log (Real.log_pos hp'), Real.exp_log hl,
      Real.exp_log (by linarith only [he] : 0 < 1+eta)]
    exact (mul_le_mul_of_nonneg_right hm (by linarith only [he] : 0 ≤ 1+eta)).trans
      (le_of_eq (by ring))
  · have hempty : mods p k = ∅ := by
      apply eq_empty_of_forall_notMem
      intro q hq
      obtain ⟨hlq,huq⟩ := mem_Ioc.mp (mem_filter.mp hq).1
      omega
    rw [hempty,toll,sum_empty,Real.exp_zero]
    exact one_le_mul_of_one_le_of_one_le (one_le_pow₀ (by linarith only [he])) hr

#print axioms toll_upper
#print axioms eta_pos
#print axioms cap_pos
#print axioms ratio_one
#print axioms inverse_product
end Erdos688.Seventh
