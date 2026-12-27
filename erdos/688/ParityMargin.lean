import ParityEntropy

/-!
# Margen bajo estimaciones explícitas para lisos y primos

Se usa la escala N = log(n)/n en la aplicación. La variable t es el
tamaño relativo de la corrección y e una cota para cada resto normalizado.
Las fórmulas analíticas se declaran como hipótesis independientes.
-/
namespace Erdos688.Center.Side
open Finset Real

noncomputable def loc (n r : ℕ) : ℝ := r / (n:ℝ)

structure Estimates (n : ℕ) (y N κ t e : ℝ) : Prop where
  low : ∀ r ≤ n, κ*shape t (loc n r) ≤ N*(smoothUpTo y r).card + e
  half : ∀ r ≤ n, N*(smoothUpTo y (r/2)).card ≤ κ*shape t (loc n r / 2) + e
  prime : ∀ r ≤ n, loc n r ≤ N*Nat.primeCounting r + e
  fourth : (1:ℝ)/4 ≤ N*Nat.primeCounting (n/4) + e
  end_full : N*Nat.primeCounting n ≤ 1 + e
  end_half : N*Nat.primeCounting (n/2) ≤ 1/2 + e

variable {n b : ℕ} {y N κ t e : ℝ}

theorem loc_range (hn : 8 ≤ n) (hb : b ≤ n) : 0 ≤ loc n b ∧ loc n b ≤ 1 := by
  have hp : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
  exact ⟨by unfold loc; positivity, (div_le_one hp).mpr (Nat.cast_le.mpr hb)⟩

theorem loc_right (hn : 8 ≤ n) (hb : b ≤ n) : loc n (n-b) = 1 - loc n b := by
  have hp : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
  rw [loc,loc,Nat.cast_sub hb,sub_div,div_self hp.ne']

theorem Estimates.clipped (h : Estimates n y N κ t e) (hr : b ≤ n) :
    max (loc n b) (1/4) ≤ N * Nat.primeCounting (max b (n/4)) + e := by
  rcases le_total b (n/4) with hb|hb
  · rw [max_eq_right hb]
    have hm : loc n b ≤ loc n (n/4) :=
      div_le_div_of_nonneg_right (Nat.cast_le.mpr hb) (Nat.cast_nonneg n)
    exact max_le (hm.trans (h.prime _ (by omega))) h.fourth
  rw [max_eq_left hb]
  rcases eq_or_lt_of_le hb with he|hl
  · rw [←he]
    exact max_le (h.prime _ (by omega)) h.fourth
  have hp : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
  have hc : (1:ℝ)/4 ≤ loc n b := by
    refine (le_div_iff₀ hp).mpr ?_
    have hx : (n:ℝ) ≤ 4*b := by exact_mod_cast (show n ≤ 4*b by omega)
    linarith
  rw [max_eq_left hc]
  exact h.prime _ hr

theorem scaled_cost (hn : 8 ≤ n) (hb : b ≤ n) (hy : ⌊y⌋₊ ≤ n/4)
    (hN : 0 ≤ N) (hs : Estimates n y N κ t e) (a : ℕ → ℕ) :
    κ-1+κ*t*offset (loc n b) + 2*credit (loc n b) ≤
      2*N*(holes n b y a).card + 2*N + 16*e := by
  have hc := mul_le_mul_of_nonneg_left (Nat.cast_le (α := ℝ) |>.mpr
    (parity_cost hn hb hy a)) hN
  push_cast at hc
  have hd : n-b ≤ n := Nat.sub_le _ _
  have h₁ := hs.low (n-b) hd
  have h₂ := hs.half (n-b) hd
  have h₃ := hs.clipped hd
  rw [loc_right hn hb] at h₁ h₂ h₃
  have he := congrArg (fun w : ℝ => κ*w) (shape_two t (loc n b))
  unfold credit
  linarith only [hc,he,h₁,h₂,h₃,hs.low b hb,hs.half b hb,hs.clipped hb,hs.end_full,hs.end_half]

theorem uniform_cost (hn : 8 ≤ n) (hb : b ≤ n) (hy : ⌊y⌋₊ ≤ n/4)
    (hN : 0 ≤ N) (hv : 0 ≤ κ*t) (hw : κ*t ≤ 1/2) (hs : Estimates n y N κ t e)
    (a : ℕ → ℕ) :
    κ-1+κ*t*offset (1/4) ≤ 2*N*(holes n b y a).card + 2*N + 16*e := by
  obtain ⟨hx,hu⟩ := loc_range hn hb
  linarith only [scaled_cost hn hb hy hN hs a, offset_all hx hu hv hw]

theorem endpoint_gap (hn : 8 ≤ n) (hb : b ≤ n) (hy : ⌊y⌋₊ ≤ n/4)
    (hN : 0 ≤ N) (ht : 0 < t) (hw : t ≤ 1/2) (hs : Estimates n y N 1 t e)
    (he : 2*N + 16*e ≤ t/10) (a : ℕ → ℕ) :
    t/20 < N*(holes n b y a).card := by
  have hm := uniform_cost hn hb hy hN (κ:=1) (t:=t) (by simpa using ht.le) (by simpa using hw) hs a
  linarith only [hm,he,mul_lt_mul_of_pos_left offset_lower ht]

#print axioms scaled_cost
#print axioms uniform_cost
#print axioms endpoint_gap
end Erdos688.Center.Side
