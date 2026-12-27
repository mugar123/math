import APMass

/-!
# Erdős 688 · Restricción a multiplicidades intermedias

Para cada θ > 261/1400 se controla el exceso en los grados d ≥ n^θ.
En particular bastaría estudiar el intervalo 5 ≤ d < n^0,1865.
-/

open Filter
namespace Erdos688.AP

open Window PrimeBridge Finset
open Peak (holes)

noncomputable def high (n : ℕ) (a : ℕ → ℕ) (θ : ℝ) :=
  (interval n).filter fun m => (n:ℝ)^θ ≤ (d n a m:ℝ)

noncomputable def middle (n : ℕ) (a : ℕ → ℕ) (θ : ℝ) :=
  (interval n).filter fun m => 5 ≤ d n a m ∧ (d n a m:ℝ) < (n:ℝ)^θ

theorem upper_card {n : ℕ} (a : ℕ → ℕ) (θ b : ℝ) (hn : 0 < n)
    (hd : ∑ m ∈ interval n, (d n a m)^2 ≤ 2*n)
    (he : 2 ≤ (n:ℝ)^(b + 2*θ - 1)) :
    ((high n a θ).card:ℝ) ≤ (n:ℝ)^b := by
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  have h₀ : ∑ m ∈ high n a θ, (d n a m)^2 ≤ 2*n :=
    (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)).trans hd
  have h₁ : ∑ m ∈ high n a θ, (d n a m:ℝ)^2 ≤ 2*(n:ℝ) := by exact_mod_cast h₀
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < ((n:ℝ)^θ)^2 by positivity)
  calc
    _ = ∑ _m ∈ high n a θ, ((n:ℝ)^θ)^2 := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ m ∈ high n a θ, (d n a m:ℝ)^2 := by
      refine sum_le_sum fun m hm => pow_le_pow_left₀ (by positivity) (mem_filter.mp hm).2 2
    _ ≤ 2*(n:ℝ) := h₁
    _ ≤ (n:ℝ)^(b + 2*θ - 1) * (n:ℝ) := mul_le_mul_of_nonneg_right he hn'.le
    _ = _ := by
      rw [← Real.rpow_mul_natCast hn'.le, ← Real.rpow_add hn', Real.rpow_sub_one hn'.ne',
        div_mul_cancel₀ _ hn'.ne']
      push_cast
      ring_nf

theorem eventually_high_small {θ : ℝ} (hθ : 261/1400 < θ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 1000000 * mass n a (high n a θ) ≤ 19395*n ∧
      19149*n ≤ 10000000 * (mass n a (middle n a θ) + 4*(holes n a).length) := by
  obtain ⟨b,hb,hb'⟩ := exists_between (show 1-2*θ < (439:ℝ)/700 by linarith)
  have he := (tendsto_rpow_atTop (show 0 < b+2*θ-1 by linarith)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_d_sq, he.eventually (eventually_ge_atTop 2),
    eventual_mass_bound hb', eventual_outside hb'] with n hn hd he' hu hl a
  have hc := upper_card a θ b hn (hd a) he'
  have hs : high n a θ ⊆ interval n := filter_subset _ _
  refine ⟨hu a _ hs hc, ?_⟩
  have hx : interval n \ high n a θ = (interval n).filter fun m => (d n a m:ℝ) < (n:ℝ)^θ := by
    ext m
    rw [Finset.mem_sdiff, high, Finset.mem_filter, Finset.mem_filter, ← not_le]
    tauto
  have hmass : mass n a (middle n a θ) = mass n a (interval n \ high n a θ) := by
    rw [hx, mass, mass, middle, sum_filter, sum_filter]
    refine sum_congr rfl ?_
    intro m _
    by_cases h : 5 ≤ d n a m
    · simp [h]
    · simp [h, excess, Nat.sub_eq_zero_of_le (show d n a m ≤ 4 by omega)]
  rw [hmass]
  exact hl a _ hs hc

theorem eventual_pattern_middle {θ : ℝ} (hθ : 261/1400 < θ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      19149*n ≤ 10000000 * mass n a (middle n a θ) := by
  filter_upwards [eventually_high_small hθ] with n he a ha
  simpa only [Stair.zero_holes ha, List.length_nil, Nat.mul_zero, Nat.add_zero] using (he a).2

/-- El supuesto no está demostrado. El coeficiente 0,00191 es estrictamente
    menor que el mínimo 0,0019149 forzado por una cobertura. -/
theorem limsup_le_of_pattern_bound {θ : ℝ} (hθ : 261/1400 < θ)
    (h : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a →
      100000 * mass n a (middle n a θ) ≤ 191*n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  apply limsup_le_of_excess
  filter_upwards [eventual_pattern_middle hθ, h, eventually_gt_atTop (0:ℕ)] with n he hu hn a ha
  have h₁ := he a ha
  have h₂ := hu a ha
  omega

theorem eventually_cover_middle :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      19149*n ≤ 10000000 * mass n a (middle n a (99/500)) :=
  eventual_pattern_middle (by norm_num)

theorem limsup_le_of_middle_bound
    (h : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a →
      100000 * mass n a (middle n a (99/500)) ≤ 191*n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 :=
  limsup_le_of_pattern_bound (by norm_num : (261:ℝ)/1400 < 99/500) h

/-- Con θ = 0,1865 basta excluir esta cantidad de exceso en grados intermedios. -/
theorem pattern_1865 :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      19149*n ≤ 10000000 * mass n a (middle n a (373/2000)) :=
  eventual_pattern_middle (by norm_num)

#print axioms pattern_1865
#print axioms eventual_pattern_middle
#print axioms limsup_le_of_pattern_bound
#print axioms upper_card
#print axioms eventually_high_small
#print axioms eventually_cover_middle
#print axioms limsup_le_of_middle_bound
end Erdos688.AP
