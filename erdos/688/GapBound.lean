import GapPowers
import GapScales

/-!
# Cota de huecos en el supremo fraccionario para una franja dada
-/

open Filter
namespace Erdos688.Gap
open Fractional Bands Sync

theorem band_holes {u v η τ : ℝ} (hu : Real.exp (-1) < u) (huv : u < v)
    (ht : τ ≤ 1) (he : 0 < η) (he' : η < τ)
    (hv : 3*v-1+2*η < τ) (hs : 2*v < 1-τ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^(1-τ) < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  have hu0 := (Real.exp_pos _).trans hu
  have hv1 : v ≤ 1 := by linarith only [he,he',hs]
  obtain ⟨κ,hk,hw⟩ := window_pairs hu0 huv hs
  filter_upwards [eventually_gt_atTop (1:ℕ),at_most hu (huv.trans_le hv1),
    tail_size he (he'.trans_le ht),hw,power_cost u hk ht he' hv]
    with n hn hd hsize hround hcost
  have ha := band_admissible hn.le (exp_range.1.trans hu).le hv1
  have hsub := band_inside hn.le hd hv1
  have hh := (window_bound hn.le (sub_nonneg.mpr ht)).1
  exact critical_holes hn hh ha hsub (Real.rpow_nonneg (Nat.cast_nonneg n) _) hsize
    hk hround hcost

theorem choose_band {τ : ℝ} (ht : 3*Real.exp (-1)-1 < τ) (hs : τ < 1/8) :
    ∃ u v η : ℝ, Real.exp (-1) < u ∧ u < v ∧ 0 < η ∧ η < τ ∧
      3*v-1+2*η < τ ∧ 2*v < 1-τ := by
  have h : Real.exp (-1) < (1+τ)/3 := by linarith
  obtain ⟨v,hv,hv'⟩ := exists_between h
  obtain ⟨u,hu,huv⟩ := exists_between hv
  refine ⟨u,v,(τ-(3*v-1))/4,hu,huv,?_,?_,?_,?_⟩ <;> linarith [exp_range.1]

theorem endpoint_holes {τ : ℝ} (ht : 3*Real.exp (-1)-1 < τ) (hs : τ < 1/8) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^(1-τ) < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  obtain ⟨u,v,η,hu,huv,he,he',hv,ht'⟩ := choose_band ht hs
  exact band_holes hu huv (by linarith) he he' hv ht'

#print axioms band_holes
#print axioms choose_band
#print axioms endpoint_holes

end Erdos688.Gap
