import TierBook

/-!
# Escalas admisibles para todas las fichas

Para una fila futura se usa la intersección con el turno actual.
Para un nivel se usa la mayor capacidad individual de este turno.
-/
namespace Erdos688.Forecast.Menu
open Finset Proposal Tier

variable (d : Menu) (p : Play) {J : ℕ}

theorem tiered_value (h : d.Legal p) {u : Ticket} {i : ℕ} {R : Rows} {U : Pool}
    (hu : u ∈ (d.tiered p.X p.k J p).tests)
    (hi : i < (d.tiered p.X p.k J p).stop u) (hr : d.Stock p.k R) (hs : U ⊆ R i) :
    (d.tiered p.X p.k J p).value u i U ∈ Set.Icc (0:ℝ) ((d.tiered p.X p.k J p).scale u) := by
  change i < min p.k u.1 at hi
  obtain ⟨hl,ht⟩ := lt_min_iff.mp hi
  rcases mem_union.mp hu with hm|hm
  · have hj := ((d.cell_iff _ _).mp hm).1
    simp only [tiered,hj,↓reduceIte]
    exact ⟨p.points_nonneg _ _ (fun l => (v_pos J l).le),
      (p.points_cap _ _ (v_le J)).trans (mul_le_mul_of_nonneg_left
        (d.test_bound p h hm ht hr hs).2 (by positivity))⟩
  have hj := not_lt.mpr (token_high hm)
  simp only [tiered,hj,↓reduceIte]
  have hc : (U.card:ℝ) ≤ d.peak := (Nat.cast_le.mpr (card_le_card hs)).trans
    ((h.data.cap i hl _ (hr i hl)).trans (h.data.uniform i hl))
  exact ⟨p.points_nonneg _ _ (change_nonneg _),
    (p.points_cap _ _ (change_cap _)).trans (mul_le_mul_of_nonneg_left hc (by positivity))⟩

theorem tiered_admissible (h : d.Legal p) (hj : 1 ≤ J) :
    (d.tiered p.X p.k J p).Admissible p := by
  have hn : 0 < (p.X.card:ℝ)^2 := lt_of_lt_of_le zero_lt_one (d.n_sq p h)
  have he : (0:ℝ) < J := Nat.cast_pos.mpr hj
  refine ⟨h.data.positive,h.data.small,le_rfl,?_,?_,?_,?_,?_⟩
  · intro u _
    dsimp only [tiered]
    split <;> positivity
  · intro u _
    dsimp only [tiered]
    split
    · exact mul_pos (by positivity) (h.data.scale _ (by assumption))
    exact mul_pos (by positivity) h.data.peak_pos
  · exact fun _ _ => min_le_left _ _
  · exact fun _ hu i hi => d.tiered_value p h hu hi h.guess (sub_guess p i)
  exact fun _ hu i hi => d.tiered_value p h hu hi h.truth (sub_truth p i)

#print axioms tiered_value
#print axioms tiered_admissible
end Erdos688.Forecast.Menu
