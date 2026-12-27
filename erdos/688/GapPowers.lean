import GapWindow

/-!
# Pago en potencias de las ternas y de los pares

Tras dividir por el peso máximo de un punto quedan dos términos.
La condición sobre el primero es la que determina 3/e − 1.
-/

open Filter Topology
namespace Erdos688.Gap
open Bands

theorem cost_identity {x : ℝ} (hx : 0 < x) (v η τ κ : ℝ) :
    x^(η-1) * (3*x^(1-τ)) * (x^(η-1)*(x^v)^3 + 2*κ) =
      3*x^(3*v-1+2*η-τ) + (6*κ)*x^(η-τ) := by
  have he : x^(η-τ) = x^(η-1) * x^(1-τ) := by
    rw [← Real.rpow_add hx,show η-1+(1-τ) = η-τ by ring]
  have hf : x^(3*v-1+2*η-τ) = x^(η-τ) * x^(η-1) * (x^v)^3 := by
    rw [← Real.rpow_mul_natCast hx.le, ← Real.rpow_add hx, ← Real.rpow_add hx,
      show η-τ+(η-1)+v*(↑(3:ℕ):ℝ) = 3*v-1+2*η-τ by push_cast; ring]
  rw [hf,he]
  ring

theorem power_cost (u : ℝ) {v η τ κ : ℝ} (hk : 0 < κ)
    (ht : τ ≤ 1) (he : η < τ) (hv : 3*v-1+2*η < τ) :
    ∀ᶠ n : ℕ in atTop,
      (n:ℝ)^(η-1) * ((⌈(n:ℝ)^(1-τ)⌉₊:ℝ)+(n:ℝ)^(1-τ)) *
        ((n:ℝ)^(η-1) * ((band n u v).card:ℝ)^3 + 2*κ) ≤ κ^2 := by
  have hs := ((power_small (sub_neg.mpr hv)).const_mul 3).add
    ((power_small (sub_neg.mpr he)).const_mul (6*κ))
  rw [mul_zero,mul_zero,add_zero] at hs
  filter_upwards [eventually_gt_atTop (0:ℕ),
    hs.eventually_lt_const (show 0 < κ^2 by positivity)] with n hn h
  have hw := (window_bound hn (sub_nonneg.mpr ht)).2
  have hb : (⌈(n:ℝ)^(1-τ)⌉₊:ℝ) + (n:ℝ)^(1-τ) ≤ 3*(n:ℝ)^(1-τ) := by
    linarith only [hw]
  refine le_trans ?_ ((cost_identity (Nat.cast_pos.mpr hn) v η τ κ).le.trans h.le)
  have hc := band_max n u v
  gcongr

#print axioms cost_identity
#print axioms power_cost

end Erdos688.Gap
