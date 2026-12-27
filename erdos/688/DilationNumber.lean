import DilationThreshold
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Certificados numéricos de los dos umbrales de reparación

Las hipótesis sobre los promedios se mantienen visibles en cada corolario.
Los cálculos de logaritmos se comprueban con desigualdades racionales.
-/

namespace Erdos688.Dilation
open Finset Repair Center Bands Filter Topology

theorem allowance_lower {x s : ℝ} (hx : 0 ≤ x) (hu : x < 1) (hs : 1-x = 2*s) :
    1/s - 1 - (x + x^2/2 + x^3/3) - x^4/(1-x) - 0.6931471808 < allowance s := by
  have hpos : 0 < s := by linarith
  have he := (abs_le.mp (Real.abs_log_sub_add_sum_range_le
    (x := x) (by rwa [abs_of_nonneg hx]) 3)).1
  rw [abs_of_nonneg hx, hs, Real.log_mul (by norm_num) hpos.ne'] at he
  norm_num [Finset.sum_range_succ] at he
  rw [← hs] at he
  unfold allowance
  linarith only [he, Real.log_two_lt_d9]

theorem exact_threshold : (316060:ℝ)/1000000 < allowance (4954589/10000000) := by
  refine lt_trans ?_ (allowance_lower (x := 90822/10000000)
    (by norm_num) (by norm_num) (by norm_num))
  norm_num

theorem exact_transfer {s : ℝ} (hs : s ≤ 4954589/10000000)
    (law : Estimates (9/25) (9/50) s) :
    ∀ᶠ n : ℕ in atTop, Few n (9/25) (316060/1000000) → Erdos688Prop n (9/50) :=
  law_transfer (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (monotone_law hs (by norm_num) law) exact_threshold

noncomputable def simpleRate : ℝ :=
  let z := Real.log (4/3)
  2/3*(1-z+z^2/2-z^3/6)

theorem log_four_thirds_lower : (287682072:ℝ)/1000000000 ≤ Real.log (4/3) := by
  have hh := Real.sum_range_le_log_div (x := (1:ℝ)/7) (by norm_num) (by norm_num) 5
  rw [show (1+(1:ℝ)/7)/(1-1/7) = 4/3 by norm_num] at hh
  norm_num [Finset.sum_range_succ] at hh
  linarith only [hh]

theorem simple_rate_upper : simpleRate ≤ 49982019/100000000 := by
  let z := Real.log (4/3)
  let t : ℝ := 287682072/1000000000
  have ht : t ≤ z := log_four_thirds_lower
  have hz : z ≤ 1/2 := by
    have hu := Real.log_le_sub_one_of_pos (x := (4:ℝ)/3) (by norm_num)
    unfold z
    linarith only [hu]
  have hp : 0 ≤ 1-(z+t)/2+(z^2+z*t+t^2)/6 := by
    have h₀ : 0 ≤ z := le_trans (by unfold t; norm_num) ht
    have h₁ : 0 ≤ z*t := mul_nonneg h₀ (by unfold t; norm_num)
    linarith only [ht,hz,sq_nonneg z,sq_nonneg t,h₁]
  change 2/3*(1-z+z^2/2-z^3/6) ≤ _
  have hd := mul_nonneg (sub_nonneg.mpr ht) hp
  have hb : (2:ℝ)/3*(1-t+t^2/2-t^3/6) ≤ 49982019/100000000 := by
    unfold t
    norm_num
  linarith only [hd,hb]

theorem simple_threshold : (307212:ℝ)/1000000 < allowance (49982019/100000000) := by
  refine lt_trans ?_ (allowance_lower (x := 35962/100000000)
    (by norm_num) (by norm_num) (by norm_num))
  norm_num

theorem simple_transfer (law : Estimates (9/25) (9/50) simpleRate) :
    ∀ᶠ n : ℕ in atTop, Few n (9/25) (307212/1000000) → Erdos688Prop n (9/50) :=
  law_transfer (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (monotone_law simple_rate_upper (by norm_num) law) simple_threshold

end Erdos688.Dilation

