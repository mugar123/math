import ForecastPlain

/-!
# Garantía finita de B-85

Las dos hipótesis de partida son los límites sobre las celdas y que
la propuesta cuesta a lo sumo lo que la respuesta real en cada paso.
-/
namespace Erdos688.Forecast.Menu
open Finset Proposal

variable (d : Menu) (p : Play) {i : ℕ} {T : Pool}

noncomputable def capLog (X : Pool) := Real.log ((X.card+2)*(X.card:ℝ)^2)

theorem row_le (h : d.Legal p) (hc : (d.plain p.X p.k).Chooses p)
    (hi : i < p.k) (ht : T ∈ d.options i) :
    -(∑ x ∈ T, p.M i x) ≤ Forecast.fee d.δ (capLog p.X) (d.m i) (d.r i) := by
  have hj : (i,T) ∈ (d.plain p.X p.k).tests :=
    mem_insert_of_mem ((d.cell_iff _ _).mpr ⟨hi,ht⟩)
  have he := (d.plain p.X p.k).gain_le p (d.ok p h) (d.plain_admissible p h)
    hc (d.plain_funded p h) hj (h.data.width _ hi)
    ((p.B_total i T).trans (h.data.cap i hi _ ht))
  rw [p.M_sum,←sum_neg_distrib]
  simpa only [Book.gain,Book.rate,plain,hi.ne,↓reduceIte,neg_sub,capLog] using he

theorem global_le (h : d.Legal p) (hc : (d.plain p.X p.k).Chooses p) :
    ∑ x ∈ p.X, p.M p.k x ≤
      Forecast.fee d.δ (capLog p.X) d.peak p.X.card := by
  have hj : (p.k,p.X) ∈ (d.plain p.X p.k).tests := mem_insert_self _ _
  have he := (d.plain p.X p.k).gain_le p (d.ok p h) (d.plain_admissible p h)
    hc (d.plain_funded p h) hj (Nat.cast_nonneg _) (p.B_total p.k p.X)
  rw [p.M_sum]
  simpa only [Book.gain,Book.rate,plain,↓reduceIte,neg_sub_neg,capLog] using he

theorem bound (h : d.Legal p) (hc : (d.plain p.X p.k).Chooses p) :
    ∑ i ∈ p.bad, ((p.R i).card:ℝ) ≤
      2 * waste (range p.k) p.R + holesCost (p.X.card+2) (p.V p.k).card +
      Forecast.fee d.δ (capLog p.X) d.peak p.X.card +
      ∑ i ∈ range p.k, Forecast.fee d.δ (capLog p.X) (d.m i) (d.r i) := by
  have hr := (d.plain p.X p.k).rent_le p (d.ok p h) (d.plain_admissible p h)
    hc (d.plain_funded p h)
  change 1 * p.rent p.k ≤ _ at hr
  rw [one_mul] at hr
  exact p.error_from_totals (d.ok p h) (fun i hi => d.row_le p h hc hi (h.truth i hi))
    (d.global_le p h hc) (p.hole_charge (by positivity) hr)

#print axioms row_le
#print axioms global_le
#print axioms bound
end Erdos688.Forecast.Menu
