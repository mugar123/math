import Conjectures.JointEntropy.HighKernel

/-! The three-term recurrence for the ordinary Laguerre polynomials
is exactly the recurrence obtained from the two raising identities. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def laguerre : ℕ → ℝ → ℝ
  | 0 => fun _ => 1
  | 1 => fun s => 1-s
  | n+2 => fun s => ((2*n+3-s)*laguerre (n+1) s - (n+1:ℝ)*laguerre n s)/(n+2:ℝ)

def diag (n : ℕ) (s : ℝ) := (-1:ℝ)^n * laguerre n s

@[simp] theorem diag_zero (s : ℝ) : diag 0 s = 1 := by simp [diag,laguerre]
@[simp] theorem diag_one (s : ℝ) : diag 1 s = s-1 := by simp [diag,laguerre]

lemma diag_succ (n : ℕ) (s : ℝ) :
    (n+2:ℝ)*diag (n+2) s = (s-2*n-3)*diag (n+1) s - (n+1:ℝ)*diag n s := by
  simp only [diag, laguerre, pow_succ]
  field_simp
  ring

lemma diag_weight (n : ℕ) (s : ℝ) :
    weight (n+2)*diag (n+2) s =
    (2*s - 4*n - 6)*(weight (n+1)*diag (n+1) s) -
    4*(n+1:ℝ)^2*(weight n*diag n s) := by
  rw [weight_succ (n+1),weight_succ]
  push_cast
  linear_combination 4*((n:ℝ)+1)*weight n * diag_succ n s

theorem W_diag_step (n : ℕ) (x p : ℝ) :
    W (n+2) (n+2) x p =
    ↑(4*(x^2+p^2) - 4*n - 6:ℝ) * W (n+1) (n+1) x p -
    4*((n:ℂ)+1)^2 * W n n x p := by
  have he := W_left n (n+1) x p
  rw [Nat.add_sub_cancel] at he
  rw [W_left (n+1),W_right (n+1) (n+1),Nat.add_sub_cancel,show n+2-1=n+1 by omega,
    mul_sub, ← mul_assoc, AB]
  push_cast at he ⊢
  linear_combination 2*((n:ℂ)+1)*he

theorem W_diag (n : ℕ) (x p : ℝ) :
    W n n x p = ↑(weight n * diag n (2*(x^2+p^2)) * gauss (x,p)) := by
  induction n using Nat.twoStepInduction with
  | zero => simp [W_zero,weight]
  | one =>
    rw [W_left 0,W_vacL,W_zero,pow_one,← mul_assoc,AB,diag_one]
    norm_num [weight]
    ring
  | more n h h' =>
    rw [W_diag_step,h',h,diag_weight]
    push_cast
    ring

/-- The normalized dyad Wigner integral, using the same phase convention as
the positive finite ensembles. -/
def dyad (m n : ℕ) (x p : ℝ) :=
  (∫ y : ℝ, Complex.exp (I * (-2 * p) * y) *
    ((level m).ψ (x+y) * conj ((level n).ψ (x-y)))) / π

theorem dyad_eq (m n : ℕ) (x p : ℝ) :
    dyad m n x p = W m n x p / ↑(√(weight m)*√(weight n)) := by
  unfold dyad W
  rw [div_right_comm]
  refine congrArg (fun z : ℂ => z / π) ?_
  rw [← integral_div]
  apply integral_congr_ae
  refine ae_of_all _ fun y => ?_
  simp only [level,Complex.conj_ofReal,kernel]
  push_cast
  ring

theorem dyad_diag (n : ℕ) (x p : ℝ) :
    dyad n n x p = ↑(gauss (x,p) * diag n (2*(x^2+p^2))) := by
  rw [dyad_eq,W_diag,Real.mul_self_sqrt (weight_pos n).le,← Complex.ofReal_div]
  have hw := weight_pos n
  congr 1
  field_simp

theorem dyad_vacR (n : ℕ) (x p : ℝ) :
    dyad n 0 x p = ↑(gauss (x,p)) * A x p ^ n / ↑(√(weight n)) := by
  have h₀ : weight 0 = 1 := by simp [weight]
  rw [dyad_eq,W_vacR,h₀,Real.sqrt_one,mul_one,mul_comm]

theorem dyad_vacL (n : ℕ) (x p : ℝ) :
    dyad 0 n x p = ↑(gauss (x,p)) * B x p ^ n / ↑(√(weight n)) := by
  have h₀ : weight 0 = 1 := by simp [weight]
  rw [dyad_eq,W_vacL,h₀,Real.sqrt_one,one_mul,mul_comm]

end JointEntropy.High
