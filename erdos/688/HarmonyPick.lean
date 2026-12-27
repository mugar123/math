import HarmonyScore

/-!
# Maximización de las puntuaciones de todas las anclas

Una vez elegidas las dos familias de abajo, se maximiza la clase de
cada primo de la familia superior sin cambiar las elecciones anteriores.
-/

namespace Erdos688.Harmony
open Finset Window Sync Redundancy Recover First
open Energy (degree)

def Maximal (n : ℕ) (X Y T : Finset ℕ) (a : ℕ → ℕ) : Prop :=
  Best n T (profile X Y a) a

def Ceiling (n : ℕ) (X Y T : Finset ℕ) (d : ℝ) : Prop :=
  ∀ a : ℕ → ℕ, Maximal n X Y T a → value n X Y T a ≤ d

theorem profile_eq {X Y : Finset ℕ} {a b : ℕ → ℕ}
    (h : ∀ p ∈ X ∪ Y, b p = a p) : profile X Y b = profile X Y a := by
  funext i
  have he (P : Finset ℕ) (hp : P ⊆ X ∪ Y) : degree P b i = degree P a i := by
    unfold Energy.degree
    exact congrArg Finset.card (filter_congr fun p t => by rw [h p (hp t)])
  unfold profile
  rw [he X subset_union_left, he Y subset_union_right]

theorem extend (n : ℕ) {X Y T : Finset ℕ} (a : ℕ → ℕ)
    (ht : ∀ p ∈ T, 0 < p) (hd : Disjoint (X ∪ Y) T) :
    ∃ b : ℕ → ℕ, (∀ p ∈ X ∪ Y, b p = a p) ∧ Maximal n X Y T b ∧
        value n X Y T a ≤ value n X Y T b := by
  obtain ⟨c,hc⟩ := best_exists n (profile X Y a) ht
  let b := fun p => if p ∈ T then c p else a p
  have he : ∀ p ∈ X ∪ Y, b p = a p := fun p hp => ite_eq_right (disjoint_left.mp hd hp)
  have hm : Best n T (profile X Y a) b := by
    intro p hp
    rw [show b p = c p from ite_eq_left hp]
    exact hc p hp
  refine ⟨b,he,?_,?_⟩
  · unfold Maximal
    rw [profile_eq he]
    exact hm
  · unfold value
    rw [profile_eq he]
    have hs := best_score hm a
    unfold score at hs
    linarith only [hs]

theorem ceiling_iff {n : ℕ} {X Y T : Finset ℕ} {d : ℝ}
    (ht : ∀ p ∈ T, 0 < p) (hd : Disjoint (X ∪ Y) T) :
    Ceiling n X Y T d ↔ ∀ a : ℕ → ℕ, value n X Y T a ≤ d := by
  constructor
  · intro h a
    obtain ⟨b,_,hb,he⟩ := extend n a ht hd
    exact he.trans (h b hb)
  · exact fun h a _ => h a

#print axioms profile_eq
#print axioms extend
#print axioms ceiling_iff
end Erdos688.Harmony
