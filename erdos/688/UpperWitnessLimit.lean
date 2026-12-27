import UpperWitnessBands

/-!
# De estimaciones de precios a exigencias uniformes

Los datos analíticos son hipótesis. Las cotas de huecos y de parejas
se aplican a todos los representantes y testigos a partir del mismo n.
-/

namespace Erdos688.Witness
open Finset Center Filter Topology Redundancy

structure Estimate (ξ : ℝ) (T : ℕ → Finset ℕ) (w M : ℕ → ℕ → ℝ) (m D : ℝ) : Prop where
  prices : ∀ᶠ n in atTop, Prices n (allowed ξ n \ T n) (w n) (M n) m
  margin : ∀ d < D, ∀ᶠ n in atTop,
    d < normFactor n * saving n (allowed ξ n) (T n) (w n) (M n)

variable {ξ m D b c β d δ r : ℝ} {w M : ℕ → ℕ → ℝ} {T : ℕ → Finset ℕ}

/-- Las dos sumas de B-222 se normalizan después de restar nA. -/
theorem estimate_of_totals {A : ℝ}
    (hp : ∀ᶠ n in atTop, Prices n (allowed ξ n \ T n) (w n) (M n) m)
    (ha : Tendsto (fun n : ℕ => normFactor n * ((∑ i ∈ Icc 1 n, w n i) - n*A))
      atTop (𝓝 0))
    (hc : Tendsto (fun n : ℕ => normFactor n *
        (n*A - ((∑ p ∈ allowed ξ n \ T n, M n p) + (T n).card)))
      atTop (𝓝 (D + Real.exp 1*ξ*A))) (hb : b ≤ D + Real.exp 1*ξ*A) :
    Estimate ξ T w M m b := by
  refine ⟨hp,?_⟩
  have hh := ha.add hc
  rw [zero_add] at hh
  intro t ht
  filter_upwards [hh.eventually_const_lt (ht.trans_le hb)] with n hn
  unfold saving
  linarith only [hn]

theorem extend_estimate (h : Estimate ξ (window β) w M m D)
    (hm : ∀ᶠ n in atTop, ∀ p ∈ freePrimes n \ window β n, 1 ≤ M n p) :
    Estimate ξ freePrimes w M m D := by
  constructor
  · filter_upwards [h.prices] with n hp
    have hs : allowed ξ n \ freePrimes n ⊆ allowed ξ n \ window β n := by
      intro p hq
      obtain ⟨ha,hb⟩ := mem_sdiff.mp hq
      exact mem_sdiff.mpr ⟨ha,fun hw => hb (window_subset β n hw)⟩
    exact ⟨hp.nonneg,hp.bounds,fun p hq => hp.pos p (hs hq),fun p hq => hp.cap p (hs hq)⟩
  · intro t ht
    filter_upwards [h.margin t ht,hm,free_allowed ξ,eventually_gt_atTop (1:ℕ)]
      with n hh hp hu hn
    exact hh.trans_le (mul_le_mul_of_nonneg_left
      (saving_mono (window_subset β n) hu hp) (scale_pos hn).le)

theorem eventual_holes (h : Estimate ξ T w M m D)
    (ht : Tendsto (fun n => normFactor n * (T n).card) atTop (𝓝 b)) (hc : c < b + D) :
    ∀ᶠ n in atTop, ∀ a : ℕ → ℕ, c < normFactor n * (holes n (allowed ξ n) (T n) a).card := by
  obtain ⟨e,he,he'⟩ := exists_between (show c - b < D by linarith only [hc])
  have hh := ht.eventually_const_lt (show c-e < b by linarith only [he])
  filter_upwards [h.prices,h.margin e he',hh,eventually_gt_atTop (1:ℕ)]
    with n hp hs ht' hn a
  have h₀ : 0 ≤ m * lost n (allowed ξ n \ T n) a :=
    mul_nonneg hp.nonneg (Nat.cast_nonneg _)
  have h₁ := (le_add_of_nonneg_right h₀).trans (before_card a hp)
  linarith only [ht',hs,mul_le_mul_of_nonneg_left h₁ (scale_pos hn).le]

theorem fraction (ht : Tendsto (fun n => normFactor n * (T n).card) atTop (𝓝 b))
    (hr : r*b < d) :
    ∀ᶠ n in atTop, ∀ k : ℕ, d < normFactor n * k → r * (T n).card < k := by
  filter_upwards [(ht.const_mul r).eventually_lt_const hr,eventually_gt_atTop (1:ℕ)]
    with n he hn k hk
  apply lt_of_mul_lt_mul_left _ (scale_pos hn).le
  linarith only [he,hk]

structure Demand (n : ℕ) (P T : Finset ℕ) (a f x : ℕ → ℕ) (w : ℕ → ℝ) (d r : ℝ) : Prop where
  count : d < normFactor n * (positive (covered n P T a) T f w).card
  share : r * T.card < (positive (covered n P T a) T f w).card
  pairs : ∀ p ∈ positive (covered n P T a) T f w,
    p ∈ doubles (covered n P (freePrimes n) a) (freePrimes n) f ∧
    fiber (covered n P T a) f p = {x p, x p+p} ∧ 1 < w (x p) + w (x p+p)

/-- El error δ se mide en unidades de n/log n. -/
theorem eventual_pairs (h : Estimate ξ T w M m D)
    (hs : ∀ n, T n ⊆ freePrimes n)
    (ht : Tendsto (fun n => normFactor n * (T n).card) atTop (𝓝 b))
    (hd : d + δ < D) (hr : r*b < d) :
    ∀ᶠ n in atTop, ∀ a f x : ℕ → ℕ,
      Dealt (covered n (allowed ξ n) (freePrimes n) a) (freePrimes n) a f →
      Matching (covered n (allowed ξ n) (freePrimes n) a) (freePrimes n) f x →
      normFactor n * (finalHoles n (allowed ξ n) a).card ≤ δ →
      Demand n (allowed ξ n) (T n) a f x (w n) d r := by
  filter_upwards [h.prices,h.margin _ hd,fraction ht hr,free_allowed ξ,eventually_gt_atTop (1:ℕ)]
    with n hp hm hh hu hn a f x hf hx hv
  have hg : Dealt (covered n (allowed ξ n) (T n) a) (T n) a f := restrict_deal hu hf (hs n)
  have hw (i : ℕ) (hi : i ∈ Icc 1 n) := (hp.bounds i hi).2
  have hc := gain_le_card covered_subset (hs n) hg hw
  have h₀ : 0 ≤ m * lost n (allowed ξ n \ T n) a :=
    mul_nonneg hp.nonneg (Nat.cast_nonneg _)
  have h₁ := (le_add_of_nonneg_right (Nat.cast_nonneg _)).trans (full_gain hg hp)
  have h₂ := ((le_add_of_nonneg_right h₀).trans h₁).trans (add_le_add_left hc _)
  have h₃ : d < normFactor n *
      (positive (covered n (allowed ξ n) (T n) a) (T n) f (w n)).card := by
    linarith only [hm,hv,mul_le_mul_of_nonneg_left h₂ (scale_pos hn).le]
  exact ⟨h₃,hh _ h₃,fun _ hq => positive_pair covered_subset (Subset.refl _) hf hx
    (covered_mono (hs n)) (hs n) hg hw hq⟩

#print axioms estimate_of_totals
#print axioms extend_estimate
#print axioms eventual_holes
#print axioms fraction
#print axioms eventual_pairs
end Erdos688.Witness
