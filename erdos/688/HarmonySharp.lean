import HarmonyUpper

/-!
# Optimalidad en la familia de dos correcciones

Los coeficientes pueden ser reales de cualquier signo. Se exige una
desigualdad punto a punto sobre todos los triples de grados naturales.
No se afirma optimalidad para las sumas sobre clases de primos.
-/

namespace Erdos688.Harmony

def Rule (c p q : ℝ) : Prop :=
  ∀ x y b : ℕ, (b:ℝ)*gap x y ≤
    c * ↑(x+y+b-1) + p*pair x y + q*pair (x+y) b

theorem attained : Rule (5/2) (3/2) (1/2) := by
  intro x y b
  linarith only [local_bound x y b]

theorem total_coeff {c p q : ℝ} (h : Rule c p q) : 2 ≤ p+q := by
  by_contra! hsmall
  have hp : 0 < 2-(p+q) := sub_pos.mpr hsmall
  obtain ⟨k,hk⟩ := exists_nat_gt ((4*|c|+|p+3*q|)/(2-(p+q)))
  have hkpos : 0 < (k:ℝ) :=
    lt_of_le_of_lt (by positivity) hk
  have hk1 : 1 ≤ k := by exact_mod_cast (show 0 < k by exact_mod_cast hkpos)
  have he : gap k 0 = (k:ℝ) := by
    simp only [gap, Nat.add_zero, Nat.cast_zero, sub_zero]
    rw [sq, mul_div_cancel_right₀ _ hkpos.ne', min_eq_left (by linarith)]
  have hr := h k 0 (2*k)
  have hc : (↑(k+0+2*k-1):ℝ) = 3*k-1 := by
    rw [Nat.cast_sub (by omega : 1 ≤ k+0+2*k), Nat.cast_one]
    push_cast
    ring
  rw [hc,he] at hr
  unfold pair at hr
  push_cast at hr
  have h₁ := mul_lt_mul_of_pos_right ((div_lt_iff₀ hp).mp hk) hkpos
  have hk' : (1:ℝ) ≤ k := by exact_mod_cast hk1
  have h₂ : c*(3*k-1) ≤ 4*|c| *k := calc
    _ ≤ |c| *(3*k-1) := mul_le_mul_of_nonneg_right (le_abs_self _) (by linarith only [hk'])
    _ ≤ _ := by nlinarith only [mul_nonneg (abs_nonneg c) hkpos.le, abs_nonneg c]
  linarith only [hr, h₁, h₂, mul_le_mul_of_nonneg_right (neg_le_abs (p+3*q)) hkpos.le]

theorem best {c p q : ℝ} (h : Rule c p q) : 5/2 ≤ c := by
  have he := h 1 1 1
  norm_num [gap, pair] at he
  linarith only [he, total_coeff h]

#print axioms attained
#print axioms total_coeff
#print axioms best
end Erdos688.Harmony
