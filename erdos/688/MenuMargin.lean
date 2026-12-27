import MenuLimits

/-!
# Paso del margen finito a la desigualdad estricta de límites
-/
namespace Erdos688.MenuBound
open Finset Anchor Filter Topology

theorem tendsto_left (k : ℝ) :
    Tendsto (fun n => left (α n) (Sync.weight (P n)) (y n) (diagScale n) (z n) k)
      atTop (𝓝 k) := by
  have hc : Tendsto (fun _ : ℕ => factor) atTop (𝓝 factor) := tendsto_const_nhds
  have h₁ := tendsto_y.const_add k
  have h₂ := tendsto_diag.const_mul ((1/2)*40^2*factor)
  have h₃ := (((((tendsto_s.pow 2).div_const 2).add
    (((tendsto_alpha.pow 3).mul tendsto_y).div_const 2)).mul tendsto_y).mul hc).mul
      (tendsto_z.const_add 1)
  have ht := (h₁.add h₂).add h₃.sqrt
  simpa only [add_zero, mul_zero, zero_mul, Real.sqrt_zero] using! ht

theorem tendsto_right (w : ℝ) :
    Tendsto (fun n => right (α n) (Sync.weight (P n)) (y n) (diagScale n) (z n)
      (t n) (r n) w) atTop (𝓝 (s^2/2-w)) := by
  have h₁ := ((tendsto_s.pow 2).sub ((tendsto_alpha.pow 2).mul tendsto_diag)).div_const 2
  have h₂ := (tendsto_t.mul (tendsto_s.pow 2)).div_const 2
  have h₃ := (((tendsto_alpha.pow 3).const_mul 3).mul tendsto_y).div_const 2
  have h₄ := ((tendsto_r.pow 2).sub tendsto_z).mul tendsto_r
  have ht := (((h₁.sub h₂).sub h₃).sub_const w).mul h₄
  simpa only [zero_mul, mul_zero, zero_div, sub_zero, one_pow, mul_one] using! ht

theorem margin_eventually {k w : ℝ} (hw : w < s^2/2-k) :
    ∀ᶠ n : ℕ in atTop, Margin n (H n) (P n) (n*w) (Sieve.constant (H n) * α n) 40
      (n*α n^3*k) (α n*r n) (α n) (α n*Q n) := by
  have he := (tendsto_left k).eventually_lt (tendsto_right w) (by linarith only [hw])
  filter_upwards [he, eventually_gt_atTop (0:ℕ)] with n h hn
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have hh : 0 < (H n:ℝ) := by exact_mod_cast height_pos n
  have ha := alpha_pos hn
  refine scale_margin (P n) (y:=y n) (t:=t n) (d:=diagScale n) (z:=z n)
    hn' hh ha (y_identity hn) ?_ ?_ ?_ h
  · rw [diagScale, mul_div_cancel₀ _ (pow_ne_zero 2 ha.ne')]
  · rw [z, mul_div_cancel₀ _ hh.ne']
  · rw [t, mul_div_cancel₀ _ hn'.ne']

theorem pair_lower_eventually :
    ∀ᶠ n : ℕ in atTop, (α n*Q n)^2 ≤ H n * (α n*r n)^2 := by
  have he := tendsto_z.eventually_lt (tendsto_r.pow 2) (by norm_num)
  filter_upwards [he] with n h
  have hh : (0:ℝ) < H n := by exact_mod_cast height_pos n
  have hs : Q n ^ 2 ≤ (H n:ℝ) * (r n)^2 := by
    rw [mul_comm]
    exact ((div_lt_iff₀ hh).mp h).le
  rw [mul_pow,mul_pow, mul_left_comm (H n:ℝ)]
  exact mul_le_mul_of_nonneg_left hs (sq_nonneg _)

theorem mass_upper : s < 117/400 := by
  unfold s
  apply (Real.log_lt_iff_lt_exp (by norm_num [u,v] : (0:ℝ) < v/u)).mpr
  refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 6)
  norm_num [Finset.sum_range_succ,Nat.factorial,u,v]

theorem mass_gap_eventually :
    ∀ᶠ n : ℕ in atTop,
      40 * (α n * Sync.weight (P n)) ≤ (40-1) * (3/10 * α n) := by
  filter_upwards [tendsto_s.eventually_lt_const mass_upper, eventually_gt_atTop (0:ℕ)]
    with n hs hn
  have hh := mul_le_mul_of_nonneg_left hs.le (alpha_pos hn).le
  linarith only [hh]

#print axioms tendsto_left
#print axioms tendsto_right
#print axioms margin_eventually
#print axioms pair_lower_eventually
#print axioms mass_upper
#print axioms mass_gap_eventually

end Erdos688.MenuBound
