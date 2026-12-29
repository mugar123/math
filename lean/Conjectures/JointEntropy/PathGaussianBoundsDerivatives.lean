import Conjectures.JointEntropy.PathGaussianBoundsEvol

/-! Compact-time control of every weighted spatial derivative of the
amplitudes and their time derivatives. The derivative here is taken in
Schwartz space. These upper estimates apply to all columns. -/

open Real MeasureTheory Set
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Barrier

variable {n : ℕ} {K : Set ℝ} {M : ℝ} {k j : ℕ} {g : ℝ → S}

lemma schwartz_deriv {t : ℝ} {v : S} (h : HasDerivAt g v t) : deriv g t = v := by
  rw [deriv, h.hasFDerivAt.fderiv, ContinuousLinearMap.toSpanSingleton_apply, one_smul]

/-- A single Schwartz seminorm for the path and its velocity. -/
structure PathSeminorm (g : ℝ → S) (K : Set ℝ) (k j : ℕ) (M : ℝ) : Prop where
  state : ∀ t ∈ K, SchwartzMap.seminorm ℝ k j (g t) ≤ M
  velocity : ∀ t ∈ K, SchwartzMap.seminorm ℝ k j (deriv g t) ≤ M

theorem PathSeminorm.decay (h : PathSeminorm g K k j M) {t : ℝ} (ht : t ∈ K) (y : ℝ) :
    |y|^k * ‖iteratedDeriv j (g t) y‖ ≤ M ∧
    |y|^k * ‖iteratedDeriv j (deriv g t : S) y‖ ≤ M :=
  ⟨(SchwartzMap.le_seminorm' ℝ k j _ y).trans (h.state t ht),
    (SchwartzMap.le_seminorm' ℝ k j _ y).trans (h.velocity t ht)⟩

private def trajectory (K : Set ℝ) (F : Fin n → ℝ → S) : Set S :=
  ⋃ i, F i '' K ∪ deriv (F i) '' K

private theorem trajectory_compact (hk : IsCompact K) {F : Fin n → ℝ → S}
    (hF : ∀ i, Continuous (F i)) (hD : ∀ i, Continuous (deriv (F i))) :
    IsCompact (trajectory K F) :=
  isCompact_iUnion fun i => (hk.image (hF i)).union (hk.image (hD i))

private theorem trajectory_bound {F : Fin n → ℝ → S}
    (h : ∀ g ∈ trajectory K F, SchwartzMap.seminorm ℝ k j g ≤ M) (i : Fin n) :
    PathSeminorm (F i) K k j M :=
  ⟨fun t ht => h _ (mem_iUnion.mpr ⟨i, Or.inl ⟨t, ht, rfl⟩⟩),
   fun t ht => h _ (mem_iUnion.mpr ⟨i, Or.inr ⟨t, ht, rfl⟩⟩)⟩

/-- A common seminorm bound for the two representations, all columns and
their time derivatives, under any continuously differentiable time change. -/
theorem reparam_seminorms {τ dτ : ℝ → ℝ} (ht : ∀ t, HasDerivAt τ (dτ t) t)
    (hd : Continuous dτ) (hk : IsCompact K) (f : Fin n → S) (k j : ℕ) :
    ∃ M : ℝ, 0 < M ∧ ∀ i,
      PathSeminorm (fun t => evol (τ t) (f i)) K k j M ∧
      PathSeminorm (fun t => physical (evol (τ t) (f i))) K k j M := by
  let F (i : Fin n) (t : ℝ) := evol (τ t) (f i)
  let G (i : Fin n) (t : ℝ) := physical (F i t)
  have hc : Continuous τ := continuous_iff_continuousAt.mpr fun t => (ht t).continuousAt
  have hf (i) : Continuous (F i) := (continuous_evol (f i)).comp hc
  have hg (i) : Continuous (G i) := physical.continuous.comp (hf i)
  have hdf (i) : Continuous (deriv (F i)) := by
    have h : deriv (F i) = fun t => dτ t • generator (F i t) :=
      funext fun t => schwartz_deriv (reparam_hasDerivAt (evol_hasDerivAt (f i) _) (ht t))
    rw [h]
    exact hd.smul (generator.continuous.comp (hf i))
  have hdg (i) : Continuous (deriv (G i)) := by
    have h : deriv (G i) = fun t => dτ t • -generator (G i t) :=
      funext fun t => schwartz_deriv (reparam_hasDerivAt (physical_evol_hasDerivAt (f i) _) (ht t))
    rw [h]
    exact hd.smul (generator.continuous.comp (hg i)).neg
  have hu := (trajectory_compact hk hf hdf).union (trajectory_compact hk hg hdg)
  have hs : Continuous (fun g : S => SchwartzMap.seminorm ℝ k j g) :=
    (schwartz_withSeminorms ℝ ℝ ℂ).continuous_seminorm (k,j)
  obtain ⟨C, hC⟩ := hu.exists_bound_of_continuousOn hs.continuousOn
  have hm (g) (h : g ∈ trajectory K F ∪ trajectory K G) :
      SchwartzMap.seminorm ℝ k j g ≤ |C|+1 := by
    have hb := hC g h
    rw [Real.norm_eq_abs] at hb
    exact (le_abs_self _).trans (hb.trans ((le_abs_self C).trans (le_add_of_nonneg_right zero_le_one)))
  exact ⟨|C|+1, by positivity, fun i =>
    ⟨trajectory_bound (F := F) (fun g h => hm g (Or.inl h)) i,
     trajectory_bound (F := G) (fun g h => hm g (Or.inr h)) i⟩⟩

theorem evol_seminorms (hk : IsCompact K) (f : Fin n → S) (k j : ℕ) :
    ∃ M : ℝ, 0 < M ∧ ∀ i,
      PathSeminorm (fun t => evol t (f i)) K k j M ∧
      PathSeminorm (fun t => physical (evol t (f i))) K k j M :=
  reparam_seminorms (τ := id) (dτ := fun _ => 1) hasDerivAt_id continuous_const hk f k j

theorem comparison_seminorms {A : ℝ} (hA : 0 ≤ A) (c : ℝ) (f : Fin n → S) (k j : ℕ) :
    ∃ M : ℝ, 0 < M ∧ ∀ i,
      PathSeminorm (fun u => evol (time A c u) (f i)) (Icc A c) k j M ∧
      PathSeminorm (fun u => physical (evol (time A c u) (f i))) (Icc A c) k j M := by
  have hv : Continuous (V A) := continuous_iff_continuousAt.mpr fun u => (V_deriv hA u).continuousAt
  have hd : Continuous (fun u => 1 / (2 * V A u)) :=
    continuous_const.div (continuous_const.mul hv)
      (fun u => mul_ne_zero (by norm_num : (2 : ℝ) ≠ 0) (V_pos hA u).ne')
  exact reparam_seminorms (time_deriv hA c) hd isCompact_Icc f k j






end JointEntropy.Path
