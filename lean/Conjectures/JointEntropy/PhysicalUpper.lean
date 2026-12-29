import Conjectures.JointEntropy.Physical

/-! Physical consequences of the finite-ensemble marginal
inequality. PhysicalTheorems discharges this hypothesis using Path.smooth_revised. -/
open Real MeasureTheory Set Filter Topology
noncomputable section
namespace JointEntropy.Physical
open Quantum Quantum.Mixed

variable {X Y C E : ℝ}

def IncludesThree (R : StateOp → Prop) : Prop :=
  ∀ ρ, three ρ → simultaneous ρ → R ρ

theorem joint_iff (finite : SmoothRevised) (hx : 0 < X) :
    (∃ (ρ : StateOp) (e : ℝ), IsDensity ρ ∧ HasEnergy ρ e ∧ entries ρ X Y C ∧
      simultaneous ρ) ↔ C ≠ 0 ∧ 1/4 < X*Y-C^2 := by
  constructor
  · rintro ⟨ρ,e,hd,he,⟨h1,h2,h3⟩,hs⟩
    have hn := (hd.revised_of_smooth he finite).necessary hd he hs.2.2
    rwa [h1,h2,h3] at hn
  · rintro ⟨hc,hd⟩
    obtain ⟨ρ,hρ,he,_,hs,hg,_⟩ := joint_witness hx hc hd (Cov.optimum_pos hc hd)
    exact ⟨ρ,_,hρ,he,hg,hs⟩

theorem covariance_lub (finite : SmoothRevised) (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) {R : StateOp → Prop} (incl : IncludesThree R) :
    IsLUB (marginalAt X Y C R) (Cov.optimum X Y C) := by
  constructor
  · rintro r ⟨ρ,e,hρ,he,⟨h1,h2,h3⟩,_,rfl⟩
    have hu := (hρ.revised_of_smooth he finite).upper
    rwa [h1,h2,h3] at hu
  · intro r hr
    by_contra! lt
    obtain ⟨ρ,hρ,he,h3,hj,hg,_,hh⟩ := joint_witness hx hc hd lt
    exact hh.not_ge (hr ⟨ρ,_,hρ,he,hg,incl ρ h3 hj,rfl⟩)

theorem covariance_sup (finite : SmoothRevised) (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) :
    sSup (marginalAt X Y C simultaneous) = Cov.optimum X Y C := by
  obtain ⟨ρ,hρ,he,_,hj,hg,_⟩ := joint_witness hx hc hd (Cov.optimum_pos hc hd)
  exact (covariance_lub finite hx hc hd (R := simultaneous) (fun _ _ h => h)).csSup_eq
    ⟨_,ρ,_,hρ,he,hg,hj,rfl⟩

theorem energy_lub (finite : SmoothRevised) (hE : 0 < E)
    {S : ℝ → ℝ → Prop} (same : S E E) (le : ∀ e, S e E → e ≤ E)
    {R : StateOp → Prop} (incl : IncludesThree R) :
    IsLUB (marginalEnergy E S R) (Energy.best E) := by
  constructor
  · rintro r ⟨ρ,e,hρ,he,h,_,rfl⟩
    exact (hρ.revised_of_smooth he finite).energy_bound hρ he hE (le e h)
  · intro r hr
    by_contra! lt
    obtain ⟨ρ,hρ,he,h3,hj,_,hh⟩ := energy_witness hE lt
    exact hh.not_ge (hr ⟨ρ,_,hρ,he,same,incl ρ h3 hj,rfl⟩)

theorem energy_sup (finite : SmoothRevised) (hE : 0 < E) :
    sSup (marginalEnergy E Eq simultaneous) = Energy.best E ∧
    sSup (marginalEnergy E (· ≤ ·) simultaneous) = Energy.best E := by
  obtain ⟨ρ,hρ,he,_,hs,_⟩ := energy_witness hE (Energy.best_positive hE)
  exact ⟨(energy_lub finite hE (S := Eq) rfl (fun _ h => h.le)
    (R := simultaneous) (fun _ _ h => h)).csSup_eq ⟨_,ρ,E,hρ,he,rfl,hs,rfl⟩,
    (energy_lub finite hE (S := (· ≤ ·)) le_rfl (fun _ h => h)
    (R := simultaneous) (fun _ _ h => h)).csSup_eq ⟨_,ρ,E,hρ,he,le_rfl,hs,rfl⟩⟩

theorem capped_ceiling (finite : SmoothRevised) (hE : 0 < E) :
    Energy.best E ∈ upperBounds (capped E) := by
  rintro r ⟨ρ,e,hd,he,h,_,rfl⟩
  exact (min_le_right _ _).trans ((hd.revised_of_smooth he finite).energy_bound hd he hE h)

theorem both_limits (finite : SmoothRevised) :
    Tendsto (fun x => B x / (x*√x)) (𝓝[>] 0) (𝓝 (8/(3*√3))) ∧
    Tendsto (fun x => B₃ x / (x*√x)) (𝓝[>] 0) (𝓝 (8/(3*√3))) :=
  ⟨Low.limit_of_upper (V := capped)
      (fun x _ => (constructed_subset x).trans (exact_subset x))
      (fun _ h => capped_ceiling finite h),
   Low.limit_of_upper (V := exactThree) (fun x _ => constructed_subset x)
      (fun x h _ hz => capped_ceiling finite h (exact_subset x hz))⟩

end JointEntropy.Physical
