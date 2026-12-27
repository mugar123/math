import ForecastTest

/-!
# Familias de celdas que se ofrecen en cada turno

Se imponen solo las condiciones geométricas usadas en la demostración.
En particular, no se exige que todas las opciones sumen la población.
-/
namespace Erdos688.Forecast
open Finset Proposal

structure Menu where
  options : ℕ → Finset Pool
  m : Weight
  r : Weight
  peak : ℝ
  δ : ℝ

namespace Menu
variable (d : Menu) (p : Play) {i : ℕ} {j : Ticket} {U T : Pool}

def cells (k : ℕ) : Finset Ticket :=
  (range k).biUnion fun i => (d.options i).image (Prod.mk i)

def Stock (k : ℕ) (R : Rows) : Prop := ∀ i < k, R i ∈ d.options i

structure Data (X : Pool) (k : ℕ) : Prop where
  population : 1 ≤ X.card
  turns : k ≤ X.card
  positive : 0 < d.δ
  small : d.δ ≤ 1/2
  peak_pos : 0 < d.peak
  scale : ∀ i < k, 0 < d.m i
  width : ∀ i < k, 0 ≤ d.r i
  options_le : ∀ i < k, (d.options i).card ≤ X.card
  sub : ∀ i < k, ∀ T ∈ d.options i, T ⊆ X
  split : ∀ i < k, ∀ U ∈ d.options i, ∀ T ∈ d.options i, U = T ∨ Disjoint U T
  cap : ∀ i < k, ∀ T ∈ d.options i, (T.card:ℝ) ≤ d.r i
  uniform : ∀ i < k, d.r i ≤ d.peak
  meet : ∀ i < k, ∀ T ∈ d.options i, ∀ l < i, ∀ U ∈ d.options l,
    ((T ∩ U).card:ℝ) ≤ d.m i

structure Legal : Prop where
  data : d.Data p.X p.k
  truth : d.Stock p.k p.R
  guess : d.Stock p.k p.Q

theorem ok (h : d.Legal p) : p.Valid := by
  intro i hi
  exact ⟨h.data.sub i hi _ (h.truth i hi),h.data.split i hi _ (h.guess i hi) _ (h.truth i hi)⟩

theorem cell_iff (k : ℕ) (j : Ticket) :
    j ∈ d.cells k ↔ j.1 < k ∧ j.2 ∈ d.options j.1 := by
  rcases j with ⟨i,T⟩
  simp [cells]

theorem cards (h : d.Legal p) : (d.cells p.k).card ≤ p.X.card ^ 2 := by
  refine (card_biUnion_le_card_mul (range p.k)
    (fun i => (d.options i).image (Prod.mk i)) p.X.card
    (fun i hi => card_image_le.trans (h.data.options_le i (mem_range.mp hi)))).trans ?_
  rw [card_range,sq]
  exact Nat.mul_le_mul_right _ h.data.turns

theorem sub_guess (i : ℕ) : p.A i ⊆ p.Q i :=
  (p.sub_A i).trans inter_subset_right

theorem sub_truth (i : ℕ) : p.B i ⊆ p.R i :=
  (p.sub_B i).trans inter_subset_right

theorem peak_bound (h : d.Legal p) (hi : i < p.k) {R : Rows} (hR : d.Stock p.k R)
    (hu : U ⊆ R i) :
    (((p.X ∩ U).card:ℝ)) ∈ Set.Icc (0:ℝ) d.peak := by
  refine ⟨by positivity,?_⟩
  exact (Nat.cast_le.mpr (card_le_card (inter_subset_right.trans hu))).trans
    ((h.data.cap i hi _ (hR i hi)).trans (h.data.uniform i hi))

theorem test_bound (h : d.Legal p) (hj : j ∈ d.cells p.k) (hi : i < j.1)
    {R : Rows} (hR : d.Stock p.k R) (hu : U ⊆ R i) :
    ((j.2 ∩ U).card:ℝ) ∈ Set.Icc (0:ℝ) (d.m j.1) := by
  obtain ⟨hl,hm⟩ := (d.cell_iff _ _).mp hj
  refine ⟨by positivity,?_⟩
  exact (Nat.cast_le.mpr (card_le_card (inter_subset_inter (Subset.refl _) hu))).trans
    (h.data.meet _ hl _ hm i hi _ (hR i (hi.trans hl)))

theorem n_pos (h : d.Legal p) : (1:ℝ) ≤ p.X.card := by
  exact_mod_cast h.data.population

theorem n_sq (h : d.Legal p) : (1:ℝ) ≤ (p.X.card:ℝ)^2 :=
  one_le_pow₀ (d.n_pos p h)

#print axioms cards
#print axioms test_bound
end Menu
end Erdos688.Forecast
