import Conjectures.JointEntropy.PathBalanceAction

/-! First and second forms after centering, diagonal rescaling and exchange
of quadratures by the physical Fourier transform. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Path.Balance
open Quantum Quantum.Mixed

variable {n : ℕ} {f : Fin n → S} {a v c : ℝ}

/-- The exact moment data needed at the start of the hyperbolic path. -/
structure Moments (f : Fin n → S) (v c : ℝ) : Prop where
  mass : form f f = 1
  mx : form f (X ∘ f) = 0
  mp : form f (P ∘ f) = 0
  xx : form (X ∘ f) (X ∘ f) = v
  pp : form (P ∘ f) (P ∘ f) = v
  xp : form (X ∘ f) (P ∘ f) = c

theorem Moments.density (h : Moments f v c) : IsDensity (waves f).op :=
  (density_iff _).mpr h.mass

theorem Moments.measured (h : Moments f v c) :
    raw (waves f).bornX 1 = 0 ∧ raw (waves f).bornP 1 = 0 ∧
    (waves f).vx = v ∧ (waves f).vp = v ∧ (waves f).cxp (domain f) = c := by
  obtain ⟨hx, hp, _⟩ := measured_forms h.density
  obtain ⟨hxx, hpp, hxp⟩ := centered_forms h.density
  simp only [hx, hp, hxx, hpp, hxp, h.mx, h.mp, h.xx, h.pp, h.xp, zero_mul,
    ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, sub_zero, and_self]

theorem Moments.swap (h : Moments f v c) : Moments (physical ∘ f) v (-c) := by
  have hx : X ∘ (physical ∘ f) = physical ∘ (P ∘ f) := funext fun _ => X_physical _
  have hp : P ∘ (physical ∘ f) = -(physical ∘ (X ∘ f)) := funext fun _ => P_physical _
  constructor <;> simp only [hx, hp, form_neg_right, form_neg_left, form_physical,
    form_comm (P ∘ f) (X ∘ f), h.mass, h.mx, h.mp, h.xx, h.pp, h.xp, neg_neg, neg_zero]

/-- Subtract the means with a single common phase-space displacement. -/
def centered (f : Fin n → S) : Fin n → S :=
  displace (-form f (X ∘ f)) (-form f (P ∘ f)) ∘ f

theorem centered_moments (hd : IsDensity (waves f).op) :
    let g := centered f
    form g (X ∘ g) = 0 ∧ form g (P ∘ g) = 0 ∧
    form (X ∘ g) (X ∘ g) = (waves f).vx ∧
    form (P ∘ g) (P ∘ g) = (waves f).vp ∧
    form (X ∘ g) (P ∘ g) = (waves f).cxp (domain f) := by
  obtain ⟨hxx, hpp, hxp⟩ := centered_forms hd
  let q := -form f (X ∘ f)
  let p := -form f (P ∘ f)
  have hx : X ∘ centered f = displace q p ∘ ((X ∘ f) + (q:ℂ) • f) :=
    funext fun _ => X_displace _ _ _
  have hp : P ∘ centered f = displace q p ∘ ((P ∘ f) + (p:ℂ) • f) :=
    funext fun _ => P_displace _ _ _
  dsimp only
  rw [hx, hp, hxx, hpp, hxp]
  have hg : centered f = displace q p ∘ f := rfl
  simp only [hg, form_displace, form_add_left, form_add_right, form_smul_left, form_smul_right,
    form_comm (X ∘ f) f, form_comm (P ∘ f) f, (density_iff _).mp hd, q, p]
  constructor
  · ring
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- After centering, a reciprocal dilation suffices to equalize variances. -/
theorem squeeze_moments (hd : IsDensity (waves f).op) (ha : 0 < a)
    (hx : a⁻¹^2 * (waves f).vx = v) (hp : a^2 * (waves f).vp = v) :
    Moments (tri ha 0 ∘ centered f) v ((waves f).cxp (domain f)) := by
  let g := centered f
  have hX : X ∘ (tri ha 0 ∘ g) = tri ha 0 ∘ ((↑(a⁻¹) : ℂ) • (X ∘ g)) :=
    funext fun _ => X_tri ha 0 _
  have hP : P ∘ (tri ha 0 ∘ g) = tri ha 0 ∘ ((a:ℂ) • (P ∘ g)) := by
    funext i
    simp only [Function.comp_apply, P_tri, Complex.ofReal_zero, zero_smul, zero_add, Pi.smul_apply]
  obtain ⟨mx, mp, hxx, hpp, hxp⟩ := centered_moments hd
  change Moments (tri ha 0 ∘ g) _ _
  constructor
  · exact (density_iff _).mp (density_tri ha 0 (density_displace _ _ hd))
  · rw [hX, form_tri, form_smul_right, mx, mul_zero]
  · rw [hP, form_tri, form_smul_right, mp, mul_zero]
  · rw [hX, form_tri, form_smul_left, form_smul_right, hxx, ← mul_assoc, ← sq, hx]
  · rw [hP, form_tri, form_smul_left, form_smul_right, hpp, ← mul_assoc, ← sq, hp]
  · rw [hX, hP, form_tri, form_smul_left, form_smul_right, hxp, inv_mul_cancel_left₀ ha.ne']






end JointEntropy.Path.Balance
