import Fractional
import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Topology.Order.Compact
import Mathlib.Analysis.Convex.Topology

/-!
# Un compacto de distribuciones

En las coordenadas no utilizadas basta imponer el intervalo unidad.
Al separar solo necesitamos que el compacto contenga todas las elecciones
puras y que toda distribución del compacto sea admisible.
-/

namespace Erdos688.Fractional
open Finset Weighted

def box (P : Finset ℕ) : Set (ℕ → ℕ → ℝ) :=
  Set.Icc (0 : ℕ → ℕ → ℝ) 1 ∩ {μ | ∀ p ∈ P, ∑ a ∈ range p, μ p a = 1}

theorem box_single {P : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) (a : ℕ → ℕ) :
    single a ∈ box P := by
  refine ⟨⟨?_, ?_⟩, (single_valid a pos).total⟩
  · intro p b
    change 0 ≤ single a p b
    unfold single
    split <;> simp
  · intro p b
    change single a p b ≤ 1
    unfold single
    split <;> simp

theorem box_valid {P : Finset ℕ} (pos : ∀ p ∈ P, 0 < p)
    {μ : ℕ → ℕ → ℝ} (h : μ ∈ box P) : Mixture P μ :=
  ⟨pos, fun p _ a _ => h.1.1 p a, h.2⟩

theorem box_compact (P : Finset ℕ) : IsCompact (box P) := by
  unfold box
  refine isCompact_Icc.inter_right ?_
  simp only [Set.ofPred_forall]
  refine isClosed_iInter fun p => isClosed_iInter fun _ => ?_
  exact isClosed_eq (continuous_finsetSum _ fun a _ =>
    (continuous_apply a).comp (continuous_apply p)) continuous_const

theorem box_convex (P : Finset ℕ) : Convex ℝ (box P) := by
  intro μ hμ ν hν a b ha hb hab
  refine ⟨(convex_Icc _ _ hμ.1 hν.1 ha hb hab), ?_⟩
  intro p hp
  change ∑ j ∈ range p, (a * μ p j + b * ν p j) = 1
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, hμ.2 p hp, hν.2 p hp, mul_one, mul_one, hab]

#print axioms box_single
#print axioms box_valid
#print axioms box_compact
#print axioms box_convex

end Erdos688.Fractional
