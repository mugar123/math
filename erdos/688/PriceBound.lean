import PriceSquare

/-!
# Interpolación de las pendientes entre grados enteros

La demostración solo pide el signo de la comparación con el valor
en d−2. En las posiciones de peso positivo ambas anclas aciertan.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

theorem slope_four (j : ℕ) :
    slope (j+4) = 1/(2*((j : ℝ)+3)) - 1/((j : ℝ)+3)^3 := by
  rw [slope, ite_eq_right (show ¬j+4 < 2 by omega), ite_eq_right (show ¬j+4 ≤ 3 by omega)]
  push_cast
  rw [show (j : ℝ)+4-1 = j+3 by ring]

theorem slope_step (j : ℕ) : slope (j+1+2) ≤ slope (j+2) := by
  match j with
  | 0 => norm_num [slope]
  | 1 => norm_num [slope]
  | t+2 =>
    change slope (t+1+4) ≤ slope (t+4)
    rw [slope_four, slope_four]
    push_cast
    rw [show (t : ℝ)+1+3 = t+4 by ring, ← sub_nonneg]
    have he : 1/(2*((t : ℝ)+3)) - 1/((t : ℝ)+3)^3 -
        (1/(2*((t : ℝ)+4)) - 1/((t : ℝ)+4)^3) =
        ((t : ℝ)^4+14*(t : ℝ)^3+67*(t : ℝ)^2+126*t+70) /
          (2*((t : ℝ)+3)^3*((t : ℝ)+4)^3) := by
      field_simp
      ring
    rw [he]
    positivity

theorem slope_anti : Antitone (fun j : ℕ => slope (j+2)) :=
  antitone_nat_of_succ_le slope_step

noncomputable def curve (y : ℝ) : ℝ :=
  slope (⌊y⌋₊+2) + (y-⌊y⌋₊)*(slope (⌊y⌋₊+1+2)-slope (⌊y⌋₊+2))

theorem curve_between {y : ℝ} (hy : 0 ≤ y) :
    slope (⌊y⌋₊+1+2) ≤ curve y ∧ curve y ≤ slope (⌊y⌋₊+2) := by
  have hh := sub_nonpos.mpr (slope_step ⌊y⌋₊)
  have hlo := sub_nonneg.mpr (Nat.floor_le hy)
  have hhi : 0 ≤ 1 - (y-⌊y⌋₊) := by linarith only [Nat.lt_floor_add_one y]
  unfold curve
  constructor
  · linarith only [mul_nonpos_of_nonneg_of_nonpos hhi hh]
  · linarith only [mul_nonpos_of_nonneg_of_nonpos hlo hh]

theorem tangent {d : ℕ} {y : ℝ} (hd : 2 ≤ d) (hy : 0 ≤ y) :
    ((d : ℝ)-2-y)*slope d ≤ ((d : ℝ)-2-y)*curve y := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le' hd
  push_cast
  rw [show (j : ℝ)+2-2 = j by ring]
  rcases lt_or_ge y (j : ℝ) with h|h
  · have hh : ⌊y⌋₊ + 1 ≤ j := Nat.succ_le_of_lt (by exact_mod_cast (Nat.floor_le hy).trans_lt h)
    exact mul_le_mul_of_nonneg_left ((slope_anti hh).trans (curve_between hy).1)
      (sub_nonneg.mpr h.le)
  · have hh : j ≤ ⌊y⌋₊ := Nat.le_floor h
    exact mul_le_mul_of_nonpos_left ((curve_between hy).2.trans (slope_anti hh))
      (sub_nonpos.mpr h)

#print axioms slope_step
#print axioms curve_between
#print axioms tangent
end Erdos688.Price
