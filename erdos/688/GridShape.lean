import GridCore

/-!
# Nueve posiciones distintas, dos distancias y una pareja común
-/
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

theorem line_card {x d : ℕ} (hd : 0 < d) : (line x d).card = 3 := by
  have he : x ∉ ({x+d,x+d+d} : Finset ℕ) := by simp; omega
  rw [line,card_insert_of_notMem he,card_pair (by omega)]

theorem tile_card {x d g : ℕ} (hd : 0 < d) (hg : 2*d < g) :
    (tile x d g).card = 9 := by
  have hs {i j : ℕ} (h : i+2*d < j) : Disjoint (line i d) (line j d) := by
    simp only [disjoint_left,line,mem_insert,mem_singleton]
    omega
  have ht : Disjoint (line x d ∪ line (x+g) d) (line (x+g+g) d) :=
    disjoint_union_left.mpr ⟨hs (by omega),hs (by omega)⟩
  rw [tile,card_union_of_disjoint ht,card_union_of_disjoint (hs (by omega)),
    line_card hd,line_card hd,line_card hd]

theorem long_gap {n A B T k l : ℕ} {e : Pair} (hp : 0 < period e)
    (hb : 0 < B) (ha : k ≤ A) (hl : 0 < l) :
    (T+3)*(k*period e) < l*(period e*long n A B T e) ∧
    n < B*(l*(period e*long n A B T e)) := by
  have he : spread n B e ≤ long n A B T e := Nat.le_add_right _ _
  have hx : (T+3)*k < long n A B T e := by
    have hz : (T+3)*k ≤ (T+3)*A := Nat.mul_le_mul_left _ ha
    have hh := Nat.le_mul_of_pos_right ((T+3)*A+2) hb
    unfold long distant
    omega
  have ht := Nat.le_mul_of_pos_left (period e*long n A B T e) hl
  constructor
  · rw [← mul_assoc]
    exact (Nat.mul_lt_mul_of_pos_right hx hp).trans_le ((mul_comm _ _).le.trans ht)
  · exact (spread_length n B hp hb).trans_le (Nat.mul_le_mul_left _
      ((Nat.mul_le_mul_left (period e) he).trans ht))

def Shape (n A B T : ℕ) (e : Pair) (S : Finset ℕ) (z : ℕ) : Prop :=
  ∃ x d g : ℕ, 0 < d ∧ period e ∣ d ∧ d ≤ A*period e ∧
    period e ∣ g ∧ (T+3)*d < g ∧ n < B*g ∧ (tile x d g).card = 9 ∧
    z ∈ tile x d g ∧ tile x d g ⊆ S

theorem shape {n A B T z : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} {I : Family} {e : Pair}
    (hn : 1 < n) (hb : 0 < B) (h : Network n a E Z A B (long n A B T) I)
    (he : e ∈ pool n a) (hz : z ∈ I e) : Shape n A B T e (I e) z := by
  rw [h.2.1 e] at hz
  obtain ⟨x,k,l,hk,ha,hl,_,ht,hu⟩ := mem_kept.mp hz
  have hp := (period_info hn he).1
  obtain ⟨hg,hs⟩ := long_gap (n:=n) (T:=T) hp hb ha hl
  have hd := Nat.mul_pos hk hp
  refine ⟨x,_,_,hd,dvd_mul_left _ k,Nat.mul_le_mul_right _ ha,
    dvd_mul_of_dvd_right (dvd_mul_right _ _) _,hg,hs,tile_card hd ?_,hu,ht⟩
  exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (by omega : 2 ≤ T+3)) hg

theorem common {n A B z w : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} {I : Family} {e : Pair}
    {R : Pair → ℕ} (hn : 1 < n) (h : Network n a E Z A B R I)
    (hz : z ∈ I e) (hw : w ∈ I e) (hne : z ≠ w) :
    (hits (primes n) a z).toFinset ∩ (hits (primes n) a w).toFinset = {e.1,e.2} :=
  only_pair hn (h.1 e hz) (h.1 e hw) hne

#print axioms line_card
#print axioms tile_card
#print axioms long_gap
#print axioms shape
#print axioms common
end Erdos688.Grid
