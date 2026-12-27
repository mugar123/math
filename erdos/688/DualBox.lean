import DualSpace

/-!
# Separación de los grados y los niveles exigidos

La separación es estricta gracias a la compacidad de la imagen. Se usa el
subtipo finito de posiciones. No hay hipótesis de densidad.
-/

namespace Erdos688.Fractional
open Finset Weighted

noncomputable def points (P X : Finset ℕ) (μ : ℕ → ℕ → ℝ) : X → ℝ :=
  fun i => load P μ i

noncomputable def loads (P X : Finset ℕ) : Set (X → ℝ) :=
  points P X '' box P

theorem loads_compact (P X : Finset ℕ) : IsCompact (loads P X) := by
  refine (box_compact P).image (continuous_pi fun x => ?_)
  exact continuous_finsetSum _ fun p _ =>
    (continuous_apply ((x:ℕ) % p)).comp (continuous_apply p)

theorem loads_convex (P X : Finset ℕ) : Convex ℝ (loads P X) := by
  rintro _ ⟨μ,hμ,rfl⟩ _ ⟨ν,hν,rfl⟩ a b ha hb hab
  refine ⟨a • μ + b • ν, box_convex P hμ hν ha hb hab, ?_⟩
  ext i
  simp only [points, load, Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib, mul_sum]

theorem separated {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) {t : ℝ}
    (h : ¬ Feasible P X t) :
    ∃ (f : StrongDual ℝ (X → ℝ)) (m : ℝ),
      (∀ μ ∈ box P, f (points P X μ) < m) ∧
      ∀ y : X → ℝ, (∀ i, t ≤ y i) → m < f y := by
  let c : X → ℝ := fun _ => t
  have hd : Disjoint (loads P X) (Set.Ici c) := by
    refine Set.disjoint_left.mpr ?_
    rintro _ ⟨μ,hμ,rfl⟩ hc
    exact h ⟨μ, box_valid pos hμ, fun x hx => hc ⟨x,hx⟩⟩
  obtain ⟨f,u,v,hu,huv,hv⟩ := geometric_hahn_banach_compact_closed
    (loads_convex P X) (loads_compact P X) (convex_Ici c) isClosed_Ici hd
  exact ⟨f,u,fun μ hμ => hu _ ⟨μ,hμ,rfl⟩,fun y hy => huv.trans (hv y hy)⟩

#print axioms loads_compact
#print axioms loads_convex
#print axioms separated

end Erdos688.Fractional
