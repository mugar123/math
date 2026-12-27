import FanDefinitions

/-!
# Primer y segundo momento del tamaño de las clases auxiliares

Como todos los índices i son positivos y menores que el primo r,
la aplicación b ↦ u + i b es una permutación de las clases. El segundo
momento se controla por la unicidad del módulo de cada diferencia no nula.
-/

namespace Erdos688.AP
open Finset

private theorem affine_sum (f : ℕ → ℕ) {r i : ℕ} (u : ℕ) (hr : r.Prime)
    (hi : 0 < i) (hi' : i < r) :
    (∑ b ∈ range r, f ((u+i*b)%r)) ≤ ∑ b ∈ range r, f b := by
  let g := fun b => (u+i*b)%r
  have hg : Set.InjOn g (range r) := by
    intro x hx y hy he
    have hc := Nat.coprime_of_lt_prime hi.ne' hi' hr
    have he' : x ≡ y [MOD r] :=
      Nat.ModEq.cancel_left_of_coprime hc (Nat.ModEq.add_left_cancel' u he)
    change x%r = y%r at he'
    exact (Nat.mod_eq_of_lt (mem_range.mp hx)).symm.trans
      (he'.trans (Nat.mod_eq_of_lt (mem_range.mp hy)))
  have hs : (range r).image g ⊆ range r := by
    intro b hb
    obtain ⟨x,_,rfl⟩ := mem_image.mp hb
    exact mem_range.mpr (Nat.mod_lt _ hr.pos)
  simpa only [sum_image hg,g] using (sum_le_sum_of_subset (f:=f) hs)

theorem fan_sum (A : Finset ℕ) {M r : ℕ} (u : ℕ) (hr : r.Prime) (hm : M < r) :
    (∑ b ∈ range r, fanSize A M r u b) ≤ M*A.card := by
  have ht (i : ℕ) (hi : i ∈ Icc 1 M) :
      (∑ b ∈ range r, fiberSize A r (u+i*b)) ≤ A.card := by
    obtain ⟨hi,hl⟩ := mem_Icc.mp hi
    have h := affine_sum (fun b => (A.filter fun x => x%r = b).card) u hr hi (hl.trans_lt hm)
    unfold fiberSize
    refine h.trans ?_
    rw [sum_card_fiberwise_eq_card_filter,filter_true_of_mem]
    exact fun x _ => mem_range.mpr (Nat.mod_lt x hr.pos)
  unfold fanSize
  rw [sum_comm]
  exact (sum_le_sum ht).trans (le_of_eq (by simp))

private theorem fan_sum_square_one (A : Finset ℕ) {M r : ℕ} (u : ℕ)
    (hr : r.Prime) (hm : M < r) :
    (∑ b ∈ range r, (fanSize A M r u b)^2) ≤
      M^2 * ((A ×ˢ A).filter fun z => z.1%r = z.2%r).card := by
  let F := fun b => (A.filter fun x => x%r = b).card
  let C := (A ×ˢ A).filter fun z => z.1%r = z.2%r
  have he : (∑ b ∈ range r, (F b)^2) = C.card := by
    have he' : ∑ b ∈ range r, (C.filter fun z => z.1%r = b).card = C.card := by
      rw [sum_card_fiberwise_eq_card_filter,filter_true_of_mem]
      exact fun _ _ => mem_range.mpr (Nat.mod_lt _ hr.pos)
    rw [← he']
    apply sum_congr rfl
    intro b _
    unfold F
    rw [sq,← card_product]
    congr 1
    ext ⟨x,y⟩
    simp only [C,mem_filter,mem_product]
    grind
  have ht (i : ℕ) (hi : i ∈ Icc 1 M) :
      (∑ b ∈ range r, (fiberSize A r (u+i*b))^2) ≤ C.card := by
    obtain ⟨hi,hl⟩ := mem_Icc.mp hi
    exact (affine_sum (fun b => (F b)^2) u hr hi (hl.trans_lt hm)).trans he.le
  have hcs (b : ℕ) (_ : b ∈ range r) :
      (fanSize A M r u b)^2 ≤ M * (∑ i ∈ Icc 1 M, (fiberSize A r (u+i*b))^2) := by
    simpa [fanSize] using sq_sum_le_card_mul_sum_sq
      (s := Icc 1 M) (f := fun i => fiberSize A r (u+i*b))
  refine (sum_le_sum hcs).trans ?_
  rw [← mul_sum,sum_comm]
  refine (Nat.mul_le_mul_left M (sum_le_sum ht)).trans ?_
  change _ ≤ M^2*C.card
  simp [sq,mul_assoc]

theorem fan_energy (A S : Finset ℕ) (a : ℕ → ℕ) (M : ℕ)
    (hs : ∀ r ∈ S, r.Prime ∧ M < r)
    (hu : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → (S.filter fun r => x%r = y%r).card ≤ 1) :
    (∑ r ∈ S, ∑ b ∈ range r, (fanSize A M r (a r) b)^2) ≤
      M^2 * (A.card * (S.card + A.card)) := by
  refine (sum_le_sum (s:=S) (fun r hr =>
    fan_sum_square_one A (a r) (hs r hr).1 (hs r hr).2)).trans ?_
  rw [← mul_sum]
  apply Nat.mul_le_mul_left
  simp only [card_filter]
  rw [sum_comm,sum_product, ← sum_const_nat (s := A) (m := S.card + A.card)
    (f := fun _ => S.card + A.card) (fun _ _ => rfl)]
  refine sum_le_sum fun x hx => ?_
  calc
    _ ≤ ∑ y ∈ A, ((if x = y then S.card else 0)+1) := by
      refine sum_le_sum fun y hy => ?_
      rw [← card_filter]
      by_cases h : x = y
      · rw [ite_eq_left h]
        exact (card_filter_le _ _).trans (Nat.le_succ _)
      · rw [ite_eq_right h,zero_add]
        exact hu _ hx _ hy h
    _ = _ := by simp [sum_add_distrib,hx]

/-- Truncamos en H⁴ para evitar potencias fraccionarias en la suma. -/
theorem fan_cut (H C F N : ℕ) (h : N^4 ≤ C^4 * F^7) :
    H*N ≤ C * (H^4*F + F^2) := by
  apply (Nat.pow_le_pow_iff_left (by decide : 4 ≠ 0)).mp
  rw [mul_pow,mul_pow]
  refine (Nat.mul_le_mul_left _ h).trans ?_
  rw [Nat.mul_left_comm]
  apply Nat.mul_le_mul_left
  rcases le_total F (H^4) with hf | hf
  · calc
      _ = H^4 * F^3 * F^4 := by ring
      _ ≤ H^4 * (H^4)^3 * F^4 := by gcongr
      _ = (H^4*F)^4 := by ring
      _ ≤ _ := Nat.pow_le_pow_left (Nat.le_add_right _ _) _
  · calc
      _ ≤ F*F^7 := Nat.mul_le_mul_right _ hf
      _ = (F^2)^4 := by ring
      _ ≤ _ := Nat.pow_le_pow_left (Nat.le_add_left _ _) _

#print axioms fan_sum
#print axioms fan_energy
#print axioms fan_cut
end Erdos688.AP
