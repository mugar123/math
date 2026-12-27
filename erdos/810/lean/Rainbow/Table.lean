module

public import Rainbow.Means
/-! Partially filled square arrays. Colours may repeat in a row or column. -/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

/-- Only three colour comparisons are needed after choosing a corner.
    Reordering the rows and columns supplies all the others. -/
structure Table (X Z : Type) where
  has : X → X → Prop
  color : X → X → Z
  rainbow : ∀ {i j x y}, i ≠ j → x ≠ y →
    has i x → has i y → has j x → has j y →
      color i x ≠ color i y ∧ color i x ≠ color j x ∧ color i x ≠ color j y

lemma sum_quot {α : Type} (s : Finset α) (f : α → ℝ) (c : ℝ) :
    ∑ i ∈ s, f i / c = (∑ i ∈ s, f i) / c := by simp only [div_eq_mul_inv, sum_mul]

namespace Table
variable {X Z : Type} [Fintype X] (T : Table X Z)

def A : Mat X X := fun i y => if T.has i y then 1 else 0
def row (x : X) (z : Z) := univ.filter fun y => T.has x y ∧ T.color x y = z
def col (y : X) (z : Z) := univ.filter fun x => T.has x y ∧ T.color x y = z

@[simp] lemma mem_row {x y : X} {z : Z} :
    y ∈ T.row x z ↔ T.has x y ∧ T.color x y = z := by simp [row]

@[simp] lemma mem_col {x y : X} {z : Z} :
    x ∈ T.col y z ↔ T.has x y ∧ T.color x y = z := by simp [col]

omit [Fintype X] in
lemma A_le (x y : X) : T.A x y ≤ 1 := by unfold A; split <;> norm_num

omit [Fintype X] in
lemma A_nonneg (x y : X) : 0 ≤ T.A x y := by unfold A; split <;> norm_num

lemma avg_le (P : Rows X) (x y : X) : P.avg T.A x y ≤ 1 := by
  have hp : (0 : ℝ) < (P.part (P.lab x)).card := by
    exact_mod_cast card_pos.mpr ⟨x, P.mem_part.mpr rfl⟩
  rw [Rows.avg, Rows.mean, div_le_iff₀ hp, one_mul]
  simpa using sum_le_card_nsmul (P.part (P.lab x)) (fun u => T.A u y) 1
    (fun u _ => T.A_le u y)

lemma sq_A_le : sq T.A ≤ (Fintype.card X : ℝ)^2 := by
  have h (x y : X) : T.A x y * T.A x y ≤ 1 := by unfold A; split <;> norm_num
  calc
    _ ≤ ∑ _x : X, ∑ _y : X, (1 : ℝ) :=
      sum_le_sum fun x _ => sum_le_sum fun y _ => h x y
    _ = _ := by simp [pow_two]

lemma sq_A : sq T.A = ∑ x, ∑ y, T.A x y := by
  unfold sq dot
  exact sum_congr rfl fun x _ => sum_congr rfl fun y _ => by
    unfold A
    split <;> norm_num

variable [Fintype Z]

lemma sum_row (x : X) (f : X → ℝ) :
    ∑ z, ∑ y ∈ T.row x z, f y = ∑ y, T.A x y * f y := by
  have h := sum_fiberwise (univ.filter (T.has x)) (T.color x) f
  simp only [filter_filter] at h
  rw [show (∑ y, T.A x y * f y) = ∑ y ∈ univ.filter (T.has x), f y by
    simp [A, sum_filter, ite_mul]]
  exact h

lemma sum_col (y : X) (f : X → ℝ) :
    ∑ z, ∑ x ∈ T.col y z, f x = ∑ x, T.A x y * f x := by
  have h := sum_fiberwise (univ.filter fun x => T.has x y) (fun x => T.color x y) f
  simp only [filter_filter] at h
  rw [show (∑ x, T.A x y * f x) = ∑ x ∈ univ.filter (fun x => T.has x y), f x by
    simp [A, sum_filter, ite_mul]]
  exact h

lemma sum_row_card (x : X) : ∑ z, ((T.row x z).card : ℝ) ≤ Fintype.card X := by
  have h := T.sum_row x (fun _ => 1)
  simp at h
  rw [h]
  simpa using sum_le_sum (s := (univ : Finset X)) (fun y _ => T.A_le x y)

/-- Size of the colour class in this cell's column. -/
def load (x y : X) : ℝ := ((T.col y (T.color x y)).card : ℝ)

omit [Fintype Z] in
lemma load_nonneg (x y : X) : 0 ≤ T.load x y := by unfold load; positivity

omit [Fintype Z] in
lemma col_pair (x u : X) (hxu : x ≠ u) :
    (∑ y, if T.has x y ∧ u ∈ T.col y (T.color x y) then (1:ℝ) else 0) ≤ 1 := by
  let s := univ.filter (fun y => T.has x y ∧ u ∈ T.col y (T.color x y))
  have hs : s.card ≤ 1 := by
    refine card_le_one.mpr ?_
    intro y hy w hw
    obtain ⟨_,hxy,huy⟩ := mem_filter.mp hy
    obtain ⟨_,hxw,huw⟩ := mem_filter.mp hw
    obtain ⟨hy',e⟩ := T.mem_col.mp huy
    obtain ⟨hw',_⟩ := T.mem_col.mp huw
    by_contra h
    exact (T.rainbow hxu h hxy hxw hy' hw').2.1 e.symm
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  exact_mod_cast hs

omit [Fintype Z] in
lemma row_load (x : X) : ∑ y, T.A x y * T.load x y ≤ 2 * Fintype.card X := by
  have ht (y : X) : T.A x y * T.load x y =
      ∑ u, if T.has x y ∧ u ∈ T.col y (T.color x y) then (1 : ℝ) else 0 := by
    by_cases h : T.has x y
    · simp [A, load, col, h]
    · simp [A, h]
  simp_rw [ht]
  rw [sum_comm]
  calc
    _ ≤ ∑ u, ((if x = u then (Fintype.card X : ℝ) else 0) + 1) := by
      refine sum_le_sum fun u _ => ?_
      by_cases h : x = u
      · rw [ite_eq_left h]
        apply le_trans _ (le_add_of_nonneg_right zero_le_one)
        calc
          _ ≤ ∑ _y : X, (1 : ℝ) := sum_le_sum fun _ _ => by split <;> norm_num
          _ = _ := by simp
      · simpa only [ite_eq_right h, zero_add] using T.col_pair x u h
    _ = _ := by simp [sum_add_distrib, two_mul]

omit [Fintype Z] in
lemma other_row (x u : X) (z : Z) (h : u ≠ x) :
    ∑ y ∈ T.row x z, T.A u y ≤ 1 := by
  let s := (T.row x z).filter (T.has u)
  have hs : s.card ≤ 1 := by
    refine card_le_one.mpr ?_
    intro y hy w hw
    obtain ⟨hy',huy⟩ := mem_filter.mp hy
    obtain ⟨hw',huw⟩ := mem_filter.mp hw
    obtain ⟨hxy,ey⟩ := T.mem_row.mp hy'
    obtain ⟨hxw,ew⟩ := T.mem_row.mp hw'
    by_contra hne
    exact (T.rainbow h.symm hne hxy hxw huy huw).1 (ey.trans ew.symm)
  simp only [A, ← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  exact_mod_cast hs

omit [Fintype Z] in
lemma repeated (P : Rows X) (x : X) (z : Z) (hr : 2 ≤ (T.row x z).card) :
    ∑ y ∈ T.row x z, (P.avg T.A x y - 1/2) ≤
      ((T.row x z).card : ℝ) / (P.part (P.lab x)).card := by
  let I := P.part (P.lab x)
  let r : ℝ := (T.row x z).card
  have hx : x ∈ I := P.mem_part.mpr rfl
  have hp : (0 : ℝ) < I.card := by exact_mod_cast card_pos.mpr ⟨x,hx⟩
  have hr' : 2 ≤ r := by unfold r; exact_mod_cast hr
  have hb : ∑ u ∈ I, ∑ y ∈ T.row x z, T.A u y ≤ (I.card : ℝ) + r := by
    calc
      _ ≤ ∑ u ∈ I, ((1 : ℝ) + if u = x then r else 0) := by
        refine sum_le_sum fun u _ => ?_
        by_cases h : u = x
        · rw [ite_eq_left h]
          have hu : ∑ y ∈ T.row x z, T.A u y ≤ r := by
            simpa [r] using sum_le_sum (s := T.row x z) fun y _ => T.A_le u y
          linarith
        · simpa only [ite_eq_right h, add_zero] using T.other_row x u z h
      _ = _ := by simp [sum_add_distrib, hx]
  simp only [Rows.avg, Rows.mean, sum_sub_distrib, sum_const, nsmul_eq_mul, sum_quot]
  rw [sum_comm]
  change (∑ u ∈ I, ∑ y ∈ T.row x z, T.A u y) / (I.card : ℝ) - r * (1/2) ≤ r / I.card
  rw [sub_le_iff_le_add, div_le_iff₀ hp, add_mul, div_mul_cancel₀ _ hp.ne']
  nlinarith

/-- Retain a colour if it occurs only once in the row and at most 4K
    times in the column. -/
def kept (K : ℕ) (x : X) (z : Z) :=
  (T.row x z).filter fun y => (T.row x z).card ≤ 1 ∧ (T.col y z).card ≤ 4*K

omit [Fintype Z] in
@[simp] lemma mem_kept {K : ℕ} {x y : X} {z : Z} :
    y ∈ T.kept K x z ↔ y ∈ T.row x z ∧
      (T.row x z).card ≤ 1 ∧ (T.col y z).card ≤ 4*K :=
  mem_filter

omit [Fintype Z] in
lemma kept_one (K : ℕ) (x : X) (z : Z) : (T.kept K x z).card ≤ 1 := by
  refine card_le_one.mpr ?_
  intro y hy w hw
  obtain ⟨hy',h1,_⟩ := T.mem_kept.mp hy
  exact card_le_one.mp h1 y hy' w (T.mem_kept.mp hw).1

omit [Fintype Z] in
lemma loss_group (P : Rows X) {K : ℕ} (hK : 0 < K) (x : X) (z : Z) :
    ∑ y ∈ T.row x z, (P.avg T.A x y - 1/2) ≤
      (∑ y ∈ T.kept K x z, (P.avg T.A x y - 1/2)) +
      ((T.row x z).card : ℝ) / (P.part (P.lab x)).card +
      (∑ y ∈ T.row x z, T.load x y) / (8*K) := by
  have hn : 0 ≤ ∑ y ∈ T.row x z, T.load x y :=
    sum_nonneg fun y _ => T.load_nonneg x y
  by_cases h : 2 ≤ (T.row x z).card
  · have he : T.kept K x z = ∅ := by
      exact eq_empty_iff_forall_notMem.mpr fun y hy => by
        have := (T.mem_kept.mp hy).2.1
        omega
    rw [he, sum_empty, zero_add]
    exact (T.repeated P x z h).trans (le_add_of_nonneg_right (by positivity))
  · rw [add_right_comm, kept, sum_filter, ← sum_quot, ← sum_add_distrib]
    apply le_trans _ (le_add_of_nonneg_right (by positivity))
    refine sum_le_sum fun y hy => ?_
    have hl := T.load_nonneg x y
    split
    · exact le_add_of_nonneg_right (by positivity)
    · rename_i hnot
      have hh : 4*K < (T.col y z).card := by omega
      have hc : (4:ℝ)*K < T.load x y := by
        rw [load, (T.mem_row.mp hy).2]
        exact_mod_cast hh
      rw [zero_add, le_div_iff₀ (by positivity : (0:ℝ) < 8*K)]
      nlinarith [mul_le_mul_of_nonneg_right (T.avg_le P x y) (Nat.cast_nonneg (α := ℝ) K)]

lemma loss_row (P : Rows X) {K : ℕ} (hK : 0 < K) (x : X) :
    ∑ y, T.A x y * (P.avg T.A x y - 1/2) ≤
      (∑ z, ∑ y ∈ T.kept K x z, (P.avg T.A x y - 1/2)) +
      (Fintype.card X : ℝ) / (P.part (P.lab x)).card +
      (2 * Fintype.card X : ℝ) / (8*K) := by
  have hh := sum_le_sum (s := univ) (fun z _ => T.loss_group P hK x z)
  rw [T.sum_row, sum_add_distrib, sum_add_distrib, sum_quot, sum_quot, T.sum_row] at hh
  exact hh.trans (add_le_add
    (add_le_add le_rfl (div_le_div_of_nonneg_right (T.sum_row_card x) (by positivity)))
    (div_le_div_of_nonneg_right (T.row_load x) (by positivity)))

lemma loss (P : Rows X) {K : ℕ} (hK : 0 < K) :
    sq (P.avg T.A) - sq T.A / 2 ≤
      (∑ z, ∑ x, ∑ y ∈ T.kept K x z, (P.avg T.A x y - 1/2)) +
      P.k * (Fintype.card X : ℝ) + (Fintype.card X : ℝ)^2 / (4*K) := by
  let n : ℝ := Fintype.card X
  have hp :
      ∑ x, n / (P.part (P.lab x)).card ≤ P.k * n := by
    rw [← P.sum_parts]
    calc
      _ ≤ ∑ _i : Fin P.k, n := by
        refine sum_le_sum fun i _ => ?_
        by_cases hi : (P.part i).Nonempty
        · have hs : (0 : ℝ) < (P.part i).card := by exact_mod_cast card_pos.mpr hi
          apply le_of_eq
          calc
            _ = ∑ _x ∈ P.part i, n / (P.part i).card :=
              sum_congr rfl fun x hx => by rw [P.mem_part.mp hx]
            _ = n := by rw [sum_const, nsmul_eq_mul]; field_simp
        · simp only [not_nonempty_iff_eq_empty.mp hi, sum_empty]
          exact Nat.cast_nonneg _
      _ = _ := by simp
  have hh := sum_le_sum (s := univ) fun x _ => T.loss_row P hK x
  rw [sum_add_distrib, sum_add_distrib, sum_comm (f := fun x z =>
        ∑ y ∈ T.kept K x z, (P.avg T.A x y - 1/2))] at hh
  have eq : ∑ _x : X, (2*n) / (8*K) = n^2 / (4*K) := by
    rw [sum_const, card_univ, nsmul_eq_mul]
    change n * (2*n / (8*K)) = n^2 / (4*K)
    have h : (0 : ℝ) < K := by positivity
    field_simp
    ring
  have he : sq (P.avg T.A) - sq T.A / 2 =
      ∑ x, ∑ y, T.A x y * (P.avg T.A x y - 1/2) := by
    rw [P.sq_avg, T.sq_A]
    simp only [dot, mul_sub, sum_sub_distrib, ← sum_mul]
    ring
  rw [he]
  exact hh.trans (add_le_add (add_le_add le_rfl hp) eq.le)

end Table
end
end Rainbow

end
