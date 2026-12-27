import OverlapMoment

/-!
# Puntuación de un perfil frente a un exceso propuesto

En B-190 se trabaja con medias. Aquí se multiplican todas las cantidades
por el tamaño del intervalo. Al centrar exactamente las parejas distintas
se conserva la diagonal y el error del resto chino es solo |P|².
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

/-- Centro de los recuentos, incluyendo la corrección por la diagonal. -/
noncomputable def center (n : ℕ) (P : Finset ℕ) : ℝ :=
  (n : ℝ) * (weight P * weight P - Sync.diag P)

/-- Distancia cuadrática sin dividir por el tamaño del intervalo. -/
noncomputable def distSq (n : ℕ) (g f : ℕ → ℝ) : ℝ :=
  ∑ x ∈ interval n, (g x - f x)^2

/-- Parte lineal que depende de la elección de las clases. -/
noncomputable def pay (n : ℕ) (P : Finset ℕ) (g : ℕ → ℝ) (a : ℕ → ℕ) : ℝ :=
  ∑ x ∈ interval n, g x * degree P a x

/-- Mayorante finito de la pérdida. -/
noncomputable def score (n : ℕ) (P : Finset ℕ) (g : ℕ → ℝ) (a : ℕ → ℕ) : ℝ :=
  center n P + (P.card : ℝ)^2 + (∑ x ∈ interval n, (g x)^2) +
    2 * (∑ x ∈ interval n, g x) - 2 * pay n P g a

theorem charge_sum (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    ∑ x ∈ interval n, charge P a x = (lost n P a : ℝ) := by
  simp only [lost, interval, charge, Nat.cast_sum]

theorem center_error {n : ℕ} {P : Finset ℕ} (a : ℕ → ℕ)
    (hp : ∀ p ∈ P, p.Prime) :
    |together n P P a - center n P| ≤ (P.card : ℝ)^2 := by
  simpa only [inter_self, center, sq] using together_round n P P a hp hp

theorem charge_sq (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    (∑ x ∈ interval n, (charge P a x)^2) + lost n P a = together n P P a := by
  rw [← charge_sum, ← sum_add_distrib, together, inter_self]
  apply sum_congr rfl
  intro x _
  unfold charge
  cases degree P a x with
  | zero => norm_num
  | succ d => rw [Nat.succ_sub_one, Nat.cast_succ]; ring

theorem dist_nonneg (n : ℕ) (g f : ℕ → ℝ) : 0 ≤ distSq n g f :=
  sum_nonneg fun _ _ => sq_nonneg _

theorem point_score (d : ℕ) (y : ℝ) :
    y^2 + 2*y - 2*(y*d) + (↑(d-1) : ℝ)^2 =
      (y - (↑(d-1) : ℝ))^2 + 2*(if d = 0 then y else 0) := by
  cases d with
  | zero => norm_num
  | succ d => simp only [Nat.succ_ne_zero, ite_false, Nat.succ_sub_one, Nat.cast_succ]; ring

theorem score_identity (n : ℕ) (P : Finset ℕ) (g : ℕ → ℝ) (a : ℕ → ℕ) :
    score n P g a - lost n P a =
      center n P + (P.card : ℝ)^2 - together n P P a +
      distSq n g (charge P a) +
      2 * ∑ x ∈ interval n, if degree P a x = 0 then g x else 0 := by
  have he := sum_congr (s₁ := interval n) (s₂ := interval n) rfl
    (fun x _ => point_score (degree P a x) (g x))
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum] at he
  unfold score pay distSq
  rw [← charge_sq]
  unfold charge
  linarith only [he]

theorem score_bounds {n : ℕ} {P : Finset ℕ} (g : ℕ → ℝ) (a : ℕ → ℕ)
    (hp : ∀ p ∈ P, p.Prime) (hg : ∀ x ∈ interval n, 0 ≤ g x) :
    (lost n P a : ℝ) + distSq n g (charge P a) ≤ score n P g a ∧
    score n P g a ≤ lost n P a + 2 * (P.card : ℝ)^2 + distSq n g (charge P a) +
      2 * ∑ x ∈ interval n, g x := by
  have h := abs_le.mp (center_error (n := n) a hp)
  have he := score_identity n P g a
  have h₀ : 0 ≤ ∑ x ∈ interval n, if degree P a x = 0 then g x else 0 :=
    sum_nonneg fun x hx => by split <;> first | exact hg x hx | exact le_rfl
  have h₁ : (∑ x ∈ interval n, if degree P a x = 0 then g x else 0) ≤
      ∑ x ∈ interval n, g x :=
    sum_le_sum fun x hx => by split <;> first | exact hg x hx | exact le_rfl
  constructor <;> linarith only [h.1, h.2, he, h₀, h₁]

#print axioms score_identity
#print axioms score_bounds
end Erdos688.Recover
