import TierPast

/-!
# Garantía simultánea de B-88

La regla fija J antes de comenzar y solo usa las respuestas anteriores.
La misma traza satisface la desigualdad para cada nivel j entre 1 y J.
No se afirma aquí ni la optimalidad del ejemplo ni el corolario asintótico.
-/
namespace Erdos688.Forecast.Menu
open Finset Proposal Tier

variable (d : Menu) (p : Play) {J j i : ℕ}

theorem tiered_fee_nonneg (h : d.Legal p) (hi : i < p.k) :
    0 ≤ fee d.δ (tierLog p.X) (d.m i) (d.r i) := by
  have hm := h.data.scale i hi
  have ht := h.data.width i hi
  have hp := h.data.positive
  have hu : 0 ≤ 1 - d.δ := by linarith only [h.data.small]
  have hl : 0 ≤ tierLog p.X :=
    Real.log_nonneg (one_le_mul_of_one_le_of_one_le (by norm_num) (d.n_sq p h))
  unfold fee
  positivity

theorem tiered_bound (h : d.Legal p) (hj : 1 ≤ j) (hl : j ≤ J) (hn : J ≤ p.X.card)
    (hc : (d.tiered p.X p.k J p).Chooses p) :
    (j:ℝ) * (∑ i ∈ p.bad, ((p.R i).card:ℝ)) ≤
      (j+2:ℝ)*waste (range p.k) p.R +
      (2^(j+1) - j - 2:ℝ)*(p.V p.k).card +
      2^j * fee d.δ (tierLog p.X) d.peak p.X.card +
      (j+2:ℝ)*2^J*(∑ i ∈ range p.k, fee d.δ (tierLog p.X) (d.m i) (d.r i)) := by
  rw [mul_assoc (j+2:ℝ) (2^J),mul_sum (range p.k) _ ((2:ℝ)^J)]
  exact p.total_charge (d.ok p h) hl
    (fun i hi => mul_nonneg (by positivity) (d.tiered_fee_nonneg p h hi))
    (fun i hi => d.weighted_cell p h (hj.trans hl) hn hc hi (h.truth i hi))
    (d.weighted_global p h hj hl hn hc)

theorem tiered_forecast (X : Pool) (k J : ℕ) (R : Rows) (hd : d.Data X k)
    (hs : d.Stock k R) (hn : J ≤ X.card) :
    let p := d.trace (d.tiered X k J) X k R
    ∀ j : ℕ, 1 ≤ j → j ≤ J →
      (j:ℝ) * (∑ i ∈ p.bad, ((R i).card:ℝ)) ≤
        (j+2:ℝ)*waste (range k) R + (2^(j+1) - j - 2:ℝ)*(p.V k).card +
        2^j * fee d.δ (tierLog X) d.peak X.card +
        (j+2:ℝ)*2^J*(∑ i ∈ range k, fee d.δ (tierLog X) (d.m i) (d.r i)) := by
  obtain ⟨hl,hh⟩ := d.actual (d.tiered X k J) X k R (d.tiered_past X k J) hd hs
  exact fun j hj hu => d.tiered_bound _ hl hj hu hn hh

theorem tiered_prefix (X : Pool) (k J : ℕ) (R S : Rows) (i : ℕ)
    (h : ∀ l < i, R l = S l) :
    (d.trace (d.tiered X k J) X k R).Q i = (d.trace (d.tiered X k J) X k S).Q i :=
  d.past_only (d.tiered X k J) X k R (d.tiered_past X k J) S i h

#print axioms tiered_bound
#print axioms tiered_forecast
#print axioms tiered_prefix
end Erdos688.Forecast.Menu
