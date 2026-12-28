import PrimeMass
import BandLimit

/-!
# Erdős 688 · Una suma telescópica para el tramo de 2/5 a 7/16

La pérdida por completar primos cuesta log p / (log n − log p)
en cada fila del segundo tramo. Ordenamos los primos de mayor a menor
y usamos la masa log p / p acumulada para controlar cada denominador.
El error 7 de Mertens solo se paga una vez.
-/

namespace Erdos688.Seventh
open Finset Filter Bands Topology

noncomputable def wt (p : ℕ) := Real.log p / (p:ℝ)
noncomputable def kernel (L : ℝ) (p : ℕ) := wt p / (L - Real.log p)

private theorem weight_nonneg (p : ℕ) : 0 ≤ wt p :=
  div_nonneg (Real.log_natCast_nonneg _) (Nat.cast_nonneg _)

private theorem mass {Y Z : ℝ} {S : Finset ℕ} (hZ : 1 ≤ Z) (hZY : Z ≤ Y)
    (hS : ∀ p ∈ S, Z < (p:ℝ) ∧ (p:ℝ) ≤ Y ∧ p.Prime) :
    (∑ p ∈ S, wt p) ≤ Real.log Y - Real.log Z + 6 := by
  let A := (Icc 1 ⌊Z⌋₊).filter Nat.Prime
  let B := (Icc 1 ⌊Y⌋₊).filter Nat.Prime
  have hd : Disjoint A S := by
    refine disjoint_left.mpr ?_
    intro p hp hx
    have hu := (mem_Icc.mp (mem_filter.mp hp).1).2
    exact (hS p hx).1.not_ge ((Nat.cast_le.mpr hu).trans
      (Nat.floor_le (zero_le_one.trans hZ)))
  have hs : A ∪ S ⊆ B := by
    intro p hp
    rcases mem_union.mp hp with hp | hp
    · obtain ⟨hl, hpr⟩ := mem_filter.mp hp
      obtain ⟨h₁,h₂⟩ := mem_Icc.mp hl
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨h₁,h₂.trans (Nat.floor_mono hZY)⟩,hpr⟩
    · obtain ⟨_,h₂,hpr⟩ := hS p hp
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hpr.one_le,Nat.le_floor h₂⟩,hpr⟩
  have hu : ∑ p ∈ A ∪ S, wt p ≤ ∑ p ∈ B, wt p :=
    sum_le_sum_of_subset_of_nonneg hs (fun p _ _ => weight_nonneg p)
  rw [sum_union hd] at hu
  have hl : -3 ≤ (∑ p ∈ A, wt p) - Real.log Z :=
    (abs_le.mp (PrimeMass.mertens_explicit hZ)).1
  have hh : (∑ p ∈ B, wt p) - Real.log Y ≤ 3 :=
    (abs_le.mp (PrimeMass.mertens_explicit (hZ.trans hZY))).2
  linarith only [hu,hl,hh]

private theorem log_step {A d : ℝ} (ha : 0 < A) (hd : 0 ≤ d) :
    d/(A+d) ≤ Real.log (A+d) - Real.log A := by
  have hb := add_pos_of_pos_of_nonneg ha hd
  have h := Real.log_le_sub_one_of_pos (div_pos ha hb)
  rw [Real.log_div ha.ne' hb.ne'] at h
  have he : A/(A+d) + d/(A+d) = 1 := by rw [← add_div,div_self hb.ne']
  linarith only [h,he]

private theorem kernel_bound {Y L B : ℝ} (hb : B = L - Real.log Y - 7) (hb' : 0 < B)
    {S : Finset ℕ} (hs : ∀ p ∈ S, (p:ℝ) ≤ Y ∧ p.Prime) :
    ∑ p ∈ S, kernel L p ≤ Real.log (B + ∑ p ∈ S, wt p) - Real.log B := by
  induction S using Finset.induction_on_min with
  | empty => simp
  | insert p S hp ih =>
    have hnot : p ∉ S := fun h => (hp p h).false
    have hS (q : ℕ) (hq : q ∈ S) := hs q (mem_insert_of_mem hq)
    have htail := ih hS
    obtain ⟨hy,hpr⟩ := hs p (mem_insert_self _ _)
    have hp' : 1 ≤ (p:ℝ) := by exact_mod_cast hpr.one_le
    have hm := mass (S:=S) hp' hy fun q hq => ⟨Nat.cast_lt.mpr (hp q hq), hS q hq⟩
    have hw : wt p ≤ 1 := by
      rw [wt,div_le_iff₀ (zero_lt_one.trans_le hp')]
      linarith only [Real.log_le_sub_one_of_pos (zero_lt_one.trans_le hp')]
    let A := B + ∑ q ∈ S, wt q
    have ha : 0 < A := add_pos_of_pos_of_nonneg hb' (sum_nonneg fun q _ => weight_nonneg q)
    have hd := weight_nonneg p
    have hc : A + wt p ≤ L - Real.log p := by
      unfold A
      linarith only [hw,hm,hb]
    have he : kernel L p ≤ Real.log (A+wt p) - Real.log A :=
      (div_le_div_of_nonneg_left hd (add_pos_of_pos_of_nonneg ha hd) hc).trans (log_step ha hd)
    rw [sum_insert hnot, sum_insert hnot, add_comm (wt p), ← add_assoc]
    unfold A at he
    linarith only [he,htail]

private theorem shrink {u v L B e : ℝ} (hu : u < 1) (hv : v < 1)
    (hl : 0 < L) (he : 0 < e) (hB : B = (1-v)*L-7) (hbig : 7/e ≤ B) :
    Real.log ((1-u)*L) - Real.log B ≤ Real.log ((1-u)/(1-v)) + e := by
  have hb : 0 < B := lt_of_lt_of_le (by positivity) hbig
  have h₁ := sub_pos.mpr hu
  have h₂ := sub_pos.mpr hv
  have hp := mul_pos h₂ hl
  have h := Real.log_le_sub_one_of_pos (div_pos hp hb)
  have hc : (1-v)*L/B ≤ 1+e := by
    rw [div_le_iff₀ hb]
    have := (div_le_iff₀ he).mp hbig
    linarith only [this,hB]
  rw [Real.log_div hp.ne' hb.ne', Real.log_mul h₂.ne' hl.ne'] at h
  rw [Real.log_mul h₁.ne' hl.ne', Real.log_div h₁.ne' h₂.ne']
  linarith only [h,hc]

/-- Parte no constante del precio de las filas. El extremo v está incluido. -/
theorem kernel_eventually {u v e : ℝ} (hu : 0 < u) (huv : u < v) (hv : v < 1) (he : 0 < e) :
    ∀ᶠ n : ℕ in atTop, ∑ p ∈ band n u v, kernel (Real.log n) p ≤
      Real.log ((1-u)/(1-v)) + e := by
  have ht := Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_gt_atTop (1:ℕ),
    ht.eventually (eventually_ge_atTop ((7/e+7)/(1-v)))] with n hn hm
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hl := Real.log_pos hn'
  let L := Real.log n
  let B := (1-v)*L-7
  have hbig : 7/e ≤ B := by
    change (7/e+7)/(1-v) ≤ Real.log n at hm
    have := (div_le_iff₀ (sub_pos.mpr hv)).mp hm
    unfold B L
    linarith only [this]
  have hb : 0 < B := lt_of_lt_of_le (by positivity) hbig
  have hb' : B = L - Real.log ((n:ℝ)^v) - 7 := by
    rw [Real.log_rpow hn0]
    unfold B L
    ring
  have hs (p : ℕ) (hp : p ∈ band n u v) :=
    (mem_band n p u v).mp hp
  have ht' := kernel_bound hb' hb (S:=band n u v)
    (fun p hp => ⟨(hs p hp).1.2, (hs p hp).2⟩)
  have hw := mass (S:=band n u v) (Real.one_lt_rpow hn' hu).le
    (Real.rpow_le_rpow_of_exponent_le hn'.le huv.le)
    (fun p hp => ⟨(hs p hp).1.1,(hs p hp).1.2,(hs p hp).2⟩)
  rw [Real.log_rpow hn0, Real.log_rpow hn0] at hw
  have hx : B + ∑ p ∈ band n u v, wt p ≤ (1-u)*L := by
    unfold B L
    linarith only [hw]
  have hd := Real.log_le_log (add_pos_of_pos_of_nonneg hb
    (sum_nonneg (s:=band n u v) (fun p _ => weight_nonneg p))) hx
  have hh := shrink (huv.trans hv) hv hl he (B:=B) rfl hbig
  unfold L at ht' hd hh
  linarith only [ht', hd, hh]

#print axioms kernel_eventually
end Erdos688.Seventh
