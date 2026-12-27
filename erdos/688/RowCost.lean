import Rows

/-!
# Erdős 688 · Una desigualdad local para las filas

Para j ≥ 19, la tangente en r = 0 ya cubre ambos sumandos.
Para 0 ≤ j ≤ 18 bastan las cuatro tangentes en r = 0, 1, 2, 3.
La prueba no acota k, X ni W.
-/

namespace Erdos688.Rows

private theorem large_choose (j : ℕ) (hj : 19 ≤ j) :
    146 * (j * (j-1)) ≤ 54 * j.choose 3 := by
  have he : (j-2) * (j * (j-1)) = 6 * j.choose 3 := by
    have h := Nat.descFactorial_eq_factorial_mul_choose j 3
    norm_num [Nat.descFactorial, Nat.factorial] at h
    rwa [Nat.mul_comm j]
  have h := Nat.mul_le_mul_right (j * (j-1)) (show 17 ≤ j-2 by omega)
  rw [he] at h
  omega

set_option maxHeartbeats 800000 in
theorem row_cost (j k X W : ℕ) (hx : X ≤ j*k)
    (h : ∀ r : ℕ, 2*W + r*(r+1)*j ≥ 2*(j.choose 3) + (j-1+2*r)*X) :
    73 * (j*(j-1)) + 199 * X ≤ 27 * W + 448 * (j+k-1) := by
  have h₀ := h 0
  by_cases hj : 19 ≤ j
  · have hc := large_choose j hj
    have hl := Nat.mul_le_mul_right X (show 15 ≤ j-1 by omega)
    simp only [Nat.zero_mul, Nat.mul_zero, Nat.add_zero] at h₀
    omega
  have h₁ := h 1
  have h₂ := h 2
  have h₃ := h 3
  clear h
  interval_cases j <;>
    norm_num [Nat.choose_eq_descFactorial_div_factorial, Nat.descFactorial, Nat.factorial] at * <;>
    omega

#print axioms row_cost
end Erdos688.Rows
