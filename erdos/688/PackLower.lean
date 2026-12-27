import PackBase

/-!
# Recuento inferior de los caminos de dos primos comunes

Para cada par ordenado de primos se cuentan dos puntos en orden creciente
de su intersección y un primo adicional en la llegada. El tercer primo y
el par determinan unívocamente la llegada.
-/
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge

private def fiber (S E : Finset ℕ) (a : ℕ → ℕ) (e : ℕ × ℕ) : Finset ℕ :=
  E.filter fun x => e ∈ edges (through S a x)

private theorem fiber_mass (S E : Finset ℕ) (a : ℕ → ℕ) :
    (∑ e ∈ edges S, (fiber S E a e).card) = pairMass S E a := by
  simp only [fiber, card_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  have he : (edges S).filter (fun e => e ∈ edges (through S a x)) =
      (through S a x).offDiag := by
    ext e
    simp only [mem_filter, mem_edges, mem_through, mem_offDiag]
    tauto
  rw [← card_filter, he, offDiag_card, card_through, Nat.mul_sub_one]

private theorem fiber_square (F : Finset ℕ) :
    F.card^2 = F.card + 2 * ∑ x ∈ F, (F.filter fun y => x < y).card := by
  have swap : (∑ x ∈ F, ∑ y ∈ F, if y < x then 1 else 0) =
      ∑ x ∈ F, ∑ y ∈ F, if x < y then 1 else 0 := by rw [sum_comm]
  simp only [card_filter]
  rw [two_mul]
  conv_rhs => rhs; lhs; rw [← swap]
  conv_lhs => rw [sq, ← sum_const_nat (f := fun _ => F.card) (fun _ _ => rfl)]
  have he : F.card = ∑ _x ∈ F, 1 := by simp
  conv_rhs => lhs; rw [he]
  rw [← sum_add_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro x hx
  have hx' : 1 = ∑ y ∈ F, if x = y then 1 else 0 := by simp [hx]
  conv_rhs => lhs; rw [hx']
  rw [← sum_add_distrib, ← sum_add_distrib, he]
  apply sum_congr rfl
  intro y _
  split_ifs <;> omega

private theorem three_unique {n x y r : ℕ} {S E : Finset ℕ} {a : ℕ → ℕ}
    {e : ℕ × ℕ} (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (hx : x ∈ fiber S E a e) (hy : y ∈ fiber S E a e)
    (hrx : r ∈ through S a x) (hry : r ∈ through S a y)
    (hr : r ∉ ({e.1,e.2} : Finset ℕ)) : x = y := by
  obtain ⟨hx',he⟩ := mem_filter.mp hx
  obtain ⟨hy',hf⟩ := mem_filter.mp hy
  obtain ⟨⟨hx₁,hx₂⟩,hne⟩ := mem_edges.mp he
  obtain ⟨⟨hy₁,hy₂⟩,_⟩ := mem_edges.mp hf
  have h (z : ℕ) (hz : z ∈ E) : z ≤ n :=
    by have := (List.mem_range'_1.mp (List.mem_toFinset.mp (hE hz))).2; omega
  by_contra hxy
  have hc : (insert r ({e.1,e.2} : Finset ℕ)).card ≤ 2 := by
    apply Centers.one_center (h x hx') (h y hy') (Ne.symm hxy)
    intro p hpr
    have hm : p ∈ through S a x ∧ p ∈ through S a y := by
      simp only [mem_insert, mem_singleton] at hpr
      rcases hpr with rfl | rfl | rfl
      · exact ⟨hrx,hry⟩
      · exact ⟨hx₁,hy₁⟩
      · exact ⟨hx₂,hy₂⟩
    obtain ⟨hs,ha⟩ := mem_through.mp hm.1
    exact ⟨hp p hs,ha.symm.trans (mem_through.mp hm.2).2⟩
  rw [card_insert_of_notMem hr,card_pair hne] at hc
  omega

private theorem forward_lower {n T x : ℕ} {S E : Finset ℕ}
    (a : ℕ → ℕ) (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (ht : ∀ y ∈ E, T ≤ degree S a y) {e : ℕ × ℕ} (he : e ∈ edges S)
    (hx : x ∈ fiber S E a e) :
    (T-2) * ((fiber S E a e).filter fun y => x < y).card ≤
    (S.filter fun r => e ∈ neighbors S E a x r).card := by
  let F := (fiber S E a e).filter fun y => x < y
  let R (y : ℕ) := through S a y \ {e.1,e.2}
  have dis : (↑F : Set ℕ).PairwiseDisjoint R := by
    intro y hy z hz hne
    apply disjoint_left.mpr
    intro r hry hrz
    exact hne (three_unique hp hE (mem_filter.mp hy).1 (mem_filter.mp hz).1
      (mem_sdiff.mp hry).1 (mem_sdiff.mp hrz).1 (mem_sdiff.mp hry).2)
  have sub : F.biUnion R ⊆ S.filter fun r => e ∈ neighbors S E a x r := by
    intro r hr
    obtain ⟨y,hy,hry⟩ := mem_biUnion.mp hr
    obtain ⟨hy',hxy⟩ := mem_filter.mp hy
    obtain ⟨hr',hrne⟩ := mem_sdiff.mp hry
    obtain ⟨hs,ha⟩ := mem_through.mp hr'
    obtain ⟨hyE,hey⟩ := mem_filter.mp hy'
    refine mem_filter.mpr ⟨hs,mem_filter.mpr ⟨(mem_filter.mp hx).2,?_,y,hyE,hxy,ha,hey⟩⟩
    intro hax
    exact hxy.ne (three_unique hp hE hx hy' (mem_through.mpr ⟨hs,hax⟩) hr' hrne)
  apply le_trans _ (card_le_card sub)
  rw [card_biUnion dis, mul_comm, ← sum_const_nat (f := fun _ => T-2) (fun _ _ => rfl)]
  apply sum_le_sum
  intro y hy
  have hh := le_card_sdiff ({e.1,e.2} : Finset ℕ) (through S a y)
  rw [card_pair (mem_edges.mp he).2, card_through] at hh
  exact le_trans (Nat.sub_le_sub_right (ht y (mem_filter.mp (mem_filter.mp hy).1).1) 2) hh

private theorem edge_lower {n T : ℕ} {S E : Finset ℕ}
    (a : ℕ → ℕ) (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (ht : ∀ y ∈ E, T ≤ degree S a y) (e : ℕ × ℕ) (he : e ∈ edges S) :
    (T-2) * (fiber S E a e).card^2 ≤
    (T-2) * (fiber S E a e).card +
      2 * ∑ x ∈ E, (S.filter fun r => e ∈ neighbors S E a x r).card := by
  rw [fiber_square, mul_add, mul_left_comm (T-2) 2]
  apply Nat.add_le_add_left
  apply Nat.mul_le_mul_left
  rw [mul_sum]
  exact (sum_le_sum (fun x hx => forward_lower a hp hE ht he hx)).trans
    (sum_le_sum_of_subset (filter_subset _ _))

private theorem edge_sum (S E : Finset ℕ) (a : ℕ → ℕ) :
    (∑ e ∈ edges S, ∑ x ∈ E, (S.filter fun r => e ∈ neighbors S E a x r).card) =
      ∑ x ∈ E, walks S E a x := by
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  simp only [card_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro r _
  rw [← card_filter]
  congr 1
  ext e
  rw [mem_filter]
  refine and_iff_right_of_imp ?_
  intro h
  obtain ⟨⟨h₁,h₂⟩,hne⟩ := mem_edges.mp (neighbors_subset S E a x r h)
  exact mem_edges.mpr ⟨⟨(mem_through.mp h₁).1,(mem_through.mp h₂).1⟩,hne⟩

theorem pair_walk_lower {n T : ℕ} {S E : Finset ℕ} (a : ℕ → ℕ)
    (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (ht : ∀ x ∈ E, T ≤ degree S a x) :
    (T-2) * (pairMass S E a)^2 ≤
      S.card^2 * ((T-2)*pairMass S E a + 2*(∑ x ∈ E, walks S E a x)) := by
  have cs := sum_mul_sq_le_sq_mul_sq (edges S) (fun _ => (1 : ℕ))
    (fun e => (fiber S E a e).card)
  simp only [one_mul, one_pow, sum_const, smul_eq_mul, mul_one, fiber_mass] at cs
  have hw := sum_le_sum (edge_lower a hp hE ht)
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum, fiber_mass, edge_sum] at hw
  have hs : (edges S).card ≤ S.card^2 := by
    rw [sq, ← card_product]
    exact card_le_card (filter_subset _ _)
  apply le_trans (Nat.mul_le_mul_left (T-2) cs)
  rw [mul_left_comm]
  exact Nat.mul_le_mul hs hw

#print axioms pair_walk_lower
end Erdos688.Pack
