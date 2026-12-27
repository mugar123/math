import CutEstimatePower

/-!
# Erdős 688 · Mejora de los factores constantes por el TNP cualitativo

Solo se necesita el TNP en n para el coste de los techos. El error en
la masa se controla mediante la desigualdad uniforme de CutEstimateMass.
-/

open Filter Topology
namespace Erdos688.CutEstimate
open Bands Fractional

private theorem shift_limit (K : ℝ) :
    Tendsto (fun n : ℕ => Real.exp (-1) + K / Real.log n) atTop (𝓝 (Real.exp (-1))) := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  simpa only [add_zero, Function.comp_apply] using
    ((Real.tendsto_log_atTop.comp hn).const_div_atTop K).const_add (Real.exp (-1))

private theorem cost_limit (K : ℝ) :
    Tendsto (fun n : ℕ => ((n.primeCounting : ℝ) / n) *
      ((Real.exp (-1) + K / Real.log n) * Real.log n)) atTop (𝓝 (Real.exp (-1))) := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hπ := (Asymptotics.isEquivalent_iff_tendsto_one (by
    filter_upwards [eventually_gt_atTop (1 : ℝ)] with x hx
    exact (div_pos (zero_lt_one.trans hx) (Real.log_pos hx)).ne')).mp Nat.isEquivalent_primeCounting
  have h := (hπ.comp hn).mul (shift_limit K)
  rw [one_mul] at h
  refine h.congr fun n => ?_
  change (Nat.primeCounting ⌊(n : ℝ)⌋₊ : ℝ) / (n / Real.log n) *
    (Real.exp (-1) + K / Real.log n) = _
  rw [Nat.floor_natCast, div_div_eq_mul_div]
  ring

/-- El coste de los techos añade a lo sumo 1/e al coeficiente límite. -/
theorem eventually_upper {K : ℝ} (hK : 3 + Real.log 4 + Real.exp (-1) < K) :
    ∀ᶠ n : ℕ in atTop, exponent n ≤ Real.exp (-1) + K / Real.log n := by
  have hD : Real.exp (-1) < K - (3 + Real.log 4) := by linarith only [hK]
  filter_upwards [eventually_gt_atTop (1 : ℕ), (cost_limit K).eventually_lt_const hD,
    (shift_limit K).eventually_const_lt (Real.exp_pos _)] with n hn hcost ha
  have hl := Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)
  let a := Real.exp (-1) + K / Real.log n
  apply upper_of_failure hn.le ha.le
  intro hc
  have hsub : band n a 1 ⊆ n.primesLE := fun p hp => by
    obtain ⟨⟨_, hpn⟩, hpr⟩ := (mem_primes n p a).mp hp
    exact Nat.mem_primesLE.mpr ⟨hpn, hpr⟩
  have hcard := (Finset.card_le_card hsub).trans (Nat.primesLE_card_eq_primeCounting n).le
  have hcost' := (mul_le_mul_of_nonneg_right
    (div_le_div_of_nonneg_right (Nat.cast_le (α := ℝ) |>.mpr hcard) (Nat.cast_nonneg n))
      (mul_pos ha hl).le).trans_lt hcost
  have hub := covered_bound hn ha hc
  rw [add_sub_cancel_left, div_mul_cancel₀ _ hl.ne'] at hub
  dsimp only [a] at hcost'
  linarith only [hub, hcost']

/-- En la otra dirección basta la masa, sin coste de redondeo. -/
theorem eventually_lower {K : ℝ} (hK : 3 + Real.log 4 < K) :
    ∀ᶠ n : ℕ in atTop, Real.exp (-1) - K / Real.log n < exponent n := by
  have ht := shift_limit (-K)
  simp only [neg_div, ← sub_eq_add_neg] at ht
  have he := Real.exp_pos (-1)
  have he1 : Real.exp (-1) < 1 := Real.exp_lt_one_iff.mpr (by norm_num)
  filter_upwards [eventually_gt_atTop (1 : ℕ), ht.eventually_const_lt he,
    ht.eventually_lt_const he1,
    (ht.mul_const K).eventually_const_lt (mul_lt_mul_of_pos_left hK he)]
    with n hn ha ha1 htest
  have hl := Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)
  refine below hn (uniform_test hn ha ha1.le ?_)
  rw [sub_sub_cancel, mul_left_comm, div_mul_cancel₀ _ hl.ne']
  exact htest.le

/-- Una pareja numérica para aplicar las comparaciones al primo eliminado. -/
theorem eventually_power :
    ∀ᶠ n : ℕ in atTop,
      Real.exp (-(4387 / 1000)) * (n : ℝ) ^ Real.exp (-1) ≤ (n : ℝ) ^ exponent n ∧
      (n : ℝ) ^ exponent n ≤ Real.exp (4755 / 1000) * (n : ℝ) ^ Real.exp (-1) := by
  have hl : 3 + Real.log 4 < 4387 / 1000 := by
    rw [Real.log_four_eq]
    linarith only [Real.log_two_lt_d9]
  have hu : 3 + Real.log 4 + Real.exp (-1) < 4755 / 1000 := by
    linarith only [hl, Real.exp_neg_one_lt_d9]
  filter_upwards [eventually_gt_atTop (1 : ℕ), eventually_lower hl, eventually_upper hu]
    with n hn h₁ h₂
  exact ⟨power_lower_of hn h₁.le, power_upper_of hn h₂⟩

#print axioms eventually_upper
#print axioms eventually_lower
#print axioms eventually_power

end Erdos688.CutEstimate
