import TenGrid

/-!
# Coste puntual de las parejas sin esquina de diez primos

Se combina un rectángulo de primos menores que la raíz con un
conjunto de pares de producto menor o igual que n. Se descuenta
una sola vez el número de parejas ordenadas de primos pequeños.
-/

namespace Erdos688.Ten
open Finset

theorem pair_square (s : ℕ) : pairs s + s = s*s := by
  cases s with
  | zero => rfl
  | succ s => simp only [pairs,Nat.succ_sub_one]; ring

theorem quadratic (s : ℕ) : 25*s ≤ s*s+156 := by
  rcases le_or_gt s 12 with h|h
  · interval_cases s <;> decide
  · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le (show 13 ≤ s by omega)
    rw [hd]
    nlinarith

theorem small_rectangle (j c : ℕ) (h : ¬good j c) :
    8*(j*c) ≤ pairs (j+c) + 90 := by
  have he := pair_square (j+c)
  by_cases ht : j+c ≤ 9
  · have hs : 4*(j*c) ≤ (j+c)*(j+c) := by
      rcases le_total j c with h₁|h₁
      · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le h₁
        rw [hd]; nlinarith
      · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le h₁
        rw [hd]; nlinarith
    nlinarith only [hs,he,ht,Nat.mul_le_mul ht ht]
  have h₃ : j*c+9 ≤ 3*(j+c) := by
    unfold good at h
    rcases (show j ≤ 3 ∨ c ≤ 3 by omega) with hj|hc
    · interval_cases j <;> omega
    · interval_cases c <;> omega
  have hb := quadratic (j+c)
  omega

theorem large_rectangle (s y z : ℕ) (hz : 1 ≤ z) (hy : y+6 ≤ 3*s+z) :
    8*y ≤ pairs s + 90 + 26*z := by
  have he := pair_square s
  have hb := quadratic s
  omega

theorem rect_cost {n : ℕ} {A B C : Finset ℕ}
    (hC : C ⊆ B) (hprod : ∀ e ∈ A ×ˢ C, e.1*e.2 ≤ n) :
    8*(A.card*C.card) ≤ pairs (A.card+C.card) + 90 + 26*(corners n A B).card := by
  by_cases hg : good A.card C.card
  · have hz := corner_exists hC hprod hg
    have h := edge_le hC (Subset.rfl : A ×ˢ C ⊆ A ×ˢ C) hprod
      ((show 3 ≤ 10 by decide).trans hg.2.2)
    rw [card_product] at h
    exact large_rectangle _ _ _ hz h
  exact (small_rectangle _ _ hg).trans (Nat.le_add_right _ _)

theorem cost {n : ℕ} {A B C : Finset ℕ} {L : Finset (ℕ × ℕ)}
    (hC : C ⊆ B) (hprod : ∀ e ∈ A ×ˢ C, e.1*e.2 ≤ n)
    (hL : L ⊆ A ×ˢ B) (hp : ∀ e ∈ L, e.1*e.2 ≤ n) :
    30*L.card + 8*(A.card*C.card) ≤ 90*(A.card+B.card-1) +
      pairs (A.card+C.card) + 56*(corners n A B).card := by
  by_cases ht : 3 ≤ A.card+B.card
  · have h₁ := edge_le (Subset.rfl : B ⊆ B) hL hp ht
    have h₂ := rect_cost hC hprod
    omega
  have h₁ := card_le_card hL
  rw [card_product] at h₁
  have h₂ := Nat.mul_le_mul_left A.card (card_le_card hC)
  have ha : A.card ≤ 2 := by omega
  interval_cases h : A.card <;> omega

#print axioms pair_square
#print axioms quadratic
#print axioms small_rectangle
#print axioms large_rectangle
#print axioms rect_cost
#print axioms cost
end Erdos688.Ten
