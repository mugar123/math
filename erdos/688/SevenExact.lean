import SevenCovers
import SevenPrices

/-! Valores exactos del supremo con el 7 como último primo imprescindible. -/

namespace Erdos688.Seven
open CoverMask

theorem cover_lower {q n t : ℕ} (ht : t ≤ q) (h : Feasible q n) : Feasible t n := by
  obtain ⟨a,ha⟩ := h
  refine ⟨a, fun m hm hmn => ?_⟩
  obtain ⟨p,hp,hq,hpn,hm'⟩ := ha m hm hmn
  exact ⟨p,hp,ht.trans hq,hpn,hm'⟩

theorem split_at {q n : ℕ} (hn : 1 < n) (hq : 0 < q)
    (yes : Feasible q n) (no : ¬Feasible (q+1) n) {c : ℝ} :
    Erdos688Prop n c ↔ c < Real.log q / Real.log n := by
  constructor
  · intro hc
    exact (admissible_lt_sup hn hc).trans_eq (exact_at hn hq yes no)
  · intro hc
    obtain ⟨a,ha⟩ := yes
    refine ⟨a, fun m hm hmn => ?_⟩
    obtain ⟨p,hp,hqp,hpn,hm'⟩ := ha m hm hmn
    have hqp' : (q : ℝ) ≤ p := by exact_mod_cast hqp
    exact ⟨p,hp,((log_cut_iff hn hq).mpr hc).trans_le hqp',hpn,hm'⟩

def Domain (n : ℕ) : Prop :=
  (733 ≤ n ∧ n ≤ 734) ∨ (739 ≤ n ∧ n ≤ 906)

theorem seven {n : ℕ} (h : Domain n) : Feasible 7 n := by
  rcases h with ⟨hl,hr⟩|⟨hl,hr⟩
  · exact cover_733_734 n hl hr
  · exact cover_739_906 n hl hr

theorem no_eight {n : ℕ} (h : Domain n) : ¬Feasible 8 n := by
  unfold Domain at h
  rintro ⟨a,ha⟩
  apply no_eleven (n := n) (by omega) (by omega)
  refine ⟨a,fun x hx hxn => ?_⟩
  obtain ⟨p,hp,h8,hpn,hm⟩ := ha x hx hxn
  have ha8 : p ≠ 8 := fun e => (by decide : ¬Nat.Prime 8) (e ▸ hp)
  have ha9 : p ≠ 9 := fun e => (by decide : ¬Nat.Prime 9) (e ▸ hp)
  have ha10 : p ≠ 10 := fun e => (by decide : ¬Nat.Prime 10) (e ▸ hp)
  exact ⟨p,hp,by omega,hpn,hm⟩

theorem exact_seven {n : ℕ} (h : Domain n) :
    epsilonFunction n = Real.log 7 / Real.log n := by
  have hn : 1 < n := by unfold Domain at h; omega
  simpa only [Nat.cast_ofNat] using exact_at hn (by decide) (seven h) (no_eight h)

theorem split_seven {n : ℕ} (h : Domain n) {c : ℝ} :
    Erdos688Prop n c ↔ c < Real.log 7 / Real.log n := by
  have hn : 1 < n := by unfold Domain at h; omega
  simpa only [Nat.cast_ofNat] using split_at (c := c) hn (by decide) (seven h) (no_eight h)

theorem exact_734 : epsilonFunction 734 = Real.log 7 / Real.log 734 := by
  simpa only [Nat.cast_ofNat] using exact_seven (n := 734) (by unfold Domain; omega)

theorem split_734 {c : ℝ} :
    Erdos688Prop 734 c ↔ c < Real.log 7 / Real.log 734 := by
  simpa only [Nat.cast_ofNat] using split_seven (n := 734) (c := c) (by unfold Domain; omega)

end Erdos688.Seven
