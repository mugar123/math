import RecoverDeficit

/-!
# Certificar con la suma de déficits

Cuando la masa total es al menos el doble de la masa de entrenamiento,
se puede omitir la norma y el coste medio del criterio escalar. La cota
superior de la pérdida no exige muestreo ni parada, ni siquiera A ⊆ P.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

theorem dist_zero (n : ℕ) (g : ℕ → ℝ) :
    distSq n (fun _ => 0) g = ∑ x ∈ interval n, (g x)^2 := by
  simp only [distSq, zero_sub, neg_sq]

theorem field_energy {A : Finset ℕ} (n : ℕ) (B : Blend)
    (ha : ∀ p ∈ A, p.Prime) :
    (∑ x ∈ interval n, (field A B x)^2) + cost n A B +
      mean B (fun i => distSq n (field A B) (charge A (B.pick i))) ≤
      center n A + (A.card : ℝ)^2 := by
  have he := dist_split n A B (fun _ => 0)
  rw [dist_zero] at he
  rw [add_right_comm, ← he, cost, ← mean_add]
  conv_rhs => rw [← mean_const B (center n A + (A.card : ℝ)^2)]
  apply mean_mono B
  intro i _
  rw [dist_zero, charge_sq]
  linarith only [(abs_le.mp (center_error (n := n) (B.pick i) ha)).2]

theorem deficit_reverse {P A : Finset ℕ} (n : ℕ) (B : Blend) (a : ℕ → ℕ) {r : ℝ}
    (ha : ∀ q ∈ A, q.Prime) (hw : r*weight A = weight P) :
    score n P (fun x => r*field A B x) a +
      r*(r-2)*cost n A B + r^2*(mean B (fun i => distSq n (field A B) (charge A (B.pick i)))) +
      (n : ℝ)*(Sync.diag P + r^2*Sync.diag A) ≤
      2*(∑ p ∈ P, deficit n P A B r p (a p)) + ((P.card : ℝ)-r*A.card)^2 := by
  have hu := mul_le_mul_of_nonneg_left (field_energy n B ha) (sq_nonneg r)
  rw [deficit_sum, score, ← mul_sum, field_sum]
  simp only [mul_pow, ← mul_sum, center, ← hw] at hu ⊢
  linarith only [hu]

/-- Las etiquetas del conjunto de prueba P pueden ser todas nuevas.
El certificado se aplica a cualquier elección, incluso sin maximizar. -/
theorem deficit_certificate {P A : Finset ℕ} (n : ℕ) (B : Blend) (a : ℕ → ℕ) {r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : ∀ q ∈ A, q.Prime)
    (hr : 2 ≤ r) (hw : r*weight A = weight P) :
    (lost n P a : ℝ) + distSq n (fun x => r*field A B x) (charge P a) +
      r*(r-2)*cost n A B ≤
      2*(∑ p ∈ P, deficit n P A B r p (a p)) + ((P.card : ℝ)-r*A.card)^2 := by
  have hr₀ : 0 ≤ r := by linarith only [hr]
  have hc := (score_bounds (n := n) (fun x => r*field A B x) a hp
    (fun x _ => mul_nonneg hr₀ (field_nonneg _ _ _))).1
  have h₂ : 0 ≤ Sync.diag P := sum_nonneg fun _ _ => sq_nonneg _
  have h₃ : 0 ≤ Sync.diag A := sum_nonneg fun _ _ => sq_nonneg _
  have h₄ : 0 ≤ (n : ℝ)*(Sync.diag P + r^2*Sync.diag A) := by positivity
  have hm := mean_nonneg B (f := fun i => distSq n (field A B) (charge A (B.pick i)))
    (fun _ _ => dist_nonneg _ _ _)
  linarith only [deficit_reverse n B a ha hw, hc, h₄, mul_nonneg (sq_nonneg r) hm]

/-- En la dirección inversa solo se usan las consultas en A y la parada.
La salida simultánea minimiza también cada déficit por separado. -/
theorem deficit_criterion {n : ℕ} {P A : Finset ℕ} {T : Batch} {B : Blend} {e r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 2 ≤ r) (hw : r*weight A = weight P) (hb : Stationary n A T B e) :
    ∃ b : ℕ → ℕ, Best n P (fun x => r*field A B x) b ∧
      (∀ p ∈ P, ∀ z : ℕ, 0 ≤ deficit n P A B r p (b p) ∧
        deficit n P A B r p (b p) ≤ deficit n P A B r p z) ∧
      (lost n P b : ℝ) + distSq n (fun x => r*field A B x) (charge P b) +
        r*(r-2)*cost n A B ≤
        2*(∑ p ∈ P, deficit n P A B r p (b p)) + ((P.card : ℝ)-r*A.card)^2 ∧
      ∀ a : ℕ → ℕ, Sampled n A a T e → RowsBound n A a T e →
        (∑ p ∈ P, deficit n P A B r p (b p)) ≤ 7/2 * margin n P A a r e := by
  obtain ⟨b,hb₁⟩ := best_exists n (fun x => r*field A B x) (fun p h => (hp p h).pos)
  have ha₁ : ∀ p ∈ A, p.Prime := fun p h => hp p (ha h)
  have hm (p : ℕ) (h : p ∈ P) (z : ℕ) : deficit n P A B r p (b p) ≤
      deficit n P A B r p z := by
    have hu := (hb₁ p h).2 (z % p) (Nat.mod_lt _ (hp p h).pos)
    rw [gain_reduce] at hu
    exact sub_le_sub_left hu _
  refine ⟨b, hb₁, fun p h z => ⟨?_, hm p h z⟩, deficit_certificate n B b hp ha₁ hr hw,
    fun a ht hq => (sum_le_sum (fun p h => hm p h (a p))).trans ?_⟩
  · exact deficit_nonneg n B (b p) ha₁ (hp p h) (by linarith only [hr]) hw
  · exact deficit_bound hp ha hs he (by linarith only [hr]) hw ht hq hb

#print axioms field_energy
#print axioms deficit_reverse
#print axioms deficit_certificate
#print axioms deficit_criterion
end Erdos688.Recover
