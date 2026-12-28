import FixedHead
import FixedCriterion

/-!
# Erdős 688 · Una condición sobre el divisor completo

Para una densidad fija ε de puntos retirados basta un coeficiente γ
estrictamente mayor que (1-ε)/(e-1) en el logaritmo del divisor fijo.
Los corolarios de mejora siguen requiriendo la cota aritmética.
-/

namespace Erdos688.Fixed
open Filter Finset RowFraction

/-- Hipótesis sobre todos los factores primos, sin escoger una franja. -/
def Total (ε γ : ℝ) : Prop :=
  ∀ᶠ M : ℕ in atTop, ∀ S : Finset ℕ, S ⊆ Icc 1 M → (S.card : ℝ) ≤ ε * M →
    γ * M * Real.log M ≤ Real.log (divisor (Icc 1 M \ S))

/-- El paso del divisor completo a una franja pierde el margen elegido
    estrictamente entre a+η y γ. -/
theorem budget_of_total {ε γ a η : ℝ} (ha : 0 ≤ a) (hgap : a + η < γ)
    (ht : Total ε γ) : Budget a 1 ε η := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hd : 0 < γ - (a + η) := sub_pos.mpr hgap
  have hL := (Real.tendsto_log_atTop.comp hn).eventually
    (eventually_ge_atTop ((Real.log 4 + 2) / (γ - (a + η))))
  filter_upwards [ht, eventually_ge_atTop (1:ℕ),hL] with M h hm hl S hi hs
  have h1 := (h S hi hs).trans (total_upper ha hm (sdiff_subset (s := Icc 1 M) (t := S)))
  change (Real.log 4 + 2) / (γ - (a + η)) ≤ Real.log (M:ℝ) at hl
  have h2 := mul_le_mul_of_nonneg_left ((div_le_iff₀ hd).mp hl) (Nat.cast_nonneg M)
  linarith only [h1,h2]

theorem density_of_total {ε γ a : ℝ} (ha : 0 ≤ a) (hγ : a < γ) (ht : Total ε γ) :
    ε ≤ density a 1 := by
  have hd := half_pos (sub_pos.mpr hγ)
  exact le_density_of_budget hd (budget_of_total ha (by linarith only [hγ]) ht)

/-- Criterio cuantitativo con el tamaño máximo ε de los conjuntos S.
    Es suficiente una sola pareja de constantes con el margen estricto. -/
theorem strict_of_total {ε γ : ℝ} (hε : 0 < ε) (hγ : 0 < γ)
    (hgap : (1 - ε) / (Real.exp 1 - 1) < γ) (ht : Total ε γ) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  have he : 1 < Real.exp 1 := Real.one_lt_exp_iff.mpr (by norm_num)
  have he2 : 2 < Real.exp 1 := by linarith only [Real.exp_one_gt_d9]
  have h1 : (1 - ε) / (Real.exp 1 - 1) < 1 := by
    rw [div_lt_iff₀ (by linarith only [he] : 0 < Real.exp 1 - 1)]
    linarith only [he2,hε]
  obtain ⟨a,hal,hau⟩ := exists_between
    (max_lt (lt_min hγ zero_lt_one) (lt_min hgap h1))
  have ha := (max_lt_iff.mp hal).1
  obtain ⟨hαγ,hα⟩ := lt_min_iff.mp hau
  exact shifted ha hα le_rfl hε (density_of_total ha.le hαγ ht) (max_lt_iff.mp hal).2

theorem strict_of_total_classical {ε γ : ℝ} (hε : 0 < ε)
    (hγ : 1 / (Real.exp 1 - 1) ≤ γ) (ht : Total ε γ) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  have he := sub_pos.mpr (Real.one_lt_exp_iff.mpr (by norm_num : (0:ℝ) < 1))
  exact strict_of_total hε ((one_div_pos.mpr he).trans_le hγ)
    ((div_lt_div_of_pos_right (sub_lt_self _ hε) he).trans_le hγ) ht

/-- Ejemplo condicional para 0,36 con el divisor completo. -/
theorem below36_of_total {γ : ℝ} (hγ : 3/4 < γ) (ht : Total (10504/100000) γ) :
    limsup epsilonFunction atTop < (9:ℝ)/25 := by
  have ha : 1 / (Real.exp 1 - 1) ≤ 3/4 := by
    have he := Real.exp_one_gt_d9
    rw [div_le_iff₀ (by linarith : 0 < Real.exp 1 - 1)]
    linarith only [he]
  have hd := density_of_total (by norm_num) hγ ht
  exact (improved ha (by norm_num) le_rfl (by norm_num) hd).1.trans_lt cut_10504

#print axioms budget_of_total
#print axioms density_of_total
#print axioms strict_of_total
#print axioms strict_of_total_classical
#print axioms below36_of_total
end Erdos688.Fixed
