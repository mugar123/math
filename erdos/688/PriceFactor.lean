import PriceStop

/-!
# Garantía de recuperación con constante 39/25

Cualquier redondeo que no aumente la pérdida media comparte la misma
garantía. También existe una selección de un índice por la pérdida de
los perfiles de la mezcla, sin consultar el perfil oculto.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

theorem rounded_bound {n : ℕ} {P : Finset ℕ} {a b : ℕ → ℕ} {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (ht : Sample n P a T e) (hb : Stopped n P T B e)
    (hl : (lost n P b : ℝ) ≤ cost n P B) :
    (lost n P b : ℝ) ≤ 39/25*lost n P a + 4*e + (P.card : ℝ)*(P.card-1) :=
  hl.trans (stopped_mean hp hs he ht hb)

/-- Elección de un índice de pérdida mínima, simultánea en todos los
perfiles que cumplen el muestreo frente a las mismas dos listas. -/
theorem recover_price {n : ℕ} {P : Finset ℕ} {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (hb : Stopped n P T B e) :
    ∃ i ∈ B.ids, (∀ j ∈ B.ids, lost n P (B.pick i) ≤ lost n P (B.pick j)) ∧
      (lost n P (B.pick i) : ℝ) ≤ cost n P B ∧
      ∀ a : ℕ → ℕ, Sample n P a T e →
        (lost n P (B.pick i) : ℝ) ≤ 39/25*lost n P a + 4*e + (P.card : ℝ)*(P.card-1) := by
  obtain ⟨j,hj,hk⟩ := member_le_mean B fun j => (lost n P (B.pick j) : ℝ)
  obtain ⟨i,hi,hu⟩ := exists_min_image B.ids (fun i => lost n P (B.pick i)) ⟨j,hj⟩
  have hl : (lost n P (B.pick i) : ℝ) ≤ cost n P B :=
    le_trans (Nat.cast_le.mpr (hu j hj)) hk
  exact ⟨i,hi,hu,hl,fun _ ht => rounded_bound hp hs he ht hb hl⟩

/-- La implicación desde una familia que alcanza todos los perfiles
usa por separado la existencia de una muestra y el estado de parada. -/
theorem dictionary {ι : Type} {n : ℕ} {P : Finset ℕ} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (T : ι → Batch) (B : ι → Blend) (out : ι → ℕ → ℕ)
    (hall : ∀ a : ℕ → ℕ, ∃ i, Sample n P a (T i) e)
    (hb : ∀ i, Stopped n P (T i) (B i) e)
    (hl : ∀ i, (lost n P (out i) : ℝ) ≤ cost n P (B i)) :
    ∀ a : ℕ → ℕ, ∃ i, (lost n P (out i) : ℝ) ≤
      39/25*lost n P a + 4*e + (P.card : ℝ)*(P.card-1) := by
  intro a
  obtain ⟨i,hi⟩ := hall a
  exact ⟨i, rounded_bound hp hs he hi (hb i) (hl i)⟩

#print axioms rounded_bound
#print axioms recover_price
#print axioms dictionary
end Erdos688.Price
