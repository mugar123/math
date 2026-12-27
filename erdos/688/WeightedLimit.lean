import WeightedCover

/-!
# Paso del coste al segundo término para el supremo

Cost contiene las cotas sobre todas las clases, la no negatividad y
la estimación asintótica de la suma de precios. Estas tres hipótesis
permiten distinguir la prueba escrita de la deducción para el supremo.
-/
namespace Erdos688.Weighted
open Filter Finset Bands

noncomputable def cut (n : ℕ) (ξ : ℝ) := Real.exp (-1) + ξ / Real.log n

structure Cost (ξ J : ℝ) (w M : ℕ → ℕ → ℝ) (err : ℕ → ℝ) : Prop where
  pos : ∀ᶠ n : ℕ in atTop, ∀ i ∈ Icc 1 n, 0 ≤ w n i
  cap : ∀ᶠ n : ℕ in atTop, ∀ p ∈ band n (cut n ξ) 1,
    ∀ a ∈ range p, row (Icc 1 n) (w n) p a ≤ M n p
  estimate : ∀ᶠ n : ℕ in atTop, (∑ p ∈ band n (cut n ξ) 1, M n p) ≤
    (∑ i ∈ Icc 1 n, w n i) + (J-Real.exp 1*ξ+err n)*((n:ℝ)/Real.log n)
  vanish : Tendsto err atTop (nhds 0)

theorem eventual_failure {ξ J : ℝ} {w M : ℕ → ℕ → ℝ} {err : ℕ → ℝ}
    (h : Cost ξ J w M err) (hJ : J < Real.exp 1*ξ) :
    ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n (cut n ξ) := by
  filter_upwards [h.pos,h.cap,h.estimate, h.vanish.eventually_lt_const (sub_pos.mpr hJ),
    eventually_gt_atTop (1:ℕ)] with n hp hc hu he hn
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hq : 0 < (n:ℝ) / Real.log n := div_pos (by linarith) (Real.log_pos hn')
  apply profile_test hc hp
  exact hu.trans_lt (add_lt_of_neg_right _ (mul_neg_of_neg_of_pos (by linarith) hq))

theorem scaled_bound {ξ J : ℝ} {w M : ℕ → ℕ → ℝ} {err : ℕ → ℝ}
    (h : Cost ξ J w M err) (hξ : 0 ≤ ξ) (hJ : J < Real.exp 1*ξ) :
    ∀ᶠ n : ℕ in atTop, (epsilonFunction n - Real.exp (-1)) * Real.log n ≤ ξ := by
  filter_upwards [eventual_failure h hJ,eventually_gt_atTop (1:ℕ)] with n hno hn
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hl := Real.log_pos hn'
  have hpos : 0 ≤ cut n ξ := add_nonneg (Real.exp_pos _).le (div_nonneg hξ hl.le)
  have he := sup_le_of_no_cover hn.le hpos hno
  unfold cut at he
  rw [← le_div_iff₀ hl]
  linarith only [he]

/-- Con la cota del coste integrado por unidad de e, ésta es la
    conclusión de segundo orden para el exponente original. -/
theorem numerical_bound {J : ℝ} (hj : J / Real.exp 1 < 548988 / 10000000)
    (h : ∃ w M err, Cost (548988 / 10000000) J w M err) :
    ∀ᶠ n : ℕ in atTop,
      (epsilonFunction n - Real.exp (-1)) * Real.log n ≤ 548988 / 10000000 := by
  obtain ⟨w,M,err,hc⟩ := h
  refine scaled_bound hc (by norm_num) ?_
  rw [mul_comm]
  exact (div_lt_iff₀ (Real.exp_pos _)).mp hj

end Erdos688.Weighted

