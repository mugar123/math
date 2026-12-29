import Conjectures.JointEntropy.CovMoments

/-! A density operator of rank three for every member of the family. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-- The undisplaced components have absolutely integrable slices in momentum. -/
theorem component_slice_x {a : ℝ} (ha : 0 < a) (b t x : ℝ) :
    Integrable (fun p => component a b t (x,p)) :=
  ((seedW_slice_x t (a*x)).comp_sub_right (b*x)).comp_mul_left' (inv_ne_zero ha.ne')

private theorem slice_p_of_wigner {n : ℕ} (u : Ensemble n) (hu : ∀ i, Integrable (u i).ψ)
    {w : ℝ × ℝ → ℝ} (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (p : ℝ) :
    Integrable (fun x => w (x,p)) := by
  have hi : Integrable (fun x => u.wigner x p) := by
    simp_rw [u.wigner_sum]
    exact (integrable_finsetSum _ (fun i _ => Wave.int_pair_outer (hu i) p)).div_const _
  refine hi.re.congr (ae_of_all _ fun x => ?_)
  simp only [hw]
  rfl

/-- Integrability on every slice follows from the L¹ wavefunctions and Fubini. -/
theorem component_slice_p {a t : ℝ} (ha : 0 < a) (ht : 0 ≤ t) (h : t ≤ T) (b p : ℝ) :
    Integrable (fun x => component a b t (x,p)) := by
  rcases ht.eq_or_lt with he|ht'
  · refine slice_p_of_wigner (lift ha b ground)
      (lift_L1 ha b ground (fun _ => vacuum_L1)) ?_ p
    intro x p
    rw [lift_wigner, ground_wigner, component, ← he, seed_zero]
    rfl
  · have hi : ∀ i, Integrable (seed t i).ψ := by
      intro i
      fin_cases i
      · exact Wave.scale_L1 vacuum_L1 _
      · exact Wave.plus_L1 (Wave.scale_L1 vacuum_L1 _) (Wave.scale_L1 third_L1 _)
    refine slice_p_of_wigner (lift ha b (seed t)) (lift_L1 ha b _ hi) ?_ p
    intro x p
    rw [lift_wigner, seed_wigner ht' h]
    rfl

theorem mixture_slice_x {a : ℝ} (ha : 0 < a) (b t : ℝ) (d e : ℝ × ℝ) (x : ℝ) :
    Integrable (fun p => mixture a b t d e (x,p)) :=
  (((component_slice_x ha b t (x-d.1)).comp_sub_right d.2).const_mul (1-t^2)).add
    (((component_slice_x ha b 0 (x-e.1)).comp_sub_right e.2).const_mul (t^2))

/-- The input displacements are chosen before the common transformation. -/
def state {a : ℝ} (ha : 0 < a) (b t : ℝ) (d e : ℝ × ℝ) : Ensemble 3 :=
  lift ha b (witness t (t^2) (body a b d).1 (body a b d).2 (body a b e).1 (body a b e).2)

variable {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T) (b : ℝ) (d e : ℝ × ℝ)

include ht h in
theorem state_density : IsDensity (state ha b t d e).op := by
  apply Ensemble.isDensity
  unfold state witness
  rw [lift_trace, mix_trace _ _ (sq_pos_of_pos ht) (weight_lt ht h),
    Ensemble.trace_shift, Ensemble.trace_shift, seed_trace ht h, ground_trace]
  push_cast
  ring

include ht h in
theorem state_rank (hne : d.1 ≠ e.1) :
    Module.finrank ℂ (LinearMap.range (state ha b t d e).op.toLinearMap) = 3 := by
  apply Ensemble.rank_of_independent
  apply lift_independent
  apply witness_independent ht h (sq_pos_of_pos ht) (weight_lt ht h)
  exact mul_right_injective₀ ha.ne' |>.ne hne

include ht h in
theorem state_wigner (x p : ℝ) :
    (state ha b t d e).wigner x p = ↑(mixture a b t d e (x,p)) := by
  rw [state, lift_wigner, witness_wigner ht h (sq_pos_of_pos ht) (weight_lt ht h)]
  simp only [mixture, component, body_sub, seed_zero]
  rfl

include ht h in
theorem state_x : (state ha b t d e).bornX = posLaw (mixture a b t d e) := by
  have hw := state_wigner ha ht h b d e
  funext x
  have hi : Integrable ((state ha b t d e).wigner x) :=
    ((mixture_slice_x ha b t d e x).ofReal (𝕜 := ℂ)).congr (ae_of_all _ fun p => (hw x p).symm)
  apply Complex.ofReal_injective
  rw [← Ensemble.position_marginal _ x hi, posLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ (hw x))

include ht h in
theorem state_p : (state ha b t d e).bornP = momLaw (mixture a b t d e) := by
  have hi : ∀ i, Integrable (state ha b t d e i).ψ := lift_L1 ha b _ (witness_L1 _ _ _ _ _ _)
  funext p
  apply Complex.ofReal_injective
  rw [← Ensemble.momentum_marginal _ hi p, momLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ fun x => state_wigner ha ht h b d e x p)

/-- Operator positivity and normalization, rank, integral Wigner transform,
both Born densities and the symmetrized canonical covariance in the centered case. -/
structure Realizes (u : Ensemble 3) (w : ℝ × ℝ → ℝ) (C : ℝ) : Prop where
  density : IsDensity u.op
  rank : Module.finrank ℂ (LinearMap.range u.op.toLinearMap) = 3
  wigner : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))
  position : u.bornX = posLaw w
  momentum : u.bornP = momLaw w
  diff : ∀ i, Differentiable ℝ (u i).ψ
  cross : Integrable u.symXP ∧ (∫ x, u.symXP x) = C

include ht h in
theorem family_realized {X Y C m b x y : ℝ} (s : Split X Y C m (internal t) a b x y) :
    ∃ u : Ensemble 3, Realizes u (family a b t x y) C := by
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have hne : d.1 ≠ e.1 := shift_ne (sq_pos_of_pos ht) (weight_lt ht h) s.displaced
  have hw := state_wigner s.scale ht h b d e
  have hd : ∀ i, Differentiable ℝ (state s.scale b t d e i).ψ :=
    lift_diff s.scale b _ (witness_differentiable _ _ _ _ _ _)
  have hm := family_moments ht h s
  exact ⟨state s.scale b t d e, state_density s.scale ht h b d e, state_rank s.scale ht h b d e hne,
    hw, state_x s.scale ht h b d e, state_p s.scale ht h b d e, hd,
    Ensemble.symXP_moment _ hd hw hm.mass.1 hm.mom.1 hm.xp⟩

end JointEntropy.Cov
