import Conjectures.JointEntropy.MixedEnsemble
import Conjectures.JointEntropy.MetaKinetic
import Mathlib.MeasureTheory.Function.Holder
import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.MeasureTheory.Function.LpSpace.InfiniteSum
import Mathlib.MeasureTheory.Function.AEEqOfIntegral

open MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Quantum
open Cov

/-!
Measurement of arbitrary mixed states. Working in L¹ gives a continuous
map from L² amplitudes, while the pointwise version of the same law
interacts directly with entropy integrals.
-/

namespace Mixed

abbrev D := Lp ℝ 1 (volume : Measure ℝ)

/-- The pointwise real inner product, with the L² × L² → L¹ bound. -/
private def pairing : H →L[ℝ] H →L[ℝ] D :=
  (innerSL ℝ (E := ℂ) : ℂ →L[ℝ] ℂ →L[ℝ] ℝ).holderL volume 2 2 1

def square (f : H) : D := pairing f f

private theorem continuous_diag {A B : Type} [NormedAddCommGroup A] [NormedSpace ℝ A]
    [NormedAddCommGroup B] [NormedSpace ℝ B] (T : A →L[ℝ] A →L[ℝ] B) :
    Continuous (fun x => T x x) :=
  T.continuous₂.comp (continuous_id.prodMk continuous_id)

theorem continuous_square : Continuous square := continuous_diag pairing

theorem square_ae (f : H) : ⇑(square f) =ᵐ[volume] fun x => ‖f x‖ ^ 2 := by
  have h := ContinuousLinearMap.coeFn_holder (r := 1)
    (innerSL ℝ (E := ℂ) : ℂ →L[ℝ] ℂ →L[ℝ] ℝ) f f
  refine h.trans (ae_of_all _ fun x => ?_)
  exact real_inner_self_eq_norm_sq (f x)

theorem norm_square (f : H) : ‖square f‖ = ‖f‖ ^ 2 := by
  rw [L1.norm_eq_integral_norm, ket_norm_integral (g := f) EventuallyEq.rfl]
  apply integral_congr_ae
  filter_upwards [square_ae f] with x hx
  rw [hx, Real.norm_of_nonneg (sq_nonneg _)]

theorem square_smul (c : ℝ) (f : H) : square ((c : ℂ) • f) = c^2 • square f := by
  apply Lp.ext
  filter_upwards [square_ae ((c : ℂ) • f), Lp.coeFn_smul (c : ℂ) f,
    Lp.coeFn_smul (c^2) (square f), square_ae f] with x ha hb hc hd
  rw [ha, hb, hc, Pi.smul_apply, Pi.smul_apply, hd, norm_smul, mul_pow,
    Complex.norm_real, Real.norm_eq_abs, sq_abs, smul_eq_mul]

@[simp] theorem square_zero : square 0 = 0 := by simp [square]

theorem square_integrable (f : H) : Integrable (fun x => ‖f x‖ ^ 2) :=
  (L1.integrable_coeFn _).congr (square_ae f)

theorem square_integral (f : H) : (∫ x, ‖f x‖ ^ 2) = ‖f‖ ^ 2 :=
  (ket_norm_integral (g := f) EventuallyEq.rfl).symm

variable {ι κ : Type} {u : ι → H} {m : ℝ}

/-- A representative of the measurement law. The sum converges almost
everywhere whenever the squared L² norms are summable. -/
def law (u : ι → H) (x : ℝ) : ℝ := ∑' i, ‖u i x‖ ^ 2

/-- The same sum as an L¹ vector. -/
def lawVec (u : ι → H) : D := ∑' i, square (u i)

theorem law_nonneg (u : ι → H) (x : ℝ) : 0 ≤ law u x :=
  tsum_nonneg fun _ => sq_nonneg _

theorem square_summable (hs : Summable (fun i => ‖u i‖ ^ 2)) :
    Summable (fun i => ‖square (u i)‖) := by simpa only [norm_square] using hs

section Countable
variable [Countable ι]

theorem law_hasSum_ae (hs : Summable (fun i => ‖u i‖ ^ 2)) :
    ∀ᵐ x : ℝ, HasSum (fun i => ‖u i x‖ ^ 2) (lawVec u x) := by
  have h := Lp.hasSum_coeFn_tsum (f := fun i => square (u i))
    (tsum_enorm_ne_top_iff_summable_norm.mpr (square_summable hs))
  filter_upwards [h, ae_all_iff.mpr (fun i => square_ae (u i))] with x hx he
  exact hx.congr_fun fun i => (he i).symm

theorem lawVec_ae (hs : Summable (fun i => ‖u i‖ ^ 2)) :
    ⇑(lawVec u) =ᵐ[volume] law u := by
  filter_upwards [law_hasSum_ae hs] with x hx using hx.tsum_eq.symm

theorem law_integrable (hs : Summable (fun i => ‖u i‖ ^ 2)) : Integrable (law u) :=
  (L1.integrable_coeFn _).congr (lawVec_ae hs)

theorem law_setIntegral (hs : Summable (fun i => ‖u i‖ ^ 2)) (s : Set ℝ) :
    HasSum (fun i => ∫ x in s, ‖u i x‖ ^ 2) (∫ x in s, law u x) := by
  apply hasSum_integral_of_summable_integral_norm (F := fun i x => ‖u i x‖ ^ 2)
    (fun i => (square_integrable (u i)).restrict)
  apply hs.of_nonneg_of_le (fun _ => integral_nonneg (fun _ => norm_nonneg _))
  intro i
  simp only [Real.norm_of_nonneg (sq_nonneg _)]
  exact (setIntegral_le_integral (square_integrable (u i))
    (ae_of_all _ fun _ => sq_nonneg _)).trans_eq (square_integral (u i))

theorem law_mass (h : HasSum (fun i => ‖u i‖ ^ 2) m) : (∫ x, law u x) = m := by
  have h' := law_setIntegral h.summable Set.univ
  simp only [setIntegral_univ, square_integral] at h'
  exact h'.unique h

theorem lawVec_dist {v : κ → H} [Countable κ] (hu : Summable (fun i => ‖u i‖ ^ 2))
    (hv : Summable (fun j => ‖v j‖ ^ 2)) :
    dist (lawVec u) (lawVec v) = ∫ x, |law u x - law v x| := by
  rw [L1.dist_eq_integral_dist]
  apply integral_congr_ae
  filter_upwards [lawVec_ae hu, lawVec_ae hv] with x hx hy
  rw [hx, hy, Real.dist_eq]

omit [Countable ι] in
theorem lawVec_tendsto {v : ℕ → ι → H} {B : ι → ℝ} (hB : Summable B)
    (hv : ∀ n i, ‖v n i‖ ^ 2 ≤ B i) (ht : ∀ i, Tendsto (fun n => v n i) atTop (𝓝 (u i))) :
    Tendsto (fun n => lawVec (v n)) atTop (𝓝 (lawVec u)) := by
  apply tendsto_tsum_of_dominated_convergence hB
  · intro i
    exact (continuous_square.tendsto _).comp (ht i)
  · exact Eventually.of_forall fun n i => (norm_square _).trans_le (hv n i)

/-- L² convergence of columns with summable uniform squared-norm bounds
implies L¹ convergence of the measured laws. -/
theorem law_tendsto {v : ℕ → ι → H} {B : ι → ℝ} (hB : Summable B)
    (hv : ∀ n i, ‖v n i‖ ^ 2 ≤ B i) (ht : ∀ i, Tendsto (fun n => v n i) atTop (𝓝 (u i))) :
    Tendsto (fun n => ∫ x, |law (v n) x - law u x|) atTop (𝓝 0) := by
  have hs (n) := hB.of_nonneg_of_le (fun i => sq_nonneg _) (hv n)
  have hu : Summable (fun i => ‖u i‖ ^ 2) := by
    apply hB.of_nonneg_of_le (fun i => sq_nonneg _)
    exact fun i => le_of_tendsto' ((ht i).norm.pow 2) fun n => hv n i
  have hc := lawVec_tendsto hB hv ht
  simpa only [lawVec_dist (hs _) hu, dist_self] using hc.dist
    (tendsto_const_nhds (x := lawVec u))

end Countable
end Mixed






end JointEntropy.Quantum
