import OverlapKernel

/-!
# Producto de las redundancias de dos grupos, incluso si se solapan

La diferencia entre los pares de primos distintos y el producto de las
redundancias es exactamente la redundancia de la unión en los puntos
donde ambos grupos aciertan. En los demás puntos es cero.
-/
namespace Erdos688.Sync
open Finset Window Energy Redundancy

noncomputable def cross (n : ℕ) (S T : Finset ℕ) (a : ℕ → ℕ) :=
  ∑ m ∈ interval n, charge S a m * charge T a m

theorem degree_mono {S T : Finset ℕ} (h : S ⊆ T) (a : ℕ → ℕ) (m : ℕ) :
    degree S a m ≤ degree T a m := card_le_card (filter_subset_filter _ h)

theorem charge_mono {S T : Finset ℕ} (h : S ⊆ T) (a : ℕ → ℕ) (m : ℕ) :
    charge S a m ≤ charge T a m := by
  unfold charge
  exact_mod_cast Nat.sub_le_sub_right (degree_mono h a m) 1

theorem degree_add (S T : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :
    degree (S ∪ T) a m + degree (S ∩ T) a m = degree S a m + degree T a m := by
  let f := fun p => a p % p = m % p
  have he : (S ∩ T).filter f = S.filter f ∩ T.filter f := by
    ext p
    simp [and_assoc,and_left_comm,and_comm]
  unfold degree
  rw [filter_union,he]
  exact card_union_add_card_inter _ _

theorem point_cross (S T : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :
    (degree S a m:ℝ)*(degree T a m:ℝ) - degree (S ∩ T) a m -
      charge S a m * charge T a m =
      if 0 < degree S a m ∧ 0 < degree T a m then charge (S ∪ T) a m else 0 := by
  have hu := degree_add S T a m
  have h₁ := degree_mono (inter_subset_left (s₁:=S) (s₂:=T)) a m
  have h₂ := degree_mono (inter_subset_right (s₁:=S) (s₂:=T)) a m
  by_cases hs : 0 < degree S a m
  · by_cases ht : 0 < degree T a m
    · have hp : 1 ≤ degree (S ∪ T) a m := by omega
      have hh : (degree (S ∪ T) a m:ℝ) + degree (S ∩ T) a m =
          (degree S a m:ℝ) + degree T a m := by exact_mod_cast hu
      simp only [hs,ht,and_self,ite_true,charge,Nat.cast_sub (show 1 ≤ degree S a m from hs),
        Nat.cast_sub (show 1 ≤ degree T a m from ht),Nat.cast_sub hp,Nat.cast_one]
      linarith
    have hz : degree T a m = 0 := by omega
    have hi : degree (S ∩ T) a m = 0 := by omega
    simp [hz,hi,charge]
  have hz : degree S a m = 0 := by omega
  have hi : degree (S ∩ T) a m = 0 := by omega
  simp [hz,hi,charge]

theorem together_cross {P S T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) (hs : S ⊆ P) (ht : T ⊆ P) :
    0 ≤ together n S T a - cross n S T a ∧
    together n S T a - cross n S T a ≤ (lost n P a:ℝ) := by
  have he : (lost n P a:ℝ) = ∑ m ∈ interval n, charge P a m := by
    simp only [lost,Nat.cast_sum,interval,charge]
  rw [he,together,cross,← sum_sub_distrib]
  simp only [point_cross]
  constructor
  · exact sum_nonneg fun m _ => by
      split
      · unfold charge; positivity
      · exact le_rfl
  apply sum_le_sum
  intro m _
  split
  · exact charge_mono (union_subset hs ht) a m
  · unfold charge; positivity

theorem cross_upper {S T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, p.Prime) (ht : ∀ q ∈ T, q.Prime) :
    cross n S T a ≤ (n:ℝ)*(weight S*weight T-diag (S ∩ T))+S.card*(T.card:ℝ) := by
  have h := (together_cross n a (subset_union_left (s₁:=S) (s₂:=T)) subset_union_right).1
  have hu := (abs_le.mp (together_round n S T a hs ht)).2
  linarith

theorem cross_lower {P S T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ)
    (hP : ∀ p ∈ P, p.Prime) (hs : S ⊆ P) (ht : T ⊆ P) :
    (n:ℝ)*(weight S*weight T-diag (S ∩ T))-S.card*(T.card:ℝ)-lost n P a ≤
      cross n S T a := by
  have h := (together_cross n a hs ht).2
  have hl := (abs_le.mp (together_round n S T a (fun p hp => hP p (hs hp))
    (fun p hp => hP p (ht hp)))).1
  linarith

#print axioms degree_add
#print axioms point_cross
#print axioms together_cross
#print axioms cross_upper
#print axioms cross_lower
end Erdos688.Sync
