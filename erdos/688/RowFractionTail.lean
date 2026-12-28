import RowFractionLoss
import RowFractionProfile
import SeventhTail

/-!
# Erdős 688 · Franja adicional con las clases que quedan

A partir de v = a/(1+a) se completa la hipótesis dentro de cada fila.
La cuenta de los socios reales usa únicamente q > p. Al sumar aparece
el núcleo log p / (p (log n - log p)) de SeventhTail.
-/

namespace Erdos688.RowFraction
open Bands Finset Filter Redundancy Local Topology
open Seventh (kernel kernel_eventually)

/-- Aporte del tramo adicional de exponentes (v,s] a la pérdida dividida por n. -/
noncomputable def tailGain (a v s δ : ℝ) : ℝ :=
  Real.log (s/v) - (1-δ)/a * Real.log ((1-v)/(1-s))

private theorem tail_rows {a b d v s : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hv : a/(1+a) ≤ v) (hs : s < 1) (hd : d < 1) (h : d < density a b) :
    ∀ᶠ n : ℕ in atTop, ∀ c : ℝ, c ≤ v → ∀ z : ℕ → ℕ, ∀ p ∈ band n v s,
      (n:ℝ) * ((p:ℝ)⁻¹ - (1-d)/a * kernel (Real.log n) p) ≤
        (charged n (band n c 1) z p : ℝ) + 1 := by
  obtain ⟨L,hL⟩ := eventually_atTop.1 (completed ha hb hd h)
  have ht := (tendsto_rpow_atTop (sub_pos.mpr hs)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_gt_atTop (1:ℕ), ht.eventually (eventually_ge_atTop (L:ℝ))]
    with n hn hl c hc z p hp
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  obtain ⟨⟨hlo,hhi⟩,hp'⟩ := (mem_band ..).mp hp
  have hp0 : 0 < (p:ℝ) := Nat.cast_pos.mpr hp'.pos
  let M := n/p+1
  let S := Real.log n - Real.log p
  obtain ⟨hx,hy⟩ := length_bounds hn.le hp' hhi
  have hM : L ≤ M := Nat.cast_le.mp (le_trans hl (hx.trans hy.le))
  have hs0 : 0 < S := by
    have hu := Real.log_le_log hp0 hhi
    rw [Real.log_rpow hn0] at hu
    exact sub_pos.mpr (hu.trans_lt (mul_lt_of_lt_one_left (Real.log_pos hn') hs))
  have hsm : S ≤ Real.log M := by
    rw [show S = Real.log ((n:ℝ)/p) from (Real.log_div hn0.ne' hp0.ne').symm]
    exact Real.log_le_log (div_pos hn0 hp0) hy.le
  have hsp : a*S ≤ Real.log p := by
    have hu := Real.log_lt_log (Real.rpow_pos_of_pos hn0 _) hlo
    rw [Real.log_rpow hn0] at hu
    have h₀ := hv.trans_lt ((lt_div_iff₀ (Real.log_pos hn')).mpr hu)
    have h₁ := (div_lt_div_iff₀ (by positivity : 0 < 1+a) (Real.log_pos hn')).mp h₀
    unfold S
    linarith only [h₁]
  have hQ : ∀ q ∈ mods M p, q.Prime ∧ p < q ∧ q ∈ band n c 1 := by
    intro q hq
    obtain ⟨hqm,hpr⟩ := mem_filter.mp hq
    obtain ⟨hpq,hqM⟩ := mem_Ioc.mp hqm
    rw [mem_band,Real.rpow_one]
    have hcp := ((mem_band ..).mp (Sync.band_inside hn.le hc hs.le hp)).1.1
    exact ⟨hpr,hpq,⟨hcp.trans (Nat.cast_lt.mpr hpq),
      Nat.cast_le.mpr (hqM.trans (Nat.div_lt_self hn.le hp'.one_lt))⟩,hpr⟩
  obtain ⟨y,hy'⟩ := transfer z hp'.pos hQ
  let R := 1 - (1-d)/a * (Real.log p / S)
  have heq : (n:ℝ) * ((p:ℝ)⁻¹ - (1-d)/a * kernel (Real.log n) p) = R * ((n:ℝ)/p) := by
    unfold R S kernel Seventh.wt
    ring
  rw [heq]
  rcases le_total R 0 with hr|hr
  · exact (mul_nonpos_of_nonpos_of_nonneg hr (by positivity)).trans (by positivity)
  have he : (R * M : ℝ) ≤ ((covered M p y).card : ℝ) := hL M hM S hs0 hsm p hsp y
  have hu : (covered M p y).card ≤ charged n (band n c 1) z p + 1 := hy'
  exact ((mul_le_mul_of_nonneg_left hy.le hr).trans he).trans (by exact_mod_cast hu)

private theorem choose_error {a v s δ w : ℝ} (hw : w < tailGain a v s δ) :
    ∃ e : ℝ, 0 < e ∧ w < Real.log (s/v) - e -
      (1-(δ-e))/a * (Real.log ((1-v)/(1-s)) + e) := by
  let f := fun e : ℝ => Real.log (s/v) - e - (1-(δ-e))/a * (Real.log ((1-v)/(1-s)) + e)
  have h₁ : w < f 0 := by simpa only [f,tailGain,sub_zero,add_zero] using hw
  have h₂ : Continuous f := by unfold f; fun_prop
  have h₃ : Tendsto f (𝓝[>] 0) (𝓝 (f 0)) := h₂.continuousWithinAt
  have h₄ : ∀ᶠ e : ℝ in 𝓝[>] 0, 0 < e := self_mem_nhdsWithin
  exact (h₄.and (h₃.eventually_const_lt h₁)).exists

theorem tail_charged {a b δ v s w : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hv : a/(1+a) ≤ v) (hvs : v < s) (hs : s < 1)
    (hδ : δ ≤ 1) (h : δ ≤ density a b) (hw : w < tailGain a v s δ) :
    ∀ᶠ n : ℕ in atTop, ∀ c : ℝ, c ≤ v → ∀ z : ℕ → ℕ,
      (n:ℝ) * w < ∑ p ∈ band n v s, (charged n (band n c 1) z p : ℝ) := by
  have hv0 := (by positivity : 0 < a/(1+a)).trans_le hv
  obtain ⟨e,he,hgap⟩ := choose_error hw
  let d := δ-e
  have hd := sub_lt_self δ he
  have ht := tail_rows ha hb hv hs (hd.trans_le hδ) (hd.trans_le h)
  have hm := tendsto_lower hv0 hvs hs.le 1
  rw [one_mul] at hm
  filter_upwards [eventually_gt_atTop (0:ℕ),ht,kernel_eventually hv0 hvs hs he,
    hm.eventually_const_lt (sub_lt_self _ he)] with n hn hr hk hl c hc z
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  have hd0 : 0 ≤ (1-d)/a := div_nonneg (sub_nonneg.mpr (hd.trans_le hδ).le) ha.le
  have h₁ := hgap.trans_le (sub_le_sub hl.le (mul_le_mul_of_nonneg_left hk hd0))
  refine (mul_lt_mul_of_pos_left h₁ hn').trans_le ?_
  have hsum := sum_le_sum (hr c hc z)
  rw [← mul_sum, sum_sub_distrib, ← mul_sum, sum_add_distrib, sum_const,
    nsmul_eq_mul, mul_one] at hsum
  rw [lower,one_mul,sub_right_comm,mul_sub,mul_div_cancel₀ _ hn'.ne']
  exact sub_le_iff_le_add.mpr hsum

#print axioms tail_charged
end Erdos688.RowFraction
