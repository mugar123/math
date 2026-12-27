import HarmonyReach

/-!
# Obstrucción para un solo tramo equilibrado de cualquier anchura

Combinar la capacidad por elección sucesiva y el tope de la recompensa
da un límite para esta expresión incluso si se varía el punto de partida.
-/

namespace Erdos688.Harmony
open First

theorem amplitude {u j z v ρ : ℝ} (h : Balanced u j z v) (ht : Margin u j z v ρ) :
    2*ρ/5 ≤ Real.log (v/u)^2/10 := by
  have hp := h.total.pos
  have hz := hp.trans h.total.low
  have hv := hz.trans h.total.high
  have he : Real.log (z/u) + Real.log (v/z) = Real.log (v/u) := by
    rw [← Real.log_mul (by positivity) (by positivity)]
    congr 1
    field_simp
  have hm := margin_cap h ht
  unfold target at hm
  rw [← he]
  nlinarith only [hm,sq_nonneg (Real.log (z/u) - Real.log (v/z))]

theorem width {u j z v ρ : ℝ} (h : Balanced u j z v)
    (ht : Margin u j z v ρ) (hc : cut (2*ρ/5) < u) : Real.log (v/u) < 3169/10000 := by
  have hp := h.total.pos
  have huv := h.total.low.trans h.total.high
  have hv := hp.trans huv
  have hr := ratio_floor hp huv h.total.top (margin_to_loss h ht) hc
  have hbig : v/u < 3/2 := by
    have he : 2/3 < u/v := by linarith only [hr, Real.log_two_gt_d9]
    rw [lt_div_iff₀ hv] at he
    rw [div_lt_iff₀ hp]
    linarith only [he]
  have hl : Real.log (v/u) < 1/2 := by
    linarith only [hbig,Real.log_le_sub_one_of_pos (div_pos hv hp)]
  have he := Real.log_lt_log (Real.exp_pos _) hc
  rw [Real.log_exp] at he
  have hd : Real.log v ≤ -Real.log 2 := by
    have h₁ := Real.log_le_log hv h.total.top
    rwa [Real.log_div one_ne_zero (by norm_num : (2:ℝ) ≠ 0),Real.log_one,zero_sub] at h₁
  have ha := amplitude h ht
  have he' : Real.log (v/u) < 1 + 2*ρ/5 - Real.log 2 := by
    rw [Real.log_div hv.ne' hp.ne']
    linarith only [he,hd]
  by_contra! hlarge
  nlinarith only [mul_nonneg (sub_nonneg.mpr hlarge) (sub_nonneg.mpr hl.le),
    ha,he',Real.log_two_gt_d9,hlarge]

theorem exp_floor : 3642/10000 < cut ((3169/10000)^2/10) := by
  let d : ℝ := ((3169/10000)^2/10)/16
  have he := pow_le_pow_left₀ (show 0 ≤ -d+1 by norm_num [d]) (Real.add_one_le_exp (-d)) 16
  rw [← Real.exp_nat_mul,show ((16:ℕ):ℝ)* -d = -((3169/10000)^2/10) by unfold d; norm_num] at he
  rw [cut,sub_eq_add_neg,Real.exp_add,Real.exp_neg,inv_mul_eq_div]
  refine (lt_div_iff₀ (Real.exp_pos _)).mpr (lt_of_lt_of_le ?_ he)
  refine lt_of_le_of_lt (mul_le_mul_of_nonneg_left Real.exp_one_lt_d9.le (by norm_num)) ?_
  norm_num [d]

theorem cut_floor {u j z v ρ : ℝ} (h : Balanced u j z v)
    (ht : Margin u j z v ρ) (hc : cut (2*ρ/5) < u) : 3642/10000 < cut (2*ρ/5) := by
  have he := Real.log_pos ((one_lt_div h.total.pos).mpr (h.total.low.trans h.total.high))
  have hl := pow_lt_pow_left₀ (width h ht hc) he.le (show (2:ℕ) ≠ 0 by decide)
  refine exp_floor.trans (Real.exp_lt_exp.mpr ?_)
  linarith only [hl,amplitude h ht]

#print axioms amplitude
#print axioms width
#print axioms exp_floor
#print axioms cut_floor
end Erdos688.Harmony
