import JointSupport
import MomentPrimes

/-!
# Escalas uniformes para el soporte de las colisiones
-/
open Filter Topology
namespace Erdos688.Sync
open Finset Window Redundancy Energy PrimeBridge Bands

theorem band_card_power (n : ℕ) {c v : ℝ} {S : Finset ℕ} (h : S ⊆ band n c v) :
    (S.card:ℝ) ≤ (n:ℝ)^v := by
  refine le_trans ?_ (Nat.floor_le (Real.rpow_nonneg (Nat.cast_nonneg n) v))
  apply Nat.cast_le.mpr
  have he := card_le_card (h.trans (filter_subset _ _))
  rw [Nat.card_Ioc] at he
  exact he.trans (Nat.sub_le _ _)

theorem weight_two :
    ∀ᶠ n : ℕ in atTop, weight (band n (9/25) 1) ≤ 2 := by
  have hx : Real.log ((1:ℝ)/(9/25)) < 2 := by
    rw [show (1:ℝ)/(9/25)=25/9 by norm_num]
    linarith [log_capacity_lt]
  exact ((tendsto_band_mass (u:=9/25) (v:=1) (by norm_num) (by norm_num)).eventually_lt_const
    hx).mono fun _ h => h.le

theorem diag_small {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, diag (band n (9/25) 1) ≤ ε := by
  have h := (tendsto_rpow_atTop (show (0:ℝ)<9/25 by norm_num)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [h.eventually (eventually_ge_atTop (2/ε)),weight_two,
    eventually_gt_atTop (0:ℕ)] with n hn hw hn'
  let u := (n:ℝ)^((9:ℝ)/25)
  let S := band n (9/25) 1
  have hu : 0 < u := by unfold u; positivity
  have hf : diag S ≤ u⁻¹ * weight S := by
    unfold diag weight
    rw [mul_sum]
    apply sum_le_sum
    intro p hp
    rw [sq]
    exact mul_le_mul_of_nonneg_right
      (by simpa only [one_div] using one_div_le_one_div_of_le hu ((mem_band ..).mp hp).1.1.le)
      (by positivity)
  refine hf.trans ((mul_le_mul_of_nonneg_left hw (inv_nonneg.mpr hu.le)).trans ?_)
  rw [inv_mul_eq_div,div_le_iff₀ hu,mul_comm ε]
  exact (div_le_iff₀ he).mp hn

theorem product_small {x b ε : ℝ} (hxb : x+b < 1) (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^x * (n:ℝ)^b ≤ ε*n := by
  have h := (tendsto_rpow_atTop (show 0 < 1-(x+b) by linarith)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [h.eventually (eventually_ge_atTop (1/ε)),eventually_gt_atTop (0:ℕ)]
    with n hi hn
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  change 1/ε ≤ (n:ℝ)^(1-(x+b)) at hi
  rw [Real.rpow_sub hn', Real.rpow_one] at hi
  rw [← Real.rpow_add hn',mul_comm ε]
  have hl := (div_le_div_iff₀ he (Real.rpow_pos_of_pos hn' _)).mp hi
  rwa [one_mul] at hl

theorem scale_support {n : ℕ} {x b z u : ℝ} (hn : 0 < n)
    (h : (z*(n:ℝ))^6 ≤ u*(2*((n:ℝ)^x)^3)^2*(5*((n:ℝ)^b)^2)^3) :
    z^6*(n:ℝ)^(6*(1-x-b)) ≤ 500*u := by
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  have hp : 0 < (n:ℝ)^(6*x+6*b) := Real.rpow_pos_of_pos hn' _
  apply (mul_le_mul_iff_left₀ hp).mp
  calc
    _ = (z*(n:ℝ))^6 := by
      rw [mul_assoc, ← Real.rpow_add hn', show 6*(1-x-b)+(6*x+6*b)=(↑(6:ℕ):ℝ) by push_cast; ring,
        Real.rpow_natCast,mul_pow]
    _ ≤ _ := h
    _ = _ := by
      rw [Real.rpow_add hn',mul_comm (6:ℝ) x,mul_comm (6:ℝ) b,
        show (6:ℝ)=↑(6:ℕ) by norm_num,Real.rpow_mul_natCast hn'.le,Real.rpow_mul_natCast hn'.le]
      ring

#print axioms band_card_power
#print axioms weight_two
#print axioms diag_small
#print axioms product_small
#print axioms scale_support
end Erdos688.Sync
