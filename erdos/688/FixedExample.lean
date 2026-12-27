import FixedUnion

/-!
# Erdős 688 · Una comprobación finita de la escala del octavo

Para L = 64 bastan cinco enteros para contener las clases de todos los
primos del tramo fijo. Solo se refuta la versión sin umbral asintótico.
-/

namespace Erdos688.Local
open Finset Bands

def exampleClass (q : ℕ) :=
  if q = 23 ∨ q = 47 then 19
  else if q = 29 ∨ q = 53 then 13
  else if q = 37 ∨ q = 41 ∨ q = 43 then 28
  else 11

theorem example_positions :
    covered 64 22 exampleClass = {11,13,19,28,42} := by
  decide +kernel

theorem example_small : 8 * (target 64 exampleClass).card < 64 := by
  have hs : target 64 exampleClass ⊆ covered 64 22 exampleClass := by
    intro m hm
    unfold target at hm
    simp only [mem_filter] at hm
    obtain ⟨hi,q,hq,he⟩ := hm
    obtain ⟨⟨hl,hu⟩,hp⟩ := (mem_band ..).mp hq
    have hc : 64^3 < q^4 := (rational_cut_iff 64 q 3 (k:=4) (by decide)).mp
      (by simpa only [Nat.cast_ofNat] using hl)
    have hq22 : 22 < q := by
      by_contra! h
      exact (show (22:ℕ)^4 ≤ 64^3 by decide).not_gt (hc.trans_le (Nat.pow_le_pow_left h _))
    have hq64 : q ≤ 64 := by
      have ha := Real.rpow_le_rpow_of_exponent_le
        (show (1:ℝ) ≤ ((64:ℕ):ℝ) by norm_num) (show (99:ℝ)/100 ≤ 1 by norm_num)
      rw [Real.rpow_one] at ha
      exact Nat.cast_le.mp (hu.trans ha)
    exact mem_filter.mpr ⟨hi,q,mem_filter.mpr ⟨mem_Ioc.mpr ⟨hq22,hq64⟩,hp⟩,he⟩
  have hl := card_le_card hs
  rw [example_positions] at hl
  have hh : ({11,13,19,28,42} : Finset ℕ).card = 5 := by decide
  omega

#print axioms example_positions
#print axioms example_small
end Erdos688.Local
