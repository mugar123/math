import Conjectures.JointEntropy.FockProjection
import Conjectures.JointEntropy.BarrierFourier

/-!
# The number form and the two measured quadratures

We describe each unbounded operator by its graph in L². The frequency
variable in Mathlib's Fourier transform is ξ, so momentum is 2πξ.
The annihilation identity below holds throughout the common domain,
including vectors without a differentiable representative.
-/

open Real MeasureTheory InnerProductSpace Filter Topology FourierTransform
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Fock
open Quantum High

/-- Position and momentum applied to an L² vector, in units [X,P] = i. -/
structure Quadratures (f x p : H) : Prop where
  position : (⇑x) =ᵐ[volume] fun t : ℝ => (t:ℂ) * f t
  momentum : (⇑(𝓕 p : H)) =ᵐ[volume] fun ξ : ℝ => ↑(2*π*ξ) * (𝓕 f : H) ξ

theorem wave_forms {w : Wave} (h : w.InDomain) : Quadratures w.ket h.xKet h.pKet := by
  constructor
  · filter_upwards [h.2.1.coeFn_toLp, w.ae_ket] with t ht hw
    rw [Wave.InDomain.xKet, ht, hw, Xop]
  · filter_upwards [Barrier.wave_fourier_ae h, Barrier.momentum_fourier_ae h] with ξ hw hp
    rw [hp,hw,Cov.kineticFourier]

namespace Quadratures

variable {f x p g y q : H}

theorem unique (h : Quadratures f x p) (h' : Quadratures f y q) : x = y ∧ p = q := by
  refine ⟨Lp.ext (h.position.trans h'.position.symm), ?_⟩
  have he : (𝓕 p : H) = 𝓕 q := Lp.ext (h.momentum.trans h'.momentum.symm)
  simpa only [fourierInv_fourier_eq] using congrArg (fun v : H => (𝓕⁻ v : H)) he

theorem sub (h : Quadratures f x p) (h' : Quadratures g y q) :
    Quadratures (f - g) (x - y) (p - q) := by
  constructor
  · filter_upwards [Lp.coeFn_sub x y, Lp.coeFn_sub f g, h.position, h'.position]
      with t hxy hfg hx hy
    rw [hxy,hfg,Pi.sub_apply,Pi.sub_apply,hx,hy,mul_sub]
  · have hs (v w : H) : (𝓕 (v - w) : H) = 𝓕 v - 𝓕 w :=
      (Lp.fourierTransformₗᵢ ℝ ℂ).map_sub v w
    rw [hs,hs]
    filter_upwards [Lp.coeFn_sub (𝓕 p : H) (𝓕 q), Lp.coeFn_sub (𝓕 f : H) (𝓕 g),
      h.momentum, h'.momentum] with t hpq hfg hp hq
    rw [hpq,hfg,Pi.sub_apply,Pi.sub_apply,hp,hq,mul_sub]

theorem smul (h : Quadratures f x p) (a : ℂ) :
    Quadratures (a • f) (a • x) (a • p) := by
  constructor
  · filter_upwards [Lp.coeFn_smul a x, Lp.coeFn_smul a f, h.position] with t hax haf hx
    rw [hax,haf,Pi.smul_apply,Pi.smul_apply,hx,smul_eq_mul,smul_eq_mul,mul_left_comm]
  · rw [fourier_smul, fourier_smul]
    filter_upwards [Lp.coeFn_smul a (𝓕 p : H), Lp.coeFn_smul a (𝓕 f : H), h.momentum]
      with t hap haf hp
    rw [hap,haf,Pi.smul_apply,Pi.smul_apply,hp,smul_eq_mul,smul_eq_mul,mul_left_comm]

theorem add (h : Quadratures f x p) (h' : Quadratures g y q) :
    Quadratures (f + g) (x + y) (p + q) := by
  simpa only [neg_smul,one_smul,sub_neg_eq_add] using h.sub (h'.smul (-1))

private lemma multiplier_inner {a : ℝ → ℝ}
    (hf : (⇑x) =ᵐ[volume] fun t => (a t:ℂ) * f t)
    (hg : (⇑y) =ᵐ[volume] fun t => (a t:ℂ) * g t) :
    ⟪f,y⟫_ℂ = ⟪x,g⟫_ℂ := by
  rw [L2.inner_def,L2.inner_def]
  apply integral_congr_ae
  filter_upwards [hf,hg] with t hx hy
  rw [hx,hy,RCLike.inner_apply,RCLike.inner_apply,map_mul,Complex.conj_ofReal]
  ring

theorem inner_X (h : Quadratures f x p) (h' : Quadratures g y q) :
    ⟪f,y⟫_ℂ = ⟪x,g⟫_ℂ := multiplier_inner (a := id) h.position h'.position

theorem inner_P (h : Quadratures f x p) (h' : Quadratures g y q) :
    ⟪f,q⟫_ℂ = ⟪p,g⟫_ℂ := by
  rw [← Lp.inner_fourier_eq, ← Lp.inner_fourier_eq p]
  exact multiplier_inner (a := fun ξ => 2*π*ξ) h.momentum h'.momentum

end Quadratures

/-- Action of P + iX on the n-th oscillator level. -/
theorem raise_level (n : ℕ) :
    (level_domain n).pKet + I • (level_domain n).xKet =
      (I * ↑(√(2*(n+1:ℝ)))) • (level (n+1)).ket := by
  have hp : (↑(√(2*(n+1:ℝ))) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (by positivity)
  have hw : (↑(√(weight n)) : ℂ) ≠ 0 :=
    Complex.ofReal_ne_zero.mpr (sqrt_pos.mpr (weight_pos n)).ne'
  apply Lp.ext
  filter_upwards [Lp.coeFn_add (level_domain n).pKet (I • (level_domain n).xKet),
    Lp.coeFn_smul I (level_domain n).xKet, (level_domain n).memP.coeFn_toLp,
    (level_domain n).2.1.coeFn_toLp,
    Lp.coeFn_smul (I * ↑(√(2*(n+1:ℝ)))) (level (n+1)).ket, (level (n+1)).ae_ket]
    with t h₁ h₂ h₃ h₄ h₅ h₆
  rw [h₁,h₅,Pi.add_apply,h₂,Pi.smul_apply,Pi.smul_apply,smul_eq_mul,smul_eq_mul,
    Wave.InDomain.pKet,Wave.InDomain.xKet,h₃,h₄,h₆,Pop,Xop,(level_deriv n t).deriv]
  simp only [level, weight_succ, Real.sqrt_mul (by positivity : (0:ℝ) ≤ 2*(n+1:ℝ))]
  push_cast
  field_simp
  ring

namespace Quadratures
variable {f x p : H}

theorem lower_coeff (h : Quadratures f x p) (n : ℕ) :
    coeff (p - I • x) n = -I * ↑(√(2*(n+1:ℝ))) * coeff f (n+1) := by
  have ht := wave_forms (level_domain n)
  have he := congrArg (fun v : H => ⟪v,f⟫_ℂ) (raise_level n)
  simp only [inner_add_left,inner_smul_left,map_mul,Complex.conj_I,Complex.conj_ofReal] at he
  rw [coeff,coeff,inner_sub_right,inner_smul_right,ht.inner_X h,ht.inner_P h]
  simpa only [neg_mul, ← sub_eq_add_neg] using he

theorem energy_sum (h : Quadratures f x p) :
    HasSum (fun n : ℕ => (n:ℝ)*‖coeff f n‖^2) (‖p - I • x‖^2/2) := by
  rw [← hasSum_nat_add_iff' 1, Finset.sum_range_one, Nat.cast_zero, zero_mul, sub_zero]
  refine ((parseval (p - I • x)).div_const 2).congr_fun ?_
  intro n
  rw [h.lower_coeff, norm_mul, norm_mul, norm_neg, Complex.norm_I, one_mul,
    Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs, Real.sq_sqrt (by positivity)]
  push_cast
  ring

theorem finiteEnergy (h : Quadratures f x p) : FiniteEnergy f :=
  h.energy_sum.summable

theorem energy_eq (h : Quadratures f x p) : energy f = ‖p - I • x‖^2/2 :=
  h.energy_sum.tsum_eq

end Quadratures

/-- Spectral and differential number forms agree on the classical domain. -/
theorem wave_energy {w : Wave} (h : w.InDomain) :
    ‖h.xKet‖^2 + ‖h.pKet‖^2 = 2*energy w.ket + ‖w.ket‖^2 := by
  rw [(wave_forms h).energy_eq, Cov.oscillator_identity h]
  ring







end JointEntropy.Fock
