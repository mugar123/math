import ReturnFive

/-!
# Consecuencias para el corte 9/25

Las constantes de las progresiones no dependen del cociente exigido
entre las dos distancias. El umbral a partir del cual se garantiza
la conclusión sí puede depender de ese cociente.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

theorem power_four_seven (D : ℕ) {γ : ℝ} (hg : γ < 4/7) :
    ∀ᶠ n : ℕ in atTop, ∀ m : ℕ, n^4 ≤ D*m^7 → (n:ℝ)^γ < (m:ℝ) := by
  have ht := (tendsto_rpow_atTop (show (0:ℝ) < 4-γ*7 by linarith)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [eventually_gt_atTop (0:ℕ),ht.eventually (eventually_gt_atTop (D:ℝ))]
    with n hn h m hm
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  change (D:ℝ) < (n:ℝ) ^ ((4:ℝ) - γ * 7) at h
  have hh : (D:ℝ)*((n:ℝ)^γ)^7 < (n:ℝ)^4 := by
    rw [← Real.rpow_mul_natCast hn'.le]
    norm_num
    rw [Real.rpow_sub hn', show (4:ℝ) = ((4:ℕ):ℝ) by norm_num,
      Real.rpow_natCast] at h
    exact (lt_div_iff₀ (by positivity)).mp h
  by_contra! hle
  have hx := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Nat.cast_nonneg _) hle 7)
    (Nat.cast_nonneg (α:=ℝ) D)
  exact (not_le_of_gt (hx.trans_lt hh)) (by exact_mod_cast hm)

theorem spread_eight (K : ℕ) {γ : ℝ} (hg : γ < 4/7) :
    ∃ B D : ℕ, 0 < B ∧ ∀ T : ℕ, ∀ᶠ n : ℕ in atTop,
    ∀ (a : ℕ → ℕ) (E Z : Finset ℕ), 50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
    Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
    ∃ S : Finset ℕ, n ≤ D*(AP.steps S).card ∧ (n:ℝ)^γ < (S.card:ℝ) ∧
      ∀ x ∈ S, Witness n a E Z B T x := by
  obtain ⟨B,D,hb,h⟩ := five_points K
  refine ⟨B,D,hb,fun T => ?_⟩
  filter_upwards [h T,power_four_seven D hg] with n hh hp a E Z hu he hz hs
  obtain ⟨S,hd,hc,hw⟩ := hh a E Z hu he hz hs
  exact ⟨S,hd,hp _ hc,hw⟩

theorem return_cover :
    ∃ B D : ℕ, 0 < B ∧ ∀ T : ℕ, ∀ᶠ n : ℕ in atTop,
    ∀ a : ℕ → ℕ, Covers n a →
      ∃ S : Finset ℕ, n ≤ D*(AP.steps S).card ∧ (n:ℝ)^(0.5714:ℝ) < (S.card:ℝ) ∧
      ∀ x ∈ S, Witness n a ∅ ∅ B T x := by
  obtain ⟨B,D,hb,h⟩ := spread_eight 0 (γ:=0.5714) (by norm_num)
  refine ⟨B,D,hb,fun T => ?_⟩
  filter_upwards [h T] with n hh a ha
  exact hh a ∅ ∅ (by rw [zero_holes ha]; simp) (by norm_num [weight]) (empty_subset _) (by simp)

theorem holes_few_eight {γ : ℝ} (hg : γ < 4/7) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, ((frequent n a ∅).card:ℝ) ≤ (n:ℝ)^γ →
      n < 50000*(holes n a).length := by
  obtain ⟨B,D,_,h⟩ := spread_eight 0 hg
  filter_upwards [h 0] with n hh a hc
  by_contra! hu
  obtain ⟨S,_,hs,hw⟩ := hh a ∅ ∅ hu (by norm_num [weight]) (empty_subset _) (by simp)
  have he : S ⊆ frequent n a ∅ := by
    intro x hx
    obtain ⟨p,q,d,g,_,_,_,_,_,_,_,_,_,_,_,_,hf,hl,_⟩ := hw x hx
    have hm : x ∈ five x d g := mem_insert_self _ _
    exact mem_filter.mpr ⟨(mem_sdiff.mp (hf hm)).1,(hl x hm).1⟩
  exact hs.not_ge ((show (S.card:ℝ) ≤ (frequent n a ∅).card by
    exact_mod_cast card_le_card he).trans hc)

#print axioms power_four_seven
#print axioms spread_eight
#print axioms return_cover
#print axioms holes_few_eight
end Erdos688.Return
