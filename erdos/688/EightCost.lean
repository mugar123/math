import EightRows

/-!
# Coste de retirar un conjunto de etiquetas

La pérdida en la cuenta de pares orientados no supera 6n/5 veces
la masa recíproca de las etiquetas que se retiran.
-/
open Filter Topology
namespace Erdos688.Eight
open Finset Energy Window PrimeBridge Bands Stair Sync

theorem pair_cost {n p q : ℕ} (a : ℕ → ℕ) (hp : p.Prime) (hq : q ∈ mates n p) :
    (∑ m ∈ interval n, off (hit a m) p q) ≤ 2*(n:ℝ)*(p:ℝ)⁻¹*(q:ℝ)⁻¹ := by
  obtain ⟨hb,hl⟩ := mem_filter.mp hq
  have hq' := ((mem_band ..).mp hb).2
  by_cases he : p=q
  · simp only [off,he,ite_true,sum_const_zero]
    positivity
  have h := (abs_le.mp (off_row n a p q hp hq')).2
  simp only [off,he,ite_false] at h ⊢
  have hh : 1 ≤ (n:ℝ)*((p:ℝ)⁻¹*(q:ℝ)⁻¹) := by
    have hu : 0 < (p:ℝ)*q := by exact_mod_cast Nat.mul_pos hp.pos hq'.pos
    rw [← mul_inv,← div_eq_mul_inv,one_le_div hu]
    exact_mod_cast hl
  linarith only [h,hh]

theorem fan_cost {n : ℕ} (a : ℕ → ℕ) (p : ℕ) (hn : 1 < n)
    (hw : weight (band n (9/25) (16/25)) ≤ 3/5) :
    (∑ m ∈ interval n, (fan n a m p:ℝ)) ≤ 6/5*n*(p:ℝ)⁻¹ := by
  by_cases hp : p.Prime
  · have hs := sum_le_sum (s:=interval n) (fun m _ => fan_off a m p hn)
    rw [sum_comm (s:=interval n)] at hs
    have he := hs.trans (sum_le_sum (fun _ hq => pair_cost a hp hq))
    rw [← mul_sum] at he
    have hu := (weight_mono (show mates n p ⊆ band n (9/25) (16/25)
      from filter_subset _ _)).trans hw
    exact he.trans ((mul_le_mul_of_nonneg_left hu
      (show 0 ≤ 2*(n:ℝ)*(p:ℝ)⁻¹ by positivity)).trans (le_of_eq (by ring)))
  have he (m : ℕ) : fan n a m p = 0 := by
    apply card_eq_zero.mpr
    refine eq_empty_of_forall_notMem fun e he => ?_
    obtain ⟨hl,rfl⟩ := mem_filter.mp he
    exact hp ((prime_iff_isPrime _).mpr (mem_labels.mp (link_info hn hl).1).1.1.1)
  simp only [he,Nat.cast_zero,sum_const_zero]
  positivity

theorem band_budget :
    ∀ᶠ n : ℕ in atTop, weight (band n (9/25) (16/25)) ≤ 3/5 := by
  have he : Real.log ((16/25)/(9/25)) < 3/5 := by
    apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < (16/25)/(9/25))).mpr
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 5)
    norm_num [sum_range_succ,Nat.factorial]
  exact (eventually_band_mass_lt (by norm_num) (by norm_num) he).mono fun _ h => h.le

theorem bill_cost :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E : Finset ℕ),
      ((∑ m ∈ interval n, bill n a E m:ℕ):ℝ) ≤ 6/5*n*weight E := by
  filter_upwards [eventually_gt_atTop (1:ℕ),band_budget] with n hn hw a E
  unfold bill weight
  rw [sum_comm]
  push_cast
  rw [mul_sum]
  exact sum_le_sum fun p _ => fan_cost a p hn hw

theorem bill_small :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E : Finset ℕ), weight E ≤ 1/5000 →
      100000*(∑ m ∈ interval n, bill n a E m) ≤ 24*n := by
  filter_upwards [bill_cost] with n h a E he
  have hb := (h a E).trans (mul_le_mul_of_nonneg_left he (by positivity))
  have hr : 100000*((∑ m ∈ interval n, bill n a E m:ℕ):ℝ) ≤ 24*(n:ℝ) := by
    linarith only [hb]
  exact_mod_cast hr

#print axioms pair_cost
#print axioms fan_cost
#print axioms band_budget
#print axioms bill_cost
#print axioms bill_small
end Erdos688.Eight
