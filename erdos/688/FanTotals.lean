import FanEnergy

/-!
# Sumar las proyecciones y absorber los términos diagonales

La escala distinguida es N ≤ H⁵W³. Por encima de ella basta la
longitud de las clases, y por debajo se trunca la potencia 7/4 en H⁴.
-/

namespace Erdos688.AP
open Finset

def fanFactor (C M : ℕ) := C*(M+2*M^2)

theorem fan_total (A S : Finset ℕ) (a : ℕ → ℕ) (M C H W : ℕ) (N : ℕ → ℕ → ℕ)
    (hs : ∀ r ∈ S, r.Prime ∧ M < r)
    (hu : ∀ x ∈ A, ∀ y ∈ A, x ≠ y → (S.filter fun r => x%r = y%r).card ≤ 1)
    (hc : ∀ r ∈ S, ∀ b : ℕ, (N r b)^4 ≤ C^4 * (fanSize A M r (a r) b)^7)
    (hh : 0 < H) (hS : S.card ≤ H*W^3) (hA : A.card ≤ H^5*W^3) :
    (∑ r ∈ S, ∑ b ∈ range r, N r b) ≤ (H^4*W) * (fanFactor C M * W^2 * A.card) := by
  let F := fun r => fanSize A M r (a r)
  have he := fan_energy A S a M hs hu
  have hf : (∑ r ∈ S, ∑ b ∈ range r, F r b) ≤ S.card*(M*A.card) := by
    refine le_trans (sum_le_sum (s:=S) (fun r hr =>
      fan_sum A (a r) (hs r hr).1 (hs r hr).2)) ?_
    rw [sum_const,smul_eq_mul]
  have hx := sum_le_sum (s:=S) (fun r hr => sum_le_sum (s:=range r)
    (fun b _ => fan_cut H C (F r b) (N r b) (hc r hr b)))
  simp only [← mul_sum,sum_add_distrib] at hx
  have hp : S.card ≤ H^5*W^3 :=
    hS.trans (Nat.mul_le_mul_right _ (Nat.le_self_pow (by decide : 5 ≠ 0) H))
  apply Nat.le_of_mul_le_mul_left _ hh
  refine hx.trans ?_
  calc
    _ ≤ C*(H^4*(S.card*(M*A.card)) + M^2*(A.card*(S.card+A.card))) :=
      Nat.mul_le_mul_left _ (Nat.add_le_add (Nat.mul_le_mul_left _ hf) he)
    _ ≤ C*(H^4*(H*W^3*(M*A.card)) + M^2*(A.card*(H^5*W^3+H^5*W^3))) :=
      Nat.mul_le_mul_left _ (Nat.add_le_add
        (Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hS))
        (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.add_le_add hp hA))))
    _ = _ := by unfold fanFactor; ring

theorem fan_absorb (A : Finset ℕ) (f : ℕ → ℕ) {K W J : ℕ} (hk : 0 < K) (hw : 0 < W)
    (h : K*(∑ m ∈ A, f m * (f m-1)) ≤ K*(J*W^2*A.card)) :
    (∑ m ∈ A, f m) ≤ (J+1)*W*A.card := by
  have he : (∑ m ∈ A, (f m)^2) = (∑ m ∈ A, f m * (f m-1)) + (∑ m ∈ A, f m) := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro m _
    cases h' : f m with
    | zero => rfl
    | succ i => rw [Nat.succ_sub_one]; ring
  have hcs := sq_sum_le_card_mul_sum_sq (s:=A) (f:=f)
  rw [Nat.cast_id, he] at hcs
  let X := ∑ m ∈ A, f m
  have h₀ : X^2 ≤ A.card * (J*W^2*A.card + X) :=
    hcs.trans (Nat.mul_le_mul_left _ (Nat.add_le_add_right
      (Nat.le_of_mul_le_mul_left h hk) _))
  by_contra! hbig
  change (J+1)*W*A.card < X at hbig
  have hw' : A.card ≤ W*A.card := Nat.le_mul_of_pos_left _ hw
  have hx : W*A.card ≤ X := (Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_left W
    (Nat.succ_pos J))).trans hbig.le
  have he' : A.card * (J*W^2*A.card+X) ≤ (J+1)*W*A.card * X := by
    calc
      _ = J*W*A.card*(W*A.card) + A.card*X := by ring
      _ ≤ J*W*A.card*X + W*A.card*X := Nat.add_le_add
        (Nat.mul_le_mul_left _ hx) (Nat.mul_le_mul_right _ hw')
      _ = _ := by ring
  rw [sq] at h₀
  exact (not_lt_of_ge (h₀.trans he')) (Nat.mul_lt_mul_of_pos_right hbig
    (lt_of_le_of_lt (Nat.zero_le _) hbig))

#print axioms fan_total
#print axioms fan_absorb
end Erdos688.AP
