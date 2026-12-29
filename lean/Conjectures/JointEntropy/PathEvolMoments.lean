import Conjectures.JointEntropy.PathBalanceMoments
import Conjectures.JointEntropy.PathTime

/-!
Ensemble second moments along the hyperbolic evolution. The formulas use
the actual unitary maps of Schwartz space. They apply to uncentered
moments and hence also to covariances of centered input.
-/

open Real MeasureTheory InnerProductSpace
open scoped InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Path.Balance
open Barrier

variable {n : ℕ}

theorem form_evol (r : ℝ) (f g : Fin n → S) :
    form (evol r ∘ f) (evol r ∘ g) = form f g := by
  simp only [form, Function.comp_apply, evol_inner]

private theorem family_X_evol (r : ℝ) (f : Fin n → S) :
    X ∘ (evol r ∘ f) =
      evol r ∘ ((cosh r : ℂ) • (X ∘ f) + (sinh r : ℂ) • (P ∘ f)) :=
  funext fun _ => X_evol r _

private theorem family_P_evol (r : ℝ) (f : Fin n → S) :
    P ∘ (evol r ∘ f) =
      evol r ∘ ((sinh r : ℂ) • (X ∘ f) + (cosh r : ℂ) • (P ∘ f)) :=
  funext fun _ => P_evol r _

/-- The angular-frequency transform interchanges the diagonal entries
and reverses the signed cross moment. -/
theorem physical_moments (f : Fin n → S) :
    let g := physical ∘ f
    form g g = form f f ∧
    form (X ∘ g) (X ∘ g) = form (P ∘ f) (P ∘ f) ∧
    form (P ∘ g) (P ∘ g) = form (X ∘ f) (X ∘ f) ∧
    form (X ∘ g) (P ∘ g) = -form (X ∘ f) (P ∘ f) := by
  have hx : X ∘ (physical ∘ f) = physical ∘ (P ∘ f) := funext fun _ => X_physical _
  have hp : P ∘ (physical ∘ f) = -(physical ∘ (X ∘ f)) := funext fun _ => P_physical _
  dsimp only
  rw [hx, hp, form_neg_left, form_neg_right, neg_neg, form_neg_right,
    form_physical, form_physical, form_physical, form_physical,
    form_comm (P ∘ f) (X ∘ f)]
  exact ⟨rfl, rfl, rfl, rfl⟩

variable {f : Fin n → S} {A v c : ℝ}

theorem evol_centered (r : ℝ)
    (hx : form f (X ∘ f) = 0) (hp : form f (P ∘ f) = 0) :
    let g := evol r ∘ f
    form g (X ∘ g) = 0 ∧ form g (P ∘ g) = 0 := by
  simp only [family_X_evol, family_P_evol, form_evol, form_add_right, form_smul_right,
    hx, hp, mul_zero, add_zero, and_self]

/-- The two equal second moments stay equal. No mass normalization
or orthogonality of the amplitudes is needed for these identities. -/
theorem evol_moments (r : ℝ)
    (hxx : form (X ∘ f) (X ∘ f) = v)
    (hpp : form (P ∘ f) (P ∘ f) = v)
    (hxp : form (X ∘ f) (P ∘ f) = c) :
    let g := evol r ∘ f
    let a := cosh r
    let b := sinh r
    form g g = form f f ∧
    form (X ∘ g) (X ∘ g) = (a^2 + b^2)*v + 2*a*b*c ∧
    form (P ∘ g) (P ∘ g) = (a^2 + b^2)*v + 2*a*b*c ∧
    form (X ∘ g) (P ∘ g) = (a^2 + b^2)*c + 2*a*b*v := by
  have hpx : form (P ∘ f) (X ∘ f) = c := (form_comm _ _).trans hxp
  refine ⟨form_evol r f f, ?_, ?_, ?_⟩ <;>
    simp only [family_X_evol, family_P_evol, form_evol, form_add_left, form_add_right, form_smul_left,
      form_smul_right, hxx, hpp, hxp, hpx] <;> ring

/-- At covariance parameter u, the common second moment is V(A,u)
and the signed mixed moment is u. -/
theorem time_evol_moments (hA : 0 ≤ A) (u : ℝ)
    (hm : form f f = 1)
    (hxx : form (X ∘ f) (X ∘ f) = V A c)
    (hpp : form (P ∘ f) (P ∘ f) = V A c)
    (hxp : form (X ∘ f) (P ∘ f) = c) :
    let g := evol (time A c u) ∘ f
    form g g = 1 ∧
    form (X ∘ g) (X ∘ g) = V A u ∧
    form (P ∘ g) (P ∘ g) = V A u ∧
    form (X ∘ g) (P ∘ g) = u := by
  obtain ⟨hm', hx, hp, hc⟩ := evol_moments (time A c u) hxx hpp hxp
  obtain ⟨hv, hu⟩ := time_moments hA c u
  exact ⟨hm'.trans hm, hx.trans hv, hp.trans hv, hc.trans hu⟩

/-- The momentum representation of the very same evolved ensemble
has the opposite signed cross moment. -/
theorem time_physical_moments (hA : 0 ≤ A) (u : ℝ)
    (hm : form f f = 1)
    (hxx : form (X ∘ f) (X ∘ f) = V A c)
    (hpp : form (P ∘ f) (P ∘ f) = V A c)
    (hxp : form (X ∘ f) (P ∘ f) = c) :
    let g := physical ∘ (evol (time A c u) ∘ f)
    form g g = 1 ∧
    form (X ∘ g) (X ∘ g) = V A u ∧
    form (P ∘ g) (P ∘ g) = V A u ∧
    form (X ∘ g) (P ∘ g) = -u := by
  obtain ⟨hm', hx, hp, hc⟩ := time_evol_moments hA u hm hxx hpp hxp
  obtain ⟨hm'', hx', hp', hc'⟩ := physical_moments (evol (time A c u) ∘ f)
  exact ⟨hm''.trans hm', hx'.trans hp, hp'.trans hx, hc'.trans (congrArg Neg.neg hc)⟩

/-- Balanced centered data remain balanced and centered at every time. -/
theorem Moments.evol (h : Moments f v c) (r : ℝ) :
    let a := cosh r
    let b := sinh r
    Moments (Path.evol r ∘ f) ((a^2 + b^2)*v + 2*a*b*c) ((a^2 + b^2)*c + 2*a*b*v) := by
  obtain ⟨hm, hx, hp, hc⟩ := evol_moments r h.xx h.pp h.xp
  obtain ⟨h₁, h₂⟩ := evol_centered r h.mx h.mp
  exact ⟨hm.trans h.mass, h₁, h₂, hx, hp, hc⟩

theorem Moments.evol_time (h : Moments f (V A c) c) (hA : 0 ≤ A) (u : ℝ) :
    Moments (Path.evol (time A c u) ∘ f) (V A u) u := by
  obtain ⟨hm, hx, hp, hc⟩ := time_evol_moments hA u h.mass h.xx h.pp h.xp
  obtain ⟨h₁, h₂⟩ := evol_centered (time A c u) h.mx h.mp
  exact ⟨hm, h₁, h₂, hx, hp, hc⟩

theorem Moments.physical_evol_time (h : Moments f (V A c) c) (hA : 0 ≤ A) (u : ℝ) :
    Moments (physical ∘ (Path.evol (time A c u) ∘ f)) (V A u) (-u) :=
  (h.evol_time hA u).swap


end JointEntropy.Path.Balance
