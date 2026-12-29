import Conjectures.JointEntropy.HighLevels

/-! Wigner integral of the unnormalized dyad |m⟩⟨n|. Raising either index
is justified by integration by parts on the whole line. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def A (x p : ℝ) : ℂ := 2*((x:ℂ)-I*p)
def B (x p : ℝ) : ℂ := 2*((x:ℂ)+I*p)

lemma AB (x p : ℝ) : A x p * B x p = ↑(4*(x^2+p^2) : ℝ) := by
  unfold A B
  push_cast
  ring_nf
  rw [Complex.I_sq]
  ring

def kernel (m n : ℕ) (x p y : ℝ) : ℂ := Complex.exp (I * (-2 * p) * y) *
  (↑(phi m (x+y)) * (↑(phi n (x-y)) : ℂ))

theorem kernel_integrable (m n : ℕ) (x p : ℝ) : Integrable (kernel m n x p) := by
  apply Integrable.bdd_mul (c := 1) _ (by fun_prop)
    (ae_of_all _ fun y => by simp [Complex.norm_exp])
  have hr : MemLp (fun y => phi n (x-y)) 2 volume := by
    apply (memLp_two_iff_integrable_sq_norm (by fun_prop)).mpr
    exact ((memLp_two_iff_integrable_sq_norm
      (phi_mem n).aestronglyMeasurable).mp (phi_mem n)).comp_sub_left x
  have hl := (phi_mem m).comp_measurePreserving (measurePreserving_add_left volume x)
  exact ((hl.integrable_mul hr).ofReal (𝕜 := ℂ)).congr
    (ae_of_all _ fun y => by simp [Function.comp_apply])

private lemma phase_deriv (p y : ℝ) :
    HasDerivAt (fun t : ℝ => Complex.exp (I * (-2 * p) * t))
      ((I * (-2 * p)) * Complex.exp (I * (-2 * p) * y)) y := by
  have d : HasDerivAt (fun x : ℝ => (x : ℂ)) 1 y := by
    simpa using (hasDerivAt_id' y).ofReal_comp
  exact ((d.const_mul (I * (-2 * p))).cexp).congr_deriv (by ring)

theorem kernel_deriv_left (m n : ℕ) (x p y : ℝ) :
    HasDerivAt (kernel m n x p) (A x p * kernel m n x p y -
      kernel (m+1) n x p y - 2*n*kernel m (n-1) x p y) y := by
  have hl := ((phi_deriv_raise m (x+y)).comp y ((hasDerivAt_id' y).const_add x)).ofReal_comp
  have hr := ((phi_deriv n (x-y)).comp y ((hasDerivAt_id' y).const_sub x)).ofReal_comp
  refine ((phase_deriv p y).fun_mul (hl.fun_mul hr)).congr_deriv ?_
  simp only [A,kernel,Function.comp_apply]
  push_cast
  ring

theorem kernel_deriv_right (m n : ℕ) (x p y : ℝ) :
    HasDerivAt (kernel m n x p) (kernel m (n+1) x p y +
      2*m*kernel (m-1) n x p y - B x p * kernel m n x p y) y := by
  have hl := ((phi_deriv m (x+y)).comp y ((hasDerivAt_id' y).const_add x)).ofReal_comp
  have hr := ((phi_deriv_raise n (x-y)).comp y ((hasDerivAt_id' y).const_sub x)).ofReal_comp
  refine ((phase_deriv p y).fun_mul (hl.fun_mul hr)).congr_deriv ?_
  simp only [B,kernel,Function.comp_apply]
  push_cast
  ring

def W (m n : ℕ) (x p : ℝ) := (∫ y, kernel m n x p y) / (π:ℂ)

theorem W_left (m n : ℕ) (x p : ℝ) :
    W (m+1) n x p = A x p * W m n x p - 2*n*W m (n-1) x p := by
  have h₀ := (kernel_integrable m n x p).const_mul (A x p)
  have h₁ := kernel_integrable (m+1) n x p
  have h₂ := (kernel_integrable m (n-1) x p).const_mul (2*(n:ℂ))
  have he := integral_eq_zero_of_hasDerivAt_of_integrable (kernel_deriv_left m n x p)
    ((h₀.sub h₁).sub h₂) (kernel_integrable m n x p)
  erw [integral_sub (h₀.sub h₁) h₂,integral_sub h₀ h₁] at he
  simp only [integral_const_mul] at he
  unfold W
  linear_combination -he / (π:ℂ)

theorem W_right (m n : ℕ) (x p : ℝ) :
    W m (n+1) x p = B x p * W m n x p - 2*m*W (m-1) n x p := by
  have h₀ := kernel_integrable m (n+1) x p
  have h₁ := (kernel_integrable (m-1) n x p).const_mul (2*(m:ℂ))
  have h₂ := (kernel_integrable m n x p).const_mul (B x p)
  have he := integral_eq_zero_of_hasDerivAt_of_integrable (kernel_deriv_right m n x p)
    ((h₀.add h₁).sub h₂) (kernel_integrable m n x p)
  erw [integral_sub (h₀.add h₁) h₂,integral_add h₀ h₁] at he
  simp only [integral_const_mul] at he
  unfold W
  linear_combination he / (π:ℂ)

theorem W_zero (x p : ℝ) : W 0 0 x p = ↑(gauss (x,p)) := by
  rw [← ground_wigner,Ensemble.wigner]
  simp only [ground,Ensemble.kernel,Fin.sum_univ_one,vacuum,normalized,
    Complex.conj_ofReal,W,kernel,phi]

theorem W_vacR (m : ℕ) (x p : ℝ) : W m 0 x p = (A x p)^m * ↑(gauss (x,p)) := by
  induction m with
  | zero => simp [W_zero]
  | succ m ih => rw [W_left,ih,pow_succ]; simp; ring

theorem W_vacL (n : ℕ) (x p : ℝ) : W 0 n x p = (B x p)^n * ↑(gauss (x,p)) := by
  induction n with
  | zero => simp [W_zero]
  | succ n ih => rw [W_right,ih,pow_succ]; simp; ring

end JointEntropy.High
