import FirstRatio

/-!
# Equivalencia de márgenes positivos

Las dos nociones admiten un límite inferior, sin suponer convergencia.
Los umbrales de este archivo se expresan como fracciones de n.
-/

namespace Erdos688.First
open Finset Sync Bands Redundancy Filter Topology

def FirstMargin (u a v ρ : ℝ) : Prop :=
  ∀ w < ρ, ∀ᶠ n : ℕ in atTop, Barrier n (band n u a) (band n a v) ((n:ℝ)*w)

def LossMargin (u v ρ : ℝ) : Prop :=
  ∀ w < ρ, ∀ᶠ n : ℕ in atTop, Waste n (band n u v) ((n:ℝ)*w)

theorem first_to_loss {u a v ρ : ℝ} (h : Span u a v) (ht : FirstMargin u a v ρ) :
    LossMargin u v ρ := by
  intro w hw
  filter_upwards [ht w hw, eventually_ge_atTop (1:ℕ)] with n hb hn
  rw [← append_bands hn h]
  exact barrier_waste (separate ..) (fun p hp => (prime_mem _ _ _ p hp).pos) hb

noncomputable def scale (r : ℝ) : ℝ := min 1 (r^2) / factor r

theorem scale_pos {r : ℝ} (hr : 0 < r) : 0 < scale r :=
  div_pos (lt_min (by norm_num) (by positivity)) (factor_pos hr.le)

theorem loss_margin_back {u a v ρ : ℝ} (h : Span u a v) (ht : LossMargin u v ρ) :
    FirstMargin u a v (scale (ratio u a v)*ρ) := by
  let r := ratio u a v
  have hr : 0 < r := ratio_pos h
  have hf := factor_pos hr.le
  have hc : 0 < min 1 (r^2) := lt_min (by norm_num) (by positivity)
  intro w hw
  change w < min 1 (r^2) / factor r * ρ at hw
  rw [div_mul_eq_mul_div, lt_div_iff₀ hf] at hw
  obtain ⟨d,hwd,hd⟩ := exists_between
    (show w*factor r/min 1 (r^2) < ρ by rw [div_lt_iff₀ hc, mul_comm ρ]; exact hw)
  have he := (toll_limit h).eventually_lt_const
    (show 0 < 2*(min 1 (r^2)*d - w*factor r) by linarith only [(div_lt_iff₀ hc).mp hwd])
  filter_upwards [ht d hd, he, eventually_gt_atTop (0:ℕ)] with n h₁ h₂ hn
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  rw [← append_bands hn h] at h₁
  intro b hb
  refine le_trans ?_ (compare_barrier (separate ..) (prime_mem _ _ _) (prime_mem _ _ _)
    hr.le h₁ b hb)
  rw [le_div_iff₀ hf]
  linarith only [(div_lt_iff₀ hn').mp h₂]

theorem positive_iff {u a v : ℝ} (h : Span u a v) :
    (∃ ρ > 0, FirstMargin u a v ρ) ↔ (∃ ρ > 0, LossMargin u v ρ) := by
  constructor
  · rintro ⟨ρ,hρ,ht⟩
    exact ⟨ρ,hρ,first_to_loss h ht⟩
  rintro ⟨ρ,hρ,ht⟩
  exact ⟨_, mul_pos (scale_pos (ratio_pos h)) hρ, loss_margin_back h ht⟩

#print axioms first_to_loss
#print axioms scale_pos
#print axioms loss_margin_back
#print axioms positive_iff
end Erdos688.First
