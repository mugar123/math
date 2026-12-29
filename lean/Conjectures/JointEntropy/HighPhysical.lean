import Conjectures.JointEntropy.HighWitness
import Conjectures.JointEntropy.HighSlices
import Conjectures.JointEntropy.MetaMeasured

/-! A rank-three density operator with the prescribed measured covariance.
The two displacements are pulled back through the common triangular unitary. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Cov

def realized (n : ℕ) {a : ℝ} (ha : 0 < a) (b t : ℝ) (d e : ℝ × ℝ) : Ensemble 3 :=
  lift ha b (witness n t (body a b d) (body a b e))

variable {n : ℕ} (hn : 3 ≤ n) {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T)
  (b : ℝ) (d e : ℝ × ℝ)

theorem realized_domain (n : ℕ) (t : ℝ) (i : Fin 3) : (realized n ha b t d e i).InDomain :=
  lift_domain ha b (witness_domain _ _ _ _ i)

include hn ht h in
theorem realized_density : IsDensity (realized n ha b t d e).op :=
  lift_density ha b _ (witness_trace hn ht h _ _)

include hn ht h in
theorem realized_rank (hne : d.1 ≠ e.1) :
    Module.finrank ℂ (LinearMap.range (realized n ha b t d e).op.toLinearMap) = 3 := by
  apply Ensemble.rank_of_independent
  apply lift_independent
  apply witness_independent hn ht h
  exact mul_right_injective₀ ha.ne' |>.ne hne

include ht h in
theorem realized_wigner (n : ℕ) (x p : ℝ) :
    (realized n ha b t d e).wigner x p = ↑(blend n a b t d e (x,p)) := by
  rw [realized,lift_wigner,witness_wigner ht h]
  simp only [blend,portion,component,body_sub,seed_zero]
  rfl

include ht h in
theorem realized_x (n : ℕ) : (realized n ha b t d e).bornX = posLaw (blend n a b t d e) := by
  have hw := realized_wigner ha ht h b d e n
  funext x
  have hi : Integrable ((realized n ha b t d e).wigner x) :=
    ((blend_slice_x n ha b t d e x).ofReal (𝕜 := ℂ)).congr (ae_of_all _ fun p => (hw x p).symm)
  apply Complex.ofReal_injective
  rw [← Ensemble.position_marginal _ x hi, posLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ (hw x))

include ht h in
theorem realized_p (n : ℕ) : (realized n ha b t d e).bornP = momLaw (blend n a b t d e) := by
  have hi (i : Fin 3) : Integrable (realized n ha b t d e i).ψ :=
    domain_L1 (realized_domain ha b d e n t i)
  funext p
  apply Complex.ofReal_injective
  rw [← Ensemble.momentum_marginal _ hi p, momLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ fun x => realized_wigner ha ht h b d e n x p)

include hn ht h in
theorem family_measured {X Y C m a b x y : ℝ} (s : Split X Y C m (internal n t) a b x y) :
    ∃ u : Ensemble 3, Measured u (family n a b t x y) X Y C := by
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have hne : d.1 ≠ e.1 := shift_ne (sq_pos_of_pos ht) (weight_lt ht h) s.displaced
  have hw := realized_wigner s.scale ht h b d e n
  have hd := realized_domain s.scale b d e n t
  have hm := family_moments hn ht h s
  have hf : ∀ i, Differentiable ℝ (realized n s.scale b t d e i).ψ := fun i => (hd i).1
  refine ⟨realized n s.scale b t d e,Realizes.measured ?_ hd hm⟩
  exact ⟨realized_density hn s.scale ht h b d e,realized_rank hn s.scale ht h b d e hne,
    hw,realized_x s.scale ht h b d e n,realized_p s.scale ht h b d e n,hf,
    Ensemble.symXP_moment _ hf hw hm.mass.1 hm.mom.1 hm.xp⟩

end JointEntropy.High
