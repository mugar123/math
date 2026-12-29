import Conjectures.JointEntropy.MixedWignerKernel
import Conjectures.JointEntropy.FockSchwartz

/-!
# Continuity of the Wigner function

Uniform control of the displaced-parity pairing permits approximation
by Schwartz functions in L². The resulting continuity statement holds
for every density operator, with no finite-energy hypothesis.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open Complex (I)
open scoped ComplexConjugate InnerProductSpace SchwartzMap ENNReal
noncomputable section
namespace JointEntropy.Quantum
namespace Mixed

theorem columnWigner_dist_le (f g : H) (z : ℝ × ℝ) :
    dist (columnWigner f z) (columnWigner g z) ≤ ‖f - g‖ * (‖f‖ + ‖g‖) / π := by
  rw [dist_eq_norm, ← Complex.norm_real, Complex.ofReal_sub, columnWigner_complex,
    columnWigner_complex, ← sub_div, norm_div, Complex.norm_real, Real.norm_of_nonneg pi_pos.le]
  apply div_le_div_of_nonneg_right _ pi_pos.le
  have hh : ⟪parity z f, f⟫_ℂ - ⟪parity z g, g⟫_ℂ =
      ⟪parity z (f-g), f⟫_ℂ + ⟪parity z g, f-g⟫_ℂ := by
    rw [map_sub, inner_sub_left, inner_sub_right, sub_add_sub_cancel]
  rw [hh, mul_add, mul_comm ‖f-g‖ ‖g‖]
  refine (norm_add_le _ _).trans (add_le_add ?_ ?_)
  · simpa only [LinearIsometryEquiv.norm_map] using norm_inner_le_norm (parity z (f-g)) f
  · simpa only [LinearIsometryEquiv.norm_map] using norm_inner_le_norm (parity z g) (f-g)

theorem columnWigner_tendsto {α : Type*} {l : Filter α} {g : α → H} {f : H}
    (h : Tendsto g l (𝓝 f)) : TendstoUniformly (fun a => columnWigner (g a)) (columnWigner f) l := by
  have ht : Tendsto (fun a => ‖f - g a‖ * (‖f‖ + ‖g a‖) / π) l (𝓝 0) := by
    simpa only [sub_self, norm_zero, zero_mul, zero_div] using
      (((h.const_sub f).norm.mul (h.norm.const_add ‖f‖)).div_const π)
  refine Metric.tendstoUniformly_iff.mpr fun ε hε => ?_
  filter_upwards [ht.eventually (gt_mem_nhds hε)] with a ha z
  exact (columnWigner_dist_le f (g a) z).trans_lt ha

private theorem continuous_pairing (s : 𝓢(ℝ,ℂ)) :
    Continuous fun z => ⟪parity z (s.toLp 2), s.toLp 2⟫_ℂ := by
  let F (z : ℝ × ℝ) (t : ℝ) := s t *
    conj (Complex.exp (I * (2*z.2) * ↑(t-z.1)) * s (2*z.1-t))
  have hf : Continuous fun z => ∫ t, F z t := by
    refine continuous_of_dominated (bound := fun t => ‖s t‖ * SchwartzMap.seminorm ℝ 0 0 s)
      (fun z => by unfold F; fun_prop) (fun z => ae_of_all _ fun t => ?_)
      ((s.integrable (μ := volume)).norm.mul_const _) (ae_of_all _ fun t => by unfold F; fun_prop)
    simp only [F, norm_mul, Complex.norm_conj]
    rw [show ‖Complex.exp (I * (2*z.2) * ↑(t-z.1))‖ = 1 by simp [Complex.norm_exp], one_mul]
    exact mul_le_mul_of_nonneg_left (SchwartzMap.norm_le_seminorm ℝ s _) (norm_nonneg _)
  refine hf.congr fun z => ?_
  rw [parity_integral]
  have hs := s.coeFn_toLp 2 volume
  apply integral_congr_ae
  filter_upwards [hs, (Measure.measurePreserving_sub_left volume (2*z.1)).quasiMeasurePreserving.ae_eq_comp hs]
    with t ht ht'
  dsimp only [Function.comp_apply] at ht'
  rw [ht, ht']

theorem continuous_columnWigner (f : H) : Continuous (columnWigner f) := by
  refine (columnWigner_tendsto (Fock.proj_tendsto f)).continuous
    (Eventually.frequently (Eventually.of_forall fun n => ?_))
  rw [← Fock.projSchwartz_ket]
  exact (Complex.continuous_re.comp (continuous_pairing _)).div_const π

end Mixed

open Mixed

theorem IsDensity.wigner_continuous {ρ : H →L[ℂ] H} (h : IsDensity ρ) :
    Continuous (wigner ρ) :=
  continuous_tsum (fun i => continuous_columnWigner (columns ρ i))
    (h.columns_expansion.mass.div_const π).summable
    (fun i z => columnWigner_bound (columns ρ i) z)






end JointEntropy.Quantum
