import PassWindow

/-!
# Del número de huecos a la diferencia entre supremos

La pérdida en 3V/2 consume, como máximo, 960 de las 1000 unidades
de tamaño nV. Esta comparación mantiene las clases al variar la franja.
-/

open Filter
namespace Erdos688.Pass
open Fractional Bands Gap Finset Sync

theorem transfer {n : ℕ} (hn : 1 < n) (hl : 40 ≤ Real.log n)
    (hc : Cost n) {d V : ℝ} (hd : 9/25 ≤ d) (hd' : d ≤ 1) (hv : Admits n V)
    (hh : ∀ a : ℕ → ℕ, 1000 * (n:ℝ) * V < ((holes n (band n d 1) a).card:ℝ)) :
    V < d - epsilonFunction n ∧
      ∀ c : ℝ, d - (3/2)*V ≤ c → ∀ a : ℕ → ℕ,
        40 * (n:ℝ) * V < ((holes n (band n c 1) a).card:ℝ) := by
  obtain ⟨hp,he,hlog,hwidth⟩ := window hn hl hd hv
  have hcost := hc d (3/2*V) hn hl hd' (by positivity) hlog hwidth
  have h0 : ∀ a : ℕ → ℕ, 40 * (n:ℝ) * V <
      ((holes n (band n (d-3/2*V) 1) a).card:ℝ) := by
    intro a
    linarith only [hh a,hcost a]
  have hi := integer_upper hn.le he.le (by positivity) h0
  refine ⟨by linarith only [hi,hp],?_⟩
  intro c hce a
  exact (h0 a).trans_le (Nat.cast_le.mpr
    (card_le_card (subset_holes n (band_inside hn.le hce le_rfl) a)))

theorem at_endpoint :
    ∀ᶠ n : ℕ in atTop, Cost n → ∀ V : ℝ, Admits n V →
      (∀ a : ℕ → ℕ,
        1000 * (n:ℝ) * V < ((holes n (band n (exponent n) 1) a).card:ℝ)) →
      V < exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (3/2)*V ≤ c → ∀ a : ℕ → ℕ,
        40 * (n:ℝ) * V < ((holes n (band n c 1) a).card:ℝ) := by
  have hlog := Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_gt_atTop (1:ℕ),hlog.eventually (eventually_ge_atTop 40),
    above (by norm_num) exp_range.1, at_most exp_range.2 (by norm_num)]
    with n hn hl hd hd' hc V hv hh
  exact transfer hn hl hc hd.le (hd'.trans (by norm_num)) hv hh

#print axioms transfer
#print axioms at_endpoint

end Erdos688.Pass
