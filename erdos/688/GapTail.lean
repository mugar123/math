import GapRange

/-!
# Muchos primos disponibles en el corte fraccionario

Para acotar el peso de una posición basta la masa de una franja
superior fija. No hace falta la fórmula asintótica de π(n).
-/

open Filter Topology
namespace Erdos688.Gap
open Bands Fractional Finset Sync

theorem power_small {t : ℝ} (ht : t < 0) :
    Tendsto (fun n : ℕ => (n:ℝ)^t) atTop (𝓝 0) := by
  simpa only [neg_neg,Function.comp_def] using
    (tendsto_rpow_neg_atTop (neg_pos.mpr ht)).comp
      (tendsto_natCast_atTop_atTop (R := ℝ))

theorem band_mass_card (n : ℕ) (u v : ℝ) :
    (n:ℝ)^u * weight (band n u v) ≤ ((band n u v).card:ℝ) := by
  calc
    _ = ∑ p ∈ band n u v, (n:ℝ)^u * (p:ℝ)⁻¹ := by rw [weight,mul_sum]
    _ ≤ ∑ _p ∈ band n u v, (1:ℝ) := by
      refine sum_le_sum fun p hp => ?_
      obtain ⟨⟨hl,_⟩,hpr⟩ := (mem_band ..).mp hp
      rw [← div_eq_mul_inv]
      exact (div_le_one (Nat.cast_pos.mpr hpr.pos)).mpr hl.le
    _ = _ := by simp

theorem tail_size {η : ℝ} (he : 0 < η) (he' : η < 1) :
    ∀ᶠ n : ℕ in atTop, 1 ≤ ((band n (exponent n) 1).card:ℝ) * (n:ℝ)^(η-1) := by
  let u := 1-η/2
  have hu : Real.exp (-1) < u := by unfold u; linarith only [exp_range.2,he']
  have hu' : u < 1 := by unfold u; linarith
  have hu0 := (Real.exp_pos _).trans hu
  have hl := Real.log_pos ((one_lt_div hu0).mpr hu')
  have ht := (power_small (show -η/2 < 0 by linarith)).eventually_lt_const (half_pos hl)
  filter_upwards [eventually_gt_atTop (0:ℕ),at_most hu hu',ht,
    eventually_band_mass hu0 hu' (half_pos hl).le (half_lt_self hl)] with n hn hd hs hm
  have hn' := Nat.cast_pos (α := ℝ) |>.mpr hn
  have hcard := card_le_card (band_inside (n := n) hn hd le_rfl (v := 1))
  have hb : (n:ℝ)^(-η/2) ≤ weight (band n u 1) := hs.le.trans hm
  have hh : (n:ℝ)^u * (n:ℝ)^(-η/2) ≤ ((band n (exponent n) 1).card:ℝ) :=
    (mul_le_mul_of_nonneg_left hb (by positivity)).trans
      ((band_mass_card ..).trans (Nat.cast_le.mpr hcard))
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hh (show 0 ≤ (n:ℝ)^(η-1) by positivity))
  rw [← Real.rpow_add hn', ← Real.rpow_add hn',
    show u + -η/2 + (η-1) = 0 by unfold u; ring,Real.rpow_zero]

#print axioms power_small
#print axioms band_mass_card
#print axioms tail_size

end Erdos688.Gap
