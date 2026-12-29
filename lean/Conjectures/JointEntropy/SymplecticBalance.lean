import Conjectures.JointEntropy.SymplecticDeficits

/-!
The fourth-root scale used in the paper, followed by a quarter turn if
the cross covariance is negative. The input may be an arbitrary mixed
state with finite energy. Both deficits and the sum of the two measured
entropies are unchanged.
-/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed
open Fock (X)

variable {a v c : ℝ} {ρ : Operator} {E : ℝ}

def scale (ρ : Operator) := √(√(covEntry ρ Fock.P Fock.P / covEntry ρ X X))

def balancedVariance (ρ : Operator) := √(covEntry ρ X X * covEntry ρ Fock.P Fock.P)

theorem fourth_root (h : IsDensity ρ) (he : HasEnergy ρ E) :
    0 < scale ρ ∧ (scale ρ)^4 = covEntry ρ Fock.P Fock.P / covEntry ρ X X ∧
    (scale ρ)^2 * covEntry ρ X X = balancedVariance ρ ∧
    (scale ρ)⁻¹^2 * covEntry ρ Fock.P Fock.P = balancedVariance ρ := by
  obtain ⟨a, ha, hx, hp⟩ := h.balanced_scale he
  have hh : a^4 = covEntry ρ Fock.P Fock.P / covEntry ρ X X := by
    apply (eq_div_iff (h.variance_pos he).1.ne').mpr
    rw [show (4:ℕ) = 2+2 by norm_num, pow_add, mul_assoc, hx, ← hp, ← mul_assoc, ← mul_pow,
      mul_inv_cancel₀ ha.ne', one_pow, one_mul]
  have hs : scale ρ = a := by
    unfold scale
    rw [← hh, show a^4 = (a^2)^2 by ring, Real.sqrt_sq (sq_nonneg _), Real.sqrt_sq ha.le]
  rw [hs]
  exact ⟨ha, hh, hx, hp⟩

structure Balanced (ρ : Operator) (v c : ℝ) : Prop where
  mx : mean ρ X = 0
  mp : mean ρ Fock.P = 0
  xx : covEntry ρ X X = v
  pp : covEntry ρ Fock.P Fock.P = v
  xp : covEntry ρ X Fock.P = c

theorem Balanced.quarter (hb : Balanced ρ v c) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    Balanced (transport momentumRep ρ) v (-c) := by
  obtain ⟨hx,hp⟩ := Affine.means Symplectic.quarter.affine h he
  obtain ⟨hxx,hpp,hxp⟩ := quarter_entries h he
  constructor <;> simp [hx,hp,hxx,hpp,hxp,first,hb.mx,hb.mp,hb.xx,hb.pp,hb.xp]

theorem Balanced.energy (hb : Balanced ρ v c) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    HasEnergy ρ (v - 1/2) := by
  have ht := h.covariance_trace he
  rw [hb.xx, hb.pp, hb.mx, hb.mp] at ht
  rwa [show v-1/2 = E by linarith]

private theorem centered_squeeze (h : IsDensity ρ) (he : HasEnergy ρ E)
    (ha : 0 < scale ρ) :
    let D := displacement (-mean ρ X) (-mean ρ Fock.P)
    let σ := transport (reciprocal ha) (transport D ρ)
    PreservesDeficits ρ σ ∧ Balanced σ (balancedVariance ρ) (covEntry ρ X Fock.P) := by
  intro D σ
  have hd : PreservesDeficits ρ (transport D ρ) := displacement_deficits h he _ _
  obtain ⟨_, he'⟩ := hd.finite
  obtain ⟨mx,mp,_⟩ := center h he
  obtain ⟨xx,pp,xp⟩ := Affine.entries (displacement_affine (-mean ρ X) (-mean ρ Fock.P)) h he
  obtain ⟨hx,hp⟩ := Affine.means (squeeze ha).affine hd.density he'
  obtain ⟨hxx,hpp,hxp⟩ := squeeze_entries ha hd.density he'
  obtain ⟨_,_,ex,ep⟩ := fourth_root h he
  refine ⟨hd.trans (squeeze_deficits ha hd.density he'), ?_⟩
  unfold σ
  constructor
  · rw [hx]; simp [first, D, mx, mp]
  · rw [hp]; simp [first, D, mx, mp]
  · rw [hxx]; simpa [D, xx, entry] using ex
  · rw [hpp]; simpa [D, pp, entry] using ep
  · rw [hxp]; simp [D, xp, entry]

/-- Every finite-energy density can be centered and balanced by an actual
unitary, with the exact balanced energy and both deficits preserved. -/
theorem balance (h : IsDensity ρ) (he : HasEnergy ρ E) :
    ∃ U : UnitaryMap, PreservesDeficits ρ (transport U ρ) ∧
      Balanced (transport U ρ) (balancedVariance ρ) |covEntry ρ X Fock.P| ∧
      HasEnergy (transport U ρ) (balancedVariance ρ - 1/2) := by
  let ha := (fourth_root h he).1
  let D := displacement (-mean ρ X) (-mean ρ Fock.P)
  let V := D.trans (reciprocal ha)
  have hc := centered_squeeze h he ha
  dsimp only at hc
  rw [transport_comp] at hc
  obtain ⟨hu,hb⟩ := hc
  obtain ⟨_, he'⟩ := hu.finite
  rcases le_total 0 (covEntry ρ X Fock.P) with hp|hn
  · rw [abs_of_nonneg hp]
    exact ⟨V, hu, hb, hb.energy hu.density he'⟩
  · rw [abs_of_nonpos hn]
    refine ⟨V.trans momentumRep, ?_⟩
    rw [← transport_comp]
    have hv := quarter_deficits hu.density he'
    have hh := hb.quarter hu.density he'
    obtain ⟨_,he''⟩ := hv.finite
    exact ⟨hu.trans hv, hh, hh.energy hv.density he''⟩






end JointEntropy.Symplectic
