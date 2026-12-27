import ForecastPlay

/-!
# Efecto de los fallos en las primeras coberturas

La suma final de M es una suma con multiplicidad sobre las filas, menos
lo que se ha contado de más, más el término de las posiciones no cubiertas.
Por elección del orden, M se congela exactamente al cubrir una posición.
-/
namespace Erdos688.Forecast.Play
open Finset Proposal

variable (p : Play) {i : ℕ}

theorem M_row (hv : p.Valid) (hi : i < p.k) :
    ∑ x ∈ p.R i, p.M p.k x = ∑ x ∈ p.R i, p.M i x + ((p.B i).card:ℝ) := by
  have he (x : ℕ) (hx : x ∈ p.R i) : p.M p.k x = p.M i x + mark (p.B i) x := by
    have hg : x ∉ p.V (i+1) := by
      rw [V_succ]
      exact fun h => (mem_sdiff.mp h).2 hx
    have ha : x ∉ p.A i := fun h => hg (p.A_future hv hi h)
    rw [p.M_stays hg hi,M_succ]
    simp [mark,ha]
  rw [sum_congr rfl he, sum_add_distrib, marked,
    inter_eq_right.mpr ((p.sub_B i).trans inter_subset_right)]

theorem M_repeats (i : ℕ) : ∑ x ∈ p.R i, p.M p.k x ≤
    ∑ x ∈ fresh (range p.k) p.R i, p.M p.k x +
      (((p.R i).card:ℝ) - (fresh (range p.k) p.R i).card) := by
  have hs := fresh_sub (range p.k) p.R i
  have he := sum_le_card_nsmul (p.R i \ fresh (range p.k) p.R i) (p.M p.k) 1
    (fun x _ => p.M_le _ x)
  rw [sum_sdiff_eq_sub hs, nsmul_eq_mul, mul_one, card_sdiff_of_subset hs,
      Nat.cast_sub (card_le_card hs)] at he
  linarith only [he]

theorem M_charge (hv : p.Valid) :
    ∑ i ∈ range p.k, (∑ x ∈ p.R i, p.M i x) + ∑ i ∈ range p.k, ((p.B i).card:ℝ) ≤
      ∑ x ∈ (range p.k).biUnion p.R, p.M p.k x + waste (range p.k) p.R := by
  rw [← sum_add_distrib]
  calc
    _ ≤ ∑ i ∈ range p.k, (∑ x ∈ fresh (range p.k) p.R i, p.M p.k x +
        (((p.R i).card:ℝ) - (fresh (range p.k) p.R i).card)) := by
      refine sum_le_sum fun i hi => ?_
      rw [← p.M_row hv (mem_range.mp hi)]
      exact p.M_repeats i
    _ ≤ _ := by
      rw [sum_add_distrib, ← sum_biUnion (fresh_disjoint (range p.k) p.R),fresh_partition]
      exact add_le_add le_rfl (fresh_cost (Subset.refl _) _)

theorem errors_new (hv : p.Valid) :
    (∑ i ∈ p.bad, ((p.R i).card:ℝ)) - waste (range p.k) p.R ≤
      ∑ i ∈ range p.k, ((p.B i).card:ℝ) := by
  refine le_trans (fresh_lower (filter_subset _ _) _) ?_
  rw [sum_filter]
  refine le_of_eq (sum_congr rfl fun i hi => ?_)
  by_cases he : p.Q i = p.R i
  · simp [he,B]
  simp [B,he,p.new_eq hv (mem_range.mp hi)]

theorem error_from_totals (hv : p.Valid) {L : Weight} {g e : ℝ}
    (hrow : ∀ i < p.k, -(∑ x ∈ p.R i, p.M i x) ≤ L i)
    (htotal : ∑ x ∈ p.X, p.M p.k x ≤ g)
    (hhole : -(∑ x ∈ p.V p.k, p.M p.k x) ≤ e) :
    ∑ i ∈ p.bad, ((p.R i).card:ℝ) ≤
      2 * waste (range p.k) p.R + e + g + ∑ i ∈ range p.k, L i := by
  have hs : (range p.k).biUnion p.R ⊆ p.X := by
    intro x hx
    obtain ⟨i,hi,hx⟩ := mem_biUnion.mp hx
    exact (hv i (mem_range.mp hi)).1 hx
  have hl := sum_le_sum (s := range p.k) fun i hi => hrow i (mem_range.mp hi)
  rw [sum_neg_distrib] at hl
  rw [V, sum_sdiff_eq_sub hs] at hhole
  linarith only [hl,htotal,hhole,p.M_charge hv,p.errors_new hv]

#print axioms M_charge
#print axioms error_from_totals
end Erdos688.Forecast.Play
