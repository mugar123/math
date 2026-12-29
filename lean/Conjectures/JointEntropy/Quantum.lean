import Conjectures.JointEntropy.QuantumWigner

/-!
Physical witness for Section 1. The finite ensemble determines a positive trace-one
operator on L²(ℝ,ℂ), and its kernel Wigner transform is the desired shifted mixture.
-/

open Real MeasureTheory
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

/-- Absorb the mixture weights into the three amplitudes. -/
def mix (u : Ensemble 2) (v : Ensemble 1) (ε : ℝ) : Ensemble 3 :=
  ![(u 0).scale (√(1-ε)), (u 1).scale (√(1-ε)), (v 0).scale (√ε)]

theorem mix_trace (u : Ensemble 2) (v : Ensemble 1) {ε : ℝ} (he : 0 < ε) (he' : ε < 1) :
    (mix u v ε).tr = ↑(1-ε) * u.tr + ↑ε * v.tr := by
  simp only [Ensemble.tr, mix, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons,
    Wave.scale_inner, c_sqrt_sq he.le, c_sqrt_sq (sub_nonneg.mpr he'.le)]
  ring

theorem mix_kernel (u : Ensemble 2) (v : Ensemble 1) {ε : ℝ} (he : 0 < ε) (he' : ε < 1)
    (s r : ℝ) :
    (mix u v ε).kernel s r = ↑(1-ε) * u.kernel s r + ↑ε * v.kernel s r := by
  simp only [Ensemble.kernel, mix, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons,
    Wave.scale, map_mul, Complex.conj_ofReal]
  simp only [mul_mul_mul_comm (↑(√(1-ε)) : ℂ) _ (↑(√(1-ε)) : ℂ),
    mul_mul_mul_comm (↑(√ε) : ℂ) _ (↑(√ε) : ℂ), ← sq, c_sqrt_sq he.le,
    c_sqrt_sq (sub_nonneg.mpr he'.le)]
  ring

theorem mix_wigner (u : Ensemble 2) (v : Ensemble 1) {ε : ℝ} (he : 0 < ε) (he' : ε < 1)
    (x p : ℝ) :
    (mix u v ε).wigner x p = ↑(1-ε) * u.wigner x p + ↑ε * v.wigner x p := by
  unfold Ensemble.wigner
  have i₀ := (u.wigner_integrable x p).const_mul (↑(1-ε) : ℂ)
  have i₁ := (v.wigner_integrable x p).const_mul (ε:ℂ)
  simp_rw [mix_kernel u v he he', mul_add,
    mul_left_comm (Complex.exp _) (↑(1-ε):ℂ), mul_left_comm (Complex.exp _) (ε:ℂ)]
  rw [integral_add i₀ i₁, integral_const_mul, integral_const_mul]
  ring

def witness (t ε q₀ k₀ q₁ k₁ : ℝ) : Ensemble 3 :=
  mix ((seed t).shift q₀ k₀) (ground.shift q₁ k₁) ε

theorem witness_isDensity {t ε : ℝ} (ht : 0 < t) (h : t ≤ T) (he : 0 < ε) (he' : ε < 1)
    (q₀ k₀ q₁ k₁ : ℝ) :
    IsDensity (witness t ε q₀ k₀ q₁ k₁).op := by
  apply Ensemble.isDensity
  unfold witness
  rw [mix_trace _ _ he he', Ensemble.trace_shift, Ensemble.trace_shift,
    seed_trace ht h, ground_trace]
  push_cast
  ring

theorem witness_wigner {t ε : ℝ} (ht : 0 < t) (h : t ≤ T) (he : 0 < ε) (he' : ε < 1)
    (q₀ k₀ q₁ k₁ x p : ℝ) :
    (witness t ε q₀ k₀ q₁ k₁).wigner x p =
    ↑((1-ε) * seedW t (x-q₀,p-k₀) + ε * gauss (x-q₁,p-k₁)) := by
  unfold witness
  rw [mix_wigner _ _ he he', Ensemble.wigner_shift, Ensemble.wigner_shift,
    seed_wigner ht h, ground_wigner, Complex.ofReal_add, Complex.ofReal_mul,
    Complex.ofReal_mul]

end JointEntropy.Quantum
