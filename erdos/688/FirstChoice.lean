import FirstBound
import RecoverChoice

/-!
# Elegir las clases superiores una a una

Se mira solo la unión de las filas inferiores. Los mínimos de todas las
clases superiores se pueden conseguir a la vez sin tocar las inferiores.
-/
namespace Erdos688.First
open Finset Window Sync Redundancy Recover
open Energy (degree)

/-- La clase de cada primo superior minimiza sus incidencias en la unión inferior. -/
def Cheapest (n : ℕ) (A T : Finset ℕ) (a : ℕ → ℕ) : Prop :=
  ∀ p ∈ T, a p < p ∧ ∀ z < p,
    gain n (occupied A a) p (a p) ≤ gain n (occupied A a) p z

theorem fee_split (n : ℕ) (A T : Finset ℕ) (a : ℕ → ℕ) :
    fee n A T a = ∑ p ∈ T, gain n (occupied A a) p (a p) :=
  pay_split n T (occupied A a) a

theorem occupied_congr {A : Finset ℕ} {a b : ℕ → ℕ}
    (h : ∀ p ∈ A, b p = a p) : occupied A b = occupied A a := by
  funext x
  have he : degree A b x = degree A a x := by
    unfold Energy.degree
    exact congrArg Finset.card (filter_congr fun p hp => by rw [h p hp])
  simp only [occupied, he]

theorem cheaper {n : ℕ} {A T : Finset ℕ} {a b : ℕ → ℕ}
    (h : ∀ p ∈ A, b p = a p) (hb : Cheapest n A T b) :
    fee n A T b ≤ fee n A T a := by
  rw [fee_split, fee_split, ← occupied_congr h]
  apply sum_le_sum
  intro p hp
  obtain ⟨hl, hm⟩ := hb p hp
  have he := hm (a p % p) (Nat.mod_lt _ (Nat.zero_le _ |>.trans_lt hl))
  rwa [gain_reduce] at he

theorem choose_min (n : ℕ) {A T : Finset ℕ} (a : ℕ → ℕ)
    (ht : ∀ p ∈ T, 0 < p) (hd : Disjoint A T) :
    ∃ b : ℕ → ℕ, (∀ p ∈ A, b p = a p) ∧ Cheapest n A T b ∧
        fee n A T b ≤ fee n A T a := by
  have one (p : ℕ) : ∃ z, p ∈ T → z < p ∧
      ∀ y < p, gain n (occupied A a) p z ≤ gain n (occupied A a) p y := by
    by_cases h : p ∈ T
    · obtain ⟨z,hz,hz'⟩ := exists_min_image (range p) (gain n (occupied A a) p)
        (nonempty_range_iff.mpr (ht p h).ne')
      exact ⟨z,fun _ => ⟨mem_range.mp hz,fun y hy => hz' y (mem_range.mpr hy)⟩⟩
    exact ⟨0,fun h' => (h h').elim⟩
  choose c hc using one
  let b := fun p => if p ∈ T then c p else a p
  have h : ∀ p ∈ A, b p = a p := fun p hp =>
    ite_eq_right (disjoint_left.mp hd hp)
  have he : Cheapest n A T b := by
    intro p hp
    rw [occupied_congr h, show b p = c p from ite_eq_left hp]
    exact hc p hp
  exact ⟨b,h,he,cheaper h he⟩

theorem all_iff_cheapest {n : ℕ} {A T : Finset ℕ} {d : ℝ}
    (ht : ∀ p ∈ T, 0 < p) (hd : Disjoint A T) :
    (∀ a : ℕ → ℕ, d ≤ fee n A T a) ↔
      (∀ a : ℕ → ℕ, Cheapest n A T a → d ≤ fee n A T a) := by
  constructor
  · exact fun h a _ => h a
  intro h a
  obtain ⟨b,_,h₁,h₂⟩ := choose_min n a ht hd
  exact (h b h₁).trans h₂

#print axioms fee_split
#print axioms occupied_congr
#print axioms cheaper
#print axioms choose_min
#print axioms all_iff_cheapest
end Erdos688.First
