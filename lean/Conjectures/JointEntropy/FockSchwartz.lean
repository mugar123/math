import Conjectures.JointEntropy.FockForms
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas

/-!
# Schwartz representatives of the number projections

The derivative of an unnormalized level is a linear combination of the
two adjacent levels. Thus rapid decay of the levels also controls all
their derivatives, directly in Mathlib's Schwartz topology.
-/

open Real MeasureTheory InnerProductSpace
open scoped ComplexConjugate InnerProductSpace SchwartzMap ContDiff ENNReal
noncomputable section
namespace JointEntropy.Fock
open Quantum High

private def Rapid (f : ℝ → ℝ) := ∀ k : ℕ, ∃ C : ℝ, ∀ x : ℝ, ‖x‖^k * ‖f x‖ ≤ C

private theorem Rapid.sub {f g : ℝ → ℝ} (hf : Rapid f) (hg : Rapid g) :
    Rapid (fun x => f x - g x) := by
  intro k
  obtain ⟨C,hC⟩ := hf k
  obtain ⟨D,hD⟩ := hg k
  refine ⟨C+D, fun x => ?_⟩
  refine (mul_le_mul_of_nonneg_left (norm_sub_le _ _) (by positivity : 0 ≤ ‖x‖^k)).trans ?_
  rw [mul_add]
  exact add_le_add (hC _) (hD _)

private theorem Rapid.const_mul {f : ℝ → ℝ} (hf : Rapid f) (a : ℝ) :
    Rapid (fun x => a * f x) := by
  intro k
  obtain ⟨C,hC⟩ := hf k
  refine ⟨‖a‖*C, fun x => ?_⟩
  rw [norm_mul,mul_left_comm]
  exact mul_le_mul_of_nonneg_left (hC x) (norm_nonneg _)

private theorem Rapid.mul_x {f : ℝ → ℝ} (hf : Rapid f) : Rapid (fun x => x*f x) := by
  intro k
  obtain ⟨C,hC⟩ := hf (k+1)
  refine ⟨C, fun x => ?_⟩
  rw [norm_mul, ← mul_assoc, ← pow_succ]
  exact hC x

private theorem rapid_vacuum : Rapid v0 := by
  intro k
  refine ⟨exp (1/2) * k.factorial / √(√π), fun x => ?_⟩
  rw [Real.norm_eq_abs,Real.norm_eq_abs,abs_of_pos (v0_pos _),v0,← mul_div_assoc]
  apply div_le_div_of_nonneg_right _ (by positivity)
  have h : |x|^k ≤ exp |x| * k.factorial :=
    (div_le_iff₀ (by positivity : (0:ℝ) < k.factorial)).mp
      (pow_div_factorial_le_exp |x| (abs_nonneg x) k)
  refine (mul_le_mul_of_nonneg_right h (exp_pos _).le).trans ?_
  rw [mul_right_comm, ← exp_add]
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  apply exp_le_exp.mpr
  nlinarith only [sq_nonneg (|x|-1),sq_abs x]

private theorem rapid_phi (n : ℕ) : Rapid (phi n) := by
  induction n using Nat.twoStepInduction with
  | zero => exact rapid_vacuum
  | one => simpa only [phi,mul_assoc] using rapid_vacuum.mul_x.const_mul 2
  | more n h h' =>
    simpa only [phi,mul_assoc] using
      (h'.mul_x.const_mul 2).sub (h.const_mul (2*(n+1:ℝ)))

@[fun_prop] theorem smooth_phi (n : ℕ) : ContDiff ℝ ∞ (phi n) := by
  induction n using Nat.twoStepInduction with
  | zero => rw [phi]; unfold v0; fun_prop
  | one => rw [phi]; unfold v0; fun_prop
  | more n h h' => rw [phi]; fun_prop

private theorem deriv_phi_adjacent (n : ℕ) :
    deriv (phi n) = fun x => (n:ℝ) * phi (n-1) x - (1/2) * phi (n+1) x := by
  funext x
  rw [(phi_deriv n x).deriv,phi_succ]
  ring

private theorem rapid_iterated (n j : ℕ) : Rapid (iteratedDeriv j (phi n)) := by
  induction j generalizing n with
  | zero => simpa using rapid_phi n
  | succ j ih =>
    have he : iteratedDeriv (j+1) (phi n) = fun x =>
        (n:ℝ) * iteratedDeriv j (phi (n-1)) x - (1/2)*iteratedDeriv j (phi (n+1)) x := by
      rw [iteratedDeriv_succ',deriv_phi_adjacent]
      funext x
      have hs (k : ℕ) : ContDiffAt ℝ j (phi k) x :=
        ((smooth_phi k).of_le (by simp)).contDiffAt
      rw [iteratedDeriv_fun_sub (contDiffAt_const.mul (hs (n-1))) (contDiffAt_const.mul (hs (n+1))),
        iteratedDeriv_const_mul_field,iteratedDeriv_const_mul_field]
    rw [he]
    exact ((ih _).const_mul _).sub ((ih _).const_mul _)

private def phiSchwartz (n : ℕ) : 𝓢(ℝ,ℝ) where
  toFun := phi n
  smooth' := smooth_phi n
  decay' k j := by
    simp_rw [norm_iteratedFDeriv_eq_norm_iteratedDeriv]
    exact rapid_iterated n j k

/-- The exact normalized wave used in the construction. -/
def levelSchwartz (n : ℕ) : 𝓢(ℝ,ℂ) :=
  (↑(√(weight n)) : ℂ)⁻¹ • (phiSchwartz n).postcompCLM Complex.ofRealCLM

theorem levelSchwartz_apply (n : ℕ) (x : ℝ) : levelSchwartz n x = (level n).ψ x := by
  rw [levelSchwartz,smul_apply,SchwartzMap.postcompCLM_apply,smul_eq_mul]
  change (↑(√(weight n)) : ℂ)⁻¹ * ↑(phi n x) = ↑(phi n x / √(weight n))
  rw [Complex.ofReal_div,div_eq_inv_mul]

theorem levelSchwartz_ket (n : ℕ) : (levelSchwartz n).toLp 2 = (level n).ket := by
  apply Lp.ext
  filter_upwards [(levelSchwartz n).coeFn_toLp 2 volume,
    (level n).ae_ket] with x h₁ h₂
  rw [h₁,h₂,levelSchwartz_apply]

/-- The partial sum as a Schwartz function. -/
def projSchwartz (n : ℕ) (f : H) : 𝓢(ℝ,ℂ) :=
  ∑ k ∈ Finset.range (n+1), coeff f k • levelSchwartz k

theorem projSchwartz_ket (n : ℕ) (f : H) :
    (projSchwartz n f).toLp 2 = proj n f := by
  change SchwartzMap.toLpCLM ℂ ℂ 2 volume (projSchwartz n f) = _
  rw [projSchwartz,map_sum,proj_apply]
  simp only [map_smul,SchwartzMap.toLpCLM_apply,levelSchwartz_ket]

/-- Passing from Schwartz functions to the continuous wave convention. -/
def asWave (s : 𝓢(ℝ,ℂ)) : Wave where
  ψ := s
  continuous := s.continuous
  mem := s.memLp 2 volume

theorem asWave_ket (s : 𝓢(ℝ,ℂ)) : (asWave s).ket = s.toLp 2 := by
  apply Lp.ext
  filter_upwards [(asWave s).ae_ket, s.coeFn_toLp 2 volume]
    with x h₁ h₂
  rw [h₁,h₂]
  rfl

theorem asWave_domain (s : 𝓢(ℝ,ℂ)) : (asWave s).InDomain := by
  refine ⟨s.differentiable,?_,?_⟩
  · have hg : (inner ℝ · (1:ℝ)).HasTemperateGrowth := by fun_prop
    refine ((SchwartzMap.smulLeftCLM ℂ (inner ℝ · (1:ℝ)) s).memLp 2 volume).ae_eq
      (ae_of_all _ fun x => ?_)
    rw [SchwartzMap.smulLeftCLM_apply_apply hg,Real.inner_apply,mul_one,Complex.real_smul]
    rfl
  · exact ((SchwartzMap.derivCLM ℂ ℂ s).memLp 2 volume).ae_eq
      (ae_of_all _ fun x => SchwartzMap.derivCLM_apply ℂ s x)

theorem proj_forms (n : ℕ) (f : H) :
    Quadratures (proj n f) (asWave_domain (projSchwartz n f)).xKet
      (asWave_domain (projSchwartz n f)).pKet := by
  have h := wave_forms (asWave_domain (projSchwartz n f))
  rw [asWave_ket,projSchwartz_ket] at h
  exact h






end JointEntropy.Fock
