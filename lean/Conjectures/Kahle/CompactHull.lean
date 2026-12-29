import Mathlib.Analysis.Convex.Caratheodory
import Mathlib.Analysis.Convex.Topology
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional

/-! Compactness of the attainable information matrices. Carathéodory bounds
the number of points, so we take a finite union of compact images, one for
each possible number of points. -/

namespace Kahle.Optimal
open Set

/-- Approximate designs on a finite space have nonnegative masses summing to one. -/
def weights (X : Type*) [Fintype X] : Set (X → ℝ) :=
  {w | (∀ x, 0 ≤ w x) ∧ ∑ x, w x = 1}

theorem compact_weights (X : Type*) [Fintype X] : IsCompact (weights X) := by
  have he : weights X = (univ.pi fun _ => Icc (0 : ℝ) 1) ∩ {w | ∑ x, w x = 1} := by
    ext w
    refine ⟨fun h => ⟨fun x _ => ⟨h.1 x, ?_⟩, h.2⟩, fun h => ⟨fun x => (h.1 x trivial).1, h.2⟩⟩
    exact (Finset.single_le_sum (f := w) (fun y _ => h.1 y) (Finset.mem_univ x)).trans h.2.le
  rw [he]
  exact (isCompact_univ_pi fun _ => isCompact_Icc).inter_right
    (isClosed_eq (by fun_prop) continuous_const)

/-- In a finite dimensional real space a compact set has compact convex hull. -/
theorem compact_hull {E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
    [TopologicalSpace E] [IsTopologicalAddGroup E] [ContinuousSMul ℝ E]
    {s : Set E} (hs : IsCompact s) : IsCompact (convexHull ℝ s) := by
  classical
  let : CompactSpace s := isCompact_iff_compactSpace.mp hs
  let combos (n : ℕ) (u : weights (Fin n) × (Fin n → s)) : E :=
    ∑ i, u.1.val i • (u.2 i).val
  have hc (n : ℕ) : Continuous (combos n) := by
    unfold combos
    refine continuous_finsetSum _ fun i _ => Continuous.smul ?_ ?_
    · exact (continuous_apply i).comp (continuous_subtype_val.comp continuous_fst)
    · exact continuous_subtype_val.comp ((continuous_apply i).comp continuous_snd)
  have he : convexHull ℝ s =
      ⋃ n ∈ Iic (Module.finrank ℝ E + 1), range (combos n) := by
    ext x
    simp only [mem_iUnion, mem_Iic, mem_range]
    constructor
    · intro hx
      obtain ⟨ι, _, z, w, hz, ha, hp, hw, he⟩ := eq_pos_convex_span_of_mem_convexHull hx
      let e := (Fintype.equivFin ι).symm
      have hb := ha.card_le_finrank_succ.trans (Nat.add_le_add_right
        (Submodule.finrank_le (vectorSpan ℝ (range z))) 1)
      refine ⟨Fintype.card ι, hb, (⟨w ∘ e, fun i => (hp _).le, (e.sum_comp w).trans hw⟩,
        fun i => ⟨z (e i), hz (mem_range_self _)⟩), ?_⟩
      exact (e.sum_comp (fun i => w i • z i)).trans he
    · rintro ⟨n, _, ⟨w, z⟩, rfl⟩
      exact mem_convexHull_of_exists_fintype w.val (fun i => (z i).val)
        w.property.1 w.property.2 (fun i => (z i).property) rfl
  rw [he]
  refine (finite_Iic _).isCompact_biUnion (fun n _ => ?_)
  let : CompactSpace (weights (Fin n)) := isCompact_iff_compactSpace.mp (compact_weights _)
  exact isCompact_range (hc n)

end Kahle.Optimal
