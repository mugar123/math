import MixFinite

/-!
# Sitios con grado mayor que dos raíces del cardinal

Se conserva la estimación de energía sin incrementar el umbral al pasar
de coeficientes reales a grados naturales.
-/

namespace Erdos688.Mix
open Finset Energy Sync

def cut (S : Finset ℕ) (a : ℕ → ℕ) (i : ℕ) : ℕ :=
  if (degree S a i)^2 ≤ 4*S.card then degree S a i else 0

def high (S : Finset ℕ) (a : ℕ → ℕ) (i : ℕ) : ℕ :=
  if (degree S a i)^2 ≤ 4*S.card then 0 else degree S a i

theorem cut_le (S : Finset ℕ) (a : ℕ → ℕ) (i : ℕ) :
    cut S a i ≤ degree S a i := by
  unfold cut
  split <;> omega

theorem parts (S : Finset ℕ) (a : ℕ → ℕ) (i : ℕ) :
    cut S a i + high S a i = degree S a i := by
  unfold cut high
  split <;> omega

theorem removed_squares {n : ℕ} {S : Finset ℕ}
    (a : ℕ → ℕ) (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) :
    (∑ i ∈ Icc 1 n, (high S a i)^2) ≤ 2*S.card^2 := by
  let H := (Icc 1 n).filter fun i => ¬ (degree S a i)^2 ≤ 4*S.card
  have hh : ∀ i ∈ H, i ≤ n :=
    fun i hi => (mem_Icc.mp (mem_filter.mp hi).1).2
  have he : (∑ i ∈ Icc 1 n, (high S a i)^2) = ∑ i ∈ H, (degree S a i)^2 := by
    unfold H
    rw [sum_filter]
    refine sum_congr rfl fun i _ => ?_
    unfold high
    by_cases h : (degree S a i)^2 ≤ 4*S.card <;> simp [h]
  have hl : 4*S.card*H.card ≤ ∑ i ∈ H, (degree S a i)^2 := by
    calc
      _ = ∑ _i ∈ H, 4*S.card := by rw [sum_const, smul_eq_mul, Nat.mul_comm H.card]
      _ ≤ _ := sum_le_sum fun i hi => Nat.le_of_lt (Nat.lt_of_not_ge (mem_filter.mp hi).2)
  rw [he]
  have ha := energy_bound a hs hh
  linarith only [ha, hl]

theorem removed_mass {n : ℕ} {S : Finset ℕ}
    (a : ℕ → ℕ) (hs : ∀ p ∈ S, PrimeBridge.Admissible n p)
    {w : ℕ → ℝ} {b : ℝ} (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) :
    (∑ i ∈ Icc 1 n, w i * (high S a i : ℝ)^2) ≤ b * (2*(S.card:ℝ)^2) := by
  have ht : (∑ i ∈ Icc 1 n, (high S a i:ℝ)^2) ≤ 2*(S.card:ℝ)^2 := by
    exact_mod_cast removed_squares a hs
  refine le_trans ?_ (mul_le_mul_of_nonneg_left ht hb)
  rw [mul_sum]
  exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hu i hi) (sq_nonneg _)

#print axioms cut_le
#print axioms parts
#print axioms removed_squares
#print axioms removed_mass

end Erdos688.Mix
