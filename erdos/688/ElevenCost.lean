import ElevenColumns

/-!
# Coste de las intersecciones y grupos de once

Cada pareja de primos bajos recibe peso uno y cada pareja de
la escalera, cinco. La fórmula explícita duplica los dos pesos.
-/
namespace Erdos688.Prefix
open Finset

def rising (A : Finset ℕ) :=
  (A ×ˢ A).filter fun e => e.1 < e.2

theorem rising_count (A : Finset ℕ) : 2*(rising A).card = pairs A.card := by
  have he : A.offDiag = rising A ∪ (rising A).image Prod.swap := by
    ext ⟨p,q⟩
    constructor
    · intro h
      obtain ⟨hp,hq,hne⟩ := mem_offDiag.mp h
      rcases lt_or_gt_of_ne hne with hlt|hlt
      · exact mem_union_left _ (mem_filter.mpr ⟨mem_product.mpr ⟨hp,hq⟩,hlt⟩)
      · exact mem_union_right _ (mem_image.mpr
          ⟨(q,p),mem_filter.mpr ⟨mem_product.mpr ⟨hq,hp⟩,hlt⟩,rfl⟩)
    · intro h
      rcases mem_union.mp h with h|h
      · obtain ⟨hh,hlt⟩ := mem_filter.mp h
        obtain ⟨hp,hq⟩ := mem_product.mp hh
        exact mem_offDiag.mpr ⟨hp,hq,hlt.ne⟩
      · obtain ⟨e,he,h⟩ := mem_image.mp h
        rw [← h]
        obtain ⟨hh,hlt⟩ := mem_filter.mp he
        obtain ⟨hp,hq⟩ := mem_product.mp hh
        exact mem_offDiag.mpr ⟨hq,hp,hlt.ne.symm⟩
  have hd : Disjoint (rising A) ((rising A).image Prod.swap) := by
    refine Finset.disjoint_left.mpr ?_
    intro z hz h
    obtain ⟨e,he,rfl⟩ := mem_image.mp h
    exact (mem_filter.mp he).2.not_ge ((mem_filter.mp hz).2.le)
  have hc := congrArg Finset.card he
  rw [card_union_of_disjoint hd,card_image_of_injective _ Prod.swap_injective,
      offDiag_card] at hc
  rw [two_mul,← hc,pairs,Nat.mul_sub,Nat.mul_one]

theorem ten_rectangle (j k : ℕ) (h : j+k ≤ 10) :
    pairs j + 10*(j*k) + 10*(j-6) ≤ 30*(j+k-1) := by
  have hj : j ≤ 10 := by omega
  interval_cases j <;> norm_num [pairs] <;> omega

theorem early_cost (A T : Finset ℕ) :
    2*(rising (A ∩ early T)).card + 10*((A ∩ early T).card*(early T \ A).card) +
      30*(T \ early T).card + 10*((A ∩ early T).card-6) ≤ 30*(T.card-1) := by
  have he : (A ∩ early T).card + (early T \ A).card = (early T).card := by
    rw [add_comm,inter_comm,card_sdiff_add_card_inter]
  have h := ten_rectangle _ _ (he.trans_le (early_le T))
  rw [he] at h
  have hc := card_sdiff_add_card_eq_card (show early T ⊆ T from filter_subset _ _)
  have hn : (early T).card = 0 → T.card = 0 := by
    intro hz
    by_contra ht
    have hh := card_pos.mp (Nat.pos_of_ne_zero ht)
    let p := T.min' hh
    have hp : p ∈ T := min'_mem _ _
    have hs : T.filter (fun q => q ≤ p) ⊆ {p} := by
      intro q hq
      obtain ⟨ha,hb⟩ := mem_filter.mp hq
      exact mem_singleton.mpr (le_antisymm hb (T.min'_le q ha))
    have hr : Ten.rank T p ≤ 10 := (card_le_card hs).trans (by simp)
    exact (Nat.pos_of_ne_zero (show (early T).card ≠ 0 from
      (card_pos.mpr ⟨p,mem_filter.mpr ⟨hp,hr⟩⟩).ne')).ne' hz
  rw [rising_count]
  omega

theorem late_pairs {n : ℕ} {A T : Finset ℕ} {F : Finset (ℕ × ℕ)}
    (hF : ∀ e ∈ F, e.2 ∈ T \ early T ∧ e.1 ∈ adjacent n A e.2) (hA : A ⊆ T) :
    F.card ≤ 3*(T \ early T).card + 3*(groups n A T).card + ((A ∩ early T).card-6) := by
  have hs : F ⊆ (T \ early T).biUnion fun q =>
      (adjacent n A q).image fun p => (p,q) := by
    intro e he
    obtain ⟨hq,hp⟩ := hF e he
    exact mem_biUnion.mpr ⟨e.2,hq,mem_image.mpr ⟨e.1,hp,rfl⟩⟩
  refine (card_le_card hs).trans (card_biUnion_le.trans ?_)
  exact (sum_le_sum (fun _ _ => card_image_le)).trans (late_sum n hA)

theorem weighted_cost {n : ℕ} {A T : Finset ℕ} {L : Finset (ℕ × ℕ)}
    (hA : A ⊆ T) (hprod : ∀ p ∈ A, ∀ q ∈ A, p*q ≤ n)
    (hL : ∀ e ∈ L, e.1 ∈ A ∧ e.2 ∈ T ∧ e.2 ∉ A ∧ e.1 < e.2 ∧ e.1*e.2 ≤ n) :
    pairs A.card + 10*L.card ≤ 30*(T.card-1) + 30*(groups n A T).card := by
  let late := fun e : ℕ × ℕ => e.2 ∉ early T
  let U := (rising A).filter late
  let V := L.filter late
  have hd : Disjoint U V := by
    refine Finset.disjoint_left.mpr fun e hu hv => ?_
    have ha := (mem_product.mp (mem_filter.mp (mem_filter.mp hu).1).1).2
    exact (hL _ (mem_filter.mp hv).1).2.2.1 ha
  have hlate : ∀ e ∈ U ∪ V, e.2 ∈ T \ early T ∧ e.1 ∈ adjacent n A e.2 := by
    intro e he
    rcases mem_union.mp he with h|h
    · obtain ⟨h₁,h₂⟩ := mem_filter.mp h
      obtain ⟨h₃,h₄⟩ := mem_filter.mp h₁
      obtain ⟨hp,hq⟩ := mem_product.mp h₃
      exact ⟨mem_sdiff.mpr ⟨hA hq,h₂⟩,mem_filter.mpr ⟨hp,h₄,hprod _ hp _ hq⟩⟩
    · obtain ⟨h₁,h₂⟩ := mem_filter.mp h
      obtain ⟨hp,hq,_,h₃,h₄⟩ := hL _ h₁
      exact ⟨mem_sdiff.mpr ⟨hq,h₂⟩,mem_filter.mpr ⟨hp,h₃,h₄⟩⟩
  have ht := late_pairs hlate hA
  rw [card_union_of_disjoint hd] at ht
  have hu : rising A ⊆ rising (A ∩ early T) ∪ U := by
    intro e he
    by_cases h : e.2 ∈ early T
    · obtain ⟨h₁,h₂⟩ := mem_filter.mp he
      obtain ⟨hp,hq⟩ := mem_product.mp h₁
      exact mem_union_left _ (mem_filter.mpr ⟨mem_product.mpr
        ⟨mem_inter.mpr ⟨hp,early_down (hA hp) h h₂⟩,mem_inter.mpr ⟨hq,h⟩⟩,h₂⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨he,h⟩)
  have hv : L ⊆ ((A ∩ early T) ×ˢ (early T \ A)) ∪ V := by
    intro e he
    by_cases h : e.2 ∈ early T
    · obtain ⟨hp,_,hq,hlt,_⟩ := hL _ he
      exact mem_union_left _ (mem_product.mpr
        ⟨mem_inter.mpr ⟨hp,early_down (hA hp) h hlt⟩,mem_sdiff.mpr ⟨h,hq⟩⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨he,h⟩)
  have hu' := (card_le_card hu).trans (card_union_le _ _)
  have hv' := (card_le_card hv).trans (card_union_le _ _)
  rw [card_product] at hv'
  have hc := early_cost A T
  have he := rising_count A
  omega

#print axioms rising_count
#print axioms ten_rectangle
#print axioms early_cost
#print axioms late_pairs
#print axioms weighted_cost
end Erdos688.Prefix
