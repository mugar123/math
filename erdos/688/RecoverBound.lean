import RecoverRows

/-!
# Factor cinco en la recuperación de la pérdida

La comparación se hace con todos los vértices de una mezcla y da también
un control cuadrático. Las dos consultas de la muestra y el estado de
parada son hipótesis finitas explícitas.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

theorem charge_nonneg (P : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) :
    0 ≤ charge P a x := Nat.cast_nonneg _

theorem score_charge (n : ℕ) (P : Finset ℕ) (a b : ℕ → ℕ) :
    score n P (charge P a) b = center n P + (P.card : ℝ)^2 +
      together n P P a + lost n P a - 2*pay n P (charge P a) b := by
  unfold score
  rw [charge_sum]
  linarith only [charge_sq n P a]

theorem mean_score {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (ht : Sampled n P a T e) (hr : RowsBound n P a T e) (hb : Stationary n P T B e) :
    mean B (fun i => score n P (charge P a) (B.pick i)) ≤
      5*lost n P a + 2*(P.card : ℝ)^2 + 12*e := by
  simp only [score_charge]
  rw [mean_sub, mean_const, mean_mul]
  have hc := (abs_le.mp (center_error (n := n) a hp)).1
  linarith only [hc, mean_pay_lower hp hs he ht hr hb]

theorem recover_mean {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (ht : Sampled n P a T e) (hr : RowsBound n P a T e) (hb : Stationary n P T B e) :
    mean B (fun i => (lost n P (B.pick i) : ℝ) +
      distSq n (charge P a) (charge P (B.pick i))) ≤
      5*lost n P a + 2*(P.card : ℝ)^2 + 12*e := by
  refine le_trans ?_ (mean_score hp hs he ht hr hb)
  exact mean_mono B fun i _ =>
    (score_bounds _ (B.pick i) hp (fun x _ => charge_nonneg P a x)).1

/-- Existe un vértice bueno en los dos sentidos a la vez. -/
theorem recover_member {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (ht : Sampled n P a T e) (hr : RowsBound n P a T e) (hb : Stationary n P T B e) :
    ∃ i ∈ B.ids, (lost n P (B.pick i) : ℝ) + distSq n (charge P a) (charge P (B.pick i)) ≤
      5*lost n P a + 2*(P.card : ℝ)^2 + 12*e := by
  obtain ⟨i,hi,hu⟩ := member_le_mean B fun i =>
    (lost n P (B.pick i) : ℝ) + distSq n (charge P a) (charge P (B.pick i))
  exact ⟨i,hi,hu.trans (recover_mean hp hs he ht hr hb)⟩

/-- Se elige el perfil de menor pérdida sin consultar el perfil oculto a.
La selección vale para todos los perfiles que cumplen las consultas. -/
theorem recover_five {n : ℕ} {P : Finset ℕ} {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (hb : Stationary n P T B e) :
    ∃ i ∈ B.ids, (∀ j ∈ B.ids, lost n P (B.pick i) ≤ lost n P (B.pick j)) ∧
      ∀ a : ℕ → ℕ, Sampled n P a T e → RowsBound n P a T e →
        (lost n P (B.pick i) : ℝ) ≤ 5*lost n P a + 2*(P.card : ℝ)^2 + 12*e := by
  obtain ⟨_,hi,_⟩ := member_le_mean B fun _ => 0
  obtain ⟨i,hi,hu⟩ := exists_min_image B.ids (fun j => lost n P (B.pick j)) ⟨_,hi⟩
  refine ⟨i, hi, hu, fun a ht hr => ?_⟩
  obtain ⟨j,hj,h⟩ := recover_member hp hs he ht hr hb
  exact le_trans (Nat.cast_le.mpr (hu j hj))
    (le_trans (le_add_of_nonneg_right (dist_nonneg _ _ _)) h)

#print axioms score_charge
#print axioms mean_score
#print axioms recover_mean
#print axioms recover_member
#print axioms recover_five
end Erdos688.Recover
