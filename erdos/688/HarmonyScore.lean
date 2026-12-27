import HarmonySum

/-!
# Puntuación armónica y déficit

La puntuación solo usa posiciones con las dos familias inferiores
presentes. Su desviación se mide respecto al producto de las masas.
-/

namespace Erdos688.Harmony
open Finset Window Sync Redundancy Recover First
open Energy (degree)

noncomputable def profile (X Y : Finset ℕ) (a : ℕ → ℕ) (i : ℕ) : ℝ :=
  reward (degree X a i) (degree Y a i)

noncomputable def value (n : ℕ) (X Y T : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  pay n T (profile X Y a) a

theorem split_value (n : ℕ) (X Y T : Finset ℕ) (a : ℕ → ℕ) :
    value n X Y T a = ∑ p ∈ T, gain n (profile X Y a) p (a p) :=
  pay_split n T (profile X Y a) a

theorem value_add_defect (n : ℕ) {X Y T : Finset ℕ} (a : ℕ → ℕ)
    (h : Disjoint X Y) (ht : Disjoint (X ∪ Y) T) :
    value n X Y T a + defect n X Y T a = together n (X ∪ Y) T a := by
  unfold value defect pay together
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  have he : degree ∅ a i = 0 := by simp [Energy.degree]
  unfold profile
  rw [disjoint_iff_inter_eq_empty.mp ht, he, Nat.cast_zero, sub_zero, degree_disjoint a i h,
    ← add_mul, add_comm (reward ..), gap_eq]

theorem value_estimate (n : ℕ) {X Y T : Finset ℕ} (a : ℕ → ℕ)
    (h : Disjoint X Y) (ht : Disjoint (X ∪ Y) T)
    (ha : ∀ p ∈ X ∪ Y, p.Prime) (hb : ∀ p ∈ T, p.Prime) :
    |value n X Y T a + defect n X Y T a - (n:ℝ) * (weight (X ∪ Y) * weight T)| ≤
      ((X ∪ Y).card:ℝ)*T.card := by
  rw [value_add_defect n a h ht]
  have hr := together_round n (X ∪ Y) T a ha hb
  simpa only [disjoint_iff_inter_eq_empty.mp ht, Sync.diag, sum_empty, sub_zero] using hr

theorem value_up (n : ℕ) {X Y T : Finset ℕ} (a : ℕ → ℕ)
    (h : Disjoint X Y) (ht : Disjoint (X ∪ Y) T)
    (ha : ∀ p ∈ X ∪ Y, p.Prime) (hb : ∀ p ∈ T, p.Prime) :
    value n X Y T a + fee n (X ∪ Y) T a ≤
      (n:ℝ)*(weight (X ∪ Y)*weight T) + ((X ∪ Y).card:ℝ)*T.card := by
  linarith only [fee_le_defect n T a h,
    (abs_le.mp (value_estimate n a h ht ha hb)).2]

#print axioms split_value
#print axioms value_add_defect
#print axioms value_estimate
#print axioms value_up
end Erdos688.Harmony
