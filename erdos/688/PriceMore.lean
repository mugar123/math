import PriceBranch
import PriceExact

/-! Cortes exactos de los exponentes para 239–630. -/

namespace Erdos688.Price
open CoverMask

theorem no_seven_630 {n : ℕ} (h : 1 ≤ n) (hr : n ≤ 630) :
    ¬Feasible 7 n := by
  by_cases h598 : n ≤ 598
  · exact no_seven h h598
  by_cases h600 : n ≤ 600
  · exact exclude_599_600 n (by omega) h600
  by_cases h606 : n ≤ 606
  · exact exclude_601_606 n (by omega) h606
  by_cases h612 : n ≤ 612
  · exact exclude_607_612 n (by omega) h612
  by_cases h616 : n ≤ 616
  · exact exclude_613_616 n (by omega) h616
  by_cases h618 : n ≤ 618
  · exact exclude_617_618 n (by omega) h618
  exact exclude_619_630 n (by omega) hr

/-- En el umbral exacto el primo 5 ya no está disponible. -/
theorem exact_239_630 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 630) :
    epsilonFunction n = Real.log 5 / Real.log n := by
  exact exact_five (by omega) (cover_239_682 n h (by omega)) (no_seven_630 (by omega) hr)

theorem split_239_630 {n : ℕ} (h : 239 ≤ n) (hr : n ≤ 630) {c : ℝ} :
    Erdos688Prop n c ↔ c < Real.log 5 / Real.log n := by
  have hn : 1 < n := by omega
  constructor
  · intro hc
    have ht := admissible_lt_sup hn hc
    rwa [exact_239_630 h hr] at ht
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
