import Conjectures.JointEntropy.HighIndependence
import Conjectures.JointEntropy.HighRates
import Conjectures.JointEntropy.MetaDomain

/-! Displaced rank-three ensembles before and after the common unitary. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Cov

def witness (n : ℕ) (t : ℝ) (d e : ℝ × ℝ) : Ensemble 3 :=
  mix ((highState n t).shift d.1 d.2) (ground.shift e.1 e.2) (t^2)

theorem witness_domain (n : ℕ) (t : ℝ) (d e : ℝ × ℝ) (i : Fin 3) :
    (witness n t d e i).InDomain := by
  fin_cases i
  · exact ((high_domain n t 0).shift _ _).scale _
  · exact ((high_domain n t 1).shift _ _).scale _
  · exact (Wave.vacuum_domain.shift _ _).scale _

variable {n : ℕ} {t : ℝ} (hn : 3 ≤ n) (ht : 0 < t) (h : t ≤ T) (d e : ℝ × ℝ)

include hn ht h in
theorem witness_trace : (witness n t d e).tr = 1 := by
  rw [witness, mix_trace _ _ (sq_pos_of_pos ht) (weight_lt ht h),
    Ensemble.trace_shift, Ensemble.trace_shift,high_trace (by omega) ht (sub_nonneg.mp (admissible h).le),
    ground_trace]
  push_cast
  ring

include hn ht h in
theorem witness_independent (hne : d.1 ≠ e.1) :
    LinearIndependent ℂ (fun i => (witness n t d e i).ket) := by
  apply Fintype.linearIndependent_iff.mpr
  intro g hg
  have hp := Ensemble.pointwise_zero _ g hg
  have hi := shifted_independent (n := n) (by omega) hne
    (g 0 * ↑(√(1-t^2)) * ↑(√(1/8-t)) + g 1 * ↑(√(1-t^2)) * ↑(√(7/8:ℝ)))
    (g 1 * ↑(√(1-t^2)) * ↑(√t) / ↑(√(weight n))) (g 2 * ↑(√(t^2))) (by
      intro x
      specialize hp x
      have hw : weight 0 = 1 := by simp [weight]
      simp only [Fin.sum_univ_three, witness, mix, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Ensemble.shift, highState, ground,
        Wave.scale, Wave.shift, Wave.plus, ← level_zero, level,hw,Real.sqrt_one,div_one,
        Complex.ofReal_div] at hp
      unfold shifted
      linear_combination hp)
  have he₀ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos (sub_pos.mpr (weight_lt ht h))).ne'
  have he₁ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos (sq_pos_of_pos ht)).ne'
  have ht₀ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos (admissible h)).ne'
  have ht₁ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos ht).ne'
  have hw := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos (weight_pos n)).ne'
  have g₂ := (mul_eq_zero.mp hi.2.2).resolve_right he₁
  have g₁ := (mul_eq_zero.mp ((mul_eq_zero.mp
    ((div_eq_zero_iff.mp hi.2.1).resolve_right hw)).resolve_right ht₁)).resolve_right he₀
  have h₀ := hi.1
  rw [g₁, zero_mul, zero_mul, add_zero] at h₀
  have g₀ := (mul_eq_zero.mp ((mul_eq_zero.mp h₀).resolve_right ht₀)).resolve_right he₀
  intro i
  fin_cases i
  · exact g₀
  · exact g₁
  · exact g₂

include ht h in
theorem witness_wigner (n : ℕ) (x p : ℝ) :
    (witness n t d e).wigner x p =
    ↑((1-t^2)*highW n t (x-d.1,p-d.2) + t^2*gauss (x-e.1,p-e.2) : ℝ) := by
  rw [witness,mix_wigner _ _ (sq_pos_of_pos ht) (weight_lt ht h),Ensemble.wigner_shift,
    Ensemble.wigner_shift,high_wigner n ht (sub_nonneg.mp (admissible h).le),ground_wigner]
  push_cast
  rfl

end JointEntropy.High
