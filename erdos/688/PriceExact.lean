import PriceBlocks
import CoverData

/-!
# Valores exactos del supremo en la primera parte de la tabla del 5
-/

namespace Erdos688.Price
open CoverMask

theorem no_seven {n : ℕ} (h : 1 ≤ n) (hr : n ≤ 598) :
    ¬Feasible 7 n := by
  by_cases h0 : n < 7
  · rintro ⟨a,ha⟩
    obtain ⟨p,_,hq,hp,_⟩ := ha 1 le_rfl h
    omega
  by_cases h10 : n ≤ 10
  · exact exclude_7_10 n (by omega) h10
  by_cases h30 : n ≤ 30
  · exact exclude_11_30 n (by omega) h30
  by_cases h72 : n ≤ 72
  · exact exclude_31_72 n (by omega) h72
  by_cases h138 : n ≤ 138
  · exact exclude_73_138 n (by omega) h138
  by_cases h226 : n ≤ 226
  · exact exclude_139_226 n (by omega) h226
  by_cases h310 : n ≤ 310
  · exact exclude_227_310 n (by omega) h310
  by_cases h358 : n ≤ 358
  · exact exclude_293_358 n (by omega) h358
  by_cases h400 : n ≤ 400
  · exact exclude_359_400 n (by omega) h400
  by_cases h430 : n ≤ 430
  · exact exclude_401_430 n (by omega) h430
  by_cases h438 : n ≤ 438
  · exact exclude_431_438 n (by omega) h438
  by_cases h442 : n ≤ 442
  · exact exclude_439_442 n (by omega) h442
  by_cases h448 : n ≤ 448
  · exact exclude_443_448 n (by omega) h448
  by_cases h462 : n ≤ 462
  · exact exclude_449_462 n (by omega) h462
  by_cases h478 : n ≤ 478
  · exact exclude_463_478 n (by omega) h478
  by_cases h490 : n ≤ 490
  · exact exclude_479_490 n (by omega) h490
  by_cases h498 : n ≤ 498
  · exact exclude_491_498 n (by omega) h498
  by_cases h502 : n ≤ 502
  · exact exclude_499_502 n (by omega) h502
  by_cases h508 : n ≤ 508
  · exact exclude_503_508 n (by omega) h508
  by_cases h520 : n ≤ 520
  · exact exclude_509_520 n (by omega) h520
  by_cases h540 : n ≤ 540
  · exact exclude_521_540 n (by omega) h540
  by_cases h556 : n ≤ 556
  · exact exclude_541_556 n (by omega) h556
  by_cases h562 : n ≤ 562
  · exact exclude_557_562 n (by omega) h562
  by_cases h568 : n ≤ 568
  · exact exclude_563_568 n (by omega) h568
  by_cases h570 : n ≤ 570
  · exact exclude_569_570 n (by omega) h570
  by_cases h576 : n ≤ 576
  · exact exclude_571_576 n (by omega) h576
  by_cases h586 : n ≤ 586
  · exact exclude_577_586 n (by omega) h586
  by_cases h592 : n ≤ 592
  · exact exclude_587_592 n (by omega) h592
  exact exclude_593_598 n (by omega) hr

/-- En el umbral exacto el primo 5 ya no está disponible. -/
theorem exact_239_598 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 598) :
    epsilonFunction n = Real.log 5 / Real.log n := by
  exact exact_five (by omega) (cover_239_682 n h (by omega)) (no_seven (by omega) hr)

theorem split_239_598 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 598) {c : ℝ} :
    Erdos688Prop n c ↔ c < Real.log 5 / Real.log n := by
  have hn : 1 < n := by omega
  constructor
  · intro hc
    have ht := admissible_lt_sup hn hc
    rwa [exact_239_598 h hr] at ht
  · intro hc
    obtain ⟨a,ha⟩ := cover_239_682 n h (by omega)
    refine ⟨a,fun x hx hxn => ?_⟩
    obtain ⟨p,hp,h5,hpn,hm⟩ := ha x hx hxn
    have h5' : (5 : ℝ) ≤ p := by exact_mod_cast h5
    have hl : (n : ℝ)^c < (5 : ℝ) := by
      simpa only [Nat.cast_ofNat] using
        (log_cut_iff hn (q := 5) (by decide)).mpr (by simpa only [Nat.cast_ofNat] using hc)
    exact ⟨p,hp,hl.trans_le h5',hpn,hm⟩

end Erdos688.Price
