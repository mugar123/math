import Conjectures.JointEntropy.SymplecticWigner

/-!
First and second moments of an affine combination of the canonical pair.
All series in the proof refer to the full density operator, via an arbitrary
normalized expansion. No summation of a signed Wigner distribution is needed.
-/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed
open Fock (X)

variable {a b c d q k : ℝ} {U : UnitaryMap} {ρ : Operator} {E : ℝ}

def affineRow (a b q : ℝ) (v x p : H) := row a b x p + (q:ℂ) • v

/-- The measured quadratures on Uv are conjugate to the given affine
combinations on v, on the full joint domain. -/
def Affine (a b c d q k : ℝ) (U : UnitaryMap) : Prop :=
  ∀ {v x p : H}, Fock.Quadratures v x p →
    Fock.Quadratures (U v) (U (affineRow a b q v x p)) (U (affineRow c d k v x p))

theorem Implements.affine (h : Implements a b c d U) : Affine a b c d 0 0 U :=
  fun hv => by simpa [affineRow] using h.graph hv

private theorem displacement_phase (q k : ℝ) (v : H) :
    displacement q k v = Complex.exp (I*k*q) • (displacement (-q) (-k)).symm v := by
  apply (displacement (-q) (-k)).injective
  rw [map_smul, LinearIsometryEquiv.apply_symm_apply]
  apply Lp.ext
  filter_upwards [displacement_apply (-q) (-k) (displacement q k v),
    (measurePreserving_sub_right volume (-q)).quasiMeasurePreserving.ae_eq_comp
      (displacement_apply q k v), Lp.coeFn_smul (Complex.exp (I*k*q)) v] with t ht hu hv
  dsimp only [Function.comp_apply] at hu
  rw [ht, hu, hv, Pi.smul_apply, smul_eq_mul, sub_neg_eq_add, add_sub_cancel_right,
    ← mul_assoc, ← Complex.exp_add]
  push_cast
  ring_nf

theorem displacement_affine (q k : ℝ) : Affine 1 0 0 1 q k (displacement q k) := by
  intro v x p h
  have hh := h.undo_displacement (-q) (-k)
  dsimp only at hh
  simpa only [affineRow, row, Complex.ofReal_neg, neg_smul, sub_neg_eq_add,
    Complex.ofReal_one, Complex.ofReal_zero, one_smul, zero_smul, add_zero, zero_add,
    displacement_phase q k] using hh.smul (Complex.exp (I*k*q))

theorem Implements.then_displace (h : Implements a b c d U) (q k : ℝ) :
    Affine a b c d q k (U.trans (displacement q k)) := by
  intro v x p hv
  simpa only [affineRow, row, LinearIsometryEquiv.trans_apply, map_add, map_smul,
    Complex.ofReal_one, Complex.ofReal_zero, one_smul, zero_smul, add_zero, zero_add] using
    displacement_affine q k (h.graph hv)

/-- Expected value of aX+bP+q. -/
def first (ρ : Operator) (a b q : ℝ) :=
  a*mean ρ X + b*mean ρ Fock.P + q

/-- The entry of the transformed centered covariance for the two specified rows. -/
def entry (ρ : Operator) (a b c d : ℝ) :=
  a*c*covEntry ρ X X + (a*d+b*c)*covEntry ρ X Fock.P + b*d*covEntry ρ Fock.P Fock.P

/-- The real part of the uncentered pairing of the same two quadratures. -/
def second (ρ : Operator) (a b q c d k : ℝ) :=
  entry ρ a b c d + first ρ a b q * first ρ c d k

private theorem affine_pair (a b q c d k : ℝ) (v x p : H) :
    (⟪affineRow a b q v x p, affineRow c d k v x p⟫_ℂ).re =
      a*c*(⟪x,x⟫_ℂ).re + (a*d+b*c)*(⟪x,p⟫_ℂ).re + b*d*(⟪p,p⟫_ℂ).re +
      (a*k+q*c)*(⟪v,x⟫_ℂ).re + (b*k+q*d)*(⟪v,p⟫_ℂ).re + q*k*‖v‖^2 := by
  have hc (z w : H) : (⟪z,w⟫_ℂ).re = (⟪w,z⟫_ℂ).re := inner_re_symm (𝕜 := ℂ) _ _
  have hn : (⟪v,v⟫_ℂ).re = ‖v‖ ^ 2 := inner_self_eq_norm_sq (𝕜 := ℂ) v
  simp only [affineRow, row, inner_add_left, inner_add_right, inner_smul_left,
    inner_smul_right, Complex.conj_ofReal, Complex.add_re, Complex.re_ofReal_mul,
    hc p x, hc x v, hc p v, hn]
  ring

theorem second_sum {ι : Type} {u : ι → H} (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (a b q c d k : ℝ) :
    HasSum (fun i =>
      (⟪affineRow a b q (u i) (X (u i)) (Fock.P (u i)),
        affineRow c d k (u i) (X (u i)) (Fock.P (u i))⟫_ℂ).re)
      (second ρ a b q c d k) := by
  have h₁ := (h.real_moment he .position .position).mul_left (a*c)
  have h₂ := (h.real_moment he .position .momentum).mul_left (a*d+b*c)
  have h₃ := (h.real_moment he .momentum .momentum).mul_left (b*d)
  have h₄ := (h.real_moment he .identity .position).mul_left (a*k+q*c)
  have h₅ := (h.real_moment he .identity .momentum).mul_left (b*k+q*d)
  have h₆ := h.mass.mul_left (q*k)
  have hs := ((((h₁.add h₂).add h₃).add h₄).add h₅).add h₆
  refine hs.summable.hasSum_iff.mpr ?_ |>.congr_fun ?_
  · rw [hs.tsum_eq]
    unfold second entry first covEntry mean
    ring
  · intro i
    exact affine_pair _ _ _ _ _ _ _ _ _

def newEnergy (ρ : Operator) (a b c d q k : ℝ) :=
  (second ρ a b q a b q + second ρ c d k c d k - 1)/2

namespace Affine

theorem energy (hu : Affine a b c d q k U) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    HasEnergy (transport U ρ) (newEnergy ρ a b c d q k) := by
  have h₀ := h.columns_expansion
  have hg (i : ℕ) := hu ((h₀.hasEnergy_iff.mp he).1 i).graph
  refine (transport_expansion U h₀).hasEnergy_iff.mpr ⟨fun i => (hg i).finiteEnergy, ?_⟩
  have hx := second_sum h₀ he a b q a b q
  have hp := second_sum h₀ he c d k c d k
  refine (((hx.add hp).sub (h₀.unitary_mass U)).div_const 2).congr_fun fun i => ?_
  have hi := (hg i).finiteEnergy.identity
  rw [(hg i).eval.1, (hg i).eval.2, LinearIsometryEquiv.norm_map,
    LinearIsometryEquiv.norm_map] at hi
  have hn (v : H) : (⟪v,v⟫_ℂ).re = ‖v‖ ^ 2 := inner_self_eq_norm_sq (𝕜 := ℂ) v
  rw [hn, hn]
  linarith only [hi]

private theorem pair (hu : Affine a b c d q k U) (h : IsDensity ρ) (he : HasEnergy ρ E)
    {A B : H → H} (hA : Fock.Factor A) (hB : Fock.Factor B)
    {r s t r' s' t' : ℝ}
    (h₁ : ∀ {v : H}, Fock.FiniteEnergy v →
      A (U v) = U (affineRow r s t v (X v) (Fock.P v)))
    (h₂ : ∀ {v : H}, Fock.FiniteEnergy v →
      B (U v) = U (affineRow r' s' t' v (X v) (Fock.P v))) :
    (moment (transport U ρ) A B).re = second ρ r s t r' s' t' := by
  have hc := h.columns_expansion
  refine ((transport_expansion U hc).real_moment (hu.energy h he) hA hB).unique
    ((second_sum hc he r s t r' s' t').congr_fun ?_)
  intro i
  have hi := (hc.hasEnergy_iff.mp he).1 i
  rw [h₁ hi, h₂ hi, LinearIsometryEquiv.inner_map_map]

theorem means (hu : Affine a b c d q k U) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    mean (transport U ρ) X = first ρ a b q ∧
    mean (transport U ρ) Fock.P = first ρ c d k := by
  have hi {v : H} (_ : Fock.FiniteEnergy v) :
      id (U v) = U (affineRow 0 0 1 v (X v) (Fock.P v)) := by simp [affineRow, row]
  have h₁ := hu.pair h he .identity .position hi (fun hv => (hu hv.graph).eval.1)
  have h₂ := hu.pair h he .identity .momentum hi (fun hv => (hu hv.graph).eval.2)
  simpa [mean, second, entry, first] using And.intro h₁ h₂

theorem entries (hu : Affine a b c d q k U) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    covEntry (transport U ρ) X X = entry ρ a b a b ∧
    covEntry (transport U ρ) Fock.P Fock.P = entry ρ c d c d ∧
    covEntry (transport U ρ) X Fock.P = entry ρ a b c d := by
  have hx {v : H} (hv : Fock.FiniteEnergy v) := (hu hv.graph).eval.1
  have hp {v : H} (hv : Fock.FiniteEnergy v) := (hu hv.graph).eval.2
  obtain ⟨hm,hn⟩ := hu.means h he
  simp only [covEntry, hu.pair h he .position .position hx hx,
    hu.pair h he .momentum .momentum hp hp, hu.pair h he .position .momentum hx hp,
    hm, hn, second, add_sub_cancel_right, and_self]

end Affine









end JointEntropy.Symplectic
