import FractionalBand

/-!
# El corte fraccionario estricto no se alcanza

El mismo exponente supremo se obtiene si solo se prueban exponentes
positivos. En el caso vacío usamos el convenio real de supremo cero.
-/

namespace Erdos688.Fractional
open Finset Weighted Bands

theorem upper_of_failure {n : ℕ} (hn : 1 ≤ n) {c : ℝ} (hc : 0 ≤ c)
    (h : ¬ Covers n c) : exponent n ≤ c := by
  refine Real.sSup_le (fun ε hε => le_of_not_gt fun hgt => ?_) hc
  exact h (lower_cut hn hgt.le hε)

theorem below {n : ℕ} (hn : 1 < n) {c : ℝ} (h : Covers n c) :
    c < exponent n := by
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  let q := ⌊(n : ℝ) ^ c⌋₊.succ
  have hq : (n : ℝ) ^ c < (q : ℝ) := Nat.lt_succ_floor _
  have hq0 := (Real.rpow_pos_of_pos hn0 c).trans hq
  have hlog := Real.log_pos hn'
  have hc : c < Real.log q / Real.log n :=
    (lt_div_iff₀ hlog).mpr ((Real.rpow_lt_iff_lt_log hn0 hq0).mp hq)
  obtain ⟨b, hcb, hb⟩ := exists_between hc
  have hbq : (n : ℝ) ^ b < q :=
    (Real.rpow_lt_iff_lt_log hn0 hq0).mpr ((lt_div_iff₀ hlog).mp hb)
  refine hcb.trans_le (le_exponent hn.le (c := b) ?_)
  refine enlarge ?_ (modules_pos n b) h
  intro p hp
  obtain ⟨⟨hc',hpn⟩,hpr⟩ := (mem_primes n p c).mp hp
  have hqp : q ≤ p := (Nat.floor_lt (Real.rpow_pos_of_pos hn0 c).le).mpr hc'
  exact (mem_primes n p b).mpr ⟨⟨hbq.trans_le (Nat.cast_le.mpr hqp), hpn⟩, hpr⟩

theorem criterion {n : ℕ} (hn : 1 < n) {c : ℝ} (hc : 0 ≤ c) :
    Covers n c ↔ c < exponent n :=
  ⟨below hn, fun h => Classical.byContradiction fun hno =>
    h.not_ge (upper_of_failure hn.le hc hno)⟩

theorem strict_endpoint {n : ℕ} (hn : 1 < n) : ¬ Covers n (exponent n) :=
  fun h => (lt_irrefl _) (below hn h)

theorem positive_sup {n : ℕ} (hn : 1 < n) :
    exponent n = sSup {c : ℝ | 0 < c ∧ Covers n c} := by
  let S := {c : ℝ | 0 < c ∧ Covers n c}
  have hub : ∀ c ∈ S, c ≤ exponent n := fun _ hc => le_exponent hn.le hc.2
  have hb : BddAbove S := ⟨_, hub⟩
  have hnS : 0 ≤ sSup S := by
    rcases S.eq_empty_or_nonempty with h|⟨c,hc⟩
    · rw [h, Real.sSup_empty]
    · exact hc.1.le.trans (le_csSup hb hc)
  apply le_antisymm _ (Real.sSup_le hub (nonneg hn.le))
  by_contra! h
  obtain ⟨d,hd,hd'⟩ := exists_between h
  have hpos : 0 < d := hnS.trans_lt hd
  have hdS : d ∈ S := ⟨hpos, (criterion hn hpos.le).mpr hd'⟩
  exact hd.not_ge (le_csSup hb hdS)

#print axioms upper_of_failure
#print axioms below
#print axioms criterion
#print axioms strict_endpoint
#print axioms positive_sup

end Erdos688.Fractional
