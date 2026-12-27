import CycleNormalize

/-!
# Criterio local de longitud fija

Se permite reutilizar un color en aristas no incidentes. Solo se pide
disjunción de las etiquetas en cada vecindad cerrada. La conclusión
impone disjunción en todo un ciclo y colores distintos en sus aristas.
-/
namespace Erdos688.Cycle
open Finset
variable {V : Type} [Fintype V] [DecidableEq V]

structure LocalGraph (R : V → Finset V) (L : V → Finset ℕ) (c : V → V → ℕ) : Prop where
  sym : ∀ i j, j ∈ R i ↔ i ∈ R j
  size : ∀ i, (L i).card = 2
  rev : ∀ i j, c i j = c j i
  neighbors : ∀ i j, j ∈ R i → Disjoint (L i) (L j)
  separate : ∀ i j k, k ∈ R i → j ∈ R k → i ≠ j → Disjoint (L i) (L j)
  proper : ∀ i j k, k ∈ R i → j ∈ R k → c i k = c k j → i = j

def palette (L : V → Finset ℕ) (c : V → V → ℕ) : Finset ℕ :=
  (univ.biUnion L) ∪ ((univ ×ˢ univ).image (fun x => c x.1 x.2))

variable {R : V → Finset V} {L : V → Finset ℕ} {c : V → V → ℕ}

theorem LocalGraph.paint (h : LocalGraph R L c) : Paint (adj R) L c (palette L c) := by
  refine ⟨adj_sym h.sym,adj_nn _,h.size,?_,?_,h.rev,?_,?_,?_⟩
  · intro i a ha
    exact mem_union_left _ (mem_biUnion.mpr ⟨i,mem_univ _,ha⟩)
  · intro i j
    exact mem_union_right _ (mem_image.mpr
      ⟨(i,j),mem_product.mpr ⟨mem_univ _,mem_univ _⟩,rfl⟩)
  · exact fun i j he => h.neighbors i j (adj_mem he)
  · exact fun i j k hi hj => h.separate i j k (adj_mem hi) (adj_mem hj)
  · exact fun i j k hi hj => h.proper i j k (adj_mem hi) (adj_mem hj)

structure Rainbow {m : ℕ} [NeZero m] (R : V → Finset V)
    (L : V → Finset ℕ) (c : V → V → ℕ) (z : Fin m → V) : Prop where
  inj : Function.Injective z
  edge : ∀ i, z (i+1) ∈ R (z i)
  labels : ∀ i j, i ≠ j → Disjoint (L (z i)) (L (z j))
  colors : Function.Injective fun i => c (z i) (z (i+1))

theorem LocalGraph.rainbow [Nonempty V] (h : LocalGraph R L c) (k : ℕ)
    {r d : ℝ} (hr : 0 < r) (hn : (Fintype.card V : ℝ) ≤ r^(k+1))
    (hg : ∀ i, d ≤ deg R i) (hd : 3*((2*(k+1) : ℕ):ℝ)^2*r < d) :
    ∃ z : Fin (2*(k+1)) → V, Rainbow R L c z := by
  have hp : 0 < d :=
    lt_of_le_of_lt (mul_nonneg (mul_nonneg (by norm_num) (sq_nonneg _)) hr.le) hd
  have hc : 3*((2*(k+1) : ℕ):ℝ)^2*d⁻¹*r < 1 := by
    rw [mul_right_comm, ← div_eq_mul_inv]
    exact (div_lt_one hp).mpr hd
  obtain ⟨z,hz⟩ := h.paint.exists_clean k hr (inv_nonneg.mpr hp.le)
    (adj_diag h.sym hp hg) hn (adj_moment h.sym (fun i => hp.trans_le (hg i)) _) hc
  refine ⟨z,hz.injective h.paint,fun i => adj_mem (hz.1 i),
    fun _ _ he => (hz.separated he).1,?_⟩
  intro i j he
  by_contra hn'
  exact (hz.separated hn').2 he

theorem LocalGraph.fourteen [Nonempty V] (h : LocalGraph R L c)
    {r d : ℝ} (hr : 0 < r) (hn : (Fintype.card V : ℝ) ≤ r^7)
    (hg : ∀ i, d ≤ deg R i) (hd : 588*r < d) :
    ∃ z : Fin 14 → V, Rainbow R L c z := by
  apply h.rainbow 6 hr hn hg
  norm_num
  exact hd

#print axioms LocalGraph.paint
#print axioms LocalGraph.rainbow
#print axioms LocalGraph.fourteen
end Erdos688.Cycle
