import OverlapAgreement

/-!
# De un momento cúbico y uno cuadrático al tamaño del soporte común

La desigualdad se demuestra con tres aplicaciones de Cauchy. Para la
redundancia hay una identidad exacta entre el cubo y las ternas incidentes.
-/
namespace Erdos688.Sync
open Finset Window Redundancy Energy PrimeBridge

theorem finite_three (H : Finset ℕ) (f : ℕ → ℕ) :
    (∑ m ∈ H, f m ^ 2)^3 ≤ H.card * (∑ m ∈ H, f m ^ 3)^2 := by
  let B := H.sigma fun m => range (f m)
  have hc := sq_sum_le_card_mul_sum_sq (s:=B) (f:=fun t => f t.1)
  have he : (∑ m ∈ H, f m^2)^2 ≤ (∑ m ∈ H, f m) * (∑ m ∈ H, f m^3) := by
    simpa only [B,sum_sigma,sum_const,smul_eq_mul,card_sigma,card_range,Nat.cast_id,sq,
      show ∀ x : ℕ, x^3=x*(x*x) by intro x; ring] using hc
  by_cases h : (∑ m ∈ H, f m ^ 2) = 0
  · rw [h]; simp
  refine Nat.le_of_mul_le_mul_left ?_ (Nat.pos_of_ne_zero h)
  calc
    _ = ((∑ m ∈ H, f m ^ 2)^2)^2 := by ring
    _ ≤ ((∑ m ∈ H, f m) * (∑ m ∈ H, f m ^ 3))^2 := Nat.pow_le_pow_left he _
    _ ≤ (H.card * ∑ m ∈ H, f m ^ 2) * (∑ m ∈ H, f m ^ 3)^2 := by
      rw [mul_pow]
      exact Nat.mul_le_mul_right _ (sq_sum_le_card_mul_sum_sq (s:=H) (f:=f))
    _ = _ := by ring

noncomputable def joint (H S T : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  ∑ m ∈ H, charge S a m * charge T a m

theorem sixth_power (H S T : Finset ℕ) (a : ℕ → ℕ) :
    (joint H S T a)^6 ≤
      H.card * (∑ m ∈ H, (charge S a m)^3)^2 * (∑ m ∈ H, (charge T a m)^2)^3 := by
  have hc : (∑ m ∈ H, (charge S a m)^2)^3 ≤
      H.card * (∑ m ∈ H, (charge S a m)^3)^2 := by
    unfold charge
    exact_mod_cast finite_three H (fun m => degree S a m - 1)
  have h := sum_mul_sq_le_sq_mul_sq H (charge S a) (charge T a)
  unfold joint
  rw [show 6=2*3 by decide,pow_mul]
  refine (pow_le_pow_left₀ (sq_nonneg _) h 3).trans ?_
  rw [mul_pow]
  exact mul_le_mul_of_nonneg_right hc (by positivity)

theorem cube_identity (x : ℕ) : (x-1)^3 = pairs x*(x-2)+(x-1) := by
  by_cases h : x<2
  · interval_cases x <;> decide
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_gt h)
  rw [hk,pairs,Nat.add_sub_cancel_left,show 2+k-1=k+1 by omega]
  ring

theorem cube_charge {n : ℕ} {S P : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) (hsp : S ⊆ P) :
    (∑ m ∈ interval n, (charge S a m)^3) ≤ (S.card:ℝ)^3 + (lost n P a:ℝ) := by
  have h : (∑ m ∈ interval n, (degree S a m-1)^3) ≤ S.card^3+lost n P a := by
    simp only [cube_identity,sum_add_distrib]
    refine Nat.add_le_add (triple_moment a hs) ?_
    exact sum_le_sum fun m _ => Nat.sub_le_sub_right (degree_mono hsp a m) 1
  unfold charge
  exact_mod_cast h

theorem square_charge (n : ℕ) (T : Finset ℕ) (a : ℕ → ℕ) (ht : ∀ q ∈ T, q.Prime) :
    (∑ m ∈ interval n, (charge T a m)^2) ≤ (n:ℝ)*(weight T)^2 + (T.card:ℝ)^2 := by
  have h := cross_upper n a ht ht
  simp only [inter_self,cross] at h
  have hd : 0 ≤ diag T := sum_nonneg fun _ _ => sq_nonneg _
  simp only [sq]
  linarith only [h,mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) hd]

#print axioms finite_three
#print axioms sixth_power
#print axioms cube_charge
#print axioms square_charge
end Erdos688.Sync
