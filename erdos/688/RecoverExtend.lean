import RecoverField

/-!
# Un perfil global sin consultar la elección oculta

Fijados la muestra y el estado de parada se construye un solo perfil.
Su certificado es válido incluso si no hay perfiles que satisfagan las
consultas. Para la cota superior se cuantifican todos ellos después.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

theorem field_bound {n : ℕ} {P A : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e r m : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 0 ≤ r) (hw : r*weight A = weight P) (hm : 1 ≤ m) (hmr : 5 ≤ 3*m*r)
    (ht : Sampled n A a T e) (hq : RowsBound n A a T e) (hb : Stationary n A T B e) :
    score n P (fun x => r*field A B x) a ≤
      lost n P a + 2*(P.card : ℝ)^2 + 6*m*allowance n P A a r e := by
  have hc := (score_bounds (n := n) (fun x => r*field A B x) a hp
    (fun x _ => mul_nonneg hr (field_nonneg _ _ _))).2
  rw [← mul_sum, field_sum] at hc
  have hd := mul_le_mul_of_nonneg_right hm
    (dist_nonneg n (fun x => r*field A B x) (charge P a))
  have hk := mul_le_mul_of_nonneg_right hmr (mul_nonneg hr (cost_nonneg n A B))
  have hu := mul_le_mul_of_nonneg_left (field_scaled hp ha hs he hr hw ht hq hb)
    ((by norm_num : (0 : ℝ) ≤ 1).trans hm)
  linarith only [hc, hd, hk, hu]

/-- Las condiciones de muestreo se comprueban en A. Los máximos de clase
y la pérdida certificada se refieren a P. -/
theorem recover_extension {n : ℕ} {P A : Finset ℕ} {T : Batch} {B : Blend} {e r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 0 ≤ r) (hw : r*weight A = weight P) (hb : Stationary n A T B e) :
    ∃ b : ℕ → ℕ, Best n P (fun x => r*field A B x) b ∧
      (lost n P b : ℝ) + distSq n (fun x => r*field A B x) (charge P b) ≤
        score n P (fun x => r*field A B x) b ∧
      (∀ a : ℕ → ℕ, score n P (fun x => r*field A B x) b ≤
        score n P (fun x => r*field A B x) a) ∧
      ∀ a : ℕ → ℕ, Sampled n A a T e → RowsBound n A a T e →
        ∀ m : ℝ, 1 ≤ m → 5 ≤ 3*m*r →
          score n P (fun x => r*field A B x) a ≤
            lost n P a + 2*(P.card : ℝ)^2 + 6*m*allowance n P A a r e := by
  obtain ⟨b,hb₁,hb₂,hb₃⟩ := best_certificate (n := n) (g := fun x => r*field A B x)
    hp (fun x _ => mul_nonneg hr (field_nonneg _ _ _))
  exact ⟨b, hb₁, hb₂, hb₃, fun _ ht hq _ hm hmr => field_bound hp ha hs he hr hw hm hmr ht hq hb⟩

/-- El coeficiente 12r−5 ya sirve para r ≥ 5/3. -/
theorem recover_prefix {n : ℕ} {P A : Finset ℕ} {T : Batch} {B : Blend} {e r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hs : weight A ≤ 1) (he : 0 ≤ e)
    (hr : 5 ≤ 3*r) (hw : r*weight A = weight P) (hb : Stationary n A T B e) :
    ∃ b : ℕ → ℕ, Best n P (fun x => r*field A B x) b ∧
      (lost n P b : ℝ) + distSq n (fun x => r*field A B x) (charge P b) ≤
        score n P (fun x => r*field A B x) b ∧
      ∀ a : ℕ → ℕ, Sampled n A a T e → RowsBound n A a T e →
        score n P (fun x => r*field A B x) b ≤
          (12*r-5)*lost n P a + 2*(P.card : ℝ)^2 + 6*((P.card : ℝ) + r*A.card)^2 +
          6/5*r^2*(2*(A.card : ℝ)^2 + 12*e) := by
  obtain ⟨b,hb₁,hb₂,hb₃,hu⟩ := recover_extension hp ha hs he (show 0 ≤ r by linarith only [hr]) hw hb
  refine ⟨b,hb₁,hb₂,fun a ht hq => (hb₃ a).trans ?_⟩
  have h := hu a ht hq 1 le_rfl (by simpa only [mul_one] using hr)
  unfold allowance at h
  linarith only [h]

#print axioms field_bound
#print axioms recover_extension
#print axioms recover_prefix
end Erdos688.Recover
