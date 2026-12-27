import FirstBands
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Consecuencias condicionales de una cota para la primera opción

Solo la aritmética de los umbrales se afirma de forma incondicional.
El coste se mide por unidad de longitud y se suma en toda la banda alta.
-/

namespace Erdos688.First
open Finset Bands Redundancy Filter Topology

theorem below_baseline {u z v ρ : ℝ} (hs : Span u z v)
    (hu : Real.exp (-1) ≤ u) (hp : 0 < ρ) (ht : FirstMargin u z v ρ) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  have he : cut ρ < Real.exp (-1) := Real.exp_lt_exp.mpr (by linarith only [hp])
  exact (upper_limit hs (he.trans_le hu) ht).trans_lt he

theorem cut_lt : cut (21651248/1000000000) < 3599999999/10000000000 := by
  rw [cut,show (-1:ℝ) - 21651248/1000000000 =
    -(1+21651248/1000000000) by ring, Real.exp_neg, ← one_div]
  apply (div_lt_iff₀ (Real.exp_pos _)).mpr
  refine lt_of_lt_of_le ?_ (mul_le_mul_of_nonneg_left
    (Real.sum_le_exp_of_nonneg (by norm_num) 14) (by norm_num))
  norm_num [sum_range_succ,Nat.factorial]

theorem spare : (4:ℝ)/10000000000 <
    1 + 21651248/1000000000 - Real.log (1/((9:ℝ)/25)) := by
  have hh : Real.log (1/((9:ℝ)/25)) < 10216512476/10000000000 := by
    apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 1/(9/25))).mpr
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 14)
    norm_num [sum_range_succ,Nat.factorial]
  linarith only [hh]

theorem below36 {u z v : ℝ} (hs : Span u z v) (hu : 9/25 ≤ u)
    (ht : FirstMargin u z v (21651248/1000000000)) :
    limsup epsilonFunction atTop < 3599999999/10000000000 ∧
    limsup epsilonFunction atTop < 9/25 := by
  have he := cut_lt.trans (by norm_num : (3599999999:ℝ)/10000000000 < 9/25)
  have hh := upper_limit hs (he.trans_le hu) ht
  exact ⟨hh.trans_lt cut_lt, hh.trans_lt he⟩

theorem holes36 {u z v : ℝ} (hs : Span u z v) (hu : 9/25 ≤ u)
    (ht : FirstMargin u z v (21651248/1000000000)) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)*(4/10000000000) < ((missing n (band n (9/25) 1) a).card : ℝ) :=
  holes_eventually hs (by norm_num) hu ht spare

#print axioms below_baseline
#print axioms cut_lt
#print axioms spare
#print axioms below36
#print axioms holes36
end Erdos688.First
