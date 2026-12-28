module

public import Rainbow.Tower
public import Mathlib.Combinatorics.SimpleGraph.DegreeSum
public import Mathlib.Data.Set.Card

/-! Local bound on the number of ordered pairs in any rectangle. -/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

variable {X Z : Type} [Fintype X]

def count (E : X → X → Prop) (S U : Finset X) : ℕ :=
  ((S ×ˢ U).filter fun p => E p.1 p.2).card

lemma count_le (E : X → X → Prop) (S U : Finset X) :
    count E S U ≤ Fintype.card X ^ 2 := by
  apply (card_filter_le _ _).trans
  rw [card_product, pow_two]
  exact Nat.mul_le_mul (card_le_univ _) (card_le_univ _)

namespace Table
variable (T : Table X Z) (S U : Finset X)

def restrict : Table X Z where
  has x y := x ∈ S ∧ y ∈ U ∧ T.has x y
  color := T.color
  rainbow hi hj h1 h2 h3 h4 :=
    T.rainbow hi hj h1.2.2 h2.2.2 h3.2.2 h4.2.2

private def groupRows : Rows X where
  k := 2
  lab x := if x ∈ S then 0 else 1

private def halfMask : Mat X X := fun x y => if x ∈ S ∧ y ∈ U then 1/2 else 0

omit [Fintype X] in
private lemma mask_flat : (groupRows S).Flat (halfMask S U) := by
  intro x u h y
  by_cases hx : x ∈ S <;> by_cases hu : u ∈ S <;>
    simp [groupRows, halfMask, hx, hu] at h ⊢

private lemma mask_norm : sq (halfMask S U) = (S.card:ℝ) * U.card / 4 := by
  calc
    _ = ∑ x : X, ∑ y : X, if x ∈ S then (if y ∈ U then (1:ℝ)/4 else 0) else 0 := by
      refine sum_congr rfl fun x _ => sum_congr rfl fun y _ => ?_
      by_cases hx : x ∈ S <;> by_cases hy : y ∈ U <;> norm_num [halfMask,hx,hy]
    _ = _ := by
      simp only [← ite_sum_zero, ← sum_filter, filter_mem_eq_inter, univ_inter,
        sum_const, nsmul_eq_mul]
      ring

private lemma mask_dot :
    2 * dot (T.restrict S U).A (halfMask S U) = sq (T.restrict S U).A := by
  rw [(T.restrict S U).sq_A, dot, mul_sum]
  refine sum_congr rfl fun x _ => ?_
  rw [mul_sum]
  refine sum_congr rfl fun y _ => ?_
  by_cases hx : x ∈ S <;> by_cases hy : y ∈ U <;> norm_num [halfMask,A,restrict,hx,hy]

lemma restricted_count : sq (T.restrict S U).A = (count T.has S U : ℝ) := by
  rw [(T.restrict S U).sq_A, count, ← sum_boole, sum_product]
  calc
    _ = ∑ x : X, if x ∈ S then
          ∑ y : X, if y ∈ U then (if T.has x y then (1:ℝ) else 0) else 0
        else 0 := by
      refine sum_congr rfl fun x _ => ?_
      by_cases hx : x ∈ S
      · rw [ite_eq_left hx]
        refine sum_congr rfl fun y _ => ?_
        by_cases hy : y ∈ U <;> simp [A, restrict, hx, hy]
      · simp [A, restrict, hx]
    _ = _ := by simp only [← sum_filter, filter_mem_eq_inter, univ_inter]


/-- The last projection argument is independent of the bound on tower height. -/
theorem local_of_gap [Nonempty X] {K : ℕ}
    (upper : ∀ P : Rows X, P.k ≤ 2 → energyGap (T.restrict S U).A P < 1/(K:ℝ)) :
    (count T.has S U : ℝ) < S.card * (U.card : ℝ) / 2 + 2 * (Fintype.card X : ℝ)^2/K := by
  let R := T.restrict S U
  let P := groupRows S
  have h := mul_lt_mul_of_pos_right (upper P le_rfl)
    (by positivity : 0 < (Fintype.card X : ℝ)^2)
  rw [gap_mul] at h
  have hl := sq_nonneg (P.avg R.A - halfMask S U)
  rw [Rows.expand, Rows.dot_avg R.A (mask_flat S U), T.mask_dot S U, mask_norm] at hl
  rw [← T.restricted_count S U]
  unfold P R at *
  simp only [div_eq_mul_inv] at h hl ⊢
  linarith only [h,hl]
/-- Theorem 1 for an array or a balanced bipartite graph. -/
theorem local_bound [Fintype Z] {C K : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (large : threshold C K ≤ Fintype.card X) :
    (count T.has S U : ℝ) < S.card * (U.card : ℝ) / 2 + 2 * (Fintype.card X : ℝ)^2/K := by
  have hn := (threshold_pos C K hC hK).trans_le large
  let _ : Nonempty X := Fintype.card_pos_iff.mp hn
  exact T.local_of_gap S U ((T.restrict S U).gap_bound hC hK pal large)

end Table
end
end Rainbow

end
