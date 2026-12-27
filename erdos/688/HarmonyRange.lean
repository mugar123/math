import HarmonyTarget

/-!
# Límite del factor 2/5 en un solo tramo equilibrado

Incluso si se anulara la recompensa, el corte obtenido solo con este
factor quedaría por encima de 0,36 cuando el tramo empieza en 0,36 o más.
-/

namespace Erdos688.Harmony
open Finset Sync Bands Redundancy First Filter Topology

theorem value_nonneg (n : ℕ) (X Y T : Finset ℕ) (a : ℕ → ℕ) :
    0 ≤ value n X Y T a := by
  unfold value Recover.pay
  apply sum_nonneg
  intro i _
  exact mul_nonneg (le_max_right _ _) (Nat.cast_nonneg _)

theorem margin_cap {u j z v ρ : ℝ} (h : Balanced u j z v)
    (ht : Margin u j z v ρ) : ρ ≤ target u z v := by
  by_contra! hρ
  obtain ⟨w,hw,hw'⟩ := exists_between hρ
  obtain ⟨n,hc,hn⟩ := ((ht w hw').and (eventually_ge_atTop (1:ℕ))).exists
  have hn' : 0 < (n:ℝ) := by exact_mod_cast (show 0 < n from hn)
  have he := (ceiling_iff (fun p hp => (prime_mem n z v p hp).pos)
      (separate_top hn h)).mp hc (fun _ => 0)
  exact (mul_neg_of_pos_of_neg hn' (sub_neg.mpr hw)).not_ge
      ((value_nonneg _ _ _ _ _).trans he)

theorem span_cap {u z v : ℝ} (hs : Span u z v) (hu : 9/25 ≤ u) :
    target u z v < 11/400 := by
  have hz := hs.pos.trans hs.low
  have hv := hz.trans hs.high
  have he : Real.log (z/u) + Real.log (v/z) = Real.log (v/u) := by
    rw [← Real.log_mul (by positivity) (by positivity)]
    congr 1
    field_simp [hs.pos.ne']
  have hl := Real.log_pos ((one_lt_div hs.pos).mpr (hs.low.trans hs.high))
  have hr : Real.log (v/u) < 33/100 := by
    apply (Real.log_lt_iff_lt_exp (div_pos hv hs.pos)).mpr
    refine lt_of_le_of_lt (show v/u ≤ 25/18 by
      rw [div_le_iff₀ hs.pos]; linarith only [hu, hs.top]) ?_
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 6)
    norm_num [sum_range_succ, Nat.factorial]
  have hs' := pow_lt_pow_left₀ hr hl.le (show (2:ℕ) ≠ 0 by decide)
  rw [← he] at hs'
  unfold target
  nlinarith only [hs', sq_nonneg (Real.log (z/u) - Real.log (v/z))]

theorem cut_above36 {u j z v ρ : ℝ} (h : Balanced u j z v)
    (hu : 9/25 ≤ u) (ht : Margin u j z v ρ) :
    3638/10000 < cut (2*ρ/5) := by
  have hf : ρ < 11/400 := (margin_cap h ht).trans_lt (span_cap h.total hu)
  have he : 989/1000 < Real.exp (-(2*ρ/5)) := by
    linarith only [hf, Real.add_one_le_exp (-(2*ρ/5))]
  rw [cut, sub_eq_add_neg, Real.exp_add, Real.exp_neg, inv_mul_eq_div]
  exact (lt_div_iff₀ (Real.exp_pos _)).mpr (by linarith only [he, Real.exp_one_lt_d9])

#print axioms value_nonneg
#print axioms margin_cap
#print axioms span_cap
#print axioms cut_above36
end Erdos688.Harmony
