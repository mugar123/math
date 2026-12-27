module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.GCongr
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.NormNum
public import Mathlib.Data.Fintype.BigOperators

/-! Row partitions and orthogonal projection with the counting inner product. -/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

abbrev Mat (X Y : Type) := X → Y → ℝ

variable {X Y : Type} [Fintype X] [Fintype Y]

def dot (A B : Mat X Y) : ℝ := ∑ x, ∑ y, A x y * B x y
def sq (A : Mat X Y) : ℝ := dot A A

lemma dot_comm (A B : Mat X Y) : dot A B = dot B A := by
  simp [dot, mul_comm]

lemma dot_sub (A B D : Mat X Y) : dot (A - B) D = dot A D - dot B D := by
  simp [dot, sub_mul, sum_sub_distrib]

lemma sq_nonneg (A : Mat X Y) : 0 ≤ sq A := by
  unfold sq dot
  exact sum_nonneg fun _ _ => sum_nonneg fun _ _ => mul_self_nonneg _

lemma dot_sq_le (A B : Mat X Y) : dot A B ^ 2 ≤ sq A * sq B := by
  have t := sum_mul_sq_le_sq_mul_sq (univ : Finset (X × Y))
    (fun p => A p.1 p.2) (fun p => B p.1 p.2)
  simpa only [Fintype.sum_prod_type, sq, dot, pow_two] using t

lemma sum_sq_bound {α : Type} (s : Finset α) (f : α → ℝ) :
    (∑ i ∈ s, f i) ^ 2 ≤ (s.card : ℝ) * ∑ i ∈ s, (f i) ^ 2 := by
  simpa using sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) f

/-- Labels may be unused. This avoids side conditions on binary refinements. -/
structure Rows (X : Type) where
  k : ℕ
  lab : X → Fin k

namespace Rows

variable (P Q : Rows X)

def part (i : Fin P.k) : Finset X := univ.filter fun x => P.lab x = i

@[simp] lemma mem_part {i : Fin P.k} {x : X} : x ∈ P.part i ↔ P.lab x = i := by
  simp [part]

theorem sum_parts (f : X → ℝ) :
    ∑ i, ∑ x ∈ P.part i, f x = ∑ x, f x :=
  sum_fiberwise univ P.lab f

theorem sum_cards : ∑ i, ((P.part i).card : ℝ) = Fintype.card X := by
  simpa using P.sum_parts (fun _ => 1)

def Finer : Prop := ∀ ⦃x x'⦄, Q.lab x = Q.lab x' → P.lab x = P.lab x'

omit [Fintype X] in
lemma finer_refl : P.Finer P := fun _ _ h => h

omit [Fintype X] in
lemma finer_trans {P Q R : Rows X} (h : P.Finer Q) (g : Q.Finer R) : P.Finer R :=
  fun _ _ a => h (g a)

def split (f : X → Bool) : Rows X where
  k := P.k * 2
  lab x := ⟨(P.lab x).val * 2 + (f x).toNat, by
    have := (P.lab x).isLt
    cases f x <;> simp only [Bool.toNat_true, Bool.toNat_false] <;> omega⟩

omit [Fintype X] in
lemma split_eq (f : X → Bool) {x x' : X} (e : (P.split f).lab x = (P.split f).lab x') :
    P.lab x = P.lab x' ∧ f x = f x' := by
  have ev := congrArg Fin.val e
  change (P.lab x).val * 2 + (f x).toNat = (P.lab x').val * 2 + (f x').toNat at ev
  cases hx : f x <;> cases hx' : f x' <;>
    simp only [hx, hx', Bool.toNat_true, Bool.toNat_false] at ev <;>
    simp <;> omega

omit [Fintype X] in
lemma finer_split (f : X → Bool) : P.Finer (P.split f) :=
  fun _ _ e => (P.split_eq f e).1

def Flat (A : Mat X Y) : Prop :=
  ∀ ⦃x x'⦄, P.lab x = P.lab x' → ∀ y, A x y = A x' y

omit [Fintype X] [Fintype Y] in
lemma flat_finer {P Q : Rows X} {A : Mat X Y} (h : P.Flat A) (g : P.Finer Q) :
    Q.Flat A := fun _ _ e => h (g e)

def mean (A : Mat X Y) (i : Fin P.k) (y : Y) : ℝ :=
  (∑ x ∈ P.part i, A x y) / (P.part i).card

def avg (A : Mat X Y) : Mat X Y := fun x y => P.mean A (P.lab x) y

omit [Fintype Y] in
lemma flat_avg (A : Mat X Y) : P.Flat (P.avg A) := by
  intro x x' h y
  simp only [avg, h]

omit [Fintype Y] in
lemma avg_sum (A : Mat X Y) (i : Fin P.k) (y : Y) :
    ∑ x ∈ P.part i, P.avg A x y = ∑ x ∈ P.part i, A x y := by
  by_cases h : (P.part i).Nonempty
  · have hp : (0 : ℝ) < (P.part i).card := by exact_mod_cast card_pos.mpr h
    calc
      _ = ∑ _x ∈ P.part i, P.mean A i y :=
        sum_congr rfl fun x hx => by simp only [avg, (P.mem_part.mp hx)]
      _ = _ := by
        rw [sum_const, nsmul_eq_mul, mean]
        field_simp
  · simp [not_nonempty_iff_eq_empty.mp h]

lemma dot_avg {P : Rows X} {B : Mat X Y} (A : Mat X Y) (h : P.Flat B) :
    dot (P.avg A) B = dot A B := by
  unfold dot
  rw [← P.sum_parts, ← P.sum_parts (fun x => ∑ y, A x y * B x y)]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm, sum_comm (s := P.part i) (t := univ)]
  refine sum_congr rfl fun y _ => ?_
  by_cases he : (P.part i).Nonempty
  · obtain ⟨u,hu⟩ := he
    have eq (x) (hx : x ∈ P.part i) : B x y = B u y :=
      h ((P.mem_part.mp hx).trans (P.mem_part.mp hu).symm) y
    calc
      _ = ∑ x ∈ P.part i, P.avg A x y * B u y :=
        sum_congr rfl fun x hx => by rw [eq x hx]
      _ = ∑ x ∈ P.part i, A x y * B u y := by
        rw [← sum_mul, ← sum_mul, avg_sum]
      _ = _ := sum_congr rfl fun x hx => by rw [eq x hx]
  · simp [not_nonempty_iff_eq_empty.mp he]

lemma sq_avg (A : Mat X Y) : sq (P.avg A) = dot A (P.avg A) :=
  dot_avg A (P.flat_avg A)

lemma expand (A B : Mat X Y) :
    sq (A - B) = sq A - 2 * dot A B + sq B := by
  unfold sq
  rw [dot_sub, dot_comm A (_ - _), dot_comm B (_ - _), dot_sub, dot_sub, dot_comm B A]
  ring

lemma increment {P Q : Rows X} (A : Mat X Y) (g : P.Finer Q) :
    sq (Q.avg A - P.avg A) = sq (Q.avg A) - sq (P.avg A) := by
  rw [expand, dot_avg A (flat_finer (P.flat_avg A) g), ← P.sq_avg]
  ring

lemma sq_avg_le (A : Mat X Y) : sq (P.avg A) ≤ sq A := by
  have h := sq_nonneg (A - P.avg A)
  rw [expand, ← P.sq_avg] at h
  linarith

end Rows
end
end Rainbow

end
