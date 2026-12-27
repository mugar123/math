import RecoverTransfer

/-!
# Un campo común a las clases de todos los primos

La mezcla fija una función de los enteros, independiente del perfil oculto.
Conservamos por separado la distancia a su media y la dispersión de los
excesos de sus vértices.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

noncomputable def field (A : Finset ℕ) (B : Blend) (x : ℕ) : ℝ :=
  mean B (fun i => charge A (B.pick i) x)

noncomputable def cost (n : ℕ) (A : Finset ℕ) (B : Blend) : ℝ :=
  mean B (fun i => (lost n A (B.pick i) : ℝ))

theorem field_nonneg (A : Finset ℕ) (B : Blend) (x : ℕ) : 0 ≤ field A B x :=
  mean_nonneg B fun _ _ => charge_nonneg _ _ _

theorem cost_nonneg (n : ℕ) (A : Finset ℕ) (B : Blend) : 0 ≤ cost n A B :=
  mean_nonneg B fun _ _ => Nat.cast_nonneg _

theorem field_sum (n : ℕ) (A : Finset ℕ) (B : Blend) :
    ∑ x ∈ interval n, field A B x = cost n A B := by
  unfold cost
  simp only [← charge_sum, mean_sum, field]

theorem square_split (B : Blend) (f : ℕ → ℝ) (t : ℝ) :
    mean B (fun i => (t - f i)^2) =
      (t - mean B f)^2 + mean B (fun i => (mean B f - f i)^2) := by
  simp only [sub_sq, mean_add, mean_sub, mean_const, mean_mul B (2*t), mean_mul B (2*mean B f)]
  ring

theorem dist_split (n : ℕ) (A : Finset ℕ) (B : Blend) (g : ℕ → ℝ) :
    mean B (fun i => distSq n g (charge A (B.pick i))) =
      distSq n g (field A B) +
      mean B (fun i => distSq n (field A B) (charge A (B.pick i))) := by
  simp only [distSq, mean_sum, ← sum_add_distrib]
  exact sum_congr rfl fun x _ => square_split B (fun i => charge A (B.pick i) x) (g x)

theorem field_fit {n : ℕ} {A : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ A, p.Prime) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (ht : Sampled n A a T e) (hr : RowsBound n A a T e) (hb : Stationary n A T B e) :
    cost n A B + distSq n (charge A a) (field A B) +
      mean B (fun i => distSq n (field A B) (charge A (B.pick i))) ≤
      5*lost n A a + 2*(A.card : ℝ)^2 + 12*e := by
  rw [add_assoc, ← dist_split, cost, ← mean_add]
  exact recover_mean hp hs he ht hr hb

/-- El error por palabra, con los sumandos de redondeo exactos. -/
noncomputable def allowance (n : ℕ) (P A : Finset ℕ) (a : ℕ → ℕ) (r e : ℝ) : ℝ :=
  (2*r-1)*lost n P a + ((P.card : ℝ) + r*A.card)^2 + r^2*(2*(A.card : ℝ)^2 + 12*e)/5

theorem field_scaled {n : ℕ} {P A : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 0 ≤ r) (hw : r*weight A = weight P)
    (ht : Sampled n A a T e) (hq : RowsBound n A a T e) (hb : Stationary n A T B e) :
    distSq n (fun x => r*field A B x) (charge P a) + 6/5*r^2*cost n A B ≤
      6 * allowance n P A a r e := by
  have hh := field_fit (fun p h => hp p (ha h)) hs he ht hq hb
  have hm := mean_nonneg B (f := fun i => distSq n (field A B) (charge A (B.pick i)))
    (fun _ _ => dist_nonneg _ _ _)
  unfold allowance
  linarith only [mul_le_mul_of_nonneg_left hh (sq_nonneg r), mul_nonneg (sq_nonneg r) hm,
    dist_ratio n a hp ha hr hw, dist_chain n (charge P a) (charge A a) (field A B) r]

#print axioms field_sum
#print axioms dist_split
#print axioms field_fit
#print axioms field_scaled
end Erdos688.Recover
