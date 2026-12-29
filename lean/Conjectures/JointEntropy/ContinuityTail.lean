import Conjectures.JointEntropy.Entropy
import Mathlib.MeasureTheory.Function.L2Space
import Mathlib.MeasureTheory.Measure.Lebesgue.Integral
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals

/-!
Section 4, approximation of the marginals. The second moment controls the integral
of the square root outside a compact interval. The constants here are explicit.
-/

open Real MeasureTheory Filter Topology Set
open scoped ENNReal

noncomputable section
namespace JointEntropy

private lemma sqrt_memLp_two {μ : Measure ℝ} {f : ℝ → ℝ}
    (hf : 0 ≤ᵐ[μ] f) (If : Integrable f μ) : MemLp (fun x => √(f x)) 2 μ := by
  refine (memLp_two_iff_integrable_sq
    (continuous_sqrt.comp_aestronglyMeasurable If.aestronglyMeasurable)).mpr (If.congr ?_)
  filter_upwards [hf] with x hx using (sq_sqrt hx).symm

/-- Cauchy–Schwarz for the geometric mean of two nonnegative integrable functions. -/
private lemma integral_sqrt_product {μ : Measure ℝ} {f g h : ℝ → ℝ}
    (hf : 0 ≤ᵐ[μ] f) (hg : 0 ≤ᵐ[μ] g) (If : Integrable f μ) (Ig : Integrable g μ)
    (he : h =ᵐ[μ] fun x => √(f x) * √(g x)) :
    Integrable h μ ∧ (∫ x, h x ∂μ) ≤ √(∫ x, f x ∂μ) * √(∫ x, g x ∂μ) := by
  have F := sqrt_memLp_two hf If
  have G := sqrt_memLp_two hg Ig
  refine ⟨(F.integrable_mul G).congr he.symm, ?_⟩
  have hc := integral_mul_le_Lp_mul_Lq_of_nonneg (μ := μ)
    (f := fun x => √(f x)) (g := fun x => √(g x))
    (show Real.HolderConjugate 2 2 by rw [Real.holderConjugate_iff]; norm_num)
    (ae_of_all _ fun _ => sqrt_nonneg _) (ae_of_all _ fun _ => sqrt_nonneg _)
    (by rwa [ENNReal.ofReal_ofNat]) (by rwa [ENNReal.ofReal_ofNat])
  have ef : (fun x => √(f x) ^ 2) =ᵐ[μ] f := hf.mono fun _ hx => sq_sqrt hx
  have eg : (fun x => √(g x) ^ 2) =ᵐ[μ] g := hg.mono fun _ hx => sq_sqrt hx
  simp only [rpow_two, ← sqrt_eq_rpow, integral_congr_ae ef, integral_congr_ae eg] at hc
  rw [integral_congr_ae he]
  exact hc

private lemma outside_Icc {R : ℝ} : (Icc (-R) R)ᶜ = {x | R < |x|} := by
  ext x
  change ¬ x ∈ Icc (-R) R ↔ R < |x|
  rw [mem_Icc, ← abs_le, not_le]

private lemma inv_sq_tail {R : ℝ} (hR : 0 < R) :
    IntegrableOn (fun x : ℝ => (x ^ 2)⁻¹) {x | R < |x|} ∧
      (∫ x : ℝ in {x | R < |x|}, (x ^ 2)⁻¹) = 2 / R := by
  let g := fun x : ℝ => (x ^ 2)⁻¹
  have he : EqOn (fun x : ℝ => x ^ (-2 : ℝ)) g (Ioi R) := by
    intro x hx
    exact (Real.rpow_neg (hR.trans hx).le 2).trans (congrArg Inv.inv (rpow_two x))
  have Ipos : IntegrableOn g (Ioi R) :=
    (integrableOn_Ioi_rpow_of_lt (by norm_num : (-2 : ℝ) < -1) hR).congr_fun he measurableSet_Ioi
  have Ineg : IntegrableOn g (Iio (-R)) := by
    have h : IntegrableOn g (Ioi (- -R)) := by rwa [neg_neg]
    simpa only [g, neg_sq] using h.comp_neg_Iio
  have hpos : (∫ x in Ioi R, g x) = R⁻¹ := by
    rw [← setIntegral_congr_fun measurableSet_Ioi he,
      integral_Ioi_rpow_of_lt (by norm_num : (-2 : ℝ) < -1) hR,
      show (-2 : ℝ) + 1 = -1 by norm_num, Real.rpow_neg_one]
    ring
  have hneg : (∫ x in Iio (-R), g x) = R⁻¹ := by
    rw [← integral_Iic_eq_integral_Iio, ← integral_comp_neg_Ioi R g]
    simpa only [g, neg_sq] using hpos
  have ht : {x : ℝ | R < |x|} = Iio (-R) ∪ Ioi R := by
    ext x
    change R < |x| ↔ x ∈ Iio (-R) ∪ Ioi R
    rw [lt_abs, mem_union, mem_Iio, mem_Ioi, lt_neg, or_comm]
  have hd : Disjoint (Iio (-R)) (Ioi R) := by
    refine Set.disjoint_left.mpr ?_
    intro x hx hy
    exact (not_lt.mpr (neg_le_self hR.le)) ((mem_Ioi.mp hy).trans (mem_Iio.mp hx))
  rw [ht]
  refine ⟨Ineg.union Ipos, ?_⟩
  change (∫ x in Iio (-R) ∪ Ioi R, g x) = 2 / R
  rw [setIntegral_union hd measurableSet_Ioi Ineg Ipos, hneg, hpos]
  ring

/-- The tail bound in the approximation argument. Only the moment must be integrable. -/
theorem integral_sqrt_tail {f : ℝ → ℝ} {R : ℝ} (hR : 0 < R) (hf : 0 ≤ᵐ[volume] f)
    (I2 : Integrable (fun x => f x * x ^ 2)) :
    IntegrableOn (fun x => √(f x)) {x | R < |x|} ∧
    (∫ x in {x | R < |x|}, √(f x)) ≤ √(∫ x, f x * x ^ 2) * √(2 / R) := by
  let s : Set ℝ := {x | R < |x|}
  have hs : MeasurableSet s := measurableSet_lt measurable_const continuous_abs.measurable
  have h2 : 0 ≤ᵐ[volume] fun x => f x * x ^ 2 :=
    hf.mono fun x hx => mul_nonneg hx (sq_nonneg x)
  obtain ⟨Ig, eg⟩ := inv_sq_tail hR
  have hg : 0 ≤ᵐ[volume.restrict s] fun x => (x ^ 2)⁻¹ :=
    ae_of_all _ fun x => inv_nonneg.mpr (sq_nonneg x)
  have he : (fun x => √(f x)) =ᵐ[volume.restrict s]
      fun x => √(f x * x ^ 2) * √((x ^ 2)⁻¹) := by
    filter_upwards [ae_restrict_mem hs, ae_restrict_of_ae h2] with x hx hx2
    have hx' : x ≠ 0 := abs_pos.mp (hR.trans hx)
    rw [← sqrt_mul hx2, mul_assoc, mul_inv_cancel₀ (pow_ne_zero 2 hx'), mul_one]
  obtain ⟨Ih, hh⟩ := integral_sqrt_product (ae_restrict_of_ae h2) hg I2.integrableOn Ig he
  rw [eg] at hh
  exact ⟨Ih, hh.trans <| mul_le_mul_of_nonneg_right
    (sqrt_le_sqrt (setIntegral_le_integral I2 h2)) (sqrt_nonneg _)⟩

/-- Integrability of the square root and a two-term interpolation bound.
The radius can be chosen freely. -/
theorem integral_sqrt_of_second_moment {f : ℝ → ℝ} {R : ℝ} (hR : 0 < R)
    (hf : 0 ≤ᵐ[volume] f) (If : Integrable f) (I2 : Integrable (fun x => f x * x ^ 2)) :
    Integrable (fun x => √(f x)) ∧ (∫ x, √(f x)) ≤
      √(∫ x, f x) * √(2 * R) + √(∫ x, f x * x ^ 2) * √(2 / R) := by
  have Ig : IntegrableOn (fun _ : ℝ => (1 : ℝ)) (Icc (-R) R) := integrableOn_const (hs := isCompact_Icc.measure_lt_top.ne)
  have hg : 0 ≤ᵐ[volume.restrict (Icc (-R) R)] fun _ => (1 : ℝ) :=
    ae_of_all _ fun _ => zero_le_one
  have he : (fun x => √(f x)) =ᵐ[volume.restrict (Icc (-R) R)]
      fun x => √(f x) * √(1 : ℝ) := by simp
  obtain ⟨Iin, hin⟩ := integral_sqrt_product (ae_restrict_of_ae hf) hg If.integrableOn Ig he
  rw [setIntegral_const, Real.volume_real_Icc_of_le (neg_le_self hR.le), smul_eq_mul,
    mul_one, sub_neg_eq_add, ← two_mul] at hin
  have ht := integral_sqrt_tail hR hf I2
  rw [← outside_Icc] at ht
  have Ih : Integrable (fun x => √(f x)) := by
    apply integrableOn_univ.mp
    rw [← union_compl_self (Icc (-R) R)]
    exact IntegrableOn.union Iin ht.1
  refine ⟨Ih, ?_⟩
  rw [← integral_add_compl measurableSet_Icc Ih]
  exact add_le_add (hin.trans <| mul_le_mul_of_nonneg_right
    (sqrt_le_sqrt (setIntegral_le_integral If hf)) (sqrt_nonneg _)) ht.2

end JointEntropy
