import MixPower

/-!
# Cuántos huecos quedan con dos franjas

Ambas conclusiones se aplican al conjunto completo de primos en
el corte fraccionario estricto, para toda elección entera.
-/

namespace Erdos688.Mix
open Finset Sync Fractional Gap Bands

theorem quantitative {n h : ℕ} (hn : 0 < (n:ℝ)) (hh : 1 ≤ h) {S T : Finset ℕ}
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (sub : S ∪ T ⊆ band n (exponent n) 1)
    {w M : ℕ → ℝ} (hc : Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ 8 / n)
    {P H : ℝ} (hp : 0 < P) (hS : ∀ p ∈ S, (p:ℝ) ≤ 2*P)
    (hT : 1/10 ≤ weight T) (hT' : weight T ≤ 1) (htn : (T.card:ℝ)^2 ≤ n)
    (hl : (n:ℝ) ≤ (S.card:ℝ)^3) (hr : 40 * P * T.card ≤ (h:ℝ))
    (hh' : (h:ℝ) ≤ H) (hH : H ≤ n)
    (hcost : 20000000000 * H * P^3 ≤ (n:ℝ)^2) :
    ∀ a : ℕ → ℕ, H < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  have hs' : ∀ p ∈ S, 0 < p :=
    fun p hmem => ((prime_iff_isPrime p).mpr (hs p hmem).1).pos
  have hr' := round_scale hp hs' hS hT hr
  have hk : 0 ≤ (S.card:ℝ)/(80*P) := by positivity
  exact critical hh hs ht hd sub hc hu (by positivity) hk
    (hr'.trans (mul_le_mul_of_nonneg_left (sub_le_sub_left (le_add_of_nonneg_right hk) _)
      (Nat.cast_nonneg _))) (power_scale hn hp hT' htn hl hh' hH hcost)

theorem quantitative_trimmed {n h : ℕ} (hn : 0 < (n:ℝ)) (hh : 1 ≤ h) {S T : Finset ℕ}
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (sub : S ∪ T ⊆ band n (exponent n) 1)
    {w M : ℕ → ℝ} (hc : Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ 8 / n)
    {P H L : ℝ} (hp : 0 < P) (hS : ∀ p ∈ S, (p:ℝ) ≤ 2*P) (hs0 : 0 < (S.card:ℝ))
    (hT : 1/10 ≤ weight T) (hT' : weight T ≤ 1) (htn : (T.card:ℝ)^2 ≤ n)
    (hl : (n:ℝ) ≤ L) (hr : 40 * P * T.card ≤ (h:ℝ))
    (hh' : (h:ℝ) ≤ H) (hH : H ≤ n) (hm : 1740800 * P^2 ≤ n)
    (hL : ∀ a : ℕ → ℕ, (trimmed n S a:ℝ) ≤ L)
    (hcost : 20000000000 * H * P^3 * L ≤ (n:ℝ)^2 * (S.card:ℝ)^3) :
    ∀ a : ℕ → ℕ, H < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  have hs' : ∀ p ∈ S, 0 < p :=
    fun p hmem => ((prime_iff_isPrime p).mpr (hs p hmem).1).pos
  have hk : 0 ≤ (S.card:ℝ)/(80*P) := by positivity
  exact trimmed_critical hh hs ht hd sub hc hu (by positivity) hk hk
    (round_scale hp hs' hS hT hr) (trim_scale hn hp hT' htn hm)
    hL (cost_scale hn hp hs0 hT' htn hl hh' hH hcost)

#print axioms quantitative
#print axioms quantitative_trimmed

end Erdos688.Mix
