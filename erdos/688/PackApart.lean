import PackWeights

/-!
# Pares de aristas sin extremos comunes

Para cada arista ordenada hay a lo sumo cuatro veces el número de
vértices elecciones de otra arista con un extremo común.
-/
namespace Erdos688.Pack
open Finset

private theorem fixed_edge {X : Finset ℕ} {Y : Finset Edge}
    (hp : ∀ p ∈ X, p.Prime) (hy : Y ⊆ edges X) (e : Edge) (he : e ∈ Y) :
    Y.card ≤ 4*X.card + (Y.filter fun f => (side e).Coprime (side f)).card := by
  let V : Finset ℕ := {e.1,e.2}
  let bad := (V ×ˢ X) ∪ (X ×ˢ V)
  obtain ⟨⟨he₁,he₂⟩,hne⟩ := mem_edges.mp (hy he)
  have hc : V.card = 2 := card_pair hne
  have hb : bad.card ≤ 4*X.card := by
    apply (card_union_le _ _).trans
    rw [card_product,card_product,hc]
    omega
  have sub : Y ⊆ bad ∪ Y.filter (fun f => (side e).Coprime (side f)) := by
    intro f hf
    obtain ⟨⟨hf₁,hf₂⟩,_⟩ := mem_edges.mp (hy hf)
    by_cases h : f ∈ bad
    · exact mem_union_left _ h
    · have h₁ : f.1 ∉ V := fun hv => h (mem_union_left _ (mem_product.mpr ⟨hv,hf₂⟩))
      have h₂ : f.2 ∉ V := fun hv => h (mem_union_right _ (mem_product.mpr ⟨hf₁,hv⟩))
      have cop (p q : ℕ) (hpx : p ∈ X) (hqx : q ∈ X) (hpv : p ∈ V) (hqv : q ∉ V) :
          p.Coprime q := (Nat.coprime_primes (hp _ hpx) (hp _ hqx)).mpr
            (fun heq => hqv (heq ▸ hpv))
      have ce₁ : e.1 ∈ V := mem_insert_self _ _
      have ce₂ : e.2 ∈ V := mem_insert_of_mem (mem_singleton_self _)
      apply mem_union_right
      exact mem_filter.mpr ⟨hf, Nat.Coprime.mul_left
        ((cop _ _ he₁ hf₁ ce₁ h₁).mul_right (cop _ _ he₁ hf₂ ce₁ h₂))
        ((cop _ _ he₂ hf₁ ce₂ h₁).mul_right (cop _ _ he₂ hf₂ ce₂ h₂))⟩
  exact (card_le_card sub).trans ((card_union_le _ _).trans (Nat.add_le_add_right hb _))

theorem apart_lower {X : Finset ℕ} {Y : Finset Edge}
    (hp : ∀ p ∈ X, p.Prime) (hy : Y ⊆ edges X) :
    Y.card^2 ≤ 4*X.card*Y.card + (apart Y).card := by
  have h := sum_le_sum (fixed_edge hp hy)
  simp only [sum_add_distrib, sum_const, smul_eq_mul, card_filter] at h
  rw [apart,card_filter,sum_product,sq,mul_comm (4*X.card)]
  exact h

theorem ticket_upper (X : Finset ℕ) (U : ℕ) :
    (tickets (edges X) U).card ≤ X.card^4*U^2 := by
  have hs : (edges X).card ≤ X.card*X.card := by
    rw [← card_product]
    exact card_le_card (filter_subset _ _)
  rw [card_tickets]
  apply Nat.mul_le_mul_right
  apply (card_filter_le _ _).trans
  rw [card_product,show X.card^4 = X.card*X.card*(X.card*X.card) by ring]
  exact Nat.mul_le_mul hs hs

#print axioms apart_lower
#print axioms ticket_upper
end Erdos688.Pack
