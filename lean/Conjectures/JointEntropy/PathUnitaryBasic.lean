import Conjectures.JointEntropy.MixedBorn
import Conjectures.JointEntropy.FockOperators

/-!
Schwartz-space position, momentum and triangular canonical transformations.
The latter are continuous linear equivalences and agree with the previously
defined unitary operators on complex L².
-/

open Real MeasureTheory InnerProductSpace Filter Topology
open Complex (I)
open scoped ENNReal InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum Cov

abbrev S := 𝓢(ℝ,ℂ)

/-- Multiplication by the coordinate. -/
def X : S →L[ℂ] S := SchwartzMap.smulLeftCLM ℂ (fun x : ℝ => (x : ℂ))

/-- Momentum in units with Planck's reduced constant equal to one. -/
def P : S →L[ℂ] S := (-I) • SchwartzMap.derivCLM ℂ ℂ

theorem X_apply (f : S) (x : ℝ) : X f x = (x : ℂ) * f x := by
  rw [X, SchwartzMap.smulLeftCLM_apply_apply Complex.hasTemperateGrowth_ofReal, smul_eq_mul]

theorem P_apply (f : S) (x : ℝ) : P f x = -I * deriv f x := by
  change ((-I) • SchwartzMap.derivCLM ℂ ℂ f : S) x = _
  rw [smul_apply, SchwartzMap.derivCLM_apply, smul_eq_mul]

theorem X_toLp (f : S) : (X f).toLp 2 = Fock.X (f.toLp 2) := by
  have hd := Fock.asWave_domain f
  rw [← Fock.asWave_ket f, (Fock.wave_eval hd).1]
  apply Lp.ext
  filter_upwards [(X f).coeFn_toLp 2 volume,
    hd.2.1.coeFn_toLp] with x hx hy
  rw [hx, Wave.InDomain.xKet, hy, X_apply]
  rfl

theorem P_toLp (f : S) : (P f).toLp 2 = Fock.P (f.toLp 2) := by
  have hd := Fock.asWave_domain f
  rw [← Fock.asWave_ket f, (Fock.wave_eval hd).2]
  apply Lp.ext
  filter_upwards [(P f).coeFn_toLp 2 volume,
    hd.memP.coeFn_toLp] with x hx hy
  rw [hx, Wave.InDomain.pKet, hy, P_apply]
  rfl

theorem phase_temperate (a b : ℝ) : (phase a b).HasTemperateGrowth := by
  have he : phase a b = (fun x : ℝ => Complex.exp (x * I)) ∘
      (fun x : ℝ => (a * b / 2) * x^2) := by
    funext x
    rw [phase, Function.comp_apply]
    push_cast
    congr 1
    ring
  rw [he]
  exact Complex.hasTemperateGrowth_exp_mul_I.comp (by fun_prop)

variable {a : ℝ}

private def scaleEquiv (ha : 0 < a) : ℝ ≃L[ℝ] ℝ where
  toLinearEquiv := LinearEquiv.smulOfNeZero ℝ ℝ a ha.ne'
  continuous_toFun := continuous_const.mul continuous_id
  continuous_invFun := continuous_const.mul continuous_id

private def triMap (ha : 0 < a) (b : ℝ) : S →L[ℂ] S :=
  (↑(√a) : ℂ) • ((SchwartzMap.smulLeftCLM ℂ (phase a b)) ∘L
    (SchwartzMap.compCLMOfContinuousLinearEquiv ℂ (scaleEquiv ha)))

private theorem triMap_apply (ha : 0 < a) (b : ℝ) (f : S) (x : ℝ) :
    triMap ha b f x = triangularAction a b f x := by
  change ((↑(√a) : ℂ) • (SchwartzMap.smulLeftCLM ℂ (phase a b)
    (SchwartzMap.compCLMOfContinuousLinearEquiv ℂ (scaleEquiv ha) f)) : S) x = _
  rw [smul_apply,
    SchwartzMap.smulLeftCLM_apply_apply (phase_temperate a b),
    SchwartzMap.compCLMOfContinuousLinearEquiv_apply, Function.comp_apply, smul_eq_mul,
    smul_eq_mul, triangularAction, mul_assoc]
  rfl

private theorem triMap_left (ha : 0 < a) (b : ℝ) (f : S) :
    triMap (inv_pos.mpr ha) (-b) (triMap ha b f) = f := by
  ext x
  rw [triMap_apply, show ⇑(triMap ha b f) = triangularAction a b f from
    funext (triMap_apply ha b f), triangularAction_left ha]

/-- Pullback by x ↦ ax, with the unitary normalization and a quadratic phase. -/
def tri (ha : 0 < a) (b : ℝ) : S ≃L[ℂ] S where
  toFun := triMap ha b
  invFun := triMap (inv_pos.mpr ha) (-b)
  map_add' := map_add _
  map_smul' := map_smul _
  left_inv := triMap_left ha b
  right_inv := by
    intro f
    simpa using triMap_left (inv_pos.mpr ha) (-b) f
  continuous_toFun := (triMap ha b).continuous
  continuous_invFun := (triMap _ _).continuous

variable (ha : 0 < a) (b : ℝ) (f : S)

theorem tri_apply (x : ℝ) : tri ha b f x = triangularAction a b f x := triMap_apply ha b f x

theorem tri_toLp : (tri ha b f).toLp 2 = triangularUnitary ha b (f.toLp 2) := by
  rw [← Fock.asWave_ket f, ← liftWave_ket, ← Fock.asWave_ket]
  apply Lp.ext
  filter_upwards [(Fock.asWave (tri ha b f)).ae_ket,
    (liftWave ha b (Fock.asWave f)).ae_ket] with x hx hy
  rw [hx, hy]
  exact tri_apply ha b f x

theorem X_tri : X (tri ha b f) = tri ha b ((↑(a⁻¹) : ℂ) • X f) := by
  ext x
  rw [X_apply, tri_apply, tri_apply, triangularAction, triangularAction, smul_apply, smul_eq_mul,
    X_apply]
  push_cast
  have h : (a:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr ha.ne'
  field_simp

theorem P_tri : P (tri ha b f) = tri ha b ((b:ℂ) • X f + (a:ℂ) • P f) := by
  ext x
  have he : ⇑(tri ha b f) = (liftWave ha b (Fock.asWave f)).ψ := funext (tri_apply ha b f)
  rw [P_apply, he, ← Pop, lift_P ha b (Fock.asWave_domain f).1, tri_apply,
    triangularAction, triangularAction, add_apply, smul_apply, smul_apply, smul_eq_mul,
    smul_eq_mul, X_apply, P_apply]
  rfl







end JointEntropy.Path
