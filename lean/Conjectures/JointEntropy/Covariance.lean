import Conjectures.JointEntropy.CovGeneral

/-! Section 2 of the proof. A centered, rank-three, strictly Wigner-positive
family realizes both violations at every prescribed admissible covariance.
No premise about quantum implementability or entropy bounds is needed for
the existence result or the lower bound on the real supremum. -/

open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-- All values of D₃ for the strict, centered rank-three class, with the
canonical moments and both Born laws required to agree with the Wigner laws. -/
def values (X Y C : ℝ) : Set ℝ :=
  {r | ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ), Strict u w X Y C ∧ marginalDeficit w = r}

theorem values_bounded (X Y C : ℝ) : BddAbove (values X Y C) := by
  refine ⟨1 + information X Y C,?_⟩
  rintro r ⟨u,w,hs,rfl⟩
  exact hs.ceiling

theorem values_nonempty {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2) :
    (values X Y C).Nonempty := by
  obtain ⟨u,w,hs⟩ := fixed_covariance hx hc hd
  exact ⟨_,u,w,hs,rfl⟩

/-- Any upper bound for these strict examples must be at least I_G - G(m). -/
theorem le_upper_bound {X Y C r : ℝ} (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2)
    (hr : r ∈ upperBounds (values X Y C)) : optimum X Y C ≤ r := by
  by_contra! h
  obtain ⟨u,w,hs,hh⟩ := fixed_covariance_above hx hc hd h
  exact hh.not_ge (hr (show marginalDeficit w ∈ values X Y C from ⟨u,w,hs,rfl⟩))

/-- The lower estimate holds for every bounded larger class containing the
explicit strict rank-three examples. -/
theorem lower_superset {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2)
    {S : Set ℝ} (hsub : values X Y C ⊆ S) (hS : BddAbove S) :
    optimum X Y C ≤ sSup S := by
  apply le_upper_bound hx hc hd
  intro r hr
  exact le_csSup hS (hsub hr)

/-- Unconditional lower bound, including boundedness of the set whose supremum
is taken. -/
theorem fixed_covariance_sup_lower {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) : optimum X Y C ≤ sSup (values X Y C) :=
  lower_superset hx hc hd (Set.Subset.refl _) (values_bounded _ _ _)

theorem values_subset_finite (X Y C : ℝ) : values X Y C ⊆ finiteValues X Y C := by
  rintro r ⟨u,w,hs,rfl⟩
  exact ⟨3,u,w,hs.finiteAt,rfl⟩

/-- The lower estimate holds for arbitrary finite ensembles, with no
centering condition, and the same strict positivity requirements. -/
theorem finite_sup_lower {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2) :
    optimum X Y C ≤ sSup (finiteValues X Y C) :=
  lower_superset hx hc hd (values_subset_finite _ _ _) (finiteValues_bounded _ _ _)

/-- The formula belongs to the closure of the realized values. -/
theorem optimum_mem_closure {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2) :
    optimum X Y C ∈ closure (values X Y C) := by
  obtain ⟨u,w,hs,_,hl⟩ := fixed_covariance_path hx hc hd
  refine isClosed_closure.mem_of_tendsto hl (Filter.Eventually.of_forall fun t => ?_)
  exact subset_closure (show marginalDeficit (w t) ∈ values X Y C from ⟨u t,w t,hs t,rfl⟩)

theorem finite_sup_eq_of_revised {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2)
    (revised : ∀ (n : ℕ) (u : Ensemble n) (w : ℝ × ℝ → ℝ), FiniteAt u w X Y C →
      vacEntropy + G (small X Y C) ≤ entropy (posLaw w) + entropy (momLaw w)) :
    sSup (finiteValues X Y C) = optimum X Y C := by
  have hn := (values_nonempty hx hc hd).mono (values_subset_finite X Y C)
  refine le_antisymm (csSup_le hn ?_) (finite_sup_lower hx hc hd)
  rintro r ⟨n,u,w,hs,rfl⟩
  rw [marginalDeficit, hs.corrected, optimum]
  linarith only [revised n u w hs]

/-- The only additional input for equality here is the revised marginal bound.
It is kept as a hypothesis, separate from the construction and lower bound. -/
theorem fixed_covariance_sup_eq_of_revised {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2)
    (revised : ∀ (u : Ensemble 3) (w : ℝ × ℝ → ℝ), Strict u w X Y C →
      vacEntropy + G (small X Y C) ≤ entropy (posLaw w) + entropy (momLaw w)) :
    sSup (values X Y C) = optimum X Y C := by
  refine le_antisymm (csSup_le (values_nonempty hx hc hd) ?_)
    (fixed_covariance_sup_lower hx hc hd)
  rintro r ⟨u,w,hs,rfl⟩
  rw [marginalDeficit, hs.moments.corrected, optimum]
  linarith only [revised u w hs]

/-- At zero cross covariance the ordinary entropic uncertainty inequality
alone excludes D₃ > 0. -/
theorem nonzero_of_uncertainty {u : Ensemble 3} {w : ℝ × ℝ → ℝ} {X Y C : ℝ}
    (h : Strict u w X Y C)
    (uncertainty : vacEntropy ≤ entropy (posLaw w) + entropy (momLaw w)) : C ≠ 0 := by
  intro hC
  have hI : information X Y C = 0 := by
    rw [information, hC, zero_pow (by decide : (2:ℕ) ≠ 0), sub_zero]
    by_cases hz : X*Y = 0
    · simp [hz]
    · simp [div_self hz]
  have hm := h.marginal
  rw [marginalDeficit,h.moments.corrected,hI] at hm
  linarith only [uncertainty,hm]

/-- Expanded version of Theorem 1's strict construction. The user can set
r = 0 or choose any target below I_G - G(m). -/
theorem simultaneous_at_covariance {X Y C r : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) (hr : r < optimum X Y C) :
    ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ),
      IsDensity u.op ∧ Module.finrank ℂ (LinearMap.range u.op.toLinearMap) = 3 ∧
      (∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) ∧ (∀ z, 0 < w z) ∧
      u.bornX = posLaw w ∧ u.bornP = momLaw w ∧
      HasMoment w 1 ∧ HasMoment (fun z => w z * z.1) 0 ∧ HasMoment (fun z => w z * z.2) 0 ∧
      HasMoment (fun z => w z * z.1^2) X ∧ HasMoment (fun z => w z * z.2^2) Y ∧
      HasMoment (fun z => w z * (z.1*z.2)) C ∧
      (Integrable u.symXP ∧ (∫ x, u.symXP x) = C) ∧
      HasMoment (fun z => w z * ((z.1^2+z.2^2-1)/2)) ((X+Y-1)/2) ∧
      EntropyIntegrable w ∧ EntropyIntegrable u.bornX ∧ EntropyIntegrable u.bornP ∧
      entropy w < log (π * exp 1) ∧
      max 0 r < log (π * exp 1) + information X Y C - entropy u.bornX - entropy u.bornP := by
  obtain ⟨u,w,s,hh⟩ := fixed_covariance_above hx hc hd hr
  have q := s.quantum
  have m := s.moments
  refine ⟨u,w,q.density,q.rank,q.wigner,s.positive,q.position,q.momentum,m.mass,m.pos,m.mom,
    m.xx,m.pp,m.xp,q.cross,m.energy,s.jointInt,?_⟩
  rw [q.position,q.momentum,log_mul pi_pos.ne' (exp_pos _).ne',log_exp,← m.corrected]
  exact ⟨s.posInt,s.momInt,sub_pos.mp s.joint,max_lt s.marginal hh⟩

end JointEntropy.Cov
