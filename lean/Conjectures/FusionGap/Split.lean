import Conjectures.FusionGap.Caps

/-! Splitting the squared amplitudes into low, high and geometric bands. -/

noncomputable section
open Finset
open scoped Classical
namespace FusionGap.Slice
variable {ι : Type*} [Fintype ι] (s : Slice ι)

private theorem band_term_nonneg (i : ι) (t : ℝ) :
    0 ≤ if i ∈ s.band t then s.m i else 0 := by
  split
  · exact s.hm i
  · exact le_rfl

/-- A mode below the last cutoff is either low or in a half-open band. -/
private theorem below_cutoff (i : ι) {D : ℝ} (hD : 1 ≤ D) (n : ℕ)
    (hi : s.m i < (4 : ℝ)^n / (12 * D) * s.p i * s.H) :
    s.m i ≤ 1 / (12 * D) * s.p i * s.H +
      ∑ k ∈ range n, if i ∈ s.band ((4 : ℝ)^k / (12 * D)) then s.m i else 0 := by
  have hlow : 0 ≤ 1 / (12 * D) * s.p i * s.H :=
    mul_nonneg (mul_nonneg (by positivity) (s.hp i)) s.H_nonneg
  induction n with
  | zero => simpa using hi.le
  | succ n ih =>
    rw [sum_range_succ, ← add_assoc]
    by_cases h : s.m i < (4 : ℝ)^n / (12 * D) * s.p i * s.H
    · exact (ih h).trans (le_add_of_nonneg_right (s.band_term_nonneg i _))
    · have hmem : i ∈ s.band ((4 : ℝ)^n / (12 * D)) := by
        refine s.mem_band.mpr ⟨le_of_not_gt h, ?_⟩
        rwa [pow_succ', mul_div_assoc] at hi
      rw [ite_eq_left hmem]
      apply le_add_of_nonneg_left
      exact add_nonneg hlow (sum_nonneg fun k _ => s.band_term_nonneg i _)

/-- The high modes cost at most half the B error. The other modes cost
at most the low cutoff times the trace plus the sum over the bands. -/
theorem split_mass {D : ℝ} (hD : 1 ≤ D) {n : ℕ} (hn : 12 * D ≤ (4 : ℝ)^n) :
    s.M ≤ 3 * (1 / (12 * D)) * s.H + s.EB / 2 +
      ∑ k ∈ range n, s.mass ((4 : ℝ)^k / (12 * D)) := by
  have hcut : 1 ≤ (4 : ℝ)^n / (12 * D) := (one_le_div (by positivity)).mpr hn
  have hpoint (i : ι) :
      s.m i ≤ 1 / (12 * D) * s.p i * s.H + s.b i / 2 +
        ∑ k ∈ range n, if i ∈ s.band ((4 : ℝ)^k / (12 * D)) then s.m i else 0 := by
    by_cases h : s.m i < s.p i * s.H
    · have hi := h.trans_le (mul_le_mul_of_nonneg_right
        (le_mul_of_one_le_left (s.hp i) hcut) s.H_nonneg)
      exact (s.below_cutoff i hD n hi).trans (add_le_add_left
        (le_add_of_nonneg_right (div_nonneg (s.hb i) (by norm_num))) _)
    · have hhigh : s.m i ≤ s.b i / 2 := by linarith [s.single_le i]
      have hlow : 0 ≤ 1 / (12 * D) * s.p i * s.H :=
        mul_nonneg (mul_nonneg (by positivity) (s.hp i)) s.H_nonneg
      exact hhigh.trans ((le_add_of_nonneg_left hlow).trans
        (le_add_of_nonneg_right (sum_nonneg fun k _ => s.band_term_nonneg i _)))
  refine (sum_le_sum (s := univ) fun i _ => hpoint i).trans ?_
  rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← mul_sum, s.trace,
    sum_comm]
  unfold mass band EB
  simp only [sum_filter, mem_filter, mem_univ, true_and, div_eq_mul_inv, ← sum_mul]
  exact le_of_eq (by ring)

end FusionGap.Slice
