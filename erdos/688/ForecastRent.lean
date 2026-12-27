import ForecastBalance

/-!
# Peso de las posiciones no cubiertas

Se duplica el peso al proponer una posición todavía libre si la clase
propuesta resulta falsa. Las retiradas se descuentan incluso en un acierto.
-/
namespace Erdos688.Forecast
open Finset Proposal

noncomputable def holesCost (K h : ℝ) := h * Real.log (K/h) / Real.log 2

theorem log_cost (U : Pool) (a : Weight) {K : ℝ} (hk : 0 < K)
    (hu : ∑ x ∈ U, Real.exp (-a x * Real.log 2) ≤ K) :
    -(∑ x ∈ U, a x) ≤ holesCost K U.card := by
  rcases U.eq_empty_or_nonempty with h|h
  · simp [h,holesCost]
  have hn : (0:ℝ) < U.card := Nat.cast_pos.mpr (card_pos.mpr h)
  let y := K / U.card
  have hy : 0 < y := div_pos hk hn
  have he (x : ℕ) (hx : x ∈ U) :
      -a x*Real.log 2 - Real.log y ≤ Real.exp (-a x*Real.log 2)/y - 1 := by
    have hg := Real.log_le_sub_one_of_pos
      (div_pos (Real.exp_pos (-a x * Real.log 2)) hy)
    rw [Real.log_div (Real.exp_pos _).ne' hy.ne',Real.log_exp] at hg
    exact hg
  have hh := sum_le_sum he
  rw [sum_sub_distrib,sum_sub_distrib,← sum_mul,← sum_div,sum_neg_distrib,
      sum_const,sum_const,nsmul_eq_mul,nsmul_eq_mul,mul_one] at hh
  have hdiv : (∑ x ∈ U, Real.exp (-a x*Real.log 2)) / y ≤ U.card := by
    rw [div_le_iff₀ hy, show (U.card:ℝ)*y = K by
      exact mul_div_cancel₀ _ hn.ne']
    exact hu
  rw [holesCost, le_div_iff₀ (Real.log_pos (by norm_num : (1:ℝ)<2))]
  change _ ≤ (U.card:ℝ)*Real.log y
  linarith only [hh,hdiv]

namespace Play

noncomputable def coin (p : Play) (i x : ℕ) := Real.exp (-p.M i x * Real.log 2)
noncomputable def rent (p : Play) (i : ℕ) := ∑ x ∈ p.V i, p.coin i x

variable (p : Play) {i x : ℕ}

theorem rent_zero : p.rent 0 = (p.X.card:ℝ) := by
  simp [rent,coin,V_zero,M_zero]

theorem coin_step (hx : x ∈ p.V (i+1)) :
    p.coin (i+1) x = p.coin i x + if x ∈ p.A i then p.coin i x else 0 := by
  have hn : x ∉ p.R i := (mem_sdiff.mp ((p.V_succ i) ▸ hx : x ∈ p.V i \ p.R i)).2
  have hb : x ∉ p.B i := fun h => hn (mem_inter.mp (p.sub_B i h)).2
  unfold coin
  rw [M_succ]
  by_cases ha : x ∈ p.A i
  · simp only [mark,hb,ha,↓reduceIte]
    rw [show -(p.M i x + (0-1))*Real.log 2 = -p.M i x*Real.log 2 + Real.log 2 by ring,
        Real.exp_add,Real.exp_log (by norm_num : (0:ℝ) < 2),mul_two]
  simp [mark,hb,ha]

theorem sum_after (T : Pool) (i : ℕ) (a : Weight) :
    (∑ x ∈ T ∩ p.V (i+1), a x) =
    (∑ x ∈ T ∩ p.V i, a x) - ∑ x ∈ T ∩ (p.V i ∩ p.R i), a x := by
  have he : T ∩ p.V (i+1) = (T ∩ p.V i) \ (T ∩ (p.V i ∩ p.R i)) := by
    rw [V_succ]
    ext x
    simp only [mem_sdiff,mem_inter]
    tauto
  rw [he,sum_sdiff_eq_sub]
  exact fun x hx => mem_inter.mpr
    ⟨(mem_inter.mp hx).1,(mem_inter.mp (mem_inter.mp hx).2).1⟩

theorem rent_step (hv : p.Valid) (hi : i < p.k) :
    p.rent (i+1) ≤ p.rent i + (∑ x ∈ p.A i, p.coin i x) - ∑ x ∈ p.B i, p.coin i x := by
  have he := p.sum_after p.X i (p.coin i)
  rw [inter_eq_right.mpr (p.V_sub (i+1)),inter_eq_right.mpr (p.V_sub i),
      inter_eq_right.mpr (inter_subset_left.trans (p.V_sub i))] at he
  have hb : (∑ x ∈ p.B i, p.coin i x) ≤ ∑ x ∈ p.V i ∩ p.R i, p.coin i x :=
    sum_le_sum_of_subset_of_nonneg (p.sub_B i) fun x _ _ => (Real.exp_pos _).le
  rw [rent,rent,sum_congr rfl (fun x hx => p.coin_step hx),sum_add_distrib,
    sum_ite_mem,inter_eq_right.mpr (p.A_future hv hi),he]
  linarith only [hb]

theorem hole_charge {K : ℝ} (hk : 0 < K) (hr : p.rent p.k ≤ K) :
    -(∑ x ∈ p.V p.k, p.M p.k x) ≤ holesCost K (p.V p.k).card :=
  log_cost _ _ hk hr

#print axioms rent_step
#print axioms hole_charge
end Play
end Erdos688.Forecast
