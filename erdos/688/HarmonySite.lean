import FirstTarget

/-!
# El déficit de la media armónica en un punto

El término de referencia es la suma de los dos grados. La puntuación
es cuatro veces el producto dividido por la suma y recortado en uno.
En el soporte vacío ambas cantidades son cero.
-/

namespace Erdos688.Harmony

noncomputable def gap (x y : ℕ) : ℝ :=
  min ((x+y:ℕ):ℝ) (1 + ((x:ℝ)-y)^2 / (↑(x+y:ℕ) : ℝ))

noncomputable def reward (x y : ℕ) : ℝ :=
  max (4*(x:ℝ)*y/(↑(x+y:ℕ) : ℝ) - 1) 0

noncomputable def pair (x y : ℕ) : ℝ :=
  ((x:ℝ)-y)^2 - ↑(x+y:ℕ)

theorem gap_zero : gap 0 0 = 0 := by
  norm_num [gap]

theorem gap_low (x y : ℕ) :
    (if 0 < x+y then (1:ℝ) else 0) ≤ gap x y := by
  unfold gap
  split
  next h =>
    have hh : (1:ℝ) ≤ ↑(x+y:ℕ) := by exact_mod_cast (show 1 ≤ x+y from h)
    exact le_min hh (le_add_of_nonneg_right (by positivity))
  next =>
    exact le_min (Nat.cast_nonneg _) (by positivity)

theorem gap_high (x y : ℕ) : gap x y ≤ (↑(x+y:ℕ):ℝ) :=
  min_le_left _ _

theorem gap_eq (x y : ℕ) :
    gap x y + reward x y = ↑(x+y:ℕ) := by
  by_cases h : x+y = 0
  · obtain ⟨rfl,rfl⟩ := Nat.add_eq_zero_iff.mp h
    norm_num [gap, reward]
  have hp : (↑(x+y:ℕ):ℝ) ≠ 0 := by exact_mod_cast h
  have he : 1 + ((x:ℝ)-y)^2 / (↑(x+y:ℕ):ℝ) =
      (↑(x+y:ℕ):ℝ) - (4*x*y/(↑(x+y:ℕ):ℝ) - 1) := by
    field_simp
    push_cast
    ring
  unfold gap reward
  rw [he]
  rcases le_total (4*(x:ℝ)*y/(↑(x+y:ℕ):ℝ) - 1) 0 with hl|hr
  · rw [max_eq_right hl, min_eq_left (show (↑(x+y:ℕ):ℝ) ≤ ↑(x+y:ℕ) - (4*x*y/(↑(x+y:ℕ):ℝ) - 1) by linarith only [hl]), add_zero]
  · rw [max_eq_left hr, min_eq_right (sub_le_self _ hr), sub_add_cancel]

theorem square_bound (x y : ℕ) :
    ((x:ℝ)-y)^2 ≤ (↑(x+y:ℕ):ℝ)^2 := by
  push_cast
  nlinarith only [mul_nonneg (Nat.cast_nonneg (α := ℝ) x) (Nat.cast_nonneg (α := ℝ) y)]

#print axioms gap_zero
#print axioms gap_low
#print axioms gap_high
#print axioms gap_eq
#print axioms square_bound
end Erdos688.Harmony
