import Conjectures.JointEntropy.MixedUncertainty
import Conjectures.JointEntropy.PathGaussianShift

/-!
The joint quadrature graph is stable under removing a displacement and
under a triangular symplectic transformation. We use only smooth identities
on the oscillator core and closure of the two operators.
-/

open Real MeasureTheory InnerProductSpace Filter Topology
open Complex (I)
open scoped InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy

namespace Path
open Quantum

theorem displace_toLp (q p : ℝ) (s : S) :
    (displace q p s).toLp 2 = displacement q p (s.toLp 2) := by
  rw [← Fock.asWave_ket, displace_wave, Wave.shift_ket, Fock.asWave_ket]

private theorem add_smul_toLp (g s : S) (a : ℂ) :
    (g + a • s).toLp 2 volume = g.toLp 2 volume + a • s.toLp 2 volume := by
  change SchwartzMap.toLpCLM ℂ ℂ 2 volume (g + a • s) = _
  rw [map_add, map_smul, SchwartzMap.toLpCLM_apply, SchwartzMap.toLpCLM_apply]

private theorem undo_displacement_core (q p : ℝ) (s : S) :
    let U := (displacement q p).symm
    Fock.Quadratures (U (s.toLp 2))
      (U (Fock.X (s.toLp 2) - (q:ℂ) • s.toLp 2 volume))
      (U (Fock.P (s.toLp 2) - (p:ℂ) • s.toLp 2 volume)) := by
  let g := (displace q p).symm s
  have he : displace q p g = s := ContinuousLinearEquiv.apply_symm_apply _ _
  have hu : displacement q p (g.toLp 2) = s.toLp 2 := by rw [← displace_toLp, he]
  have hx := congrArg (fun f : S => f.toLp 2 volume) (X_displace q p g)
  have hp := congrArg (fun f : S => f.toLp 2 volume) (P_displace q p g)
  rw [he, X_toLp, displace_toLp, add_smul_toLp, X_toLp, map_add, map_smul, hu] at hx
  rw [he, P_toLp, displace_toLp, add_smul_toLp, P_toLp, map_add, map_smul, hu] at hp
  have hg := (Fock.wave_forms (Fock.asWave_domain g)).finiteEnergy
  rw [Fock.asWave_ket] at hg
  dsimp only
  rw [hx, hp, add_sub_cancel_right, add_sub_cancel_right, ← hu,
    LinearIsometryEquiv.symm_apply_apply, LinearIsometryEquiv.symm_apply_apply,
    LinearIsometryEquiv.symm_apply_apply]
  exact hg.graph

end Path

namespace Fock.Quadratures
open Quantum Cov

variable {f x p : H}

/-- Removing the means on the entire joint domain. -/
theorem undo_displacement (h : Quadratures f x p) (q k : ℝ) :
    let U := (displacement q k).symm
    Quadratures (U f) (U (x - (q:ℂ) • f)) (U (p - (k:ℂ) • f)) := by
  let U := (displacement q k).symm
  have h₀ (n : ℕ) := Path.undo_displacement_core q k (projSchwartz n f)
  dsimp only at h₀
  simp only [projSchwartz_ket, (eval_proj _ _).1, (eval_proj _ _).2] at h₀
  obtain ⟨hx, hp⟩ := h.proj_tendsto
  have hf := Fock.proj_tendsto f
  exact Quadratures.closed h₀ ((U.continuous.tendsto _).comp hf)
    ((U.continuous.tendsto _).comp (hx.sub ((tendsto_const_nhds (x := (q:ℂ))).smul hf)))
    ((U.continuous.tendsto _).comp (hp.sub ((tendsto_const_nhds (x := (k:ℂ))).smul hf)))

/-- Unitary implementation of X ↦ X/a and P ↦ bX + aP. -/
theorem triangular (h : Quadratures f x p) {a : ℝ} (ha : 0 < a) (b : ℝ) :
    let U := triangularUnitary ha b
    Quadratures (U f) (U ((↑(a⁻¹):ℂ) • x)) (U ((b:ℂ) • x + (a:ℂ) • p)) := by
  let U := triangularUnitary ha b
  have hs (n : ℕ) : Quadratures (U (proj n f))
      (U ((↑(a⁻¹):ℂ) • projX n f)) (U ((b:ℂ) • projX n f + (a:ℂ) • projP n f)) := by
    have hd := asWave_domain (projSchwartz n f)
    have hw := wave_forms (lift_domain ha b hd)
    rw [liftWave_ket, lift_xKet ha b hd, lift_pKet ha b hd,
      asWave_ket, projSchwartz_ket] at hw
    exact hw
  obtain ⟨hx, hp⟩ := h.proj_tendsto
  exact Quadratures.closed hs ((U.continuous.tendsto _).comp (Fock.proj_tendsto f))
    ((U.continuous.tendsto _).comp ((tendsto_const_nhds (x := (↑(a⁻¹):ℂ))).smul hx))
    ((U.continuous.tendsto _).comp (((tendsto_const_nhds (x := (b:ℂ))).smul hx).add
      ((tendsto_const_nhds (x := (a:ℂ))).smul hp)))

/-- The kernel of the annihilation operator consists of the vacuum line.
The ladder coefficient identity applies on the full joint domain. -/
theorem vacuum_line (h : Quadratures f x p) (hz : p = I • x) :
    f = coeff f 0 • vacuum.ket := by
  rw [← High.level_zero]
  apply Fock.ext
  intro k
  cases k with
  | zero => rw [coeff, coeff, inner_smul_right, High.level_norm, mul_one]
  | succ k =>
    have hc := h.lower_coeff k
    rw [hz, sub_self, coeff, inner_zero_right] at hc
    have hn : -I * ↑(√(2*(k+1:ℝ))) ≠ (0:ℂ) :=
      mul_ne_zero (neg_ne_zero.mpr Complex.I_ne_zero)
        (Complex.ofReal_ne_zero.mpr (by positivity))
    rw [(mul_eq_zero.mp hc.symm).resolve_left hn, coeff, inner_smul_right,
      High.level_orthogonal (Nat.succ_ne_zero k), mul_zero]

end Fock.Quadratures






end JointEntropy
