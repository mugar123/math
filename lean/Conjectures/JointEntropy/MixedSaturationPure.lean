import Conjectures.JointEntropy.MixedSaturationGraph
import Conjectures.JointEntropy.MetaSaturation

/-!
Equality in the Schrödinger–Robertson inequality forces every expansion
column into the same displaced, squeezed vacuum line. Summing the operator
expansion then gives the rank-one projector, with no regularity or
positivity assumption on the Wigner function.
-/

open Real MeasureTheory InnerProductSpace Filter Topology
open Complex (I)
open scoped InnerProductSpace ComplexConjugate SchwartzMap
noncomputable section
namespace JointEntropy
open Quantum Cov

namespace Fock.Quadratures

private theorem slope_cancel {v a : ℝ} (hv : 0 < v) (ha : 0 < a) (ha₂ : a^2 = 2*v)
    (c : ℝ) :
    (↑(-(a*c/v)) : ℂ) + a * (((c:ℂ) + I/2)/(v:ℂ)) = I * ↑(a⁻¹) := by
  have hx : (a:ℂ)^2 = 2*(v:ℂ) := by exact_mod_cast ha₂
  have hv' := Complex.ofReal_ne_zero.mpr hv.ne'
  have ha' := Complex.ofReal_ne_zero.mpr ha.ne'
  push_cast
  field_simp
  linear_combination I * hx

/-- A common complex slope can be cancelled by a real dilation and chirp.
In these coordinates the column belongs to the kernel of P−iX. -/
theorem squeeze_to_vacuum {f x p : H} (h : Quadratures f x p) {v a c : ℝ}
    (hv : 0 < v) (ha : 0 < a) (ha₂ : a^2 = 2*v)
    (he : p = (((c:ℂ) + I/2)/(v:ℂ)) • x) :
    ∃ d : ℂ, f = d • triangularUnitary (inv_pos.mpr ha) (a*c/v) vacuum.ket := by
  let U := triangularUnitary ha (-(a*c/v))
  have hs : U ((↑(-(a*c/v)) : ℂ) • x + (a:ℂ) • p) = I • U ((↑(a⁻¹) : ℂ) • x) := by
    rw [he, smul_smul, ← add_smul, ← map_smul, smul_smul, slope_cancel hv ha ha₂]
  have hz : U f = coeff (U f) 0 • vacuum.ket :=
    (h.triangular ha (-(a*c/v))).vacuum_line hs
  have hu : U.symm vacuum.ket =
      triangularUnitary (inv_pos.mpr ha) (a*c/v) vacuum.ket := by
    change triangularUnitary (inv_pos.mpr ha) (- -(a*c/v)) vacuum.ket = _
    rw [neg_neg]
  refine ⟨coeff (U f) 0, ?_⟩
  rw [← hu, ← map_smul, ← hz, LinearIsometryEquiv.symm_apply_apply]

end Fock.Quadratures

namespace Quantum
open Mixed
open Fock (X)

variable {ρ : H →L[ℂ] H} {E : ℝ}

namespace IsExpansion
variable {ι : Type} {u : ι → H}

/-- A normalized expansion supported on one unit line is the orthogonal
projector onto that line, even for an infinite family with zero entries. -/
theorem rankOne_of_collinear (h : IsExpansion ρ u) {v : H} (hv : ‖v‖^2 = 1)
    (hc : ∀ i, ∃ d : ℂ, u i = d • v) : ρ = rankOne ℂ v v := by
  ext1 g
  rw [rankOne_apply]
  have hs := (Complex.hasSum_ofReal.mpr h.mass).smul_const (⟪v,g⟫_ℂ • v)
  rw [Complex.ofReal_one, one_smul] at hs
  refine (h.apply g).unique (hs.congr_fun ?_)
  intro i
  obtain ⟨d, hi⟩ := hc i
  rw [hi, norm_smul, mul_pow, hv, mul_one, inner_smul_left, smul_smul, smul_smul,
    ← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self]
  congr 1
  ring

/-- Every column has the same Gaussian direction, determined by the
state's own means, position variance, and cross covariance. -/
theorem saturation_columns (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hd : covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4)
    {a : ℝ} (ha : 0 < a) (ha₂ : a^2 = 2*covEntry ρ X X) (i : ι) :
    ∃ d : ℂ, u i = d • displacement (mean ρ X) (mean ρ Fock.P)
      (triangularUnitary (inv_pos.mpr ha)
        (a * covEntry ρ X Fock.P / covEntry ρ X X) vacuum.ket) := by
  let U := displacement (mean ρ X) (mean ρ Fock.P)
  have hc : U.symm (centered ρ Fock.P (u i)) =
      (((covEntry ρ X Fock.P : ℂ) + I/2) / ↑(covEntry ρ X X)) •
        U.symm (centered ρ X (u i)) := by
    rw [(h.determinant_eq_iff he).mp hd i, map_smul]
  have hg := ((h.hasEnergy_iff.mp he).1 i).graph.undo_displacement
    (mean ρ X) (mean ρ Fock.P)
  obtain ⟨d, hd'⟩ := hg.squeeze_to_vacuum (h.position_variance_pos he) ha ha₂ hc
  refine ⟨d, ?_⟩
  simpa only [U, LinearIsometryEquiv.apply_symm_apply, map_smul] using congrArg U hd'

end IsExpansion





end Quantum
end JointEntropy
