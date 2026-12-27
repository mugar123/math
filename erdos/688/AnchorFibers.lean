import AnchorTranslation
import Mathlib.Algebra.Order.Chebyshev

/-!
# Un coste cuadrático por pareja paga la suma de las discrepancias

No hay multiplicidad oculta. La primera coordenada del recuento es
un conjunto de tres primos, sin marcas ni posición. Se elige una
ordenación por terna. El error cuadrático disponible para cada pareja
ordenada se usa una única vez, sumando sobre su tercera etiqueta.
-/
namespace Erdos688.Anchor
open Finset

/-- El orden se puede elegir arbitrariamente para cada terna, siempre
que se usen sus tres etiquetas una vez. -/
theorem order_edges (L : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    ∃ e : Finset ℕ → ℕ × ℕ × ℕ, Set.InjOn e ↑(edges L P a) ∧
      ∀ T ∈ edges L P a, (e T).1 ∈ P ∧ (e T).2.1 ∈ P ∧ (e T).2.2 ∈ P ∧
        (e T).1 ≠ (e T).2.1 ∧ (e T).1 ≠ (e T).2.2 ∧ (e T).2.1 ≠ (e T).2.2 ∧
        T = {(e T).1, (e T).2.1, (e T).2.2} := by
  have hex : ∀ T : Finset ℕ, ∃ t : ℕ × ℕ × ℕ, T ∈ edges L P a →
      t.1 ∈ P ∧ t.2.1 ∈ P ∧ t.2.2 ∈ P ∧ t.1 ≠ t.2.1 ∧ t.1 ≠ t.2.2 ∧ t.2.1 ≠ t.2.2 ∧
        T = {t.1,t.2.1,t.2.2} := by
    intro T
    by_cases h : T ∈ edges L P a
    · obtain ⟨x,_,hu⟩ := mem_biUnion.mp h
      obtain ⟨hs,hc,_⟩ := mem_triples.mp hu
      have ht : T ⊆ P := hs.trans (filter_subset _ _)
      obtain ⟨p,q,r,hpq,hpr,hqr,heq⟩ := card_eq_three.mp hc
      subst T
      exact ⟨(p,q,r),fun _ => ⟨ht (by simp),ht (by simp),ht (by simp),hpq,hpr,hqr,rfl⟩⟩
    exact ⟨(0,0,0),fun h' => (h h').elim⟩
  choose e he using hex
  refine ⟨e,?_,he⟩
  intro T hT S hS h
  have h₁ := (he T hT).2.2.2.2.2.2
  have h₂ := (he S hS).2.2.2.2.2.2
  rw [h] at h₁
  exact h₁.trans h₂.symm

/-- Acumulación de errores en las ternas incidentes. La hipótesis de varianza
no depende de las ternas que se acabarán usando. -/
theorem square_budget {L : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {V : ℝ}
    (δ : ℕ → ℕ → ℕ → ℝ) (cost : Finset ℕ → ℝ) (hV : 0 ≤ V)
    (hv : ∀ p ∈ P, ∀ q ∈ P, p ≠ q → (∑ r ∈ P, (δ p q r)^2) ≤ V)
    (hcost : ∀ p ∈ P, ∀ q ∈ P, ∀ r ∈ P, p ≠ q → p ≠ r → q ≠ r →
       cost {p,q,r} ≤ |δ p q r|) :
    (∑ T ∈ edges L P a, cost T) ≤
      Real.sqrt (((edges L P a).card : ℝ) * ((P.card : ℝ)^2 * V)) := by
  obtain ⟨e,he,ht⟩ := order_edges L P a
  let f : ℕ × ℕ × ℕ → ℝ := fun z =>
    if z.1 = z.2.1 then 0 else |δ z.1 z.2.1 z.2.2|
  have hfin : (edges L P a).image e ⊆ P ×ˢ (P ×ˢ P) := by
    intro z hz
    obtain ⟨T,hT,rfl⟩ := mem_image.mp hz
    obtain ⟨hp,hq,hr,_⟩ := ht T hT
    exact mem_product.mpr ⟨hp,mem_product.mpr ⟨hq,hr⟩⟩
  have hsum : (∑ T ∈ edges L P a, cost T) ≤ ∑ T ∈ edges L P a, f (e T) := by
    refine sum_le_sum fun T hT => ?_
    obtain ⟨hp,hq,hr,hpq,hpr,hqr,h⟩ := ht T hT
    have hc := hcost _ hp _ hq _ hr hpq hpr hqr
    rw [← h] at hc
    simpa only [f, ite_eq_right hpq] using hc
  have hs : (∑ T ∈ edges L P a, f (e T)^2) ≤ (P.card : ℝ)^2 * V := by
    calc
      _ ≤ ∑ z ∈ P ×ˢ (P ×ˢ P), f z ^ 2 :=
        sum_le_sum_of_injOn (g:=fun z => f z ^ 2) e he hfin
          (fun _ _ => le_rfl) (fun _ _ _ => sq_nonneg _)
      _ = ∑ p ∈ P, ∑ q ∈ P, ∑ r ∈ P, f (p,q,r) ^ 2 := by simp only [sum_product]
      _ ≤ ∑ _p ∈ P, ∑ _q ∈ P, V := by
        refine sum_le_sum fun p hp => sum_le_sum fun q hq => ?_
        by_cases h : p = q
        · simpa only [f, h, ite_true, zero_pow (by decide : 2 ≠ 0), sum_const_zero] using hV
        simpa only [f, ite_eq_right h, sq_abs] using hv p hp q hq h
      _ = _ := by simp only [sum_const, nsmul_eq_mul]; ring
  apply hsum.trans
  apply Real.le_sqrt_of_sq_le
  exact (sq_sum_le_card_mul_sum_sq (s:=edges L P a) (f:=fun T => f (e T))).trans
    (mul_le_mul_of_nonneg_left hs (by positivity))

#print axioms order_edges
#print axioms square_budget

end Erdos688.Anchor
