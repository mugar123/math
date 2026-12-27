import WeightedBalance
import Mathlib.Algebra.BigOperators.Field

/-!
# Asignaciones con dos medias unidades por módulo
-/
namespace Erdos688.Weighted
open Finset

def bit (c : ℕ → ℕ) (p x : ℕ) : ℕ := if c p % p = x % p then 1 else 0

noncomputable def halves (c d : ℕ → ℕ) (p a : ℕ) : ℝ :=
  (single c p a + single d p a)/2

theorem halves_valid {P : Finset ℕ} (c d : ℕ → ℕ) (h : ∀ p ∈ P, 0 < p) :
    Mixture P (halves c d) := by
  have hc := single_valid c h
  have hd := single_valid d h
  refine ⟨h, ?_, ?_⟩
  · intro p hp a ha
    exact div_nonneg (add_nonneg (hc.prob p hp a ha) (hd.prob p hp a ha)) (by norm_num)
  · intro p hp
    simp only [halves, ← sum_div, sum_add_distrib, hc.total p hp, hd.total p hp]
    norm_num

theorem bit_single (c : ℕ → ℕ) (p x : ℕ) :
    (bit c p x : ℝ) = single c p (x % p) := by
  by_cases h : c p % p = x % p
  · simp [bit,single,h]
  · simp [bit,single,h,Ne.symm h]

theorem halves_load {P : Finset ℕ} {c d : ℕ → ℕ} {x : ℕ}
    (h : 2 ≤ ∑ p ∈ P, (bit c p x + bit d p x)) :
    1 ≤ load P (halves c d) x := by
  have h' := Nat.cast_le (α := ℝ) |>.mpr h
  simp only [Nat.cast_ofNat,Nat.cast_sum,Nat.cast_add,bit_single] at h'
  simp only [load,halves,← sum_div]
  linarith

end Erdos688.Weighted

