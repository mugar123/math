import Conjectures.JointEntropy.QuantumMoments
import Mathlib.MeasureTheory.Function.L2Space
import Mathlib.Analysis.InnerProductSpace.Positive
import Mathlib.Analysis.InnerProductSpace.l2Space

open MeasureTheory Real InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

abbrev H := Lp ℂ 2 (volume : Measure ℝ)

/-- Continuous representative of an L² vector, including any probability amplitude. -/
structure Wave where
  ψ : ℝ → ℂ
  continuous : Continuous ψ
  mem : MemLp ψ 2 volume

attribute [fun_prop] Wave.continuous

def Wave.ket (f : Wave) : H := f.mem.toLp f.ψ

lemma Wave.ae_ket (f : Wave) : (f.ket : ℝ → ℂ) =ᵐ[volume] f.ψ :=
  f.mem.coeFn_toLp

lemma Wave.ket_inner (f g : Wave) :
    ⟪f.ket, g.ket⟫_ℂ = ∫ y, g.ψ y * conj (f.ψ y) := by
  rw [L2.inner_def]
  apply integral_congr_ae
  filter_upwards [f.ae_ket, g.ae_ket] with y hf hg
  rw [hf, hg, RCLike.inner_apply]

def Wave.scale (f : Wave) (a : ℝ) : Wave where
  ψ x := (a:ℂ) * f.ψ x
  continuous := by fun_prop
  mem := f.mem.const_mul _

def Wave.plus (f g : Wave) : Wave where
  ψ x := f.ψ x + g.ψ x
  continuous := by fun_prop
  mem := f.mem.add g.mem

/-- Position translation followed by momentum modulation. A global phase is immaterial. -/
def Wave.shift (f : Wave) (q k : ℝ) : Wave where
  ψ x := Complex.exp (I * k * x) * f.ψ (x-q)
  continuous := by fun_prop
  mem := by
    refine (f.mem.comp_measurePreserving (measurePreserving_sub_right volume q)).congr_norm
      (by fun_prop) (Filter.Eventually.of_forall fun x => ?_)
    simp [Complex.norm_exp]

theorem Wave.shift_inner (f g : Wave) (q k : ℝ) :
    ⟪(f.shift q k).ket, (g.shift q k).ket⟫_ℂ = ⟪f.ket, g.ket⟫_ℂ := by
  rw [ket_inner, ket_inner, ← integral_sub_right_eq_self (fun y => g.ψ y * conj (f.ψ y)) q]
  apply integral_congr_ae
  refine Filter.Eventually.of_forall fun x => ?_
  simp only [shift, map_mul, ← Complex.exp_conj, Complex.conj_I, Complex.conj_ofReal]
  rw [mul_mul_mul_comm, ← Complex.exp_add, show I * k * x + -I * k * x = 0 by ring]
  simp

theorem Wave.scale_inner (f : Wave) (a : ℝ) :
    ⟪(f.scale a).ket, (f.scale a).ket⟫_ℂ = (a:ℂ)^2 * ⟪f.ket, f.ket⟫_ℂ := by
  rw [ket_inner, ket_inner, ← integral_const_mul]
  apply integral_congr_ae
  refine Filter.Eventually.of_forall fun x => ?_
  simp only [scale, map_mul, Complex.conj_ofReal]
  ring

/-- Positivity and a summable unit diagonal in every Hilbert basis. -/
def IsDensity (ρ : H →L[ℂ] H) : Prop :=
  ρ.IsPositive ∧ ∀ {ι : Type} (b : HilbertBasis ι ℂ H),
    HasSum (fun i => ⟪b i, ρ (b i)⟫_ℂ) 1

/-- A finite ensemble. Its vectors already contain the square roots of weights. -/
abbrev Ensemble (n : ℕ) := Fin n → Wave

namespace Ensemble
variable {n : ℕ} (u : Ensemble n)

def op : H →L[ℂ] H := ∑ i, rankOne ℂ (u i).ket (u i).ket
def kernel (x y : ℝ) : ℂ := ∑ i, (u i).ψ x * conj ((u i).ψ y)
def tr : ℂ := ∑ i, ⟪(u i).ket, (u i).ket⟫_ℂ

theorem op_positive : u.op.IsPositive :=
  ContinuousLinearMap.isPositive_sum _ fun _ _ => isPositive_rankOne_self _

theorem op_apply (f : H) :
    u.op f = ∑ i, ⟪(u i).ket, f⟫_ℂ • (u i).ket := by
  simp only [op, _root_.sum_apply, rankOne_apply]

theorem trace_eq {ι : Type*} (b : HilbertBasis ι ℂ H) :
    HasSum (fun i => ⟪b i, u.op (b i)⟫_ℂ) u.tr := by
  simp only [op_apply, inner_sum, inner_smul_right, tr]
  exact hasSum_sum (fun j _ => b.hasSum_inner_mul_inner (u j).ket (u j).ket)

theorem isDensity (h : u.tr = 1) : IsDensity u.op :=
  ⟨u.op_positive, fun b => h ▸ u.trace_eq b⟩

theorem trace_integral : u.tr = ∫ x, u.kernel x x := by
  simp only [tr, kernel, Wave.ket_inner]
  exact (integral_finsetSum _ fun i _ => (u i).mem.integrable_mul (u i).mem.star).symm

/-- The continuous kernel represents the operator on all of L². -/
theorem op_kernel (f : H) :
    (u.op f : ℝ → ℂ) =ᵐ[volume] fun x => ∫ y, u.kernel x y * f y := by
  rw [op_apply]
  refine (Lp.coeFn_finsetSum _ _).trans ?_
  have h : ∀ᵐ x : ℝ, ∀ i, (⟪(u i).ket, f⟫_ℂ • (u i).ket : H) x =
      ⟪(u i).ket, f⟫_ℂ * (u i).ψ x := by
    apply Filter.eventually_all.mpr
    intro i
    filter_upwards [Lp.coeFn_smul ⟪(u i).ket, f⟫_ℂ (u i).ket, (u i).ae_ket] with x h₁ h₂
    simp only [h₁, Pi.smul_apply, h₂, smul_eq_mul]
  filter_upwards [h] with x hx
  simp only [Finset.sum_apply, hx, kernel, Finset.sum_mul]
  erw [integral_finsetSum _ (fun i _ =>
    (((u i).mem.star.const_mul ((u i).ψ x)).integrable_mul (Lp.memLp f)))]
  apply Finset.sum_congr rfl
  intro i _
  rw [L2.inner_def, ← integral_mul_const]
  apply integral_congr_ae
  filter_upwards [(u i).ae_ket] with y hy
  rw [RCLike.inner_apply, hy]
  change f y * conj ((u i).ψ y) * (u i).ψ x = (u i).ψ x * conj ((u i).ψ y) * f y
  ring

/-- Wigner transform in units [X,P] = i. We keep the complex integral
and prove a real answer, without projecting onto ℝ. -/
def wigner (x p : ℝ) : ℂ :=
  (∫ y : ℝ, Complex.exp (I * (-2 * p) * y) * u.kernel (x+y) (x-y)) / π

theorem wigner_integrable (x p : ℝ) :
    Integrable fun y : ℝ => Complex.exp (I * (-2 * p) * y) * u.kernel (x+y) (x-y) := by
  apply Integrable.bdd_mul (c := 1) _ (by fun_prop)
    (Filter.Eventually.of_forall fun y => by simp [Complex.norm_exp])
  apply integrable_finsetSum
  intro i _
  have hr : MemLp (fun y => (u i).ψ (x-y)) 2 volume := by
    apply (memLp_two_iff_integrable_sq_norm (by fun_prop)).mpr
    exact ((memLp_two_iff_integrable_sq_norm
      (u i).mem.aestronglyMeasurable).mp (u i).mem).comp_sub_left x
  exact ((u i).mem.comp_measurePreserving
    (measurePreserving_add_left volume x)).integrable_mul hr.star

def shift (q k : ℝ) : Ensemble n := fun i => (u i).shift q k

theorem trace_shift (q k : ℝ) : (u.shift q k).tr = u.tr := by
  simp only [tr, shift, Wave.shift_inner]

theorem kernel_shift (q k s r : ℝ) :
    (u.shift q k).kernel s r = Complex.exp (I * k * (s-r)) * u.kernel (s-q) (r-q) := by
  unfold kernel
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  simp only [shift, Wave.shift, map_mul, ← Complex.exp_conj, Complex.conj_I,
    Complex.conj_ofReal]
  rw [mul_mul_mul_comm, ← Complex.exp_add]
  congr 2
  ring

theorem wigner_shift (q k x p : ℝ) :
    (u.shift q k).wigner x p = u.wigner (x-q) (p-k) := by
  unfold wigner
  refine congrArg (fun z : ℂ => z / π) ?_
  apply integral_congr_ae
  refine Filter.Eventually.of_forall fun y => ?_
  dsimp only
  rw [kernel_shift, ← mul_assoc, ← Complex.exp_add,
    show x+y-q = x-q+y by ring, show x-y-q = x-q-y by ring]
  push_cast
  ring_nf

end Ensemble
end JointEntropy.Quantum
