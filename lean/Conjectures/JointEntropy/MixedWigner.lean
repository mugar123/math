import Conjectures.JointEntropy.MixedEnergy
import Conjectures.JointEntropy.QuantumUnitary

/-!
# Wigner transform of a density on L²

Parity about a phase-space point is a self-adjoint unitary. Its
expectation can be evaluated in any expansion of a positive trace-one
operator. The column sum is absolutely convergent with a majorant
independent of the phase-space point.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

variable {ι κ : Type} {ρ : H →L[ℂ] H} {u : ι → H} {v : κ → H}

namespace Mixed

/-- Parity about zero in position space. -/
def reflection : H →ₗᵢ[ℂ] H :=
  Lp.compMeasurePreservingₗᵢ ℂ Neg.neg (Measure.measurePreserving_neg volume)

theorem reflection_ae (f : H) :
    ⇑(reflection f) =ᵐ[volume] fun t => f (-t) :=
  Lp.coeFn_compMeasurePreserving f (Measure.measurePreserving_neg volume)

theorem reflection_involutive : Function.Involutive reflection := by
  intro f
  apply Lp.ext
  filter_upwards [reflection_ae (reflection f),
    (Measure.measurePreserving_neg volume).quasiMeasurePreserving.ae_eq_comp
      (reflection_ae f)] with t ht ht'
  simp only [Function.comp_apply] at ht'
  rw [ht, ht', neg_neg]

/-- Conjugate parity by the displacement implementing (x,p). -/
def parity (z : ℝ × ℝ) : H ≃ₗᵢ[ℂ] H :=
  (displacement z.1 z.2).symm.trans
    ((LinearIsometryEquiv.ofSurjective reflection reflection_involutive.surjective).trans
      (displacement z.1 z.2))

theorem parity_def (z : ℝ × ℝ) (f : H) :
    parity z f = displacement z.1 z.2 (reflection ((displacement z.1 z.2).symm f)) := rfl

theorem parity_involutive (z : ℝ × ℝ) : Function.Involutive (parity z) := by
  intro f
  rw [parity_def, parity_def, LinearIsometryEquiv.symm_apply_apply, reflection_involutive _,
    LinearIsometryEquiv.apply_symm_apply]

theorem parity_symmetric (z : ℝ × ℝ) (f g : H) :
    ⟪parity z f, g⟫_ℂ = ⟪f, parity z g⟫_ℂ := by
  simpa only [parity_involutive z g] using (parity z).inner_map_map f (parity z g)

/-- The rank-one Wigner function includes the squared norm of f. -/
def columnWigner (f : H) (z : ℝ × ℝ) : ℝ := (⟪parity z f, f⟫_ℂ).re / π

/-- The complex expectation is real, with precisely the stated value. -/
theorem columnWigner_complex (f : H) (z : ℝ × ℝ) :
    (columnWigner f z : ℂ) = ⟪parity z f, f⟫_ℂ / π := by
  have hr : conj ⟪parity z f, f⟫_ℂ = ⟪parity z f, f⟫_ℂ :=
    (inner_conj_symm f (parity z f)).trans (parity_symmetric z f f).symm
  rw [columnWigner, Complex.ofReal_div, Complex.conj_eq_iff_re.mp hr]

theorem columnWigner_bound (f : H) (z : ℝ × ℝ) :
    ‖columnWigner f z‖ ≤ ‖f‖ ^ 2 / π := by
  rw [← Complex.norm_real, columnWigner_complex, norm_div, Complex.norm_real,
    Real.norm_of_nonneg pi_pos.le]
  apply div_le_div_of_nonneg_right _ pi_pos.le
  simpa only [LinearIsometryEquiv.norm_map, sq] using norm_inner_le_norm (parity z f) f

/-- The Wigner function of a density operator. The defining expansion is
given by the columns of its positive square root in the number basis. -/
def wigner (ρ : H →L[ℂ] H) (z : ℝ × ℝ) : ℝ :=
  ∑' i, columnWigner (columns ρ i) z

theorem parity_add_norm (f : H) (z : ℝ × ℝ) :
    ‖f + parity z f‖ ^ 2 = 2 * ‖f‖ ^ 2 + 2 * π * columnWigner f z := by
  rw [norm_add_sq (𝕜 := ℂ), LinearIsometryEquiv.norm_map, RCLike.re_to_complex,
    columnWigner, parity_symmetric z f f]
  field_simp
  ring

end Mixed

open Mixed

namespace IsExpansion

theorem wigner_norm_summable (h : IsExpansion ρ u) (z : ℝ × ℝ) :
    Summable (fun i => ‖columnWigner (u i) z‖) :=
  (h.mass.div_const π).summable.of_nonneg_of_le (fun _ => norm_nonneg _)
    (fun i => columnWigner_bound (u i) z)

/-- Apply Parseval to the vectors (1 + displaced parity) uᵢ. The
left side depends only on the operator, the point and the basis. -/
theorem parity_diagonal (h : IsExpansion ρ u) (z : ℝ × ℝ) (b : HilbertBasis κ ℂ H) :
    HasSum (fun j => (⟪b j + parity z (b j), ρ (b j + parity z (b j))⟫_ℂ).re)
      (2 + 2 * π * ∑' i, columnWigner (u i) z) := by
  have hs := (h.wigner_norm_summable z).of_norm.hasSum
  have ht := (h.mass.mul_left 2).add (hs.mul_left (2*π))
  rw [mul_one] at ht
  have hh := ht.congr_fun (g := fun i => ‖u i + parity z (u i)‖ ^ 2)
    fun i => parity_add_norm (u i) z
  refine (trace_parseval (u := fun i => u i + parity z (u i)) hh b).congr_fun fun j => ?_
  rw [← (h.diagonal_re _).tsum_eq]
  exact tsum_congr fun i => by rw [inner_add_left, inner_add_right, parity_symmetric]

theorem wigner_eq (h : IsExpansion ρ u) (hv : IsExpansion ρ v) (z : ℝ × ℝ) :
    (∑' i, columnWigner (u i) z) = ∑' j, columnWigner (v j) z := by
  have he := (h.parity_diagonal z Fock.basis).unique (hv.parity_diagonal z Fock.basis)
  exact mul_left_cancel₀ (by positivity : 2*π ≠ 0) (add_left_cancel he)

/-- Pointwise equality, for arbitrary index sets, with an absolutely
summable series. -/
theorem wigner_sum (h : IsExpansion ρ u) (z : ℝ × ℝ) :
    HasSum (fun i => columnWigner (u i) z) (wigner ρ z) :=
  (h.wigner_norm_summable z).of_norm.hasSum_iff.mpr
    (h.wigner_eq h.isDensity.columns_expansion z)

theorem wigner_complex (h : IsExpansion ρ u) (z : ℝ × ℝ) :
    HasSum (fun i => ⟪parity z (u i), u i⟫_ℂ / π) (wigner ρ z : ℂ) :=
  (Complex.hasSum_ofReal.mpr (h.wigner_sum z)).congr_fun
    fun i => (columnWigner_complex (u i) z).symm

end IsExpansion

/-- The universal phase-space ceiling in the units [X,P] = i. -/
theorem IsDensity.wigner_bound (h : IsDensity ρ) (z : ℝ × ℝ) :
    |wigner ρ z| ≤ 1/π := by
  have hu := h.columns_expansion
  rw [← Real.norm_eq_abs, wigner]
  refine (norm_tsum_le_tsum_norm (hu.wigner_norm_summable z)).trans ?_
  exact ((hu.wigner_norm_summable z).tsum_le_tsum
    (fun i => columnWigner_bound (columns ρ i) z) (hu.mass.div_const π).summable).trans_eq
      (hu.mass.div_const π).tsum_eq











end JointEntropy.Quantum
