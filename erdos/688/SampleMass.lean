import BandLimit

/-!
# Muestreo de segmentos con solapamientos

Cada segmento tiene un índice en J. Para cada posición x, la colección
incidente A x se restringe a J. La distribución sobre los subconjuntos
de J toma cada segmento con la misma probabilidad, con independencia.
-/
namespace Erdos688.Sample
open Finset

abbrev Pool := Finset ℕ
abbrev Profile := ℕ → Pool

noncomputable def prob (b : ℝ) (J Z : Pool) := b^Z.card * (1-b)^(J \ Z).card
noncomputable def val (b : ℝ) (d : ℕ) := ∑ j ∈ range d, (1-b)^j

theorem prob_nonneg {b : ℝ} (hb : 0 ≤ b) (hu : b ≤ 1) (J Z : Pool) :
    0 ≤ prob b J Z :=
  mul_nonneg (pow_nonneg hb _) (pow_nonneg (sub_nonneg.mpr hu) _)

theorem norm (b : ℝ) (J : Pool) :
    ∑ Z ∈ J.powerset, prob b J Z = 1 := by
  simpa [prob] using (prod_add (fun _ : ℕ => b) (fun _ : ℕ => 1-b) J).symm

theorem no_hit (b : ℝ) (J U : Pool) :
    ∑ Z ∈ J.powerset, (if Disjoint Z U then prob b J Z else 0) =
    (1-b)^(J ∩ U).card := by
  let f (i : ℕ) : ℝ := if i ∈ U then 0 else b
  have he (Z : Pool) : (∏ i ∈ Z, f i) = if Disjoint Z U then b^Z.card else 0 := by
    split_ifs with h
    · have h' (i : ℕ) (hi : i ∈ Z) : f i = b := ite_eq_right (disjoint_left.mp h hi)
      rw [prod_congr rfl h', prod_const]
    · rw [disjoint_left] at h
      push Not at h
      obtain ⟨i,hi,hu⟩ := h
      exact prod_eq_zero hi (ite_eq_left hu)
  have he' (i : ℕ) : f i + (1-b) = if i ∈ U then 1-b else 1 := by
    by_cases h : i ∈ U <;> simp [f,h]
  calc
    _ = ∑ Z ∈ J.powerset, (∏ i ∈ Z, f i) * ∏ _i ∈ J \ Z, (1-b) := by
      refine sum_congr rfl fun Z _ => ?_
      rw [he, prod_const]
      split_ifs <;> simp [prob]
    _ = ∏ i ∈ J, (f i + (1-b)) := (prod_add f (fun _ => 1-b) J).symm
    _ = ∏ i ∈ J, (if i ∈ U then 1-b else 1) := prod_congr rfl fun i _ => he' i
    _ = (1-b)^(J ∩ U).card := by
      rw [← prod_filter,filter_mem_eq_inter,prod_const]

theorem val_mul (b : ℝ) (d : ℕ) : b * val b d = 1-(1-b)^d := by
  induction d with
  | zero => simp [val]
  | succ d ih =>
    rw [show val b (d+1) = val b d + (1-b)^d from sum_range_succ _ _,mul_add,ih,pow_succ]
    ring

theorem hit (b : ℝ) (J U : Pool) :
    ∑ Z ∈ J.powerset, prob b J Z * (if Disjoint Z U then 0 else 1) =
    b * val b (J ∩ U).card := by
  rw [val_mul,← no_hit b J U]
  conv_rhs => lhs; rw [← norm b J]
  rw [← sum_sub_distrib]
  exact sum_congr rfl fun Z _ => by split_ifs <;> ring

theorem val_nonneg {b : ℝ} (hu : b ≤ 1) (d : ℕ) : 0 ≤ val b d :=
  sum_nonneg fun _ _ => pow_nonneg (sub_nonneg.mpr hu) _

theorem val_ge {b : ℝ} (hu : b ≤ 1) {d : ℕ} (h : 0 < d) : 1 ≤ val b d := by
  simpa [val] using (single_le_sum (f:=fun i => (1-b)^i)
    (fun _ _ => pow_nonneg (sub_nonneg.mpr hu) _) (mem_range.mpr h))

theorem val_anti {b c : ℝ} (h : b ≤ c) (hu : c ≤ 1) (d : ℕ) : val c d ≤ val b d :=
  sum_le_sum fun _ _ => pow_le_pow_left₀ (sub_nonneg.mpr hu) (by linarith) _

theorem val_le {b : ℝ} (hb : 0 ≤ b) (hu : b ≤ 1) (d : ℕ) :
    val b d ≤ d := by
  simpa [val] using val_anti hb hu d

#print axioms norm
#print axioms no_hit
#print axioms hit
#print axioms val_anti
end Erdos688.Sample
