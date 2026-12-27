import ShiftCapacity

/-!
# Margen de paridad con dos tramos libres

Se distinguen la parte baja de la masa de los primos desplazados,
el primer recuento de criba y las dos estimaciones para las listas.
Las estimaciones analíticas tienen el carácter de hipótesis.
-/
namespace Erdos688.Center.Shift
open Finset Side

noncomputable def mass (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) :=
  ∑ p ∈ moved n b z y a, (1:ℝ)/p

noncomputable def nearMass (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) :=
  ∑ p ∈ (moved n b z y a).filter (fun p : ℕ => (p:ℝ) ≤ y^2), (1:ℝ)/p

variable {n b z D : ℕ} {y N κ t e U C R : ℝ} {a : ℕ → ℕ}

theorem mass_pos : 0 ≤ mass n b z y a :=
  sum_nonneg fun _ _ => by positivity

/-- U es el crecimiento de la cuenta lisa por un factor desplazado.
R mide el aumento de masa por encima de y² en la primera criba. -/
structure Counts (n b z D : ℕ) (y : ℝ) (a : ℕ → ℕ) (N e U C R : ℝ) : Prop where
  near : nearMass n b z y a ≤ 7/10
  coarse : R*(mass n b z y a - nearMass n b z y a) ≤ 6 + N*(uncovered n b z y a).card
  rescue : N*(rescues n b z y a).card ≤ C*mass n b z y a + e
  extra : mass n b z y a ≤ 3/4 →
    (1-mass n b z y a-e)*(U*mass n b z y a) ≤ 2*N*(entries n b z y a D).card + e

theorem close_mass (hc : Counts n b z D y a N e U C R)
    (hh : N*(uncovered n b z y a).card ≤ 1) (hr : 140 ≤ R) :
    mass n b z y a ≤ 3/4 := by
  by_contra! h
  have ha : 1/20 < mass n b z y a - nearMass n b z y a := by linarith only [h,hc.near]
  have hb : (7:ℝ) < R*(mass n b z y a - nearMass n b z y a) := by
    calc
      (7:ℝ) = 140*(1/20) := by norm_num
      _ < 140*(mass n b z y a - nearMass n b z y a) :=
        mul_lt_mul_of_pos_left ha (by norm_num)
      _ ≤ _ := mul_le_mul_of_nonneg_right hr (by linarith only [ha])
  linarith only [hb,hc.coarse,hh]

theorem net_gain (hc : Counts n b z D y a N e U C R)
    (hh : N*(uncovered n b z y a).card ≤ 1) (hr : 140 ≤ R)
    (he : e ≤ 1/8) (hu : 0 ≤ U) (hC : 32*C ≤ U) :
    2*N*(rescues n b z y a).card + U*mass n b z y a / 16 ≤
      2*N*(entries n b z y a D).card + 3*e := by
  have hl := close_mass hc hh hr
  have h₀ : 0 ≤ mass n b z y a := mass_pos
  have h₁ := mul_le_mul_of_nonneg_right (show 1/8 ≤ 1-mass n b z y a-e by
    linarith only [hl,he]) (mul_nonneg hu h₀)
  have h₂ := mul_le_mul_of_nonneg_right hC h₀
  linarith only [h₁,h₂,hc.rescue,hc.extra hl]

theorem scaled_lists (hn : 8 ≤ n) (hb : b ≤ n) (hy : ⌊y⌋₊ ≤ n/4)
    (hN : 0 ≤ N) (hs : Estimates n y N κ t e) (a : ℕ → ℕ) (z D : ℕ) :
    κ-1+κ*t*offset (loc n b) + 2*credit (loc n b) + 2*N*(entries n b z y a D).card ≤
      2*N*(uncovered n b z y a).card + 2*N*(rescues n b z y a).card + 2*N + 16*e := by
  have hc := mul_le_mul_of_nonneg_left (Nat.cast_le (α := ℝ) |>.mpr
    (two_lists hn hb hy a z D)) hN
  push_cast at hc
  have hd : n-b ≤ n := Nat.sub_le _ _
  have h₁ := hs.low (n-b) hd
  have h₂ := hs.half (n-b) hd
  have h₃ := hs.clipped hd
  rw [loc_right hn hb] at h₁ h₂ h₃
  have he := congrArg (fun w : ℝ => κ*w) (shape_two t (loc n b))
  unfold credit
  linarith only [hc,he,h₁,h₂,h₃,hs.low b hb,hs.half b hb,hs.clipped hb,hs.end_full,hs.end_half]

theorem critical_net (hn : 8 ≤ n) (hb : b ≤ n) (hy : ⌊y⌋₊ ≤ n/4)
    (hN : 0 ≤ N) (ht : 0 < t) (hw : t ≤ 1/2) (hs : Estimates n y N 1 t e)
    (hc : Counts n b z D y a N e U C R)
    (hh : N*(uncovered n b z y a).card ≤ 1) (hr : 140 ≤ R)
    (he : 2*N + 19*e ≤ t/10) (hu : 0 ≤ U) (hC : 32*C ≤ U) :
    t/20 + U*mass n b z y a / 32 < N*(uncovered n b z y a).card := by
  obtain ⟨hl,hh'⟩ := loc_range hn hb
  have hn' := net_gain hc hh hr (by linarith only [he,hw,hN]) hu hC
  linarith only [scaled_lists hn hb hy hN hs a z D, hn',offset_all hl hh' ht.le hw,
    he,mul_lt_mul_of_pos_left offset_lower ht]

#print axioms close_mass
#print axioms net_gain
#print axioms scaled_lists
#print axioms critical_net
end Erdos688.Center.Shift
