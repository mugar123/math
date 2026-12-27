import PackFourth
import PackLower

/-!
# Cota del número de caminos desde cada posición

Las constantes se conservan explícitamente. Solo importa que sean
independientes de n, del grado y de las clases elegidas.
-/
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge

theorem walks_fourth {n U K : ℕ} {S E : Finset ℕ} (a : ℕ → ℕ)
    (hn : 1 < n) (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (hu : 1 ≤ U) (hl : ∀ p ∈ S, U < p) (hk : 1 ≤ K)
    (hK : ∀ p ∈ S, ∀ q ∈ S, n ≤ K*(p*q)) (x : ℕ) :
    (walks S E a x)^4 * U^2 ≤
      4096*S.card^4*(degree S a x)^4*U^2 + 2359296*S.card^4*K^2 +
      576*S.card^3*U^3*K*(degree S a x)^8 := by
  let X := through S a x
  let F (r : ℕ) := tickets (neighbors S E a x r) U
  have sub : X ⊆ S := filter_subset _ _
  have sd := sum_defects (X:=X) (F:=F) hn (fun p h => hp p (sub h)) (fun p h => hl p (sub h))
    hp (fun r _ => ticket_mono (neighbors_subset S E a x r) U)
  have he : (∑ r ∈ S, defects (F r) r) ≤ 24*((degree S a x)^4*U^2)^2 :=
    sd.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (ticket_upper X U) 2))
  have hs := sum_le_sum (s:=S) (fun r hr => fourth_neighbors a hp hE hu hl hk hK x r hr)
  rw [← sum_mul,sum_add_distrib,sum_const,smul_eq_mul,← mul_sum] at hs
  have hh := hs.trans (Nat.add_le_add_left (Nat.mul_le_mul_left (24*U*K) he) _)
  have hm := Nat.mul_le_mul_right (U^4)
    (fourth_sum S (fun r => (neighbors S E a x r).card))
  rw [mul_assoc] at hm
  have hb := hm.trans (Nat.mul_le_mul_left (S.card^3) hh)
  apply Nat.le_of_mul_le_mul_right _ (pow_pos hu 2)
  unfold walks
  rw [mul_assoc _ (U^2),← pow_add]
  exact hb.trans (le_of_eq (by ring))

theorem square_on_high {S E : Finset ℕ} {a : ℕ → ℕ} (ht : ∀ x ∈ E, 2 ≤ degree S a x) :
    (∑ x ∈ E, degree S a x ^ 2) ≤ 2*pairMass S E a := by
  unfold pairMass
  rw [mul_sum]
  apply sum_le_sum
  intro x hx
  have h := ht x hx
  have h' : degree S a x ≤ 2*(degree S a x-1) := by omega
  rw [sq,mul_left_comm]
  exact Nat.mul_le_mul_left _ h'

theorem walks_to_mass {n T : ℕ} {S E : Finset ℕ} (a : ℕ → ℕ)
    (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (ht : ∀ x ∈ E, T ≤ degree S a x) (hT : 2 ≤ T) {R : ℝ} (hR : 0 ≤ R)
    (hu : ∀ x ∈ E, (walks S E a x:ℝ) ≤ R*(degree S a x:ℝ)^2) :
    ((T-2:ℕ):ℝ)*pairMass S E a ≤ (S.card:ℝ)^2*(((T-2:ℕ):ℝ)+4*R) := by
  have h1 : (∑ x ∈ E, (degree S a x:ℝ)^2) ≤ 2*(pairMass S E a:ℝ) := by
    exact_mod_cast square_on_high (S:=S) (a:=a) (fun x hx => hT.trans (ht x hx))
  have h2 := sum_le_sum hu
  rw [← mul_sum] at h2
  have h3 := h2.trans (mul_le_mul_of_nonneg_left h1 hR)
  have hf : ((T-2:ℕ):ℝ)*(pairMass S E a:ℝ)^2 ≤
      (S.card:ℝ)^2*(((T-2:ℕ):ℝ)*pairMass S E a+2*∑ x ∈ E, (walks S E a x:ℝ)) := by
    exact_mod_cast pair_walk_lower a hp hE ht
  by_cases hh : pairMass S E a=0
  · rw [hh,Nat.cast_zero,mul_zero]
    positivity
  apply (mul_le_mul_iff_left₀ (Nat.cast_pos.mpr (Nat.pos_of_ne_zero hh) : 0 < (pairMass S E a:ℝ))).mp
  have hh' := mul_le_mul_of_nonneg_left h3 (sq_nonneg (S.card:ℝ))
  linarith only [hh',hf]

#print axioms walks_fourth
#print axioms square_on_high
#print axioms walks_to_mass
end Erdos688.Pack
