import PackCollision
import PackStep
import PackApart

/-!
# Cuarto momento del número de pares que desembocan en un primo

Se mantienen en el término diagonal solo las tuplas que llegan al primo
considerado. Una desigualdad cuadrática absorbe el término lineal antes
de sumar en ese primo.
-/
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge

theorem absorb {Q B L : ℕ} (h : Q^2 ≤ L*(256*Q+B)) :
    Q^2 ≤ (256*L)^2 + 2*L*B := by
  rcases le_total Q (256*L) with hq|hq
  · exact (Nat.pow_le_pow_left hq 2).trans (Nat.le_add_right _ _)
  nlinarith only [h,Nat.mul_le_mul_right (Q-256*L) hq, Nat.sub_add_cancel hq, Nat.zero_le ((Q-256*L)^2)]

theorem fourth_point {m D A B U K : ℕ} (hu : 1 ≤ U) (hk : 1 ≤ K)
    (hm : m^2 ≤ 4*D*m+A)
    (hf : (A*U^2)^2 ≤ (2*U*K+1)*(256*(A*U^2)+B)) :
    m^4*U^4 ≤ (4096*D^4*U^4+2359296*U^2*K^2) + 24*U*K*B := by
  by_cases h : m ≤ 8*D
  · have h' := Nat.mul_le_mul_right (U^4) (Nat.pow_le_pow_left h 4)
    refine h'.trans ?_
    have he : (8*D)^4*U^4=4096*D^4*U^4 := by ring
    rw [he]
    omega
  have hh : m^2 ≤ 2*A := by nlinarith only [hm,Nat.mul_le_mul_right m (le_of_not_ge h)]
  have hK : 2*U*K+1 ≤ 3*U*K := by
    have := Nat.mul_le_mul hu hk
    nlinarith
  have he := absorb (hf.trans (Nat.mul_le_mul_right _ hK))
  calc
    m^4*U^4 = (m^2)^2*U^4 := by ring
    _ ≤ (2*A)^2*U^4 := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hh 2)
    _ = 4*(A*U^2)^2 := by ring
    _ ≤ 4*((256*(3*U*K))^2+2*(3*U*K)*B) := Nat.mul_le_mul_left 4 he
    _ = 2359296*U^2*K^2+24*U*K*B := by ring
    _ ≤ _ := Nat.add_le_add_right (Nat.le_add_left _ _) _

theorem fourth_sum (S : Finset ℕ) (f : ℕ → ℕ) :
    (∑ r ∈ S, f r)^4 ≤ S.card^3 * ∑ r ∈ S, f r^4 := by
  have hs := sq_sum_le_card_mul_sum_sq (s:=S) (f:=f)
  have ht := sq_sum_le_card_mul_sum_sq (s:=S) (f:=fun r => f r^2)
  simp only [← pow_mul,show 2*2=4 by decide] at ht
  calc
    _ = ((∑ r ∈ S, f r)^2)^2 := by ring
    _ ≤ (S.card*∑ r ∈ S, f r^2)^2 := Nat.pow_le_pow_left hs 2
    _ = S.card^2*(∑ r ∈ S, f r^2)^2 := mul_pow _ _ _
    _ ≤ S.card^2*(S.card * ∑ r ∈ S, f r^4) := Nat.mul_le_mul_left _ ht
    _ = _ := by ring

theorem fourth_neighbors {n U K : ℕ} {S E : Finset ℕ} (a : ℕ → ℕ)
    (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (hu : 1 ≤ U) (hl : ∀ p ∈ S, U < p) (hk : 1 ≤ K)
    (hK : ∀ p ∈ S, ∀ q ∈ S, n ≤ K*(p*q)) (x r : ℕ) (hr : r ∈ S) :
    (neighbors S E a x r).card^4 * U^4 ≤
    (4096*(degree S a x)^4*U^4+2359296*U^2*K^2) +
      24*U*K*defects (tickets (neighbors S E a x r) U) r := by
  have hs (p) (h : p ∈ through S a x) := (mem_through.mp h).1
  have hp' (p) (h : p ∈ through S a x) := (prime_iff_isPrime p).mpr (hp _ (hs _ h)).1
  have hm := apart_lower hp' (neighbors_subset S E a x r)
  obtain ⟨f,hf,he⟩ := neighbor_scores (x:=x) (U:=U) a hp hE hr hK
  have hh := scoring_bound hp' (fun p h => hl _ (hs p h))
    (ticket_mono (neighbors_subset S E a x r) U) f hf he
  rw [card_tickets] at hh
  exact fourth_point hu hk hm hh

#print axioms absorb
#print axioms fourth_point
#print axioms fourth_sum
#print axioms fourth_neighbors
end Erdos688.Pack
