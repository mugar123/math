import SevenExact
import TableSeven
import TableEleven
import TablePrices

/-! Valores exactos del 7 en dos intervalos y testigos para el salto al 11. -/

namespace Erdos688.Tables
open CoverMask

def Domain (n : ℕ) : Prop :=
  (733 ≤ n ∧ n ≤ 734) ∨ (739 ≤ n ∧ n ≤ 1290)

theorem cover_739_1870 {n : ℕ} (h : 739 ≤ n) (hr : n ≤ 1870) :
    Feasible 7 n := by
  by_cases hu : n ≤ 906
  · exact Seven.cover_739_906 n h hu
  · exact cover_907_1870 n (by omega) hr

theorem cover_739_2477 {n : ℕ} (h : 739 ≤ n) (hr : n ≤ 2477) :
    Feasible 7 n := by
  by_cases hu : n ≤ 1870
  · exact cover_739_1870 h hu
  · exact Seven.cover_lower (by decide : 7 ≤ 11) (cover_1871_2477 n (by omega) hr)

theorem no_eleven_733_1290 {n : ℕ} (h : 733 ≤ n) (hr : n ≤ 1290) :
    ¬Feasible 11 n := by
  by_cases hu : n ≤ 906
  · exact Seven.no_eleven h hu
  · exact no_eleven_1290 (by omega) hr

theorem seven {n : ℕ} (h : Domain n) : Feasible 7 n := by
  rcases h with ⟨hl,hr⟩|⟨hl,hr⟩
  · exact Seven.cover_733_734 n hl hr
  · exact cover_739_1870 hl (by omega)

theorem no_eight {n : ℕ} (h : Domain n) : ¬Feasible 8 n := by
  unfold Domain at h
  rintro ⟨a,ha⟩
  apply no_eleven_733_1290 (n := n) (by omega) (by omega)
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
  simpa only [Nat.cast_ofNat] using Seven.split_at (c := c) hn (by decide) (seven h) (no_eight h)

end Erdos688.Tables
