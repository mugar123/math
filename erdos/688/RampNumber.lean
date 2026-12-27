import BandLimit

/-!
# Certificado de la escalera de cincuenta rectángulos

La primera potencia de la serie de log y una identidad de tres
factores dan una suma inferior que telescopa sobre el índice entero.
-/
namespace Erdos688.Ramp
open Finset

noncomputable def lower (k : ℕ) : ℝ := (507 - 3*(k:ℝ))/1000
noncomputable def upper (k : ℕ) : ℝ := (510 - 3*(k:ℝ))/1000
noncomputable def right (k : ℕ) : ℝ := (360 + 3*(k:ℝ))/1000
noncomputable def cell (k : ℕ) : ℝ :=
  Real.log (upper k / lower k) * Real.log (right k / (9/25))
noncomputable def slope (x : ℝ) := 4 * (x*(x-1)*(2*x+719)/6) / 273^3

theorem log_minor {x y : ℝ} (hy : 0 < y) (hle : y ≤ x) :
    2*(x-y)/(x+y) ≤ Real.log (x/y) := by
  let a := x/y-1
  have ha : 0 ≤ a := sub_nonneg.mpr ((one_le_div hy).mpr hle)
  have he : a / (a + 2) = (x-y)/(x+y) := by
    have hu : 0 < x+y := by linarith
    have hu' : 0 < a+2 := by linarith
    apply (div_eq_div_iff hu'.ne' hu.ne').mpr
    unfold a
    field_simp
    ring
  have hs := Real.hasSum_log_one_add ha
  have ht := hs.summable.sum_le_tsum (range 1) (fun k _ => by positivity)
  rw [hs.tsum_eq, show 1+a = x/y by unfold a; ring] at ht
  norm_num [sum_range_succ,he] at ht
  rw [mul_div_assoc]
  exact ht

theorem three_factors {x : ℝ} (hx : 0 ≤ x) (hb : x ≤ 49) :
    4*(x*(240+x))/273^3 ≤ (2/(339-2*x))*(2*x/(240+x)) := by
  have h₁ : 0 < 339-2*x := by linarith
  have h₂ : 0 < 240+x := by linarith
  have h : (339-2*x)*(240+x)^2 ≤ 273^3 := by
    have he : (273:ℝ)^3-(339-2*x)*(240+x)^2 = (x-33)^2*(753+2*x) := by ring
    exact sub_nonneg.mp (he.symm ▸ (mul_nonneg (sq_nonneg _) (by linarith : 0 ≤ 753+2*x)))
  rw [div_mul_div_comm]
  apply (div_le_div_iff₀ (by norm_num) (mul_pos h₁ h₂)).mpr
  linarith only [mul_le_mul_of_nonneg_left h hx]

theorem cell_cost (k : ℕ) (hk : k < 50) :
    slope (↑(k+1:ℕ)) - slope k ≤ cell k := by
  have hx : (k:ℝ) ≤ 49 := by exact_mod_cast (show k ≤ 49 by omega)
  have hy : 0 ≤ (k:ℝ) := Nat.cast_nonneg _
  have hap : 0 < lower k := by unfold lower; linarith
  have hle : lower k ≤ upper k := by unfold lower upper; linarith
  have hr : 9/25 ≤ right k := by unfold right; linarith
  have ha := log_minor hap hle
  have hb := log_minor (by norm_num) hr
  have ea : 2*(upper k-lower k)/(upper k+lower k) = 2/(339-2*(k:ℝ)) := by
    refine (div_eq_div_iff (by linarith) (by linarith)).mpr ?_
    unfold upper lower
    ring
  have eb : 2*(right k-9/25)/(right k+9/25) = 2*(k:ℝ)/(240+k) := by
    refine (div_eq_div_iff (by linarith) (by linarith)).mpr ?_
    unfold right
    ring
  rw [ea] at ha
  rw [eb] at hb
  have hn : 0 ≤ 2/(339-2*(k:ℝ)) := div_nonneg (by norm_num) (by linarith)
  calc
    _ = 4*((k:ℝ)*(240+k))/273^3 := by unfold slope; push_cast; ring
    _ ≤ _ := (three_factors hy hx).trans (mul_le_mul ha hb (by positivity) (hn.trans ha))

theorem fifty : 100/1521 ≤ ∑ k ∈ range 50, cell k := by
  have h := sum_le_sum (s:=range 50) (fun k hk => cell_cost k (mem_range.mp hk))
  rw [sum_range_sub (fun k : ℕ => slope k)] at h
  norm_num [slope] at h
  exact h

#print axioms log_minor
#print axioms three_factors
#print axioms cell_cost
#print axioms fifty
end Erdos688.Ramp
