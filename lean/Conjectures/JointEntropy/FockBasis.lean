import Conjectures.JointEntropy.HighLevels
import Mathlib.Analysis.Distribution.SchwartzSpace.Fourier
import Mathlib.Analysis.Distribution.AEEqOfIntegralContDiff

/-!
# Completeness of the oscillator levels

We use the same functions as in the Wigner calculation. Orthogonality to
all levels forces all moments of the product with the vacuum to vanish.
The Gaussian gives an integrable majorant for every exponential series.
Hence the Fourier transform vanishes, and testing against inverse Fourier
transforms of smooth compactly supported functions proves completeness.
-/

open Real MeasureTheory InnerProductSpace FourierTransform
open Complex (I)
open scoped ComplexConjugate InnerProductSpace SchwartzMap ContDiff
noncomputable section
namespace JointEntropy.Fock
open Quantum High

/-- Orthonormality with the convention that the first argument is conjugated. -/
theorem orthonormal : Orthonormal ℂ (fun n => (level n).ket) := by
  rw [orthonormal_iff_ite]
  intro i j
  split_ifs with h
  · exact h ▸ level_norm i
  · exact level_orthogonal h

private theorem weighted_integrable (f : H) (k n : ℕ) :
    Integrable (fun x : ℝ => (↑(x^k * phi n x) : ℂ) * f x) := by
  have hm : MemLp (fun x : ℝ => (↑(x^k * phi n x) : ℂ)) 2 volume :=
    (weighted_mem n k).congr_norm (by fun_prop) (ae_of_all _ fun x => by simp)
  exact hm.integrable_mul (Lp.memLp f)

/-- The recurrence for multiplication by x allows simultaneous induction
on powers, with the Hermite index unrestricted. -/
private theorem weighted_zero {f : H} (h : ∀ n, ⟪(level n).ket, f⟫_ℂ = 0) (k n : ℕ) :
    (∫ x : ℝ, (↑(x^k * phi n x) : ℂ) * f x) = 0 := by
  induction k generalizing n with
  | zero =>
    have hp : (↑(√(weight n)) : ℂ) ≠ 0 :=
      Complex.ofReal_ne_zero.mpr (sqrt_pos.mpr (weight_pos n)).ne'
    refine Eq.trans ?_ (show (↑(√(weight n)) : ℂ) * ⟪(level n).ket,f⟫_ℂ = 0 by
      rw [h,mul_zero])
    rw [L2.inner_def, ← integral_const_mul]
    apply integral_congr_ae
    filter_upwards [(level n).ae_ket] with x hx
    rw [hx, RCLike.inner_apply]
    simp only [level, map_div₀, Complex.conj_ofReal, pow_zero, one_mul, Complex.ofReal_div]
    field_simp
  | succ k ih =>
    have ha := (weighted_integrable f k (n+1)).const_mul (1/2 : ℂ)
    have hb := (weighted_integrable f k (n-1)).const_mul (n : ℂ)
    refine Eq.trans (integral_congr_ae ?_) ((integral_add ha hb).trans ?_)
    · refine ae_of_all _ fun x => ?_
      dsimp only
      rw [pow_succ, phi_succ]
      push_cast
      ring
    · rw [integral_const_mul, integral_const_mul, ih, ih, mul_zero, mul_zero, add_zero]

private theorem integrable_exp_vacuum (a : ℝ) :
    MemLp (fun x : ℝ => exp (a * |x|) * v0 x) 2 volume := by
  apply (memLp_two_iff_integrable_sq_norm (by fun_prop)).mpr
  have hg := (integrable_exp_neg_mul_sq (show (0:ℝ) < 1/2 by norm_num)).const_mul
    (exp (2*a^2) / √π)
  refine hg.mono' (by fun_prop) (ae_of_all _ fun x => ?_)
  simp only [Real.norm_eq_abs, sq_abs, mul_pow, v0_sq, g1]
  rw [sq (exp _), ← exp_add, ← mul_div_assoc, ← exp_add, div_mul_eq_mul_div, ← exp_add]
  rw [abs_of_pos (by positivity)]
  apply div_le_div_of_nonneg_right _ (by positivity)
  apply exp_le_exp.mpr
  nlinarith only [sq_nonneg (|x| - 2*a), sq_abs x]

private def weighted (f : H) (x : ℝ) := (v0 x : ℂ) * f x

private theorem exp_weighted_integrable (f : H) (z : ℂ) :
    Integrable (fun x : ℝ => exp ‖z * x‖ * ‖weighted f x‖) := by
  refine ((integrable_exp_vacuum ‖z‖).integrable_mul (Lp.memLp f).norm).congr
    (ae_of_all _ fun x => ?_)
  simp only [Pi.mul_apply, weighted, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos (v0_pos _),
    mul_assoc]

private theorem weighted_transform_zero {f : H} (h : ∀ n, ⟪(level n).ket, f⟫_ℂ = 0) (z : ℂ) :
    (∫ x : ℝ, Complex.exp (z*x) * weighted f x) = 0 := by
  let F (n : ℕ) (x : ℝ) := (z*x)^n / n.factorial * weighted f x
  have hi (n : ℕ) : Integrable (F n) :=
    ((weighted_integrable f n 0).const_mul (z^n / n.factorial)).congr (ae_of_all _ fun x => by
      dsimp only [F,weighted,phi]
      push_cast
      ring)
  have hz (n : ℕ) : (∫ x, F n x) = 0 := by
    refine Eq.trans ?_ (show z^n / n.factorial *
        (∫ x : ℝ, (↑(x^n * phi 0 x) : ℂ) * f x) = 0 by rw [weighted_zero h, mul_zero])
    rw [← integral_const_mul]
    refine integral_congr_ae (ae_of_all _ fun x => ?_)
    dsimp only [F,weighted,phi]
    push_cast
    ring
  have hm (x : ℝ) : HasSum (fun n => ‖F n x‖) (exp ‖z*x‖ * ‖weighted f x‖) := by
    simpa only [F, norm_mul, norm_div, norm_pow, Complex.norm_natCast, exp_eq_exp_ℝ]
      using (NormedSpace.expSeries_div_hasSum_exp ‖z*x‖).mul_right ‖weighted f x‖
  have hs := hasSum_integral_of_dominated_convergence (F := F)
    (f := fun x => Complex.exp (z*x) * weighted f x) (fun n x => ‖F n x‖)
    (fun n => (hi n).aestronglyMeasurable) (fun _ => ae_of_all _ fun _ => le_rfl)
    (ae_of_all _ fun x => (hm x).summable)
    ((exp_weighted_integrable f z).congr (ae_of_all _ fun x => (hm x).tsum_eq.symm))
    (ae_of_all _ fun x => by
      rw [Complex.exp_eq_exp_ℂ]
      exact (NormedSpace.expSeries_div_hasSum_exp (z*x)).mul_right (weighted f x))
  exact hs.unique (by simpa only [hz] using (hasSum_zero (α := ℂ) (β := ℕ)))

/-- Fourier uniqueness for the L¹ function obtained after multiplying by the vacuum. -/
private theorem ae_zero_of_fourier_zero {g : ℝ → ℂ} (hg : Integrable g)
    (h : ∀ ξ, 𝓕 g ξ = 0) : ∀ᵐ x, g x = 0 := by
  apply ae_eq_zero_of_integral_contDiff_smul_eq_zero hg.locallyIntegrable
  intro a ha hca
  have hc : HasCompactSupport (Complex.ofRealCLM ∘ a) := hca.comp_left rfl
  have hd : ContDiff ℝ ∞ (Complex.ofRealCLM ∘ a) := by fun_prop
  let s := hc.toSchwartzMap hd
  have he (t : 𝓢(ℝ,ℂ)) : (∫ x, (𝓕 t) x * g x) = ∫ x, t x * 𝓕 g x := by
    simpa [SchwartzMap.fourier_coe, smul_eq_mul] using!
      VectorFourier.integral_fourierIntegral_smul_eq_flip (L := innerₗ ℝ)
        continuous_fourierChar continuous_inner (t.integrable (μ := volume)) hg
  simpa [fourier_fourierInv_eq, h, s, Complex.real_smul] using he (𝓕⁻ s)

/-- Completeness on the entire complex Lebesgue L² space. -/
theorem eq_zero_of_inner_zero {f : H} (h : ∀ n, ⟪(level n).ket, f⟫_ℂ = 0) : f = 0 := by
  have hi : Integrable (weighted f) := by
    unfold weighted
    simpa only [phi, pow_zero, one_mul] using weighted_integrable f 0 0
  have hz (ξ : ℝ) : 𝓕 (weighted f) ξ = 0 := by
    rw [fourier_real_eq_integral_exp_smul]
    refine Eq.trans (integral_congr_ae (ae_of_all _ fun x => ?_))
      (weighted_transform_zero h (↑(-2*π*ξ) * I))
    dsimp only
    rw [smul_eq_mul]
    push_cast
    ring_nf
  rw [Lp.eq_zero_iff_ae_eq_zero]
  filter_upwards [ae_zero_of_fourier_zero hi hz] with x hx
  exact (mul_eq_zero.mp hx).resolve_left (Complex.ofReal_ne_zero.mpr (v0_pos x).ne')

theorem orthogonal_eq_bot :
    (Submodule.span ℂ (Set.range fun n => (level n).ket))ᗮ = ⊥ := by
  apply (Submodule.eq_bot_iff _).mpr
  intro f hf
  apply eq_zero_of_inner_zero
  intro n
  exact hf _ (Submodule.subset_span ⟨n,rfl⟩)

/-- Number basis in the Schrödinger representation. -/
def basis : HilbertBasis ℕ ℂ H :=
  HilbertBasis.mkOfOrthogonalEqBot orthonormal orthogonal_eq_bot

theorem basis_apply (n : ℕ) : basis n = (level n).ket :=
  congrFun (HilbertBasis.coe_mkOfOrthogonalEqBot orthonormal orthogonal_eq_bot) n

theorem dense_span :
    (Submodule.span ℂ (Set.range fun n => (level n).ket)).topologicalClosure = ⊤ := by
  simp_rw [← basis_apply]
  exact basis.dense_span






end JointEntropy.Fock
