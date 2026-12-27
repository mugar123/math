import EdgeResult

/-!
# Consecuencias de mejorar el recuento de ternas

Solo esta variante exige una hipótesis sobre el grado. La cota es
uniforme en la asignación y versa sobre los primos en (P,2P].
-/

open Filter
namespace Erdos688.Edge
open Fractional Bands Gap Finset Mobile

theorem from_triples :
    ∀ᶠ n : ℕ in atTop, ∀ L V : ℝ, (n:ℝ) ≤ L → Pass.Admits n V →
      (∀ a : ℕ → ℕ, (Mix.trimmed n (lower n) a:ℝ) ≤ L) →
      20000000000000 * V * (base n)^3 * L ≤ (n:ℝ) * ((lower n).card:ℝ)^3 →
      V < exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (3/2)*V ≤ c → ∀ a : ℕ → ℕ,
        40 * (n:ℝ) * V < ((holes n (band n c 1) a).card:ℝ) := by
  have ht := Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_gt_atTop (0:ℕ),ht.eventually (eventually_ge_atTop 1000),
    Pass.at_endpoint,holes_at_endpoint,holes_with_triples] with
    n hn hlog hpass he htrim L V hl hv hL hcost
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  change (1000:ℝ) ≤ Real.log n at hlog
  apply hpass (cost n) V hv
  by_cases hh : allowance n ≤ 1000*(n:ℝ)*V
  · have hp := (Real.rpow_pos_of_pos hn' _).trans_le hv.1
    have hu : 1000*V ≤ 1 := by
      linarith only [mul_le_mul_of_nonneg_left hlog hp.le,hv.2,hp]
    refine htrim L _ hl hh ?_ hL ?_
    · linarith only [mul_le_mul_of_nonneg_left hu hn'.le]
    · linarith only [mul_le_mul_of_nonneg_left hcost hn'.le]
  · exact fun a => lt_trans (lt_of_not_ge hh) (he a)

#print axioms from_triples

end Erdos688.Edge
