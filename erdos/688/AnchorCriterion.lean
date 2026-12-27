import AnchorPair

/-!
# Un criterio finito para encontrar una subfamilia que supera el tope de ternas

El margen final solo usa tamaños, masa recíproca, diagonal y una
cota de pérdida para el perfil libre. El único insumo sobre combinaciones
de indicadores periódicos es la desigualdad cuadrática del enunciado.
-/
namespace Erdos688.Anchor
open Finset PrimeBridge Redundancy Energy

noncomputable def lowerCount (n H : ℕ) (P : Finset ℕ) (W : ℝ) :=
  (n:ℝ) * (Sync.weight P ^ 2 - Sync.diag P) / 2 -
    (H:ℝ) * Sync.weight P ^ 2 / 2 - 3 * (P.card : ℝ)^2 / 2 - W

noncomputable def upperCount (n : ℕ) (P : Finset ℕ) :=
  (n:ℝ) * Sync.weight P ^ 2 / 2 + (P.card : ℝ)^2 / 2

theorem finite_edges {P : Finset ℕ} {n : ℕ} {a : ℕ → ℕ} {W : ℝ}
    (H : ℕ) (hP : ∀ p ∈ P, Admissible n p) (hw : (lost n P a : ℝ) ≤ W) :
    lowerCount n H P W ≤ ((edges (n-H) P a).card : ℝ) ∧
      ((edges (n-H) P a).card : ℝ) ≤ upperCount n P := by
  obtain ⟨hl,hu⟩ := abs_le.mp (edges_round hP a)
  have he := edges_trim hP a H
  have ha : ((edges (n-H) P a).card : ℝ) ≤ (edges n P a).card := by
    rw [← edges_cut hP a H, Nat.cast_add]
    exact le_add_of_nonneg_right (by positivity)
  have hd : 0 ≤ Sync.diag P := sum_nonneg fun _ _ => sq_nonneg _
  have hn := mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) hd
  constructor
  · unfold lowerCount
    linarith only [hl,he,hw]
  · unfold upperCount
    linarith only [ha,hu,hn,Nat.cast_nonneg (α:=ℝ) (lost n P a)]

/-- Las densidades y el máximo de los tamaños determinan ambas cotas
para todas las parejas. -/
theorem finite_pair {P : Finset ℕ} {M : ℕ → Finset ℕ} {b₀ b₁ Z : ℝ}
    (H : ℕ) (a : ℕ → ℕ) (hb : 0 ≤ b₀)
    (hp : ∀ p ∈ P, p.Prime) (hm : ∀ p ∈ P, ∀ z ∈ M p, z < p)
    (hd : ∀ p ∈ P, b₀ ≤ density M p ∧ density M p ≤ b₁ ∧ ((M p).card : ℝ) ≤ Z) :
    ∀ p ∈ P, ∀ q ∈ P, p ≠ q →
       H * b₀^2 - Z^2 ≤ pairTotal H a M p q ∧
       pairTotal H a M p q ≤ H * b₁^2 + Z^2 := by
  intro p h₁ q h₂ hne
  obtain ⟨he,hf⟩ := abs_le.mp (pair_round H a M (hp _ h₁) (hp _ h₂) hne (hm _ h₁) (hm _ h₂))
  obtain ⟨dp,ep,zp⟩ := hd _ h₁
  obtain ⟨dq,eq,zq⟩ := hd _ h₂
  have hz : ((M p).card : ℝ) * (M q).card ≤ Z^2 := by
    rw [pow_two]
    exact mul_le_mul zp zq (by positivity) ((Nat.cast_nonneg _).trans zp)
  have hl := mul_le_mul_of_nonneg_left (mul_le_mul dp dq hb (hb.trans dp))
    (Nat.cast_nonneg (α:=ℝ) H)
  have hu := mul_le_mul_of_nonneg_left (mul_le_mul ep eq (hb.trans dq) ((hb.trans dp).trans ep))
    (Nat.cast_nonneg (α:=ℝ) H)
  constructor <;> linarith only [he,hf,hz,hl,hu]

theorem target_le {P : Finset ℕ} {θ : ℕ → ℝ} {b : ℝ} (hd : ∀ p ∈ P, θ p ≤ b) :
    target P θ ≤ b * Sync.weight P := by
  rw [target, Sync.weight, mul_sum]
  refine sum_le_sum fun p hp => ?_
  rw [mul_comm b]
  exact mul_le_mul_of_nonneg_left (hd _ hp) (by positivity)

/-- Test numérico sin variables de incidencia, salvo la cota libre W. -/
def Margin (n H : ℕ) (P : Finset ℕ) (W D c K b₀ b₁ Z : ℝ) : Prop :=
  (H:ℝ) * (K + (P.card : ℝ)^2) + (n:ℝ)/2 * c^2 * (D * Sync.diag P) +
      Real.sqrt (upperCount n P * ((P.card : ℝ)^2 * (D * (H * b₁^2 + Z^2)))) <
    lowerCount n H P W * ((H * b₀^2 - Z^2) * b₀)

/-- Resultado finito para el perfil trasladado exactamente en la orientación
(a p + h) % p. La conclusión incluye el recuento en Icc 1 n completo. -/
theorem finite_shift {n H : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {M : ℕ → Finset ℕ}
    {W D c m K b₀ b₁ Z : ℝ} (hP : ∀ p ∈ P, Admissible n p)
    (hm : ∀ p ∈ P, ∀ z ∈ M p, z < p)
    (hd : ∀ p ∈ P, b₀ ≤ density M p ∧ density M p ≤ b₁ ∧ ((M p).card : ℝ) ≤ Z)
    (hw : (lost n P a : ℝ) ≤ W) (hb : 0 ≤ b₀) (hD : 0 ≤ D)
    (hc : 1 ≤ c) (hK : 0 ≤ K) (hL : Z^2 ≤ H * b₀^2)
    (hgap : c * (b₁ * Sync.weight P) ≤ (c-1)*m)
    (hq : QuadraticBound H P (centered a M (density M)) D)
    (hmargin : Margin n H P W D c K b₀ b₁ Z) :
    ∃ h < H, ∃ A : Finset ℕ, A ⊆ P ∧ Sync.weight A ≤ m ∧
      (∀ p ∈ A, (a p + h) % p ∈ M p) ∧
      K < ∑ x ∈ Icc 1 n, (B (degree A (translate a h) x) : ℝ) := by
  have hp : ∀ p ∈ P, p.Prime := fun p h => (prime_iff_isPrime p).mpr (hP _ h).1
  obtain ⟨hl,hu⟩ := finite_edges H hP hw
  have h₀ := sub_nonneg.mpr hL
  have h₁ : 0 ≤ (H:ℝ) * b₁^2 + Z^2 := by positivity
  have hg := (mul_le_mul_of_nonneg_left
    (target_le (θ:=density M) (P:=P) (b:=b₁) (fun p h => (hd p h).2.1))
    (show 0 ≤ c by linarith only [hc])).trans hgap
  have hr := Real.sqrt_le_sqrt (mul_le_mul_of_nonneg_right hu
    (mul_nonneg (sq_nonneg (P.card : ℝ)) (mul_nonneg hD h₁)))
  have ht := mul_le_mul_of_nonneg_right hl (mul_nonneg h₀ hb)
  unfold Margin at hmargin
  have hs := (lt_of_le_of_lt (add_le_add le_rfl hr) hmargin).trans_le ht
  obtain ⟨h,hh,hs',hv⟩ := select_shift hp hD h₀ h₁ hb hc hK hg
    (fun p h => (hd p h).1) (finite_pair H a hb hp hm hd) hq hs
  exact ⟨h,hh,accepted P a M h, filter_subset _ _,hs',fun _ h => (mem_filter.mp h).2,hv⟩

#print axioms finite_edges
#print axioms finite_pair
#print axioms target_le
#print axioms finite_shift

end Erdos688.Anchor
