import CycleGraph

/-!
# Del número de aristas al grado mínimo

Maximizamos el número de aristas orientadas internas menos una
penalización por vértice. Borrar un vértice resta dos veces su grado.
-/
namespace Erdos688.Cycle
open Finset
variable {V : Type} [DecidableEq V] {R : V → Finset V}
    {L : V → Finset ℕ} {c : V → V → ℕ}

noncomputable def arcs (R : V → Finset V) (T : Finset V) : ℝ :=
  ∑ i ∈ T, ((R i ∩ T).card : ℝ)

omit [DecidableEq V] in
theorem LocalGraph.loopless (h : LocalGraph R L c) (i : V) : i ∉ R i := by
  intro hi
  obtain ⟨a,ha⟩ := card_pos.mp (show 0 < (L i).card by rw [h.size]; decide)
  exact disjoint_left.mp (h.neighbors i i hi) ha ha

theorem LocalGraph.add_vertex (h : LocalGraph R L c) {T : Finset V}
    {i : V} (hi : i ∉ T) :
    arcs R (insert i T) = arcs R T + 2 * ((R i ∩ T).card : ℝ) := by
  have he (j : V) : ((R j ∩ insert i T).card : ℝ) =
      ((R j ∩ T).card : ℝ) + if j ∈ R i then 1 else 0 := by
    by_cases hj : i ∈ R j
    · have hnot : i ∉ R j ∩ T := fun hmem => hi (mem_inter.mp hmem).2
      rw [inter_insert_of_mem hj,card_insert_of_notMem hnot,ite_eq_left ((h.sym j i).mp hj)]
      simp
    · rw [inter_insert_of_notMem hj,ite_eq_right (mt (h.sym i j).mp hj),add_zero]
  rw [arcs, sum_insert hi, inter_insert_of_notMem (h.loopless i)]
  simp_rw [he]
  rw [sum_add_distrib, sum_boole,filter_mem_eq_inter,inter_comm T,arcs]
  ring

def restrictR (R : V → Finset V) (T : Finset V) (i : ↥T) : Finset ↥T :=
  (R i.val).subtype (· ∈ T)

theorem restrict_card (R : V → Finset V) (T : Finset V) (i : ↥T) :
    deg (restrictR R T) i = ((R i.val ∩ T).card : ℝ) := by
  rw [deg, restrictR, card_subtype, filter_mem_eq_inter]

theorem LocalGraph.restrict (h : LocalGraph R L c) (T : Finset V) :
    LocalGraph (restrictR R T) (fun i => L i.val) (fun i j => c i.val j.val) where
  sym i j := by simp only [restrictR,mem_subtype]; exact h.sym _ _
  size i := h.size i.val
  rev i j := h.rev i.val j.val
  neighbors i j he := h.neighbors _ _ (mem_subtype.mp he)
  separate i j k hi hj hn := h.separate _ _ _ (mem_subtype.mp hi) (mem_subtype.mp hj)
    (fun he => hn (Subtype.ext he))
  proper i j k hi hj he := Subtype.ext (h.proper _ _ _ (mem_subtype.mp hi)
    (mem_subtype.mp hj) he)

variable [Fintype V]

theorem LocalGraph.peel (h : LocalGraph R L c) {d : ℝ}
    (hm : 2*d*(Fintype.card V : ℝ) < ∑ i, deg R i) :
    ∃ T : Finset V, T.Nonempty ∧ ∀ i : ↥T, d ≤ deg (restrictR R T) i := by
  let score (T : Finset V) := arcs R T - 2*d*T.card
  obtain ⟨T,_,ht⟩ := exists_max_image univ score univ_nonempty
  have hp : 0 < score T := by
    apply lt_of_lt_of_le _ (ht univ (mem_univ _))
    simpa [score, arcs, deg] using sub_pos.mpr hm
  refine ⟨T,?_,?_⟩
  · by_contra hn
    simp [score,arcs,not_nonempty_iff_eq_empty.mp hn] at hp
  · rintro ⟨i,hi⟩
    rw [restrict_card]
    let U := T.erase i
    have hu : i ∉ U := notMem_erase i T
    have he : insert i U = T := insert_erase hi
    have hc : score U ≤ score (insert i U) := he.symm ▸ ht U (mem_univ _)
    change d ≤ ((R i ∩ T).card : ℝ)
    rw [← he, inter_insert_of_notMem (h.loopless i)]
    unfold score at hc
    rw [h.add_vertex hu,card_insert_of_notMem hu,Nat.cast_add,Nat.cast_one] at hc
    linarith

theorem LocalGraph.from_sum (h : LocalGraph R L c) {r d : ℝ}
    (hr : 0 < r) (hn : (Fintype.card V : ℝ) ≤ r^7)
    (hm : 2*d*(Fintype.card V : ℝ) < ∑ i, deg R i) (hd : 588*r < d) :
    ∃ z : Fin 14 → V, Rainbow R L c z := by
  obtain ⟨T,ht,hg⟩ := h.peel hm
  let : Nonempty ↥T := ht.to_subtype
  have hsize : (Fintype.card ↥T : ℝ) ≤ r^7 := by
    rw [Fintype.card_coe]
    exact (Nat.cast_le.mpr (card_le_univ T)).trans hn
  obtain ⟨z,hz⟩ := (h.restrict T).fourteen hr hsize hg hd
  exact ⟨fun i => (z i).val,Subtype.val_injective.comp hz.inj,
    fun i => mem_subtype.mp (hz.edge i),hz.labels,hz.colors⟩

#print axioms LocalGraph.loopless
#print axioms LocalGraph.add_vertex
#print axioms restrict_card
#print axioms LocalGraph.restrict
#print axioms LocalGraph.peel
#print axioms LocalGraph.from_sum
end Erdos688.Cycle
