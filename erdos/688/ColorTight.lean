import ColorPairs
import BandLimit

/-!
# Erdős 688 · Cota asintótica para k colores

La cota de Cauchy por grupos pierde un término de diagonal y otro
de redondeo. Tras la normalización, ambos tienden a cero para cada k
fijo. Ni el umbral ni la cota dependen de la coloración o los residuos.
-/

open Filter Topology
namespace Erdos688.Color
open PrimeBridge Bands

private noncomputable def lower (k n : ℕ) : ℝ :=
  ((simpleSum n : ℝ) / n) ^ 2 - (k : ℝ) ^ 2 *
    (((smallPrimes n).length : ℝ) * (smallPrimes n).length / n +
      ((simpleSum n : ℝ) / n) / (n:ℝ) ^ ((9:ℝ) / 25))

private theorem tendsto_lower (k : ℕ) :
    Tendsto (lower k) atTop (𝓝 (Real.log (25 / 18) ^ 2)) := by
  have h₁ := tendsto_band_length_product smallPrimes_nodup smallPrimes_eq_band
    smallPrimes_nodup smallPrimes_eq_band (by norm_num) (by norm_num) (by norm_num)
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have h₂ := tendsto_simpleSum.div_atTop
    ((tendsto_rpow_atTop (by norm_num : (0:ℝ) < 9/25)).comp hn)
  have h := (tendsto_simpleSum.pow 2).sub ((h₁.add h₂).const_mul ((k:ℝ)^2))
  rw [add_zero, mul_zero, sub_zero] at h
  exact h

private theorem lower_le {k n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (χ : ℕ → Fin k) :
    lower k n ≤ (k:ℝ) * same n a χ / n := by
  let y := (n : ℝ) ^ ((9:ℝ) / 25)
  let L := ⌊(n:ℝ) / y⌋₊
  have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr (zero_lt_one.trans hn)
  have hy : 0 < y := Real.rpow_pos_of_pos hn' _
  have hL : ∀ p ∈ smallPrimes n, n / p ≤ L := by
    intro p hp
    have hh := List.mem_toFinset.mpr hp
    rw [smallPrimes_eq_band n hn, mem_band] at hh
    exact (Nat.le_floor_iff (div_nonneg hn'.le hy.le)).mpr
      (Nat.cast_div_le.trans (div_le_div_of_nonneg_left hn'.le hy hh.1.1.le))
  have hs : (simpleSum n : ℝ) ^ 2 ≤ (k:ℝ) * ((n:ℝ) * same n a χ +
      (k:ℝ) * ((n:ℝ) * pairs (smallPrimes n).length + (L:ℝ) * simpleSum n)) := by
    exact_mod_cast same_bound n L a χ hL
  have hlen : (pairs (smallPrimes n).length : ℝ) ≤
      ((smallPrimes n).length : ℝ) * (smallPrimes n).length := by
    rw [← Nat.cast_mul, Nat.cast_le, pairs]
    exact Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  have hL' : (L:ℝ) ≤ (n:ℝ) / y := Nat.floor_le (div_nonneg hn'.le hy.le)
  calc
    lower k n ≤ (k:ℝ) * ((n:ℝ) * same n a χ +
        (k:ℝ) * ((n:ℝ) * ((smallPrimes n).length * ((smallPrimes n).length:ℝ)) +
        ((n:ℝ) / y) * simpleSum n)) / (n:ℝ)^2 -
        (k:ℝ)^2 * (((smallPrimes n).length : ℝ) * (smallPrimes n).length / n +
        ((simpleSum n : ℝ) / n) / y) := by
      unfold lower
      rw [div_pow]
      refine sub_le_sub (div_le_div_of_nonneg_right (hs.trans ?_) (by positivity)) le_rfl
      gcongr
    _ = _ := by
      field_simp
      ring

/-- Todo coeficiente estrictamente inferior al cuadrado del logaritmo
    se obtiene, dividido por k, para todos los residuos y colores. -/
theorem eventually_same_gt (k : ℕ) (hk : 0 < k) {c : ℝ}
    (hc : c < Real.log (25 / 18) ^ 2) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin k),
      c / k < (same n a χ : ℝ) / n := by
  filter_upwards [eventually_gt_atTop (1:ℕ), (tendsto_lower k).eventually_const_lt hc]
    with n hn h a χ
  rw [div_lt_iff₀ (Nat.cast_pos.mpr hk), div_mul_eq_mul_div, mul_comm _ (k:ℝ)]
  exact h.trans_le (lower_le hn a χ)

theorem eventually_same_rat (k : ℕ) (hk : 0 < k) {A B : ℕ} (hB : 0 < B)
    (hc : (A:ℝ) / B < Real.log (25 / 18) ^ 2) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin k),
      A * n ≤ B * (k * same n a χ) := by
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_same_gt k hk hc] with n hn h a χ
  have hh := h a χ
  rw [div_div, div_lt_div_iff₀ (mul_pos (Nat.cast_pos.mpr hB) (Nat.cast_pos.mpr hk))
    (Nat.cast_pos.mpr hn), mul_comm _ ((B:ℝ) * k), mul_assoc] at hh
  exact_mod_cast hh.le

theorem log_small_sq_precise : 107914922 / 1000000000 < Real.log (25 / 18) ^ 2 := by
  have hlog : 32850406696 / 100000000000 < Real.log (25 / 18) := by
    rw [show (25:ℝ) / 18 = 1 + 7 / 18 by norm_num]
    have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 7/18)
    rw [← h.tsum_eq]
    refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 6) (fun k _ => by positivity))
    norm_num [Finset.sum_range_succ]
  refine lt_of_lt_of_le ?_ (pow_le_pow_left₀ (by norm_num) hlog.le 2)
  norm_num

theorem eventually_same_precise (k : ℕ) (hk : 0 < k) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin k),
      107914922 * n ≤ 1000000000 * (k * same n a χ) :=
  eventually_same_rat k hk (by decide) (by exact_mod_cast log_small_sq_precise)

theorem eventually_same_tight (k : ℕ) (hk : 0 < k) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin k),
      107913 * n ≤ 1000000 * (k * same n a χ) := by
  filter_upwards [eventually_same_precise k hk] with n h a χ
  have := h a χ
  omega

theorem log_capacity_precise : Real.log (25 / 9) < 1021651248 / 1000000000 := by
  apply (Real.log_lt_iff_lt_exp (by norm_num : (0 : ℝ) < 25 / 9)).mpr
  refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 13)
  norm_num [Finset.sum_range_succ, Nat.factorial]

theorem eventually_capacity_precise :
    ∀ᶠ n : ℕ in atTop, 1000000000 * capacity n ≤ 1021651248 * n := by
  filter_upwards [eventually_gt_atTop (0:ℕ), tendsto_capacity.eventually_lt_const
    log_capacity_precise] with n hn h
  have hh := (div_lt_div_iff₀ (Nat.cast_pos.mpr hn) (by norm_num)).mp h
  rw [mul_comm _ (1000000000:ℝ)] at hh
  exact_mod_cast hh.le

theorem eventually_capacity_tight :
    ∀ᶠ n : ℕ in atTop, 10000000 * capacity n ≤ 10216513 * n := by
  filter_upwards [eventually_capacity_precise] with n h
  omega

#print axioms eventually_same_gt
#print axioms eventually_same_rat
#print axioms eventually_same_precise
#print axioms eventually_same_tight
#print axioms eventually_capacity_precise
#print axioms eventually_capacity_tight
end Erdos688.Color
