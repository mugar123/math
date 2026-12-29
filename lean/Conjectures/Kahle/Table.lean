import Conjectures.Kahle.Witnesses
import Mathlib.Algebra.Order.Archimedean.Real.Basic

/-! Exact floor entries from the two rows of the appendix. -/
namespace Kahle
open Finset
variable {k : ℕ} {C : Finset (Fin k)}

private theorem millionths {u v n : ℕ} (hv : 0 < v)
    (h : n * v ≤ 10^6 * u ∧ 10^6 * u < (n + 1) * v) :
    ⌊10^6 * ((u : ℝ) / v)⌋₊ = n := by
  have hp : (0 : ℝ) < v := Nat.cast_pos.mpr hv
  rw [Nat.floor_eq_iff (by positivity), ← mul_div_assoc, le_div_iff₀ hp, div_lt_iff₀ hp]
  exact_mod_cast h

theorem normalized_table (h : 3 ≤ C.card) (h' : C.card ≤ 5) :
    ⌊10^6 * value (.printed 1) 2 (symmetric (9/25) (499/500)) C⌋₊ =
      if C.card = 3 then 572257 else if C.card = 4 then 986716 else 1013596 := by
  rw [normalized_real h]
  apply millionths (by unfold KahleChecks.den; positivity)
  rcases (show C.card = 3 ∨ C.card = 4 ∨ C.card = 5 by omega) with he | he | he <;>
    rw [he] <;> decide

theorem literal_table (h : 3 ≤ C.card) (h' : C.card ≤ 7) :
    ⌊10^6 * value (.printed (1/1000)) 2 (symmetric (464/1000) (999/1000)) C⌋₊ =
      if C.card = 3 then 100540 else if C.card = 4 then 416540 else
      if C.card = 5 then 768840 else if C.card = 6 then 985264 else 1022001 := by
  have he := literal_real h (by decide : 0 < 464) (by decide : 0 < 999)
  simp only [Nat.cast_ofNat] at he
  rw [he]
  apply millionths (by unfold KahleChecks.unden; positivity)
  rcases (show C.card = 3 ∨ C.card = 4 ∨ C.card = 5 ∨ C.card = 6 ∨ C.card = 7 by omega)
    with hm | hm | hm | hm | hm <;> rw [hm] <;> decide

end Kahle
