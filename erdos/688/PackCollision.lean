import PackDivisors

/-!
# Coste de las colisiones al fijar el tercer primo
-/
namespace Erdos688.Pack
open Finset PrimeBridge
open scoped Classical

def irregular (r : ℕ) (z t : Ticket) : Prop :=
  ¬same z t ∧ num z * den t ≡ num t * den z [MOD r]

noncomputable def defects (F : Finset Ticket) (r : ℕ) :=
  ∑ z ∈ F, (F.filter (irregular r z)).card

theorem defects_mono {F G : Finset Ticket} (hs : F ⊆ G) (r : ℕ) :
    defects F r ≤ defects G r := by
  refine le_trans (sum_le_sum (s:=F) (fun z _ =>
    card_le_card (filter_subset_filter (irregular r z) hs))) ?_
  exact sum_le_sum_of_subset hs

theorem sum_defects {n U : ℕ} {S X : Finset ℕ}
    (hn : 1 < n) (hp : ∀ p ∈ X, Admissible n p) (hl : ∀ p ∈ X, U < p)
    (hs : ∀ r ∈ S, Admissible n r) {F : ℕ → Finset Ticket}
    (hF : ∀ r ∈ S, F r ⊆ tickets (edges X) U) :
    ∑ r ∈ S, defects (F r) r ≤ 24*(tickets (edges X) U).card^2 := by
  let G := tickets (edges X) U
  refine (sum_le_sum (s:=S) (fun r hr => defects_mono (hF r hr) r)).trans ?_
  have hi {z t : Ticket} (hz : z ∈ G) (ht : t ∈ G) :
      (S.filter fun r => irregular r z t).card ≤ 24 := by
    by_cases h : same z t
    · simp [irregular,h]
    exact off_diagonal_fiber hn hp hl hz ht h
      (fun r hr => hs _ (mem_filter.mp hr).1) (fun r hr => (mem_filter.mp hr).2.2)
  change ∑ r ∈ S, defects G r ≤ 24*G.card^2
  unfold defects
  rw [sum_comm]
  calc
    _ ≤ ∑ _z ∈ G, ∑ _t ∈ G, 24 := by
      apply sum_le_sum
      intro z hz
      simp only [card_filter]
      rw [sum_comm]
      apply sum_le_sum
      intro t ht
      simpa only [card_filter] using hi hz ht
    _ = _ := by simp only [sum_const,smul_eq_mul];ring

theorem collision_count {α : Type*} (F : Finset α) {M : ℕ} (f : α → ℕ)
    (hf : ∀ z ∈ F, f z ≤ M) :
    F.card^2 ≤ (M+1)*(∑ z ∈ F, (F.filter fun t => f t = f z).card) := by
  let B := range (M+1)
  let g (i : ℕ) := (F.filter fun t => f t = i).card
  have hh (z) (hz : z ∈ F) : f z ∈ B := mem_range.mpr (Nat.lt_succ_iff.mpr (hf z hz))
  have h1 : ∑ i ∈ B, g i = F.card := by
    simpa only [g,sum_const,smul_eq_mul,mul_one] using sum_fiberwise_of_maps_to hh (fun _ => 1 : α → ℕ)
  have h2 : (∑ i ∈ B, g i ^ 2) = ∑ z ∈ F, g (f z) := by
    rw [← sum_fiberwise_of_maps_to hh (fun z => g (f z))]
    apply sum_congr rfl
    intro i _
    calc
      _ = ∑ _z ∈ F with f _z=i, g i := by
        rw [sum_const,smul_eq_mul,sq]
      _ = _ := sum_congr rfl (fun z hz => by rw [(mem_filter.mp hz).2])
  have hc := sq_sum_le_card_mul_sum_sq (s:=B) (f:=g)
  rw [h1,h2, show B.card=M+1 from card_range _] at hc
  exact hc

theorem scoring_bound {X : Finset ℕ} {U M r : ℕ} {F : Finset Ticket}
    (hp : ∀ p ∈ X, p.Prime) (hl : ∀ p ∈ X, U < p) (hs : F ⊆ tickets (edges X) U)
    (f : Ticket → ℕ) (hf : ∀ z ∈ F, f z ≤ M)
    (he : ∀ z ∈ F, ∀ t ∈ F, f z = f t → num z * den t ≡ num t * den z [MOD r]) :
    F.card^2 ≤ (M+1)*(256*F.card+defects F r) := by
  apply (collision_count F f hf).trans
  apply Nat.mul_le_mul_left
  rw [mul_comm 256,← smul_eq_mul,← sum_const]
  unfold defects
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro z hz
  have h : (F.filter fun t => f t=f z) ⊆ (F.filter (same z)) ∪ (F.filter (irregular r z)) := by
    intro t ht
    obtain ⟨ht,hft⟩ := mem_filter.mp ht
    by_cases hst : same z t
    · exact mem_union_left _ (mem_filter.mpr ⟨ht,hst⟩)
    exact mem_union_right _ (mem_filter.mpr ⟨ht,hst,he z hz t ht hft.symm⟩)
  exact (card_le_card h).trans ((card_union_le _ _).trans
    (Nat.add_le_add_right (diagonal_fiber hp hl hs hz) _))

#print axioms sum_defects
#print axioms collision_count
#print axioms scoring_bound
end Erdos688.Pack
