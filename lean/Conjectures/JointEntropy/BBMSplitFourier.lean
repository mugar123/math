import Conjectures.JointEntropy.BBMSplitJoint

/-! Fourier sign and endpoints for a finite input.
The Fourier integral of each unnormalized Hermite function satisfies a
two-step recurrence by integration by parts. The common vacuum factor
is evaluated with the same Gaussian transform as in the Wigner proof. -/

open Real MeasureTheory Set Finset
open Complex (I)
open scoped InnerProductSpace ComplexConjugate SchwartzMap
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum High

private def modPhi (n : ℕ) (p x : ℝ) : ℂ :=
  Complex.exp (-I * p * x) * ↑(phi n x)

private def transform (n : ℕ) (p : ℝ) : ℂ := ∫ x, modPhi n p x

private lemma modPhi_int (n : ℕ) (p : ℝ) : Integrable (modPhi n p) := by
  have hw := Complex.ofReal_ne_zero.mpr (sqrt_pos.mpr (weight_pos n)).ne'
  have hi := Wave.modulated_int (Cov.domain_L1 (level_domain n)) p
  refine (hi.mul_const (↑(√(weight n)):ℂ)).congr (ae_of_all _ fun x => ?_)
  simp only [Wave.modulated, level, Complex.ofReal_div, modPhi]
  field_simp

private lemma transform_succ (n : ℕ) (p : ℝ) :
    transform (n+1) p = 2*n*transform (n-1) p - 2*I*p*transform n p := by
  have hd (x : ℝ) : HasDerivAt (fun y => (2:ℂ)*modPhi n p y)
      (2*n*modPhi (n-1) p x - 2*I*p*modPhi n p x - modPhi (n+1) p x) x := by
    have d : HasDerivAt (fun y : ℝ => (y:ℂ)) 1 x := by
      simpa using (hasDerivAt_id' x).ofReal_comp
    refine ((((d.const_mul (-I*p)).cexp).fun_mul
      (phi_deriv n x).ofReal_comp).const_mul 2).congr_deriv ?_
    unfold modPhi
    rw [phi_succ]
    push_cast
    ring
  have h₀ := (modPhi_int (n-1) p).const_mul (2*(n:ℂ))
  have h₁ := (modPhi_int n p).const_mul (2*I*p)
  have h₂ := modPhi_int (n+1) p
  have he := integral_eq_zero_of_hasDerivAt_of_integrable hd
    ((h₀.sub h₁).sub h₂) ((modPhi_int n p).const_mul (2:ℂ))
  erw [integral_sub (h₀.sub h₁) h₂, integral_sub h₀ h₁,
    integral_const_mul, integral_const_mul, sub_eq_zero] at he
  exact he.symm

private lemma transform_zero (p : ℝ) :
    transform 0 p = ↑(√(2*π)) * ↑(v0 p) := by
  have he (x : ℝ) : modPhi 0 p x = (Complex.exp (I * (-(p:ℂ)) * x) *
      Complex.exp (-(1/2:ℂ) * x^2)) / ↑(√(√π)) := by
    simp only [modPhi, phi, v0, Complex.ofReal_div, Complex.ofReal_exp]
    push_cast
    ring_nf
  unfold transform
  simp_rw [he]
  rw [integral_div, fourierIntegral_gaussian (show 0 < (1/2:ℂ).re by norm_num)]
  rw [show (π:ℂ)/(1/2:ℂ) = ↑(2*π:ℝ) by push_cast; ring]
  rw [v0, Complex.ofReal_div, Complex.ofReal_exp, Real.sqrt_eq_rpow (2*π),
    Complex.ofReal_cpow (by positivity)]
  push_cast
  ring_nf

private lemma transform_eq (n : ℕ) (p : ℝ) :
    transform n p = ↑(√(2*π)) * (-I)^n * ↑(phi n p) := by
  induction n using Nat.twoStepInduction with
  | zero => simp [transform_zero, phi]
  | one =>
    rw [transform_succ 0, transform_zero, phi]
    push_cast
    ring
  | more n h h' =>
    rw [transform_succ (n+1), Nat.add_sub_cancel, h, h', phi]
    push_cast
    rw [show (-I)^(n+2) = (-I)^n * (-1) by rw [pow_add, neg_sq, Complex.I_sq], pow_succ]
    ring_nf
    rw [Complex.I_sq]
    ring

/-- The measured physical momentum of each normalized Hermite level. -/
theorem level_momentum (n : ℕ) (p : ℝ) :
    (level n).momentum p = (-I)^n * (level n).ψ p := by
  have he (x : ℝ) : (level n).modulated p x = modPhi n p x / ↑(√(weight n)) := by
    simp only [Wave.modulated, level, modPhi, Complex.ofReal_div, mul_div_assoc]
  unfold Wave.momentum
  simp_rw [he, integral_div]
  rw [← transform, transform_eq]
  have hπ : (↑(√(2*π)):ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (by positivity)
  have hw := Complex.ofReal_ne_zero.mpr (sqrt_pos.mpr (weight_pos n)).ne'
  simp only [level, Complex.ofReal_div]
  field_simp

def wave (N : ℕ) (c : ℕ → ℂ) : Wave :=
  ⟨synth N c, synth_continuous N c, synth_mem N c⟩

theorem wave_ket (N : ℕ) (c : ℕ → ℂ) : (wave N c).ket = vector N c :=
  Lp.ext ((wave N c).ae_ket.trans (vector_ae N c).symm)

theorem wave_domain (N : ℕ) (c : ℕ → ℂ) : (wave N c).InDomain := by
  let s : 𝓢(ℝ,ℂ) := ∑ j ∈ range (N+1), c j • Fock.levelSchwartz j
  have he : (wave N c).ψ = (Fock.asWave s).ψ := by
    funext x
    simp only [wave, synth, Fock.asWave, s, _root_.sum_apply, smul_apply,
      Fock.levelSchwartz_apply, smul_eq_mul]
  unfold Wave.InDomain
  rw [he]
  exact Fock.asWave_domain s

theorem wave_momentum (N : ℕ) (c : ℕ → ℂ) (p : ℝ) :
    (wave N c).momentum p = synth N (turn c) p := by
  have he (x : ℝ) : (wave N c).modulated p x =
      ∑ j ∈ range (N+1), c j * (level j).modulated p x := by
    simp only [Wave.modulated, wave, synth, mul_sum]
    exact sum_congr rfl fun j _ => by ring
  unfold Wave.momentum
  simp_rw [he]
  rw [integral_finsetSum _ (fun j _ =>
    (Wave.modulated_int (Cov.domain_L1 (level_domain j)) p).const_mul (c j)), sum_div]
  refine sum_congr rfl fun j _ => ?_
  rw [integral_const_mul, mul_div_assoc, ← Wave.momentum, level_momentum, turn]
  ring





end JointEntropy.BBM.Split
