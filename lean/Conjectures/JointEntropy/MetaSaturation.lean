import Conjectures.JointEntropy.MetaRegular

open Real MeasureTheory InnerProductSpace
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Equality in the determinant bound as an identity of density operators. -/

variable {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain)
variable {w : ℝ × ℝ → ℝ} {μ ν X Y C : ℝ}

theorem oscillator_zero_operator (ht : u.tr = 1) (hz : oscillatorLoss u h = 0) :
    u.op = ground.op := by
  ext1 f
  apply Lp.ext
  have he := u.op_kernel f
  rw [oscillator_zero_kernel u h ht hz] at he
  exact he.trans (ground.op_kernel f).symm

theorem ground_rank : Module.finrank ℂ (LinearMap.range ground.op.toLinearMap) = 1 := by
  apply Ensemble.rank_of_independent
  apply Fintype.linearIndependent_iff.mpr
  intro g hg i
  have he := congrArg (fun v => ⟪vacuum.ket,v⟫_ℂ) hg
  rw [Subsingleton.elim i (0 : Fin 1)]
  simpa only [ground, Fin.sum_univ_one, inner_smul_right, vacuum_norm, mul_one, inner_zero_right]
    using he

include h in
theorem determinant_saturation_operator (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C)
    (he : (X-μ^2)*(Y-ν^2) - (C-μ*ν)^2 = 1/4) :
    ∃ (a b : ℝ) (ha : 0 < a), (lift ha b (u.shift (-μ) (-ν))).op = ground.op := by
  rw [← centered_form_det u h hw hm] at he
  have ht := (u.trace_shift (-μ) (-ν)).trans (density_trace u hd)
  obtain ⟨a,b,ha,hz⟩ := oscillator_reduce (u.shift (-μ) (-ν)) (fun i => (h i).shift (-μ) (-ν)) ht
  rw [he, sub_self, mul_zero] at hz
  exact ⟨a,b,ha,oscillator_zero_operator _ _ ((lift_trace ha b _).trans ht) hz⟩

theorem shift_finrank (q k : ℝ) :
    Module.finrank ℂ (LinearMap.range (u.shift q k).op.toLinearMap) =
      Module.finrank ℂ (LinearMap.range u.op.toLinearMap) := by
  have he : LinearMap.range (u.shift q k).op.toLinearMap =
      (LinearMap.range u.op.toLinearMap).map (displacement q k).toLinearEquiv.toLinearMap := by
    ext f
    constructor
    · rintro ⟨g, rfl⟩
      exact ⟨_, ⟨(displacement q k).symm g, rfl⟩, (u.shift_op q k g).symm⟩
    · rintro ⟨_, ⟨g,rfl⟩, rfl⟩
      refine ⟨displacement q k g, ?_⟩
      change (u.shift q k).op _ = displacement q k (u.op g)
      rw [Ensemble.shift_op, LinearIsometryEquiv.symm_apply_apply]
  rw [he, LinearEquiv.finrank_map_eq]

include h in
theorem determinant_saturation_rank (hd : IsDensity u.op)
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hm : Moments w μ ν X Y C)
    (he : (X-μ^2)*(Y-ν^2) - (C-μ*ν)^2 = 1/4) :
    Module.finrank ℂ (LinearMap.range u.op.toLinearMap) = 1 := by
  obtain ⟨a,b,ha,hg⟩ := determinant_saturation_operator u h hd hw hm he
  rw [← shift_finrank u (-μ) (-ν), ← lift_finrank ha b, hg]
  exact ground_rank

end JointEntropy.Cov
