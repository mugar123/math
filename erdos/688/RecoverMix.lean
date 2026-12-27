import RecoverChoice

/-!
# Mezclas de perfiles y parejas de anclas

Se permiten repeticiones de perfiles y de parejas. Cada ocurrencia
tiene un índice natural propio. Todos los sumatorios son finitos.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

structure Blend where
  ids : Finset ℕ
  mass : ℕ → ℝ
  pick : ℕ → ℕ → ℕ
  positive : ∀ i ∈ ids, 0 ≤ mass i
  total : ∑ i ∈ ids, mass i = 1

structure Batch where
  ids : Finset ℕ
  left : ℕ → ℕ
  right : ℕ → ℕ
  mass : ℕ → ℕ → ℝ

noncomputable def mean (B : Blend) (f : ℕ → ℝ) : ℝ :=
  ∑ i ∈ B.ids, B.mass i * f i

theorem mean_const (B : Blend) (c : ℝ) : mean B (fun _ => c) = c := by
  rw [mean, ← sum_mul, B.total, one_mul]

theorem mean_add (B : Blend) (f g : ℕ → ℝ) :
    mean B (fun i => f i + g i) = mean B f + mean B g := by
  simp only [mean, mul_add, sum_add_distrib]

theorem mean_sub (B : Blend) (f g : ℕ → ℝ) :
    mean B (fun i => f i - g i) = mean B f - mean B g := by
  simp only [mean, mul_sub, sum_sub_distrib]

theorem mean_mul (B : Blend) (t : ℝ) (f : ℕ → ℝ) :
    mean B (fun i => t * f i) = t * mean B f := by
  rw [mean, mean, mul_sum]
  exact sum_congr rfl fun _ _ => mul_left_comm _ _ _

theorem mean_sum (B : Blend) (S : Finset ℕ) (f : ℕ → ℕ → ℝ) :
    mean B (fun i => ∑ j ∈ S, f i j) = ∑ j ∈ S, mean B (fun i => f i j) := by
  simp only [mean, mul_sum]
  rw [sum_comm]

theorem mean_mono (B : Blend) {f g : ℕ → ℝ} (h : ∀ i ∈ B.ids, f i ≤ g i) :
    mean B f ≤ mean B g :=
  sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (h i hi) (B.positive i hi)

theorem mean_nonneg (B : Blend) {f : ℕ → ℝ} (h : ∀ i ∈ B.ids, 0 ≤ f i) :
    0 ≤ mean B f :=
  sum_nonneg fun i hi => mul_nonneg (B.positive i hi) (h i hi)

theorem member_le_mean (B : Blend) (f : ℕ → ℝ) : ∃ i ∈ B.ids, f i ≤ mean B f := by
  have hn : B.ids.Nonempty := by
    by_contra he
    have := B.total
    simp [not_nonempty_iff_eq_empty.mp he] at this
  obtain ⟨i,hi,hu⟩ := exists_min_image B.ids f hn
  refine ⟨i,hi,?_⟩
  have hc : mean B (fun _ => f i) ≤ mean B f := mean_mono B hu
  rwa [mean_const] at hc

/-- Primos que pueden contribuir al gradiente en una pareja de anclas. -/
def unmarked (P : Finset ℕ) (T : Batch) (j : ℕ) : Finset ℕ :=
  (P.erase (T.left j)).erase (T.right j)

/-- Número de aciertos de una elección tras exceptuar las dos anclas. -/
noncomputable def rest (P : Finset ℕ) (T : Batch) (j : ℕ) (a : ℕ → ℕ) (x : ℕ) : ℝ :=
  degree (unmarked P T j) a x

noncomputable def mixed (P : Finset ℕ) (T : Batch) (B : Blend) (j x : ℕ) : ℝ :=
  mean B (fun i => rest P T j (B.pick i) x)

theorem erase_one (P : Finset ℕ) (p : ℕ) (a : ℕ → ℕ) (x : ℕ) :
    degree P a x ≤ degree (P.erase p) a x + 1 := by
  let S := P.filter fun q => a q % q = x % q
  have he : degree (P.erase p) a x = (S.erase p).card := by
    unfold degree
    rw [filter_erase]
  rw [he]
  change S.card ≤ _
  by_cases h : p ∈ S
  · rw [card_erase_add_one h]
  · rw [erase_eq_of_notMem h]
    omega

theorem omit_two (P : Finset ℕ) (T : Batch) (j : ℕ) (a : ℕ → ℕ) (x : ℕ) :
    (degree P a x : ℝ) ≤ 2 + rest P T j a x := by
  have h₁ := erase_one P (T.left j) a x
  have h₂ := erase_one (P.erase (T.left j)) (T.right j) a x
  unfold rest unmarked
  exact_mod_cast (show degree P a x ≤ 2 +
    degree ((P.erase (T.left j)).erase (T.right j)) a x by omega)

theorem mixed_nonneg (P : Finset ℕ) (T : Batch) (B : Blend) (j x : ℕ) :
    0 ≤ mixed P T B j x :=
  mean_nonneg B fun _ _ => Nat.cast_nonneg _

#print axioms member_le_mean
#print axioms omit_two
#print axioms mixed_nonneg
end Erdos688.Recover
