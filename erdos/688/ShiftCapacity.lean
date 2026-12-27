import ShiftList

/-!
# Coste exacto con obligaciones nuevas y rescates

Toda posición de las dos listas que no se ha rescatado con una
clase desplazada es un hueco o pertenece a la banda alta.
-/
namespace Erdos688.Center.Shift
open Finset Side

variable {n b z x : ℕ} {y : ℝ} {a : ℕ → ℕ}

theorem first_high (hn : 8 ≤ n) (hb : b ≤ n) (hx : x ∈ exposed n b y)
    (hr : x ∉ rescues n b z y a) (hh : hit n b z y a x) :
    ∃ p ∈ high n n, a p % p = x % p := by
  classical
  obtain ⟨p,hp,he⟩ := hh
  by_cases hu : p ≤ n/4
  · rcases plan_changed hp hu he with h|h
    · exact False.elim (hr (mem_filter.mpr ⟨hx,p,h⟩))
    exact exposed_high hn hb hx ⟨p,hp,by simpa only [ite_eq_left hu] using h⟩
  obtain ⟨hh,hpr⟩ := mem_filter.mp hp
  refine ⟨p,mem_high.mpr ⟨lt_of_not_ge hu,(mem_Ioc.mp hh).2,hpr⟩,?_⟩
  simpa [plan,hu] using he

theorem charge (hn : 8 ≤ n) (hb : b ≤ n) (F : Finset Entry)
    (hf : ∀ u ∈ F, Active n b z y a u) :
    F.card + (exposed n b y).card ≤ (uncovered n b z y a).card +
      (rescues n b z y a).card + ((high n n).card + (high n (n/2)).card) := by
  classical
  let H := F.image (position b) ∪ exposed n b y
  let row := fun p => H.filter fun x => a p % p = x % p
  have ha (x : ℕ) (hx : x ∈ H) : x ∈ Icc 1 n ∧ x%2 = (b+1)%2 := by
    rcases mem_union.mp hx with hx|hx
    · obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
      exact ⟨(hf u hu).inside,(position_spec (hf u hu)).2.1⟩
    exact ⟨(exposed_spec hn hb hx).1,(exposed_spec hn hb hx).2.1⟩
  have hs : H ⊆ (uncovered n b z y a ∪ rescues n b z y a) ∪ (high n n).biUnion row := by
    intro x hx
    by_cases hr : x ∈ rescues n b z y a
    · exact mem_union_left _ (mem_union_right _ hr)
    by_cases hc : hit n b z y a x
    · have hp : ∃ p ∈ high n n, a p % p = x % p := by
        rcases mem_union.mp hx with h|h
        · obtain ⟨u,hu,rfl⟩ := mem_image.mp h
          have ht := hf u hu
          exact product_high ht.large ht.smooth (position_spec ht).1 ht.survives hc
        exact first_high hn hb h hr hc
      obtain ⟨p,hp,he⟩ := hp
      exact mem_union_right _ (mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hx,he⟩⟩)
    exact mem_union_left _ (mem_union_left _ (mem_filter.mpr ⟨(ha x hx).1,hc⟩))
  have he (p : ℕ) (hp : p ∈ high n n) :
      (row p).card ≤ 1 + if p ≤ n/2 then 1 else 0 := by
    obtain ⟨hl,_,hpr⟩ := mem_high.mp hp
    exact one_row (a p) H (fun x hx => (ha x hx).1) (fun x hx => (ha x hx).2) hn hpr hl
  have hh := sum_le_sum he
  rw [sum_add_distrib,←sum_filter,half_filter,sum_const,sum_const] at hh
  simp only [smul_eq_mul,mul_one] at hh
  have heq : H.card = F.card + (exposed n b y).card := by
    unfold H
    rw [card_union_of_disjoint (separate hn hb F hf),image_card F hf]
  rw [←heq]
  exact ((card_le_card hs).trans (card_union_le _ _)).trans
    (Nat.add_le_add (card_union_le _ _) (card_biUnion_le.trans hh))

theorem two_lists (hn : 8 ≤ n) (hb : b ≤ n) (hy : ⌊y⌋₊ ≤ n/4)
    (a : ℕ → ℕ) (z D : ℕ) :
    (smoothUpTo y b).card + (smoothUpTo y (n-b)).card +
      Nat.primeCounting (max b (n/4)) + Nat.primeCounting (max (n-b) (n/4)) +
      (entries n b z y a D).card ≤
    (smoothUpTo y (b/2)).card + (smoothUpTo y ((n-b)/2)).card +
      Nat.primeCounting n + Nat.primeCounting (n/2) + (uncovered n b z y a).card +
      (rescues n b z y a).card + 1 := by
  have h₁ := high_count n n
  have h₂ := high_count n (n/2)
  rw [max_eq_left (by omega : n/4 ≤ n)] at h₁
  rw [max_eq_left (by omega : n/4 ≤ n/2)] at h₂
  have h₃ := side_count hy b
  have h₄ := side_count hy (n-b)
  have h₅ := exposed_count hn b y
  have h₆ := charge hn hb (entries n b z y a D) (fun _ hu => entries_spec hu)
  omega

#print axioms first_high
#print axioms charge
#print axioms two_lists
end Erdos688.Center.Shift
