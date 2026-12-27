import CoreEnergy

/-!
# Coste finito de exigir muchos grados simultáneos
-/
namespace Erdos688.Sync
open Finset Window Energy Redundancy PrimeBridge
open scoped Classical

theorem error_sum (n : ℕ) (X : Finset (Finset ℕ)) (S : Finset ℕ) (a : ℕ → ℕ) :
    ∑ m ∈ interval n, errors X S a m = ∑ T ∈ X, gap n S T a := by
  unfold errors gap
  rw [sum_comm]

theorem coherent_loss {n K : ℕ} {S P : Finset ℕ} {X : Finset (Finset ℕ)}
    (a : ℕ → ℕ) {τ D R : ℝ} (hsp : S ⊆ P)
    (hs : weight S ≤ 2) (ht : ∀ T ∈ X, 2*τ ≤ weight T)
    (hτ : 0 < τ) (hD : 0 < D) (hR : (K:ℝ) ≤ R) (hR' : 2*K ≤ τ*R) :
    energy (interval n) S a ≤ energy (coherent n K S X a τ D) S a +
      (R*lost n P a + (∑ m ∈ interval n, charge S a m^3)/D +
        (∑ T ∈ X, gap n S T a)/τ^2) := by
  have he : (lost n P a:ℝ) = ∑ m ∈ interval n, charge P a m := by
    simp only [lost,Nat.cast_sum,interval,charge]
  have hf := sum_le_sum (s:=interval n)
    (fun m hm => coherent_point (a:=a) hm hsp hs ht hτ hD hR hR')
  simp only [sum_add_distrib,← sum_div,← mul_sum,← sum_filter] at hf
  have hc : (interval n).filter (· ∈ coherent n K S X a τ D) = coherent n K S X a τ D := by
    ext m
    simp only [mem_filter, and_iff_right_iff_imp]
    exact fun h => (mem_filter.mp h).1
  rw [hc,← he,error_sum] at hf
  exact hf

theorem uniform_gap {n : ℕ} {S T P B : Finset ℕ} (a : ℕ → ℕ)
    (hp : ∀ p ∈ P, p.Prime) (hs : S ⊆ P) (ht : T ⊆ P) (hw : weight P ≤ 2)
    (hsb : S ⊆ B) (htb : T ⊆ B) :
    gap n S T a ≤ 16*(B.card:ℝ)^2 + 8*(lost n P a:ℝ) := by
  have hS := (weight_mono hs).trans hw
  have hT := (weight_mono ht).trans hw
  have hS0 := weight_nonneg S
  have hT0 := weight_nonneg T
  have h1 : weight T*S.card + weight S*T.card ≤ 2*(B.card:ℝ)+2*(B.card:ℝ) :=
    add_le_add (mul_le_mul hT (Nat.cast_le.mpr (card_le_card hsb)) (by positivity) (by norm_num))
      (mul_le_mul hS (Nat.cast_le.mpr (card_le_card htb)) (by positivity) (by norm_num))
  have h2 : weight S*weight T ≤ 2*2 := mul_le_mul hS hT hT0 (by norm_num)
  refine (finite_sync n a hp hs ht).trans ?_
  have h3 := pow_le_pow_left₀ (by positivity) h1 2
  have h4 := mul_le_mul_of_nonneg_right h2 (Nat.cast_nonneg (α:=ℝ) (lost n P a))
  linarith only [h3,h4]

theorem coherent_finite {n K J : ℕ} {S P B : Finset ℕ} {X : Finset (Finset ℕ)}
    (a : ℕ → ℕ) {τ D R : ℝ} (hp : ∀ p ∈ P, p.Prime) (hw : weight P ≤ 2)
    (hsp : S ⊆ P) (hsb : S ⊆ B) (hsa : ∀ p ∈ S, Admissible n p)
    (ht : ∀ T ∈ X, T ⊆ P ∧ T ⊆ B ∧ 2*τ ≤ weight T) (hJ : X.card ≤ J)
    (hτ : 0 < τ) (hD : 0 < D) (hR : (K:ℝ) ≤ R) (hR' : 2*K ≤ τ*R) :
    (n:ℝ)*(weight S^2-diag S) - (B.card:ℝ)^2 - lost n P a ≤
    energy (coherent n K S X a τ D) S a + (R*lost n P a +
      ((S.card:ℝ)^3+lost n P a)/D + J*(16*(B.card:ℝ)^2+8*(lost n P a:ℝ))/τ^2) := by
  have hc : (n:ℝ)*(weight S^2-diag S)-(B.card:ℝ)^2-lost n P a ≤ energy (interval n) S a := by
    have hl := cross_lower n a hp hsp hsp
    rw [inter_self,← sq,← sq] at hl
    have hc := pow_le_pow_left₀ (Nat.cast_nonneg (α:=ℝ) _)
      (Nat.cast_le.mpr (card_le_card hsb)) 2
    have h' := (sub_le_sub_left hc ((n:ℝ)*(weight S^2-diag S)))
    have hg := (sub_le_sub h' (le_refl (lost n P a:ℝ))).trans hl
    simpa only [cross,energy,sq] using hg
  have he : (∑ T ∈ X, gap n S T a) ≤ J*(16*(B.card:ℝ)^2+8*(lost n P a:ℝ)) := by
    refine le_trans (sum_le_sum (s:=X) (fun T hT =>
      uniform_gap a hp hsp (ht T hT).1 hw hsb (ht T hT).2.1)) ?_
    rw [sum_const,nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hJ) (by positivity)
  have hc' := coherent_loss (n:=n) a hsp ((weight_mono hsp).trans hw)
    (fun T hT => (ht T hT).2.2) hτ hD hR hR'
  refine hc.trans (hc'.trans ?_)
  have hf := cube_charge a hsa hsp
  gcongr

#print axioms coherent_loss
#print axioms uniform_gap
#print axioms coherent_finite
end Erdos688.Sync
