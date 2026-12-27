import TenGroups

/-!
# Familias de conjuntos de diez primos

Se olvida explícitamente la partición de cada conjunto. El corte común
permite recuperarla, de modo que no se pierde cardinal.
-/

open Filter
namespace Erdos688.Ten
open Finset Window Bands Peak

def forget (g : GroupPair) := g.1 ∪ g.2

theorem recover {n : ℕ} {a : ℕ → ℕ} {Z : Finset ℕ} {g : GroupPair}
    (hg : g ∈ collections n a Z) :
    (forget g ∩ lower n,forget g ∩ upper n) = g := by
  obtain ⟨m,_,hm⟩ := mem_biUnion.mp hg
  have h := mem_groups.mp hm
  have hl : g.1 ⊆ lower n := h.1.trans (filter_subset _ _)
  have hr : g.2 ⊆ upper n := h.2.1.trans (filter_subset _ _)
  have hd : Disjoint (lower n) (upper n) :=
    Finset.disjoint_left.mpr fun _ hp hq =>
      ((mem_band ..).mp hq).1.1.not_ge ((mem_band ..).mp hp).1.2
  have h₁ := Finset.disjoint_iff_inter_eq_empty.mp (hd.mono_right hr).symm
  have h₂ := Finset.disjoint_iff_inter_eq_empty.mp (hd.mono_left hl)
  simp only [forget,union_inter_distrib_right,inter_eq_left.mpr hl,inter_eq_left.mpr hr,
    h₁,h₂,union_empty,empty_union,Prod.mk.eta]

theorem forget_inj (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) :
    Set.InjOn forget (collections n a Z : Set GroupPair) := by
  intro g hg h hh he
  calc
    _ = _ := (recover hg).symm
    _ = _ := by rw [he]; exact recover hh

/-- Se elige una clase por primo. Hay al menos n/16000 grupos diferentes
de diez primos, cada uno incidente fuera de las excepciones. En cada grupo,
todo producto entre las dos franjas es admisible. -/
theorem eventual_ten_sets (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), (∀ m ∈ Z, m ≤ n) →
      Z.card*Z.card ≤ K*K*n → 50000*(holes n a).length ≤ n →
      ∃ T : Finset (Finset ℕ), n ≤ 16000*T.card ∧ ∀ P ∈ T,
        P.card = 10 ∧ (∃ m ∈ Icc 1 n, m ∉ Z ∧ ∀ p ∈ P, a p % p = m % p) ∧
        ∃ U V : Finset ℕ, P = U ∪ V ∧ 4 ≤ U.card ∧ 4 ≤ V.card ∧
          (∀ p ∈ U, p.Prime ∧ (n:ℝ)^((9:ℝ)/25) < p ∧ (p:ℝ) ≤ (n:ℝ)^((89:ℝ)/200)) ∧
          (∀ q ∈ V, q.Prime ∧ (n:ℝ)^((89:ℝ)/200) < q ∧ (q:ℝ) ≤ (n:ℝ)^((16:ℝ)/25)) ∧
          (∀ p ∈ U, ∀ q ∈ V, p*q ≤ n) := by
  filter_upwards [eventual_groups K] with n hh a Z hz hsize hholes
  refine ⟨(collections n a Z).image forget,?_,?_⟩
  · rw [card_image_of_injOn (forget_inj n a Z)]
    exact hh a Z hz hsize hholes
  intro P hp
  obtain ⟨g,hg,rfl⟩ := mem_image.mp hp
  obtain ⟨m,hm,hg'⟩ := mem_biUnion.mp hg
  obtain ⟨hl,hr,h₁,h₂,he,hpr⟩ := mem_groups.mp hg'
  refine ⟨?_,?_,g.1,g.2,rfl,h₁,h₂,?_,?_,hpr⟩
  · have hd : Disjoint g.1 g.2 := by
      refine Finset.disjoint_left.mpr fun p hp hq => ?_
      exact ((mem_band ..).mp (mem_filter.mp (hr hq)).1).1.1.not_ge
        ((mem_band ..).mp (mem_filter.mp (hl hp)).1).1.2
    exact (card_union_of_disjoint hd).trans he
  · obtain ⟨hi,hz'⟩ := mem_sdiff.mp hm
    have := List.mem_range'_1.mp (List.mem_toFinset.mp hi)
    refine ⟨m,mem_Icc.mpr (by omega),hz',fun p h => ?_⟩
    rcases mem_union.mp h with h|h
    · exact (mem_filter.mp (hl h)).2
    · exact (mem_filter.mp (hr h)).2
  · intro p h
    exact And.symm ((mem_band ..).mp (mem_filter.mp (hl h)).1)
  · intro q h
    exact And.symm ((mem_band ..).mp (mem_filter.mp (hr h)).1)

#print axioms recover
#print axioms forget_inj
#print axioms eventual_ten_sets
end Erdos688.Ten
