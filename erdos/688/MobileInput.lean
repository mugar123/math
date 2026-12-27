import MobileWindow

/-!
# Datos simultáneos para las dos estimaciones de huecos

La existencia de pesos y su tope son para todo el conjunto de primos
que quedan en el corte, no para la unión de las dos franjas.
-/

open Filter
namespace Erdos688.Mobile
open Finset Bands Sync Gap Fractional

structure Ready (n : ℕ) : Prop where
  hn : 0 < (n:ℝ)
  hh : 1 ≤ width n
  hs : ∀ p ∈ lower n, PrimeBridge.Admissible n p
  ht : ∀ p ∈ upper n, p.Prime
  hd : Disjoint (lower n) (upper n)
  sub : lower n ∪ upper n ⊆ band n (exponent n) 1
  cert : ∃ w M : ℕ → ℝ, Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M ∧
    ∀ i ∈ Icc 1 n, w i ≤ (8:ℝ)/n
  hp : 0 < base n
  hS : ∀ p ∈ lower n, (p:ℝ) ≤ 2 * base n
  hT : 1/10 ≤ weight (upper n)
  hT' : weight (upper n) ≤ 1
  htn : ((upper n).card:ℝ)^2 ≤ n
  hl : (n:ℝ) ≤ ((lower n).card:ℝ)^3
  hr : 40 * base n * (upper n).card ≤ (width n:ℝ)
  hh' : (width n:ℝ) ≤ allowance n
  hH : allowance n ≤ n
  hm : 1740800 * (base n)^2 ≤ n

theorem prepared : ∀ᶠ n : ℕ in atTop, Ready n := by
  filter_upwards [eventually_gt_atTop (1:ℕ),above (by norm_num) exp_range.1,
    split_bands,JumpPrice.eventually_le_eight,upper_weight,cube_size,enough_width,
    width_le,allowance_le,small_square] with n hn hf hb he ht hc hr hw hg hm
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr (zero_lt_one.trans hn)
  have hp : 0 < base n := Real.rpow_pos_of_pos hn' _
  obtain ⟨w,M,hcert⟩ := critical_certificate hn
  refine ⟨hn', (window_bound hn.le (by norm_num : (0:ℝ) ≤ 83/100)).1, ?_, ?_, hb.1, hb.2,
    ⟨w,M,hcert,he hcert⟩,hp,?_,ht.1,ht.2,upper_square hn.le,hc,hr,hw,hg,hm⟩
  · intro p h
    exact band_admissible hn.le hf.le le_rfl p (hb.2 (mem_union_left _ h))
  · intro p h
    exact ((mem_band ..).mp h).2
  · intro p h
    exact ((mem_dyadic hp.le).mp h).1.2

#print axioms prepared

end Erdos688.Mobile
