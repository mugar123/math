module

public import Rainbow.LogStar

/-! Specialization to classes of equal size in the balanced bipartite case. -/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

namespace Table
variable {X Z : Type} [Fintype X] [Fintype Z] (T : Table X Z)

/-- Number of occupied cells of a specified colour. -/
def classSize (z : Z) : ℕ :=
  ((univ.filter fun p : X × X => T.has p.1 p.2).filter fun p => T.color p.1 p.2 = z).card

lemma class_sum : ∑ z, (T.classSize z:ℝ) = (count T.has univ univ : ℝ) := by
  have h := sum_fiberwise (univ.filter fun p : X × X => T.has p.1 p.2)
    (fun p => T.color p.1 p.2) (fun _ => (1:ℝ))
  simpa only [sum_const, nsmul_eq_mul, mul_one, classSize, count, univ_product_univ] using h

/-- Uniform in c. No assumption of a proper colouring is used. -/
theorem equal_classes {c : ℝ} (hc : 0 < c) (hu : c ≤ 1) (hn : 2 ≤ Fintype.card X)
    (he : ∀ z, (T.classSize z:ℝ) = c * Fintype.card X) :
    (Fintype.card Z:ℝ) / Fintype.card X ≤
      1/(2*c) + 168/(c^2 * logStar (Fintype.card X)) := by
  let n : ℝ := Fintype.card X
  let t : ℝ := Fintype.card Z
  let L : ℝ := logStar (Fintype.card X)
  have hp : 0 < n := by unfold n; positivity
  have hl : 0 < L := by unfold L; exact_mod_cast logStar_pos hn
  have ha := T.class_sum
  simp only [he, sum_const, card_univ, nsmul_eq_mul] at ha
  have htotal : t * (c*n) ≤ n^2 := by
    apply ha.le.trans
    unfold n
    exact_mod_cast count_le T.has univ univ
  have pal : t ≤ 1/c*n := by
    apply le_of_mul_le_mul_right _ (mul_pos hc hp)
    apply htotal.trans_eq
    field_simp
  have h1 : 1 ≤ 1/c := (le_div_iff₀ hc).mpr (by linarith)
  have hr := T.log_bound univ univ h1 hn pal
  rw [← ha,card_univ] at hr
  change t / n ≤ 1/(2*c) + 168/(c^2*L)
  apply le_of_mul_le_mul_right _ (by positivity : 0 < c*n^2)
  calc
    _ = t*(c*n) := by field_simp
    _ ≤ n*n/2 + 168*(1/c)*n^2/L := hr
    _ = _ := by field_simp

end Table

/-- Difference from the coefficient obtained by taking the limit in
    Gyárfás and Sárközy, Theorem 2.2, on its range 2/3 < c ≤ 1. -/
theorem coefficient_difference {c : ℝ} (hc : 2/3 < c) :
    (1/c - 1/2) - 1/(2*c) = (1-c)/(2*c) := by
  have h : 0 < c := by linarith
  field_simp
  ring

end
end Rainbow

end
