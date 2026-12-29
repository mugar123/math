import Conjectures.JointEntropy.HighHermite

/-! Normalized oscillator eigenvectors in the Schrödinger representation. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def level (n : ℕ) : Wave where
  ψ x := ↑(phi n x / √(weight n))
  continuous := by fun_prop
  mem := by
    have h : MemLp (fun x => (↑(phi n x) : ℂ)) 2 volume :=
      (phi_mem n).congr_norm (by fun_prop) (ae_of_all _ fun x => by simp)
    refine (h.const_mul ((↑(√(weight n)):ℂ)⁻¹)).ae_eq (ae_of_all _ fun x => ?_)
    push_cast
    ring

theorem level_inner (n m : ℕ) :
    ⟪(level n).ket, (level m).ket⟫_ℂ = ↑(pairing m n / (√(weight m)*√(weight n))) := by
  rw [Wave.ket_inner]
  simp only [level, Complex.conj_ofReal, ← Complex.ofReal_mul, div_mul_div_comm,
    integral_complex_ofReal, integral_div, pairing]

@[simp] theorem level_norm (n : ℕ) : ⟪(level n).ket, (level n).ket⟫_ℂ = 1 := by
  rw [level_inner,pairing_diag,Real.mul_self_sqrt (weight_pos n).le,div_self (weight_pos n).ne',
    Complex.ofReal_one]

theorem level_orthogonal {n m : ℕ} (h : n ≠ m) :
    ⟪(level n).ket, (level m).ket⟫_ℂ = 0 := by
  rw [level_inner, pairing_zero h.symm, zero_div, Complex.ofReal_zero]

theorem level_zero : level 0 = vacuum := by
  have hw : weight 0 = 1 := by simp [weight]
  unfold level vacuum normalized
  simp only [phi,hw,Real.sqrt_one,div_one]

theorem level_deriv (n : ℕ) (x : ℝ) :
    HasDerivAt (level n).ψ (↑((x*phi n x - phi (n+1) x)/√(weight n)) : ℂ) x :=
  ((phi_deriv_raise n x).div_const _).ofReal_comp

theorem level_domain (n : ℕ) : (level n).InDomain := by
  have hm (r : ℕ) (k : ℕ) :
      MemLp (fun x => (↑(x^k * phi r x) : ℂ)) 2 volume :=
    (weighted_mem r k).congr_norm (by fun_prop) (ae_of_all _ fun x => by simp)
  have hc : MemLp (fun x => (↑(x * phi n x) : ℂ)) 2 volume := by simpa using hm n 1
  have hd : MemLp (fun x => (↑(phi (n+1) x) : ℂ)) 2 volume := by simpa using hm (n+1) 0
  refine ⟨fun x => (level_deriv n x).differentiableAt,?_,?_⟩
  · refine (hc.const_mul ((↑(√(weight n)):ℂ)⁻¹)).ae_eq (ae_of_all _ fun x => ?_)
    simp only [Xop,level]
    push_cast
    ring
  · refine ((hc.sub hd).const_mul ((↑(√(weight n)):ℂ)⁻¹)).ae_eq (ae_of_all _ fun x => ?_)
    rw [(level_deriv n x).deriv]
    simp only [Pi.sub_apply]
    push_cast
    ring

theorem level_number (n : ℕ) (x : ℝ) :
    numberOp (level n).ψ x = n * (level n).ψ x := by
  have hd : deriv (level n).ψ =
      fun y => (↑((y * phi n y - phi (n+1) y)/√(weight n)) : ℂ) :=
    funext fun y => (level_deriv n y).deriv
  have hd' := ((((hasDerivAt_id' x).fun_mul (phi_deriv_raise n x)).fun_sub
    (phi_deriv (n+1) x)).div_const (√(weight n))).ofReal_comp
  rw [numberOp,hd,hd'.deriv]
  simp only [level,Nat.add_sub_cancel]
  push_cast
  ring

end JointEntropy.High
