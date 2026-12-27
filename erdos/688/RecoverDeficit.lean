import RecoverCeiling

/-!
# Déficit total y cota en cualquier subfamilia

Se polariza en cada vértice antes de tomar la media, para utilizar la
dispersión conservada en la comparación de la mezcla. Así se obtiene
el factor 7/2 en vez del factor 16 de B-190.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

theorem dist_mean {n : ℕ} {P A : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 0 ≤ r) (hw : r*weight A = weight P)
    (ht : Sampled n A a T e) (hq : RowsBound n A a T e) (hb : Stationary n A T B e) :
    mean B (fun i => distSq n (fun x => r*charge A (B.pick i) x) (charge P a) +
      r^2*lost n A (B.pick i)) ≤ 6 * allowance n P A a r e := by
  have hh := recover_mean (fun p h => hp p (ha h)) hs he ht hq hb
  have hk := dist_ratio n a hp ha hr hw
  refine le_trans (b := mean B (fun i =>
    6 * distSq n (charge P a) (fun x => r*charge A a x) +
    6/5 * r^2 * ((lost n A (B.pick i) : ℝ) +
    distSq n (charge A a) (charge A (B.pick i))))) ?_ ?_
  · apply mean_mono B
    intro i _
    have hl := mul_nonneg (sq_nonneg r) (Nat.cast_nonneg (α := ℝ) (lost n A (B.pick i)))
    linarith only [hl, dist_chain n (charge P a) (charge A a) (charge A (B.pick i)) r]
  · rw [mean_add, mean_const, mean_mul]
    unfold allowance
    linarith only [hk, mul_le_mul_of_nonneg_left hh (sq_nonneg r)]

theorem charge_le_degree (P : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) :
    charge P a x ≤ (degree P a x : ℝ) := Nat.cast_le.mpr (Nat.sub_le _ _)

theorem vertex_polar {P A : Finset ℕ} (n : ℕ) (a b : ℕ → ℕ) {r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hr : 0 ≤ r) :
    center n P - (P.card : ℝ)^2 + r^2 * (center n A - (A.card : ℝ)^2) - lost n P a ≤
      distSq n (fun x => r*charge A b x) (charge P a) + r^2*lost n A b +
      2 * pay n P (fun x => r*charge A b x) a := by
  have hh := (abs_le.mp (center_error (n := n) a hp)).1
  have hk := (abs_le.mp (center_error (n := n) b (fun p h => hp p (ha h)))).1
  rw [← charge_sq] at hh hk
  have he : (∑ x ∈ interval n, (charge P a x)^2) +
      r^2 * (∑ x ∈ interval n, (charge A b x)^2) ≤
      distSq n (fun x => r*charge A b x) (charge P a) +
      2 * pay n P (fun x => r*charge A b x) a := by
    unfold distSq pay
    simp only [mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro x _
    have hg := mul_le_mul_of_nonneg_left (charge_le_degree P a x)
      (mul_nonneg hr (charge_nonneg A b x))
    linarith only [hg]
  linarith only [he, hh, mul_le_mul_of_nonneg_left hk (sq_nonneg r)]

theorem pay_mean (n : ℕ) (P A : Finset ℕ) (B : Blend) (r : ℝ) (a : ℕ → ℕ) :
    mean B (fun i => pay n P (fun x => r*charge A (B.pick i) x) a) =
      pay n P (fun x => r*field A B x) a := by
  rw [show (fun i => pay n P (fun x => r*charge A (B.pick i) x) a) =
    (fun i => ∑ x ∈ interval n, r * (charge A (B.pick i) x * degree P a x)) by
      simp only [pay, mul_assoc]]
  simp only [mean_sum, mean_mul B r]
  simp only [pay, field, mean, sum_mul, mul_assoc]

/-- Margen que incluye las diagonales necesarias al polarizar. -/
noncomputable def margin (n : ℕ) (P A : Finset ℕ) (a : ℕ → ℕ) (r e : ℝ) : ℝ :=
  allowance n P A a r e + (n : ℝ)*(Sync.diag P + r^2*Sync.diag A)

theorem deficit_bound {n : ℕ} {P A : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 1 ≤ r) (hw : r*weight A = weight P)
    (ht : Sampled n A a T e) (hq : RowsBound n A a T e) (hb : Stationary n A T B e) :
    (∑ p ∈ P, deficit n P A B r p (a p)) ≤ 7/2 * margin n P A a r e := by
  have hr₀ : 0 ≤ r := zero_le_one.trans hr
  have hu := dist_mean hp ha hs he hr₀ hw ht hq hb
  have hv := mean_mono B (f := fun _ => center n P - (P.card : ℝ)^2 +
      r^2 * (center n A - (A.card : ℝ)^2) - lost n P a)
    (g := fun i => distSq n (fun x => r*charge A (B.pick i) x) (charge P a) +
      r^2*lost n A (B.pick i) + 2 * pay n P (fun x => r*charge A (B.pick i) x) a)
    (fun _ _ => vertex_polar n a _ hp ha hr₀)
  rw [mean_const, mean_add, mean_mul, pay_mean] at hv
  have h₁ := mul_le_mul_of_nonneg_right hr (Nat.cast_nonneg (α := ℝ) (lost n P a))
  have h₂ : 0 ≤ Sync.diag P := sum_nonneg fun _ _ => sq_nonneg _
  have h₃ : 0 ≤ Sync.diag A := sum_nonneg fun _ _ => sq_nonneg _
  have h₄ : 0 ≤ (n : ℝ)*(Sync.diag P + r^2*Sync.diag A) := by positivity
  have h₅ : 0 ≤ r^2*(2*(A.card : ℝ)^2 + 12*e) := by positivity
  rw [deficit_sum, margin]
  unfold center at hv
  unfold allowance at hu ⊢
  rw [← hw] at hv ⊢
  linarith only [hu, hv, h₁, h₄, h₅]

theorem subfamily_bound {n : ℕ} {P A S : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 1 ≤ r) (hw : r*weight A = weight P)
    (ht : Sampled n A a T e) (hq : RowsBound n A a T e) (hb : Stationary n A T B e)
    (hS : S ⊆ P) :
    (n : ℝ) * weight P * weight S - 7/2 * margin n P A a r e ≤
      pay n S (fun x => r*field A B x) a := by
  have h : (∑ p ∈ S, deficit n P A B r p (a p)) ≤ 7/2 * margin n P A a r e := by
    refine le_trans ?_ (deficit_bound hp ha hs he hr hw ht hq hb)
    exact sum_le_sum_of_subset_of_nonneg hS fun p h _ =>
      deficit_nonneg n B (a p) (fun q hq => hp q (ha hq)) (hp p h) (zero_le_one.trans hr) hw
  simp only [deficit, sum_sub_distrib, sum_add_distrib, sum_const, nsmul_eq_mul,
    ← mul_sum, ← pay_split] at h
  have hk : 0 ≤ (S.card : ℝ) * (r*A.card) := by positivity
  unfold weight
  unfold weight at h
  linarith only [h, hk]

#print axioms dist_mean
#print axioms vertex_polar
#print axioms pay_mean
#print axioms deficit_bound
#print axioms subfamily_bound
end Erdos688.Recover
