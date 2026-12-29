import Conjectures.JointEntropy.QuantumDomain

/-! The Hermite functions with physicists' normalization before division
by the square root of the squared norm 2^n n!. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

/-- The physicists' Hermite recurrence, multiplied by the vacuum wavefunction. -/
def phi : ℕ → ℝ → ℝ
  | 0 => v0
  | 1 => fun x => 2*x*v0 x
  | n+2 => fun x => 2*x*phi (n+1) x - 2*(n+1:ℝ)*phi n x

lemma phi_succ (n : ℕ) (x : ℝ) :
    phi (n+1) x = 2*x*phi n x - 2*n*phi (n-1) x := by
  cases n <;> simp [phi]

theorem phi_deriv (n : ℕ) (x : ℝ) :
    HasDerivAt (phi n) (2*n*phi (n-1) x - x*phi n x) x := by
  have hd : HasDerivAt v0 (-x * v0 x) x := by
    refine (((((hasDerivAt_id' x).pow 2).neg.div_const 2).exp).div_const (√(√π))).congr_deriv ?_
    simp only [v0]
    norm_num
    ring
  induction n using Nat.twoStepInduction with
  | zero => simpa [phi] using hd
  | one =>
    refine (((hasDerivAt_id' x).const_mul 2).fun_mul hd).congr_deriv ?_
    norm_num [phi]
    ring
  | more n h h' =>
    have hu : HasDerivAt (phi n) (x*phi n x - phi (n+1) x) x := by
      refine h.congr_deriv ?_
      rw [phi_succ]
      ring
    refine ((((hasDerivAt_id' x).const_mul 2).fun_mul h').sub
      (hu.const_mul (2*(n+1:ℝ)))).congr_deriv ?_
    simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_ofNat, Nat.cast_one]
    rw [phi_succ (n+1)]
    push_cast
    ring

theorem phi_deriv_raise (n : ℕ) (x : ℝ) :
    HasDerivAt (phi n) (x*phi n x - phi (n+1) x) x := by
  refine (phi_deriv n x).congr_deriv ?_
  rw [phi_succ]
  ring

@[fun_prop] theorem continuous_phi (n : ℕ) : Continuous (phi n) :=
  continuous_iff_continuousAt.mpr fun x => (phi_deriv n x).continuousAt

theorem weighted_mem (n k : ℕ) : MemLp (fun x => x^k * phi n x) 2 volume := by
  have hv (r : ℕ) : MemLp (fun x => x^r * v0 x) 2 volume := by
    apply (memLp_two_iff_integrable_sq_norm (by fun_prop)).mpr
    refine (g1_monomial_integrable (r*2)).congr (ae_of_all _ fun x => ?_)
    simp only [Real.norm_eq_abs, sq_abs, mul_pow, v0_sq, pow_mul]
    ring
  induction n using Nat.twoStepInduction generalizing k with
  | zero => exact hv k
  | one =>
    refine ((hv (k+1)).const_mul 2).ae_eq (ae_of_all _ fun x => ?_)
    simp only [phi,pow_succ]
    ring
  | more n h h' =>
    refine (((h' (k+1)).const_mul 2).sub ((h k).const_mul (2*(n+1:ℝ)))).ae_eq
      (ae_of_all _ fun x => ?_)
    simp only [phi,pow_succ,Pi.sub_apply]
    ring

theorem phi_mem (n : ℕ) : MemLp (phi n) 2 volume := by
  simpa only [pow_zero, one_mul] using weighted_mem n 0

def pairing (n m : ℕ) := ∫ x, phi n x * phi m x

theorem pairing_succ (n m : ℕ) : pairing (n+1) m = 2*m*pairing n (m-1) := by
  have hd (x : ℝ) : HasDerivAt (fun y => phi n y * phi m y)
      (2*m*(phi n x * phi (m-1) x) - phi (n+1) x * phi m x) x := by
    exact ((phi_deriv_raise n x).fun_mul (phi_deriv m x)).congr_deriv (by ring)
  have h₀ := ((phi_mem n).integrable_mul (phi_mem (m-1))).const_mul (2*(m:ℝ))
  have h₁ := (phi_mem (n+1)).integrable_mul (phi_mem m)
  have he := integral_eq_zero_of_hasDerivAt_of_integrable hd (h₀.sub h₁)
    ((phi_mem n).integrable_mul (phi_mem m))
  erw [integral_sub h₀ h₁,integral_const_mul, sub_eq_zero] at he
  exact he.symm

def weight (n : ℕ) : ℝ := 2^n * n.factorial

lemma weight_pos (n : ℕ) : 0 < weight n :=
  mul_pos (by positivity) (by exact_mod_cast n.factorial_pos)

lemma weight_succ (n : ℕ) : weight (n+1) = 2*(n+1:ℝ)*weight n := by
  rw [weight, weight, Nat.factorial_succ, pow_succ]
  push_cast
  ring

theorem pairing_diag (n : ℕ) : pairing n n = weight n := by
  induction n with
  | zero =>
    simp only [pairing,phi,← sq,v0_sq,g1_integral]
    simp [weight]
  | succ n ih =>
    rw [pairing_succ, Nat.add_sub_cancel, ih, weight_succ]
    push_cast
    rfl

theorem pairing_zero {n m : ℕ} (h : n ≠ m) : pairing n m = 0 := by
  induction n generalizing m with
  | zero =>
    cases m with
    | zero => exact False.elim (h rfl)
    | succ m =>
      have he : pairing 0 (m+1) = pairing (m+1) 0 :=
        integral_congr_ae (ae_of_all _ fun x => mul_comm _ _)
      rw [he,pairing_succ]
      simp
  | succ n ih =>
    rw [pairing_succ]
    cases m with
    | zero => simp
    | succ m =>
      rw [Nat.add_sub_cancel, ih (by omega), mul_zero]

end JointEntropy.High
