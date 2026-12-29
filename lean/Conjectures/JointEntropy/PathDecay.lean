import Conjectures.JointEntropy.Transport
import Conjectures.JointEntropy.PathUnitaryBasic
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals

/-! Local integrable domination along continuous families of Schwartz
waves. Two seminorms suffice, independently of any Gaussian lower bound. -/
open Real MeasureTheory Set Filter Topology
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path

variable {n : ℕ}

def envelope (f : Fin n → S) : ℝ :=
  ∑ i, (SchwartzMap.seminorm ℝ 0 0 (f i) + SchwartzMap.seminorm ℝ 2 0 (f i))

lemma envelope_bound (f : Fin n → S) (x : ℝ) (y : EuclideanSpace ℂ (Fin n))
    (hy : ∀ i, y i = f i x) : (1+x^2)*‖y‖ ≤ envelope f := by
  have hb : ‖y‖ ≤ ∑ i, ‖y i‖ := by
    rw [← sq_le_sq₀ (norm_nonneg y) (by positivity), EuclideanSpace.norm_sq_eq]
    exact Finset.sum_sq_le_sq_sum_of_nonneg (fun _ _ => norm_nonneg _)
  refine (mul_le_mul_of_nonneg_left hb (by positivity : 0 ≤ 1+x^2)).trans ?_
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rw [hy, add_mul, one_mul]
  have h₂ := SchwartzMap.norm_pow_mul_le_seminorm ℝ (f i) 2 x
  rw [Real.norm_eq_abs, sq_abs] at h₂
  exact add_le_add (SchwartzMap.norm_le_seminorm ℝ _ _) h₂

lemma envelope_continuous {f : ℝ → Fin n → S} (hf : ∀ i, Continuous (fun t => f t i)) :
    Continuous (fun t => envelope (f t)) := by
  apply continuous_finsetSum
  intro i _
  exact (((schwartz_withSeminorms ℝ ℝ ℂ).continuous_seminorm (0,0)).comp (hf i)).add
    (((schwartz_withSeminorms ℝ ℝ ℂ).continuous_seminorm (2,0)).comp (hf i))

theorem path_dominated {f g : ℝ → Fin n → S}
    (hf : ∀ i, Continuous (fun t => f t i)) (hg : ∀ i, Continuous (fun t => g t i))
    {Y T : ℝ → ℝ → EuclideanSpace ℂ (Fin n)}
    (hy : ∀ t x i, Y t x i = f t i x) (ht : ∀ t x i, T t x i = g t i x) (u : ℝ) :
    Transport.Dominated Y T u := by
  have hf' := (envelope_continuous hf).continuousAt (x := u)
  have hg' := (envelope_continuous hg).continuousAt (x := u)
  refine ⟨{t | envelope (f t) < envelope (f u) + 1 ∧
    envelope (g t) < envelope (g u) + 1}, envelope (f u)+1,
    fun x => (envelope (g u)+1)*(1+x^2)⁻¹, ?_, integrable_inv_one_add_sq.const_mul _, ?_, ?_⟩
  · exact (hf'.eventually (gt_mem_nhds (lt_add_one _))).and
      (hg'.eventually (gt_mem_nhds (lt_add_one _)))
  · intro t h x
    have hk := envelope_bound (f t) x (Y t x) (hy t x)
    exact le_trans (le_mul_of_one_le_left (norm_nonneg _) (by simp [sq_nonneg]))
      (hk.trans h.1.le)
  · intro t h x
    dsimp only
    rw [← div_eq_mul_inv, le_div_iff₀ (by positivity), mul_comm]
    exact (envelope_bound (g t) x (T t x) (ht t x)).trans h.2.le

end JointEntropy.Path
