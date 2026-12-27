module

public import Rainbow.Table
/-! Pairing retained cells of one colour within one block of rows. -/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

lemma weighted_cs {Z : Type} [Fintype Z] (w f : Z → ℝ) (hw : ∀ z, 0 ≤ w z) :
    (∑ z, w z * f z)^2 ≤ (∑ z, w z) * (∑ z, w z * (f z)^2) := by
  let a := ∑ z, w z * f z
  let b := ∑ z, w z
  have aux (i : Z) :
      0 ≤ w i * (∑ z, w z * (f z)^2) - 2 * w i * f i * a + w i * (f i)^2 * b := by
    have hh : 0 ≤ ∑ j, w i * w j * (f j - f i)^2 :=
      sum_nonneg fun j _ => mul_nonneg (mul_nonneg (hw i) (hw j)) (_root_.sq_nonneg _)
    apply le_trans hh
    unfold a b
    rw [mul_sum, mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    refine le_of_eq (sum_congr rfl fun j _ => ?_)
    ring
  have h := sum_nonneg (s := univ) (fun i _ => aux i)
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, ← sum_mul] at h
  have he : (∑ i, 2 * w i * f i) = 2 * a := by
    unfold a
    simp only [mul_assoc, mul_sum]
  rw [he] at h
  unfold a b at h
  linarith

namespace Table
variable {X Z : Type} [Fintype X] (T : Table X Z) (I : Finset X) (K : ℕ) (z : Z)

def sites : Finset X := I.filter fun x => (T.kept K x z).Nonempty

def mate (x : X) : X :=
  if h : (T.kept K x z).Nonempty then h.choose else x

@[simp] lemma mem_sites {x : X} :
    x ∈ T.sites I K z ↔ x ∈ I ∧ (T.kept K x z).Nonempty :=
  mem_filter

lemma mate_mem {x : X} (hx : x ∈ T.sites I K z) : T.mate K z x ∈ T.kept K x z := by
  have h := ((T.mem_sites I K z).mp hx).2
  rw [mate, dite_eq_left h]
  exact h.choose_spec

lemma kept_eq {x : X} (hx : x ∈ T.sites I K z) :
    T.kept K x z = {T.mate K z x} := by
  have hm := T.mate_mem I K z hx
  ext y
  rw [mem_singleton]
  exact ⟨fun h => card_le_one.mp (T.kept_one K x z) y h _ hm, fun e => e.symm ▸ hm⟩

lemma mate_row {x : X} (hx : x ∈ T.sites I K z) :
    T.has x (T.mate K z x) ∧ T.color x (T.mate K z x) = z :=
  T.mem_row.mp (T.mem_kept.mp (T.mate_mem I K z hx)).1

def fibre (y : X) : Finset X :=
  (T.sites I K z).filter (fun x => T.mate K z x = y)

def mult (y : X) : ℝ := ((T.fibre I K z y).card : ℝ)

lemma mult_nonneg (y : X) : 0 ≤ T.mult I K z y := by unfold mult; positivity

lemma fibre_sub (y : X) : T.fibre I K z y ⊆ T.col y z := by
  intro x hx
  obtain ⟨h,e⟩ := mem_filter.mp hx
  rw [← e]
  exact T.mem_col.mpr (T.mate_row I K z h)

lemma mult_le (y : X) : T.mult I K z y ≤ 4*K := by
  by_cases h : (T.fibre I K z y).Nonempty
  · obtain ⟨x,hx⟩ := h
    obtain ⟨hs,e⟩ := mem_filter.mp hx
    have hh := (T.mem_kept.mp (T.mate_mem I K z hs)).2.2
    rw [e] at hh
    unfold mult
    exact_mod_cast (card_le_card (T.fibre_sub I K z y)).trans hh
  · simp [mult, not_nonempty_iff_eq_empty.mp h]

lemma mult_dot (f : X → ℝ) :
    ∑ y, T.mult I K z y * f y = ∑ x ∈ T.sites I K z, f (T.mate K z x) := by
  have h := sum_fiberwise (T.sites I K z) (T.mate K z) (fun x => f (T.mate K z x))
  rw [← h]
  refine sum_congr rfl fun y _ => ?_
  calc
    _ = ∑ _x ∈ T.fibre I K z y, f y := by simp [mult]
    _ = _ := sum_congr rfl fun x hx => by rw [(mem_filter.mp hx).2]

lemma mult_sum : ∑ y, T.mult I K z y = (T.sites I K z).card := by
  simpa using T.mult_dot I K z (fun _ => 1)

lemma mult_palette [Fintype Z] (y : X) : ∑ z, T.mult I K z y ≤ I.card := by
  have ht (w : Z) : T.fibre I K w y ⊆ I.filter (fun x => T.color x y = w) := by
    intro x h
    obtain ⟨hs,_⟩ := mem_filter.mp h
    exact mem_filter.mpr ⟨((T.mem_sites I K w).mp hs).1,
      (T.mem_col.mp (T.fibre_sub I K w y h)).2⟩
  have hh := sum_fiberwise I (fun x => T.color x y) (fun _ => (1:ℝ))
  simp only [sum_const, nsmul_eq_mul, mul_one] at hh
  rw [← hh]
  exact sum_le_sum fun w _ => Nat.cast_le.mpr (card_le_card (ht w))

/-- Between two different columns there is at most one occupied cross. -/
lemma cross_pair {x u : X} (hx : x ∈ T.sites I K z) (hu : u ∈ T.sites I K z) :
    T.A x (T.mate K z u) + T.A u (T.mate K z x) ≤
      1 + if T.mate K z x = T.mate K z u then 1 else 0 := by
  split
  · exact add_le_add (T.A_le _ _) (T.A_le _ _)
  · rename_i hne
    have hxu : x ≠ u := fun h => hne (congrArg _ h)
    obtain ⟨hxx,ex⟩ := T.mate_row I K z hx
    obtain ⟨huu,eu⟩ := T.mate_row I K z hu
    unfold A
    split <;> split
    · rename_i h₁ h₂
      exact False.elim ((T.rainbow hxu hne hxx h₁ h₂ huu).2.2 (ex.trans eu.symm))
    all_goals norm_num

lemma cross_total :
    let R := T.sites I K z
    (∑ x ∈ R, ∑ u ∈ R, T.A x (T.mate K z u)) ≤
       ((R.card : ℝ)/2 + 2*K) * R.card := by
  intro R
  have h (u : X) (hu : u ∈ R) :
      ∑ x ∈ R, (T.A x (T.mate K z u) + T.A u (T.mate K z x)) ≤ (R.card : ℝ) + 4*K := by
    apply (sum_le_sum (s := R) (fun x hx => T.cross_pair I K z hx hu)).trans
    rw [sum_add_distrib, sum_const, nsmul_eq_mul, mul_one, ← sum_filter, sum_const,
        nsmul_eq_mul, mul_one]
    exact add_le_add le_rfl (T.mult_le I K z (T.mate K z u))
  have hs := sum_le_sum h
  simp only [sum_add_distrib, sum_const, nsmul_eq_mul] at hs
  rw [sum_comm (f := fun u x => T.A x (T.mate K z u))] at hs
  linarith

/-- The factor on a row of a single normalized block. -/
def factor (x : X) : ℝ :=
  if x ∈ T.sites I K z then 1 / ((T.sites I K z).card : ℝ) else 0

def atom : Mat X X := fun x y => T.mult I K z y * T.factor I K z x

lemma factor_sum (f : X → ℝ) :
    ∑ x ∈ I, f x * T.factor I K z x =
      (∑ x ∈ T.sites I K z, f x) / ((T.sites I K z).card : ℝ) := by
  have he : I.filter (fun x => x ∈ T.sites I K z) = T.sites I K z := by
    ext x
    simp
  simp only [factor, mul_ite, mul_zero, ← sum_filter, he, ← sum_mul]
  ring

lemma atom_eq (B : Mat X X) :
    (∑ x ∈ I, ∑ y, B x y * T.atom I K z x y) =
      (∑ x ∈ T.sites I K z, ∑ u ∈ T.sites I K z, B x (T.mate K z u)) /
      ((T.sites I K z).card : ℝ) := by
  have he (x : X) : (∑ y, B x y * T.atom I K z x y) =
      (∑ u ∈ T.sites I K z, B x (T.mate K z u)) * T.factor I K z x := by
    rw [← T.mult_dot I K z (B x), sum_mul]
    exact sum_congr rfl fun y _ => by unfold atom; ring
  simp_rw [he]
  exact T.factor_sum I K z _

lemma atom_A :
    (∑ x ∈ I, ∑ y, T.A x y * T.atom I K z x y) ≤
       ((T.sites I K z).card : ℝ)/2 + 2*K := by
  rw [atom_eq]
  by_cases hp : (T.sites I K z).Nonempty
  · have hm : (0 : ℝ) < (T.sites I K z).card := by exact_mod_cast card_pos.mpr hp
    exact (div_le_iff₀ hm).mpr (T.cross_total I K z)
  · simp [not_nonempty_iff_eq_empty.mp hp]

lemma atom_flat (B : Mat X X) (h : ∀ x ∈ I, ∀ u ∈ I, ∀ y, B x y = B u y) :
    (∑ x ∈ I, ∑ y, B x y * T.atom I K z x y) =
      ∑ u ∈ T.sites I K z, B u (T.mate K z u) := by
  rw [atom_eq]
  by_cases hp : (T.sites I K z).Nonempty
  · have hm : (0 : ℝ) < (T.sites I K z).card := by exact_mod_cast card_pos.mpr hp
    rw [div_eq_iff hm.ne', mul_comm _ ((T.sites I K z).card : ℝ)]
    have hi {x : X} (hx : x ∈ T.sites I K z) := ((T.mem_sites I K z).mp hx).1
    calc
      _ = ∑ _x ∈ T.sites I K z, ∑ u ∈ T.sites I K z, B u (T.mate K z u) :=
        sum_congr rfl fun x hx => sum_congr rfl fun u hu => h x (hi hx) u (hi hu) _
      _ = _ := by rw [sum_const, nsmul_eq_mul]
  · simp [not_nonempty_iff_eq_empty.mp hp]

lemma retained_sum (B : Mat X X) :
    (∑ x ∈ I, ∑ y ∈ T.kept K x z, B x y) =
    ∑ x ∈ T.sites I K z, B x (T.mate K z x) := by
  unfold sites
  rw [sum_filter]
  refine sum_congr rfl fun x hx => ?_
  split
  · rename_i h
    rw [T.kept_eq I K z ((T.mem_sites I K z).mpr ⟨hx,h⟩), sum_singleton]
  · rename_i h
    simp [not_nonempty_iff_eq_empty.mp h]

lemma atom_gain (B : Mat X X) (h : ∀ x ∈ I, ∀ u ∈ I, ∀ y, B x y = B u y) :
    (∑ x ∈ I, ∑ y ∈ T.kept K x z, (B x y - 1/2)) ≤
      (∑ x ∈ I, ∑ y, (B - T.A) x y * T.atom I K z x y) + 2*K := by
  rw [T.retained_sum I K z (fun x y => B x y - 1/2)]
  simp only [Pi.sub_apply, sub_mul, sum_sub_distrib, sum_const, nsmul_eq_mul]
  rw [T.atom_flat I K z B h]
  linarith [T.atom_A I K z]

lemma mass_factor :
    ∑ x ∈ I, ∑ y, T.mult I K z y * T.factor I K z x ^ 2 ≤ 1 := by
  let R := T.sites I K z
  have he (x : X) : (∑ y, T.mult I K z y * T.factor I K z x ^ 2) =
      ((T.sites I K z).card : ℝ) * T.factor I K z x * T.factor I K z x := by
    rw [← sum_mul, mult_sum, pow_two, mul_assoc]
  simp_rw [he]
  rw [T.factor_sum I K z (fun x => ((T.sites I K z).card : ℝ) * T.factor I K z x)]
  by_cases hp : R.Nonempty
  · have hm : (0 : ℝ) < (T.sites I K z).card := by exact_mod_cast card_pos.mpr hp
    rw [div_le_iff₀ hm, one_mul]
    apply le_of_eq
    calc
      _ = ∑ _x ∈ T.sites I K z, (1:ℝ) := by
        refine sum_congr rfl fun x hx => ?_
        rw [factor, ite_eq_left hx]
        field_simp
      _ = _ := by simp
  · have hm : T.sites I K z = ∅ := not_nonempty_iff_eq_empty.mp hp
    simp [hm]

lemma atom_norm :
    ∑ x ∈ I, ∑ y, (T.atom I K z x y)^2 ≤ 4*K := by
  calc
    _ ≤ ∑ x ∈ I, ∑ y, (4*(K:ℝ)) * (T.mult I K z y * T.factor I K z x ^ 2) := by
      refine sum_le_sum fun x _ => sum_le_sum fun y _ => ?_
      unfold atom
      rw [mul_pow, pow_two (T.mult _ _ _ _), mul_assoc]
      exact mul_le_mul_of_nonneg_right (T.mult_le I K z y)
        (mul_nonneg (T.mult_nonneg I K z y) (_root_.sq_nonneg _))
    _ ≤ _ := by
      simp only [← mul_sum]
      exact mul_le_of_le_one_right (by positivity) (T.mass_factor I K z)

lemma palette_norm [Fintype Z] :
    ∑ x ∈ I, ∑ y, (∑ z, T.atom I K z x y)^2 ≤ I.card * (Fintype.card Z : ℝ) := by
  calc
    _ ≤ ∑ x ∈ I, ∑ y, (I.card : ℝ) *
        (∑ z, T.mult I K z y * T.factor I K z x ^ 2) := by
      refine sum_le_sum fun x _ => sum_le_sum fun y _ => ?_
      exact (weighted_cs (fun z => T.mult I K z y) (fun z => T.factor I K z x)
         (fun z => T.mult_nonneg I K z y)).trans
        (mul_le_mul_of_nonneg_right (T.mult_palette I K y) (sum_nonneg fun z _ =>
          mul_nonneg (T.mult_nonneg I K z y) (_root_.sq_nonneg _)))
    _ ≤ _ := by
      simp only [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
      calc
        _ = ∑ z, ∑ x ∈ I, ∑ y, T.mult I K z y * T.factor I K z x ^ 2 := by
          rw [sum_comm (s := (univ : Finset Z)) (t := I)]
          exact sum_congr rfl fun _ _ => sum_comm
        _ ≤ _ := by
          simpa using sum_le_sum (s := (univ : Finset Z)) (fun z _ => T.mass_factor I K z)

end Table
end
end Rainbow

end
