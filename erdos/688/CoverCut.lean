import CoverMask
import RealBridge

/-!
# Paso del umbral entero al supremo estricto del problema 688

Al exponente log q / log n el primo q ya ha quedado excluido. Por eso se
demuestra la cota inferior mediante exponentes estrictamente menores.
-/

namespace Erdos688.CoverMask

theorem log_cut_iff {n q : ℕ} (hn : 1 < n) (hq : 0 < q) {c : ℝ} :
    (n : ℝ) ^ c < (q : ℝ) ↔ c < Real.log q / Real.log n := by
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hq' : 0 < (q : ℝ) := by exact_mod_cast hq
  rw [lt_div_iff₀ (Real.log_pos hn')]
  exact Real.rpow_lt_iff_lt_log (zero_lt_one.trans hn') hq'

theorem lower {q n : ℕ} (hn : 1 < n) (hq : 0 < q) (h : Feasible q n) :
    Real.log q / Real.log n ≤ epsilonFunction n := by
  obtain ⟨a,ha⟩ := h
  by_contra! hbad
  obtain ⟨c,hc,hc'⟩ := exists_between hbad
  apply hc.not_ge
  apply exponent_le_sup hn.le
  refine ⟨a, fun m hm hmn => ?_⟩
  obtain ⟨p,hp,hqp,hpn,hm'⟩ := ha m hm hmn
  have hqp' : (q : ℝ) ≤ p := by exact_mod_cast hqp
  exact ⟨p,hp,((log_cut_iff hn hq).mpr hc').trans_le hqp',hpn,hm'⟩

theorem successor_iff {q n : ℕ} (hn : 1 < n) (hq : 0 < q) :
    Feasible (q+1) n ↔ Real.log q / Real.log n < epsilonFunction n := by
  have hq' : 1 ≤ (q : ℝ) := by exact_mod_cast hq
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have he : (n : ℝ) ^ (Real.log q / Real.log n) = q := by
    rw [Real.rpow_def_of_pos (zero_lt_one.trans hn'),
      mul_div_cancel₀ _ (Real.log_pos hn').ne', Real.exp_log (zero_lt_one.trans_le hq')]
  rw [← admissible_iff_lt_sup hn
    (div_nonneg (Real.log_nonneg hq') (Real.log_pos hn').le)]
  simp only [Feasible, Erdos688Prop, he, Nat.cast_lt, Nat.succ_le_iff]

theorem exact_at {q n : ℕ} (hn : 1 < n) (hq : 0 < q)
    (yes : Feasible q n) (no : ¬Feasible (q+1) n) :
    epsilonFunction n = Real.log q / Real.log n := by
  exact le_antisymm (le_of_not_gt (fun h => no ((successor_iff hn hq).mpr h)))
    (lower hn hq yes)

theorem exact_five {n : ℕ} (hn : 1 < n)
    (yes : Feasible 5 n) (no : ¬Feasible 7 n) :
    epsilonFunction n = Real.log 5 / Real.log n := by
  have hx := exact_at hn (by decide : 0 < 5) yes
  rw [Nat.cast_ofNat] at hx
  apply hx
  rintro ⟨a,ha⟩
  apply no
  refine ⟨a, fun m hm hmn => ?_⟩
  obtain ⟨p,hp,hp6,hpn,hmod⟩ := ha m hm hmn
  have hne : p ≠ 6 := fun h => (by decide : ¬Nat.Prime 6) (h ▸ hp)
  exact ⟨p,hp,by omega,hpn,hmod⟩

end Erdos688.CoverMask
