import ProposalMass

/-!
# Primeras retiradas por clase

En una familia de filas la suma del cardinal de los trozos nuevos es
exactamente el cardinal de la unión. Cobrar solo algunos de los trozos
repetidos nunca supera la pérdida de la familia completa.
-/
namespace Erdos688.Proposal
open Finset

def early (A : Pool) (R : Rows) (p : ℕ) := (A.filter (· < p)).biUnion R
def fresh (A : Pool) (R : Rows) (p : ℕ) := R p \ early A R p

noncomputable def waste (A : Pool) (R : Rows) :=
  (∑ p ∈ A, ((R p).card:ℝ)) - ((A.biUnion R).card:ℝ)

variable {A F : Pool} {R : Rows} {p q x : ℕ}

theorem fresh_sub (A : Pool) (R : Rows) (p : ℕ) :
    fresh A R p ⊆ R p := sdiff_subset

theorem fresh_skip (hp : p ∈ A) (hl : p < q) (hx : x ∈ R p) :
    x ∉ fresh A R q := by
  intro hm
  exact (mem_sdiff.mp hm).2 (mem_biUnion.mpr ⟨p,mem_filter.mpr ⟨hp,hl⟩,hx⟩)

theorem fresh_disjoint (A : Pool) (R : Rows) :
    (↑A : Set ℕ).PairwiseDisjoint (fresh A R) := by
  intro p hp q hq hne
  refine disjoint_left.mpr fun x hx hy => ?_
  rcases hne.lt_or_gt with h|h
  · exact fresh_skip hp h (fresh_sub _ _ _ hx) hy
  · exact fresh_skip hq h (fresh_sub _ _ _ hy) hx

theorem fresh_partition (A : Pool) (R : Rows) :
    A.biUnion (fresh A R) = A.biUnion R := by
  ext x
  constructor
  · intro hx
    obtain ⟨p,hp,hx⟩ := mem_biUnion.mp hx
    exact mem_biUnion.mpr ⟨p,hp,fresh_sub _ _ _ hx⟩
  intro hx
  obtain ⟨p,hp,hx⟩ := mem_biUnion.mp hx
  let S := A.filter fun q => x ∈ R q
  have hn : S.Nonempty := ⟨p,mem_filter.mpr ⟨hp,hx⟩⟩
  obtain ⟨hs,hm⟩ := mem_filter.mp (S.min'_mem hn)
  refine mem_biUnion.mpr ⟨_,hs,mem_sdiff.mpr ⟨hm,?_⟩⟩
  intro hr
  obtain ⟨q,hq,hxq⟩ := mem_biUnion.mp hr
  obtain ⟨ha,hlt⟩ := mem_filter.mp hq
  exact (not_lt.mpr (S.min'_le q (mem_filter.mpr ⟨ha,hxq⟩))) hlt

theorem fresh_total (A : Pool) (R : Rows) :
    ∑ p ∈ A, ((fresh A R p).card:ℝ) = ((A.biUnion R).card:ℝ) := by
  rw [← Nat.cast_sum,← card_biUnion (fresh_disjoint A R),fresh_partition]

theorem fresh_cost (h : F ⊆ A) (R : Rows) :
    ∑ p ∈ F, (((R p).card:ℝ) - (fresh A R p).card) ≤ waste A R := by
  rw [waste,← fresh_total,← sum_sub_distrib]
  exact sum_le_sum_of_subset_of_nonneg h fun p _ _ =>
    sub_nonneg.mpr (Nat.cast_le.mpr (card_le_card (fresh_sub A R p)))

theorem fresh_lower (h : F ⊆ A) (R : Rows) :
    (∑ p ∈ F, ((R p).card:ℝ)) - waste A R ≤ ∑ p ∈ F, ((fresh A R p).card:ℝ) := by
  have hb := fresh_cost h R
  rw [sum_sub_distrib] at hb
  linarith only [hb]

theorem waste_nonneg (A : Pool) (R : Rows) : 0 ≤ waste A R := by
  simpa using fresh_cost (empty_subset A) R

theorem subfamily (h : F ⊆ A) (R : Rows) :
    waste F R ≤ waste A R := by
  apply le_trans _ (fresh_cost h R)
  rw [waste,← fresh_total,sum_sub_distrib]
  refine sub_le_sub_left (sum_le_sum fun p _ => Nat.cast_le.mpr (card_le_card ?_)) _
  intro x hx
  obtain ⟨hx,hnot⟩ := mem_sdiff.mp hx
  refine mem_sdiff.mpr ⟨hx,fun hy => hnot ?_⟩
  obtain ⟨q,hq,hxq⟩ := mem_biUnion.mp hy
  obtain ⟨hq,hl⟩ := mem_filter.mp hq
  exact mem_biUnion.mpr ⟨q,mem_filter.mpr ⟨h hq,hl⟩,hxq⟩

#print axioms fresh_partition
#print axioms fresh_lower
#print axioms subfamily
end Erdos688.Proposal
