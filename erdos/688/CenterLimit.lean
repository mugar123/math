import CenterSmooth
import CenterPrimes

/-!
# Límite del modelo de centro único con los primos mayores que n/2 libres

La ley de los huecos se mantiene como hipótesis explícita. El recuento
de primos, la capacidad por clase y el paso al umbral están demostrados.
-/

open Filter Topology
namespace Erdos688.Center
open Finset

noncomputable def critical : ℝ := (Real.sqrt 17 - 1)/4

theorem critical_range : 1/2 < critical ∧ critical < 1 := by
  have hs := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 17)
  have hn := Real.sqrt_nonneg 17
  unfold critical
  constructor <;> nlinarith

theorem critical_eq : critical^2 + critical/2 = 1 := by
  unfold critical
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 17)]

theorem critical_bounds : 780776/1000000 < critical ∧ critical < 780777/1000000 := by
  have hs := critical_eq
  have hn := critical_range.1
  constructor <;> nlinarith

private theorem threshold {κ : ℝ} (hκ : critical < κ) :
    1/2 + (critical-1/2)^2 < κ*(1-(1-(critical-1/2))^2/2) := by
  let r := critical-1/2
  have hr : 0 < r := sub_pos.mpr critical_range.1
  have hr' : r < 1/2 := by unfold r; linarith [critical_range.2]
  have hpos : 0 < 1-(1-r)^2/2 := by nlinarith
  have he : 1/2 + r^2 = critical*(1-(1-r)^2/2) := by
    unfold r
    linear_combination (critical/2-3/4) * critical_eq
  exact he.trans_lt (mul_lt_mul_of_pos_right hκ hpos)

/-- La ley de densidad solo se supone para los intervalos centrales de huecos.
El número de primos por intervalo proviene del teorema de los números primos. -/
theorem eventual_obstruction (F : ℕ → Finset ℕ) {κ : ℝ}
    (hκ : critical < κ) (hF : ∀ n : ℕ, F n ⊆ Icc 1 n) (h : CentralLaw F κ) :
    ∀ᶠ n : ℕ in atTop, ¬Assignable n (F n) := by
  let r := critical-1/2
  have hr : 0 ≤ r := (sub_pos.mpr critical_range.1).le
  have hr' : r ≤ 1/2 := by unfold r; linarith [critical_range.2]
  have hd := demand_limit F hr (by linarith) hF h
  have hp := budget_limit hr hr'
  have hlt : 1/2+r^2 < κ*(1-(1-r)^2/2) := threshold hκ
  obtain ⟨z,hz,hz'⟩ := exists_between hlt
  filter_upwards [eventually_gt_atTop (1:ℕ), hp.eventually_lt_const hz,
    hd.eventually_const_lt hz'] with n hn hupper hlower ha
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hw : 0 ≤ normFactor n :=
    div_nonneg (Real.log_pos hn').le (Nat.cast_nonneg n)
  exact (hupper.trans hlower).not_ge
    (mul_le_mul_of_nonneg_left (weighted_necessary hr (hF n) ha) hw)

theorem eventual_no_centered (b : ℕ → ℕ) (y : ℕ → ℝ) {κ : ℝ}
    (hκ : critical < κ) (h : CentralLaw (fun n => gaps n (b n) (y n)) κ) :
    ∀ᶠ n : ℕ in atTop, ¬Centered n (b n) (y n) := by
  classical
  have hg (n : ℕ) : gaps n (b n) (y n) ⊆ Icc 1 n := by
    unfold gaps
    exact filter_subset _ _
  filter_upwards [eventual_obstruction _ hκ hg h] with n he hn
  exact he (centered_assignable hn)

/-- El único supuesto analítico restante aquí es la ley para los lisos. -/
theorem smooth_obstruction {κ : ℝ} {y : ℕ → ℝ} (hκ : critical < κ)
    (h : SmoothLaw y κ) : ∀ᶠ n : ℕ in atTop, ¬Centered n (mid n) (y n) :=
  eventual_no_centered mid y hκ (smooth_central h)
#print axioms smooth_obstruction
#print axioms critical_eq
#print axioms critical_bounds
#print axioms eventual_obstruction
#print axioms eventual_no_centered
end Erdos688.Center
