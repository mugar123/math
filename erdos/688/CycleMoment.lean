import CycleTrace

/-!
# Cociente de trazas consecutivas

La cota del momento de orden anterior se deduce por descenso. Basta
una cota inferior para el último momento y una potencia que supere el
número de vértices.
-/
namespace Erdos688.Cycle
open Matrix
variable {V : Type} [Fintype V] [DecidableEq V]

noncomputable def moment (B : Mat V) (j : ℕ) := (B^(2*j)).trace

theorem moment_zero (B : Mat V) : moment B 0 = (Fintype.card V : ℝ) := by
  simp [moment]

theorem moment_gram {B : Mat V} (hB : Bᵀ = B) (j : ℕ) :
    moment B j = ((B^j)ᵀ * B^j).trace := by
  rw [moment, two_mul, pow_add, transpose_pow, hB]

theorem moment_nonneg {B : Mat V} (hB : Bᵀ = B) (j : ℕ) : 0 ≤ moment B j := by
  rw [moment_gram hB]
  exact trace_squares _

omit [DecidableEq V] in
theorem trace_scale (X Y : Mat V) (c : ℝ) :
    2*c * (Xᵀ * Y).trace ≤ (Xᵀ * X).trace + c^2 * (Yᵀ * Y).trace := by
  have h := trace_mid X (c • Y)
  rw [Matrix.mul_smul, trace_smul, transpose_smul, Matrix.smul_mul, Matrix.mul_smul,
    trace_smul, trace_smul] at h
  simp only [smul_eq_mul] at h
  linarith

theorem moment_scale {B : Mat V} (hB : Bᵀ = B) (c : ℝ) (j : ℕ) :
    2*c * moment B (j+1) ≤ moment B j + c^2 * moment B (j+2) := by
  have hh : moment B (j+1) = ((B^j)ᵀ * B^(j+2)).trace := by
    rw [moment, transpose_pow,hB, ← pow_add, show 2*(j+1) = j+(j+2) by omega]
  rw [hh,moment_gram hB j, moment_gram hB (j+2)]
  exact trace_scale _ _ _

theorem descend (f : ℕ → ℝ) {c : ℝ} (hc : 0 < c)
    (hs : ∀ j, 2*c * f (j+1) ≤ f j + c^2 * f (j+2))
    (j : ℕ) (h : c*f (j+1) < f j) : c^(j+1)*f (j+1) < f 0 := by
  induction j with
  | zero => simpa only [zero_add,pow_one] using h
  | succ j ih =>
    have h₁ := mul_lt_mul_of_pos_left h hc
    have h₂ : c*f (j+1) < f j := by linarith [hs j]
    have h₃ := mul_lt_mul_of_pos_left h (pow_pos hc (j+1))
    rw [pow_succ c (j+1),mul_assoc]
    exact h₃.trans (ih h₂)

theorem moment_ratio {B : Mat V} (hB : Bᵀ = B) (j : ℕ)
    {c : ℝ} (hc : 0 < c) (hsize : (Fintype.card V : ℝ) ≤ c^(j+1))
    (h : 1 ≤ moment B (j+1)) :
    moment B j ≤ c * moment B (j+1) := by
  by_contra! hbad
  have hh := descend (moment B) hc (moment_scale hB c) j hbad
  rw [moment_zero] at hh
  exact (not_lt_of_ge (hsize.trans (le_mul_of_one_le_right (pow_pos hc _).le h))) hh

#print axioms moment_zero
#print axioms moment_gram
#print axioms moment_nonneg
#print axioms trace_scale
#print axioms moment_scale
#print axioms descend
#print axioms moment_ratio
end Erdos688.Cycle
