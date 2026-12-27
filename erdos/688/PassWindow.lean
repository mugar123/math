import MobileBounds
import GapResult

/-!
# Escalas admisibles para bajar el corte

Se desplaza el corte en 3V/2 para poder dar una desigualdad estricta
entre los supremos a distancia V.
-/

open Filter Topology
namespace Erdos688.Pass
open Fractional Bands Gap Finset

def Cost (n : ℕ) : Prop :=
  ∀ d v : ℝ, 1 < n → 40 ≤ Real.log n → d ≤ 1 → 0 < v → v * Real.log n ≤ 1/8 →
    (n:ℝ)^(1/5:ℝ) ≤ (n:ℝ)^d * v * Real.log n → ∀ a : ℕ → ℕ,
    ((holes n (band n d 1) a).card:ℝ) ≤
      ((holes n (band n (d-v) 1) a).card:ℝ) + 640 * (n:ℝ) * v

def Admits (n : ℕ) (V : ℝ) : Prop :=
  (n:ℝ)^(-(3/20:ℝ)) ≤ V ∧ 12 * V * Real.log n ≤ 1

theorem window {n : ℕ} (hn : 1 < n) (hl : 40 ≤ Real.log n) {d V : ℝ}
    (hd : 9/25 ≤ d) (hv : Admits n V) :
    0 < V ∧ 0 < d - (3/2)*V ∧ (3/2)*V*Real.log n ≤ 1/8 ∧
    (n:ℝ)^(1/5:ℝ) ≤ (n:ℝ)^d * (3/2*V) * Real.log n := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hp := (Real.rpow_pos_of_pos hn0 _).trans_le hv.1
  refine ⟨hp,?_,?_,?_⟩
  · have h := mul_le_mul_of_nonneg_left hl hp.le
    linarith only [hd,h,hv.2]
  · linarith only [hv.2]
  calc
    _ ≤ (n:ℝ)^(d + -(3/20:ℝ)) :=
      Real.rpow_le_rpow_of_exponent_le hn'.le (by linarith only [hd])
    _ = (n:ℝ)^d * (n:ℝ)^(-(3/20:ℝ)) := Real.rpow_add hn0 _ _
    _ ≤ (n:ℝ)^d * (3/2*V) :=
      mul_le_mul_of_nonneg_left (hv.1.trans (by linarith only [hp])) (by positivity)
    _ ≤ _ := le_mul_of_one_le_right (by positivity) (by linarith only [hl])

theorem power_admits {A ρ : ℝ} (ha : 0 < A) (hr : 0 < ρ) (hr' : ρ < 3/20) :
    ∀ᶠ n : ℕ in atTop, Admits n (A * (n:ℝ)^(-ρ)) := by
  have hlog : Tendsto (fun n : ℕ => Real.log n / (n:ℝ)^ρ) atTop (𝓝 0) :=
    (isLittleO_log_rpow_atTop hr).tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  filter_upwards [Mobile.power_eventually (neg_lt_neg hr') (inv_pos.mpr ha),
    hlog.eventually_lt_const (by positivity : 0 < 1 / (12 * A))]
    with n hs he
  refine ⟨?_,?_⟩
  · rw [inv_mul_le_iff₀ ha] at hs
    exact hs
  · change Real.log n / (n:ℝ)^ρ < 1 / (12 * A) at he
    rw [lt_div_iff₀ (by positivity)] at he
    rw [Real.rpow_neg (Nat.cast_nonneg n)]
    exact le_trans (le_of_eq (by ring : 12 * (A * ((n:ℝ)^ρ)⁻¹) * Real.log n =
      Real.log n / (n:ℝ)^ρ * (12*A))) he.le

#print axioms window
#print axioms power_admits

end Erdos688.Pass
