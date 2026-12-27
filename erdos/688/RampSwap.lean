import GridSwitch

/-!
# Emparejamiento con pérdida de tres incidencias por redundancia

Para cada sentido, las parejas fijas tienen intersección dos a dos.
Se reflejan para contar ambos órdenes y se aplica la cota de emparejamiento
de la ronda anterior. Tres etiquetas permiten el triángulo excepcional.
-/
namespace Erdos688.Ramp
open Finset Grid
variable {U : Finset ℕ} {P : Finset Pair} {f : Pair → Pair}

def idle (P : Finset Pair) (f : Pair → Pair) (b : Bool) :=
  (P.filter fun e => f e = e).filter fun e => sense e = b

theorem swap_sense {e : Pair} (h : e.1 ≠ e.2) : sense e ≠ sense e.swap := by
  simp only [sense,Prod.fst_swap,Prod.snd_swap,ne_eq,decide_eq_decide]
  omega

theorem idle_bound (hu : 4 ≤ U.card) (hp : P ⊆ U.offDiag)
    (h : Swaps P f) (b : Bool) : (idle P f b).card ≤ U.card-1 := by
  let S := idle P f b
  let T := S ∪ S.image Prod.swap
  have hs : S ⊆ U.offDiag := (filter_subset _ _).trans ((filter_subset _ _).trans hp)
  have he : T.card = 2*S.card := by
    have hd : Disjoint S (S.image Prod.swap) := by
      refine disjoint_left.mpr fun e he hx => ?_
      obtain ⟨d,hd,rfl⟩ := mem_image.mp hx
      exact swap_sense (mem_offDiag.mp (hs hd)).2.2
        ((mem_filter.mp hd).2.trans (mem_filter.mp he).2.symm)
    rw [show T = _ from rfl,card_union_of_disjoint hd,card_image_of_injective _ Prod.swap_injective,
      two_mul]
  have ht : T ⊆ U.offDiag := by
    intro e he'
    rcases mem_union.mp he' with he' | he'
    · exact hs he'
    obtain ⟨d,hd,rfl⟩ := mem_image.mp he'
    obtain ⟨hl,hr,hn⟩ := mem_offDiag.mp (hs hd)
    exact mem_offDiag.mpr ⟨hr,hl,hn.symm⟩
  have ha (e) (he' : e ∈ T) : ∃ d ∈ S, tags d = tags e := by
    rcases mem_union.mp he' with he' | he'
    · exact ⟨e,he',rfl⟩
    obtain ⟨d,hd,rfl⟩ := mem_image.mp he'
    exact ⟨d,hd,by simp [tags,pair_comm]⟩
  obtain ⟨M,hm⟩ := best_exists T
  have hm' : M.card ≤ 1 := by
    by_contra! hbad
    obtain ⟨e,he',d,hd,hne⟩ := one_lt_card.mp hbad
    have hdj := hm.2.1 he' hd hne
    obtain ⟨u,hu',heu⟩ := ha e (hm.1 he')
    obtain ⟨v,hv,hdv⟩ := ha d (hm.1 hd)
    obtain ⟨hf,hsu⟩ := mem_filter.mp hu'
    obtain ⟨hg,hsv⟩ := mem_filter.mp hv
    obtain ⟨hpu,hfu⟩ := mem_filter.mp hf
    obtain ⟨hpv,hfv⟩ := mem_filter.mp hg
    exact h.maximal u hpu v hpv hfu hfv
      ⟨by rw [heu,hdv]; exact hdj,hsu.trans hsv.symm⟩
  have hbound := (few_edges ht hm (by omega)).trans
    (Nat.mul_le_mul_right _ (show 2*M.card ≤ 2 by omega))
  change S.card ≤ _
  omega

theorem swaps_three (hp : P ⊆ U.offDiag) (h : Swaps P f) :
    P.card ≤ (moved P f).card + 3*(U.card-1) := by
  by_cases hu : 4 ≤ U.card
  · have h₁ := idle_bound hu hp h true
    have h₂ := idle_bound hu hp h false
    let S := P.filter fun e => f e = e
    have hs : S.card ≤ (idle P f true).card + (idle P f false).card := by
      refine (card_le_card ?_).trans (card_union_le _ _)
      intro e he
      cases hb : sense e
      · exact mem_union_right _ (mem_filter.mpr ⟨he,hb⟩)
      · exact mem_union_left _ (mem_filter.mpr ⟨he,hb⟩)
    have hc : S.card + (moved P f).card = P.card :=
      card_filter_add_card_filter_not (s:=P) (fun e => f e = e)
    omega
  · have hh := card_le_card hp
    rw [offDiag_card] at hh
    interval_cases huc : U.card <;> omega

#print axioms swap_sense
#print axioms idle_bound
#print axioms swaps_three
end Erdos688.Ramp
