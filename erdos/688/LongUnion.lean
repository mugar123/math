import ProgressionBlocks
import KatzTen

/-!
# Uniones de clases de residuos con progresiones de cinco y diez términos

Los módulos de (Q, 2Q] dan pasos de cinco términos en cada bloque de
longitud 10 Q y de diez términos en cada bloque de 20 Q. La cota es incondicional y uniforme en los residuos.
-/

open Filter
namespace Erdos688.Local
open Finset

theorem five_terms : Projection 5 4 7 := by
  intro D A h
  apply AP.projection_five
  intro d hd
  obtain ⟨x,hx⟩ := h d hd
  exact ⟨x, by simpa using hx 0 (by decide), hx 2 (by decide), hx 3 (by decide),
    hx 4 (by decide)⟩

theorem eventual_five_explicit :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ,
      (L:ℝ)^((19:ℝ)/28) / (20 * (2 * Real.log L)^((4:ℝ)/7)) ≤
        ((target L b).card:ℝ) := by
  convert projected_explicit (by decide) (by decide) five_terms using 1
  norm_num

theorem eventual_five_power {a : ℝ} (ha : a < 19/28) :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ, (L:ℝ)^a ≤ ((target L b).card:ℝ) :=
  projected_power (by decide) (by decide) (by decide) five_terms (by norm_num; linarith)

theorem ten_terms : Projection 10 7 12 := AP.projection_ten

theorem eventual_ten_explicit :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ,
      (L:ℝ)^((11:ℝ)/16) / (40 * (2 * Real.log L)^((7:ℝ)/12)) ≤
        ((target L b).card:ℝ) := by
  convert projected_explicit (by decide) (by decide) ten_terms using 1
  norm_num

theorem eventual_ten_power {a : ℝ} (ha : a < 11/16) :
    ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ, (L:ℝ)^a ≤ ((target L b).card:ℝ) :=
  projected_power (by decide) (by decide) (by decide) ten_terms (by norm_num; linarith)

#print axioms ten_terms
#print axioms eventual_ten_explicit
#print axioms eventual_ten_power
#print axioms five_terms
#print axioms eventual_five_explicit
#print axioms eventual_five_power
end Erdos688.Local
