import RecoverExtend

/-!
# Un techo aritmético para cada clase

En un vértice de la mezcla se quita la etiqueta del primo que se consulta,
si aparece. Lo que queda acota el exceso desde arriba con independencia
del residuo consultado. El resto chino da entonces una cota por clase.
La idea de usar el complemento procede de la revisión de B-190.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

theorem charge_erase (A : Finset ℕ) (b : ℕ → ℕ) (x p : ℕ) :
    charge A b x ≤ (degree (A.erase p) b x : ℝ) := by
  unfold charge degree
  apply Nat.cast_le.mpr
  rw [filter_erase]
  by_cases h : p ∈ A.filter (fun q => b q % q = x % q)
  · rw [card_erase_of_mem h]
  · rw [erase_eq_of_notMem h]
    exact Nat.sub_le _ _

theorem gain_ceiling {A : Finset ℕ} (n : ℕ) (b : ℕ → ℕ) {p : ℕ} (z : ℕ)
    (ha : ∀ q ∈ A, q.Prime) (hp : p.Prime) :
    gain n (charge A b) p z ≤ (n : ℝ) * (p : ℝ)⁻¹ * weight A + A.card := by
  let c := Function.update b p z
  have hpz : c p = z := Function.update_self _ _ _
  have top (x : ℕ) :
      charge A b x * (if z%p = x%p then (1:ℝ) else 0) ≤
        ∑ q ∈ A, off (hit c x) p q := by
    have hand : (∑ q ∈ A, off (hit c x) p q) =
        (degree (A.erase p) b x : ℝ) * (if z%p = x%p then (1:ℝ) else 0) := by
      rw [← hit_sum, sum_mul]
      have hzero : (∑ q ∈ A, off (hit c x) p q) =
          ∑ q ∈ A.erase p, off (hit c x) p q := by
        by_cases h : p ∈ A
        · rw [← add_sum_erase _ _ h]
          simp only [off, ite_true, zero_add]
        · rw [erase_eq_of_notMem h]
      rw [hzero]
      apply sum_congr rfl
      intro q hq
      have hne := (mem_erase.mp hq).1
      have hqz : c q = b q := Function.update_of_ne hne _ _
      simp only [off, ite_eq_right (Ne.symm hne), hit, hpz, hqz, mul_comm]
    rw [hand]
    exact mul_le_mul_of_nonneg_right (charge_erase A b x p) (by split <;> norm_num)
  refine (sum_le_sum (s := interval n) (fun x _ => top x)).trans ?_
  rw [sum_comm]
  unfold weight
  rw [mul_sum]
  have hcard : (A.card : ℝ) = ∑ _q ∈ A, (1:ℝ) := by simp
  rw [hcard, ← sum_add_distrib]
  apply sum_le_sum
  intro q hq
  have hu := (abs_le.mp (off_row n c p q hp (ha q hq))).2
  by_cases hn : p=q
  · simp only [off, hn, ite_true, sum_const_zero]
    positivity
  · simp only [off, ite_eq_right hn] at hu ⊢
    linarith only [hu]

/-- Déficit frente al techo. Solo la primera etiqueta del sumatorio, p,
se elige en P. Las clases de entrenamiento vienen de A. -/
noncomputable def deficit (n : ℕ) (P A : Finset ℕ) (B : Blend) (r : ℝ) (p z : ℕ) : ℝ :=
  (n : ℝ) * weight P * (p : ℝ)⁻¹ + r*A.card - gain n (fun x => r*field A B x) p z

theorem deficit_nonneg {P A : Finset ℕ} (n : ℕ) (B : Blend) {r : ℝ} {p : ℕ} (z : ℕ)
    (ha : ∀ q ∈ A, q.Prime) (hp : p.Prime) (hr : 0 ≤ r) (hw : r*weight A = weight P) :
    0 ≤ deficit n P A B r p z := by
  have hu : mean B (fun i => gain n (charge A (B.pick i)) p z) ≤
      mean B (fun _ => (n : ℝ) * (p : ℝ)⁻¹ * weight A + A.card) :=
    mean_mono B fun _ _ => gain_ceiling n _ z ha hp
  rw [mean_const] at hu
  have he : gain n (fun x => r*field A B x) p z =
      r * mean B (fun i => gain n (charge A (B.pick i)) p z) := by
    simp only [gain, field, mean, mul_sum]
    rw [sum_comm]
    simp only [sum_mul, mul_assoc]
  unfold deficit
  rw [he, ← hw]
  linarith only [mul_le_mul_of_nonneg_left hu hr]

theorem deficit_sum (n : ℕ) (P A : Finset ℕ) (B : Blend) (r : ℝ) (a : ℕ → ℕ) :
    (∑ p ∈ P, deficit n P A B r p (a p)) =
      (n : ℝ)*(weight P * weight P) + P.card * (r*A.card) -
      pay n P (fun x => r*field A B x) a := by
  simp only [deficit, sum_sub_distrib, sum_add_distrib, sum_const, nsmul_eq_mul,
    ← mul_sum, ← pay_split, weight, mul_assoc]

#print axioms charge_erase
#print axioms gain_ceiling
#print axioms deficit_nonneg
#print axioms deficit_sum
end Erdos688.Recover
