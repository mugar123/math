import JointPower

/-!
# Muchos aciertos simultáneos de las dos familias

Fuera del conjunto donde cada familia tiene más de K aciertos, se pierde
a lo sumo K veces la redundancia. Dentro, una desigualdad de momentos
acota el producto por el tamaño del conjunto. Las familias pueden solaparse.
-/
namespace Erdos688.Sync
open Finset Window Redundancy Energy PrimeBridge

def shared (n K : ℕ) (S T : Finset ℕ) (a : ℕ → ℕ) :=
  (interval n).filter fun m => K < degree S a m ∧ K < degree T a m

theorem charge_nonneg (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :
    0 ≤ charge S a m := Nat.cast_nonneg _

theorem shared_cost {P S T : Finset ℕ} (n K : ℕ) (a : ℕ → ℕ)
    (hs : S ⊆ P) (ht : T ⊆ P) :
    cross n S T a ≤ joint (shared n K S T a) S T a + (K:ℝ)*lost n P a := by
  have he : (lost n P a:ℝ) = ∑ m ∈ interval n, charge P a m := by
    simp only [lost,Nat.cast_sum,interval,charge]
  rw [he,joint,shared,sum_filter,mul_sum,← sum_add_distrib]
  apply sum_le_sum
  intro m _
  split
  · exact le_add_of_nonneg_right (mul_nonneg (Nat.cast_nonneg K) (charge_nonneg P a m))
  rename_i h
  rw [zero_add]
  by_cases hx : K < degree S a m
  · have hl : charge T a m ≤ K := Nat.cast_le.mpr (by omega)
    rw [mul_comm (charge S a m)]
    exact mul_le_mul hl (charge_mono hs a m) (charge_nonneg _ _ _) (Nat.cast_nonneg _)
  have hl : charge S a m ≤ K := Nat.cast_le.mpr (by omega)
  exact mul_le_mul hl (charge_mono ht a m) (charge_nonneg _ _ _) (Nat.cast_nonneg _)

theorem shared_lower {P S T : Finset ℕ} (n K : ℕ) (a : ℕ → ℕ)
    (hP : ∀ p ∈ P, p.Prime) (hs : S ⊆ P) (ht : T ⊆ P) :
    (n:ℝ)*(weight S*weight T-diag (S ∩ T)) - S.card*(T.card:ℝ) -
      ((K:ℝ)+1)*lost n P a ≤ joint (shared n K S T a) S T a := by
  linarith only [cross_lower n a hP hs ht,shared_cost n K a hs ht]

theorem joint_power_bound {n : ℕ} {S T P H : Finset ℕ} (a : ℕ → ℕ)
    (hS : ∀ p ∈ S, Admissible n p) (hsp : S ⊆ P) (hT : ∀ q ∈ T, q.Prime)
    (hH : H ⊆ interval n) :
    (joint H S T a)^6 ≤
      H.card*((S.card:ℝ)^3+lost n P a)^2*((n:ℝ)*weight T^2+(T.card:ℝ)^2)^3 := by
  have hs : (∑ m ∈ H, (charge S a m)^3) ≤ (S.card:ℝ)^3+lost n P a := by
    refine le_trans (sum_le_sum_of_subset_of_nonneg hH fun m _ _ => ?_) (cube_charge a hS hsp)
    exact pow_nonneg (charge_nonneg _ _ _) _
  have ht : (∑ m ∈ H, (charge T a m)^2) ≤ (n:ℝ)*weight T^2+(T.card:ℝ)^2 := by
    exact (sum_le_sum_of_subset_of_nonneg hH fun _ _ _ => sq_nonneg _).trans
      (square_charge n T a hT)
  have h0 : 0 ≤ ∑ m ∈ H, (charge S a m)^3 :=
    sum_nonneg fun _ _ => pow_nonneg (charge_nonneg _ _ _) _
  refine (sixth_power H S T a).trans ?_
  gcongr

theorem finite_shared {n : ℕ} {S T P : Finset ℕ} (K : ℕ) (a : ℕ → ℕ)
    (hP : ∀ p ∈ P, p.Prime) (hs : S ⊆ P) (ht : T ⊆ P)
    (hS : ∀ p ∈ S, Admissible n p) {z : ℝ} (hz : 0 ≤ z)
    (h : z ≤ (n:ℝ)*(weight S*weight T-diag (S ∩ T)) - S.card*(T.card:ℝ) -
      ((K:ℝ)+1)*lost n P a) :
    z^6 ≤ (shared n K S T a).card*((S.card:ℝ)^3+lost n P a)^2*
      ((n:ℝ)*weight T^2+(T.card:ℝ)^2)^3 :=
  (pow_le_pow_left₀ hz (h.trans (shared_lower n K a hP hs ht)) 6).trans
    (joint_power_bound a hS hs (fun q hq => hP q (ht hq)) (filter_subset _ _))

#print axioms shared_lower
#print axioms joint_power_bound
#print axioms finite_shared
end Erdos688.Sync
