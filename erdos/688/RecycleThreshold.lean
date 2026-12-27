import RecycleLimit
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Consecuencias numéricas y obstrucción en todas las asignaciones
-/

namespace Erdos688.Repair
open Finset Filter Center Bands

theorem half_allowance : (3:ℝ)/10 < allowance (1/2) := by
  rw [allowance,show (1:ℝ)/2 = (2:ℝ)⁻¹ by norm_num,Real.log_inv]
  norm_num
  linarith only [Real.log_two_lt_d9]

/-- Si hay a lo sumo 0,30 n / log n huecos en a, se puede cubrir todo al corte a/2. -/
theorem half_cover {a : ℝ} (ha : 0 < a) (ha' : a < 1) :
    ∀ᶠ n : ℕ in atTop, Few n a (3/10) → Erdos688Prop n (a/2) := by
  have he : a/2/a = (1:ℝ)/2 := by field_simp
  apply transfer (half_pos ha) (half_lt_self ha) ha'
  rw [he]
  exact half_allowance

theorem necessary_loss {a r C : ℝ} (ha : 0 < a) (ha' : a < 1)
    (hr : 0 < r) (hr' : r < 1) (hC : C < allowance r) :
    ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ a*r →
      ∀ f : ℕ → ℕ, C < normFactor n * (missed (Icc 1 n) (band n a 1) f).card := by
  filter_upwards [lower_sup ha ha' hr hr' hC] with n he
  intro h f
  exact lt_of_not_ge (fun hbad => h.not_gt (he ⟨f,hbad⟩))

/-- Basta comprobar la obstrucción en una sola constante fija en la escala
    n / log n para cada exponente. -/
theorem fixed_barrier_iff {C : ℝ} (hC : 0 ≤ C) :
    (∀ a : ℝ, 0 < a → a < 1 → ∀ᶠ n : ℕ in atTop, ¬ Few n a C) ↔
      epsilonFunction =o[atTop] (fun (_ : ℕ) ↦ (1 : ℝ)) := by
  rw [← robust_iff_littleO]
  refine ⟨fun h => ?_,fun h a ha ha' => h a ha ha' C hC⟩
  intro a ha ha' D hD
  let b := a/(4*(D+1))
  have hb : 0 < b := by unfold b; positivity
  have hba : b < a := by
    unfold b
    rw [div_lt_iff₀ (by positivity : 0 < 4*((D:ℝ)+1))]
    nlinarith [mul_nonneg ha.le hD]
  have hsmall : b/a * (D+1) < 1/2 := by
    have hd' : 0 < D+1 := by linarith
    have he : b/a * (D+1) = 1/4 := by unfold b; field_simp
    linarith
  filter_upwards [eventual_patch hb hba ha' hsmall,h b hb (hba.trans ha')] with n he hn
  intro hf
  obtain ⟨f,hf'⟩ := few_of_cover (he hf)
  exact hn ⟨f,hf'.trans hC⟩

end Erdos688.Repair

