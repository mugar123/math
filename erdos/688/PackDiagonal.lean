import PackWeights

/-!
# Multiplicidad de las coincidencias racionales

Basta la cota 4^4 para el número de elecciones de los cuatro extremos
ordenados. Fijada esa elección, los dos coeficientes son únicos.
-/
namespace Erdos688.Pack
open Finset
open scoped Classical

def vertices (z : Ticket) : Finset ℕ := {z.1.1.1,z.1.1.2,z.1.2.1,z.1.2.2}

theorem vertices_card (z : Ticket) : (vertices z).card ≤ 4 := by
  unfold vertices
  have ha := card_insert_le z.1.1.1 {z.1.1.2,z.1.2.1,z.1.2.2}
  have hb := card_insert_le z.1.1.2 {z.1.2.1,z.1.2.2}
  have hc := card_insert_le z.1.2.1 {z.1.2.2}
  rw [card_singleton] at hc
  omega

theorem vertices_prime {X : Finset ℕ} {U : ℕ} {z : Ticket} (hz : z ∈ tickets (edges X) U)
    (hp : ∀ p ∈ X, p.Prime) {p : ℕ} (hm : p ∈ vertices z) : p.Prime := by
  obtain ⟨⟨⟨he,hf⟩,_⟩,_⟩ := mem_tickets.mp hz
  obtain ⟨⟨h1,h2⟩,_⟩ := mem_edges.mp he
  obtain ⟨⟨h3,h4⟩,_⟩ := mem_edges.mp hf
  simp only [vertices,mem_insert,mem_singleton] at hm
  rcases hm with rfl|rfl|rfl|rfl
  · exact hp _ h1
  · exact hp _ h2
  · exact hp _ h3
  · exact hp _ h4

theorem vertex_iff_dvd {X : Finset ℕ} {U : ℕ} {z : Ticket} (hz : z ∈ tickets (edges X) U)
    (hp : ∀ p ∈ X, p.Prime) {p : ℕ} (h : p.Prime) : p ∈ vertices z ↔ p ∣ den z := by
  obtain ⟨⟨⟨he,hf⟩,_⟩,_⟩ := mem_tickets.mp hz
  obtain ⟨⟨h1,h2⟩,_⟩ := mem_edges.mp he
  obtain ⟨⟨h3,h4⟩,_⟩ := mem_edges.mp hf
  simp only [vertices,mem_insert,mem_singleton,den,side,h.dvd_mul,
    Nat.prime_dvd_prime_iff_eq h (hp _ h1),Nat.prime_dvd_prime_iff_eq h (hp _ h2),
    Nat.prime_dvd_prime_iff_eq h (hp _ h3),Nat.prime_dvd_prime_iff_eq h (hp _ h4),or_assoc]

theorem same_vertices {X : Finset ℕ} {U : ℕ} {z t : Ticket} (hp : ∀ p ∈ X, p.Prime)
    (hl : ∀ p ∈ X, U < p) (hz : z ∈ tickets (edges X) U)
    (ht : t ∈ tickets (edges X) U) (h : same z t) : vertices t ⊆ vertices z := by
  intro p hpt
  have hpr := vertices_prime ht hp hpt
  rw [vertex_iff_dvd hz hp hpr,same_den hp hl hz ht h]
  exact (vertex_iff_dvd ht hp hpr).mp hpt

theorem diagonal_fiber {X : Finset ℕ} {U : ℕ} {F : Finset Ticket}
    (hp : ∀ p ∈ X, p.Prime) (hl : ∀ p ∈ X, U < p) (hs : F ⊆ tickets (edges X) U)
    {z : Ticket} (hz : z ∈ F) : (F.filter (same z)).card ≤ 256 := by
  let V := vertices z
  have hV : ((V ×ˢ V) ×ˢ (V ×ˢ V)).card ≤ 256 := by
    simp only [card_product]
    change V.card * V.card * (V.card * V.card) ≤ 4 * 4 * (4 * 4)
    have h : V.card ≤ 4 := vertices_card z
    gcongr
  refine le_trans (card_le_card_of_injOn Prod.fst ?_ ?_) hV
  · intro t h
    obtain ⟨ht,he⟩ := mem_filter.mp h
    have hh := same_vertices hp hl (hs hz) (hs ht) he
    simp only [Finset.mem_coe,mem_product]
    exact ⟨⟨hh (by simp [vertices]),hh (by simp [vertices])⟩,
      ⟨hh (by simp [vertices]),hh (by simp [vertices])⟩⟩
  · intro u hu v hv he
    obtain ⟨hu',hzu⟩ := mem_filter.mp hu
    obtain ⟨hv',hzv⟩ := mem_filter.mp hv
    have hD := same_den hp hl (hs hz) (hs hu') hzu
    have hD' := same_den hp hl (hs hz) (hs hv') hzv
    unfold same at hzu hzv
    rw [← hD] at hzu
    rw [← hD'] at hzv
    apply ticket_unique hl (hs hu') (hs hv') he
    unfold same
    rw [← hD,← hD',← hzu,← hzv]

#print axioms same_vertices
#print axioms diagonal_fiber
end Erdos688.Pack
