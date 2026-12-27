import CenterLimit
import CenterMoves

/-!
# Certificado asintótico para las clases desplazadas

Quedan como hipótesis exactamente la ley de los números lisos y la
existencia de los dos emparejamientos con los tamaños indicados. Se
formalizan la contabilidad, el paso al límite y el margen racional.
-/

open Filter Topology
namespace Erdos688.Center
open Finset

theorem smooth_gap_limit {y : ℕ → ℝ} {κ : ℝ} (h : SmoothLaw y κ) :
    Tendsto (fun n => normFactor n * (gaps n (mid n) (y n)).card) atTop (𝓝 κ) := by
  classical
  let F := fun n => gaps n (mid n) (y n)
  have he (n : ℕ) : cumulative F radius n 1 = normFactor n * (F n).card := by
    unfold cumulative
    rw [filter_true_of_mem]
    intro m hm
    unfold F gaps at hm
    exact radius_le (mem_filter.mp hm).1
  have hF : CentralLaw F κ := smooth_central h
  simpa only [he, mul_one] using hF 1 ⟨zero_le_one,le_rfl⟩

/-- El tamaño de A no puede exceder κ/24 en el límite. Las ganancias y las
parejas deben alcanzar 5κ/48 y κ/(2+κ) salvo el error de aproximación. -/
def MatchingInput (n : ℕ) (y κ δ : ℝ) : Prop :=
  ∃ (A T P : Finset ℕ) (r : ℕ → Move) (x : ℕ → ℕ),
    Packing n y A T r ∧ P ⊆ freePrimes n ∧
    (∀ p ∈ P, x p ∈ obligations n y A \ moved T r ∧
      x p + p ∈ obligations n y A \ moved T r) ∧
    (P : Set ℕ).PairwiseDisjoint (fun p => ({x p,x p+p} : Finset ℕ)) ∧
    normFactor n * (2*A.card:ℝ) ≤ κ/12+δ ∧
    κ/(2+κ)-δ ≤ normFactor n * P.card ∧
    5*κ/48-δ ≤ normFactor n * ((∑ p ∈ T, (r p).gain):ℝ)

theorem construction_margin :
    (1:ℝ)/2 + (502/625)/(2+502/625) - 47*(502/625)/48 = 23/365000 := by
  norm_num

theorem construction_of_matchings {c : ℕ → ℝ} {κ δ : ℝ}
    (hδ : 0 < δ) (hm : 5*δ < 1/2+κ/(2+κ)-47*κ/48)
    (hs : SmoothLaw (fun n => (n:ℝ)^(c n)) κ)
    (hp : ∀ᶠ n : ℕ in atTop, MatchingInput n ((n:ℝ)^(c n)) κ δ) :
    ∀ᶠ n : ℕ in atTop, Erdos688Prop n (c n) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),
    (smooth_gap_limit hs).eventually_lt_const (show κ < κ+δ by linarith),
    free_count.eventually_const_lt (show 1/2-δ < 1/2 by linarith),hp] with n hn hg hf h
  obtain ⟨A,T,P,r,x,hT,hP,hx,hd,hA,hsave,hgain⟩ := h
  refine move_and_pair hT hP hx hd ?_
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 : 0 < normFactor n := div_pos (Real.log_pos hn') (zero_lt_one.trans hn')
  apply Nat.cast_le (α:=ℝ) |>.mp
  rw [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat,Nat.cast_add,Nat.cast_add]
  apply le_of_mul_le_mul_left _ hn0
  rw [mul_add,mul_add,mul_add,Nat.cast_sum]
  linarith only [hm,hg,hf,hA,hsave,hgain]

/-- Aplicación numérica. El margen absorbe cinco errores de una cienmilésima. -/
theorem conditional_8032 {c : ℕ → ℝ}
    (hs : SmoothLaw (fun n => (n:ℝ)^(c n)) (502/625))
    (hp : ∀ᶠ n : ℕ in atTop, MatchingInput n ((n:ℝ)^(c n)) (502/625) (1/100000)) :
    ∀ᶠ n : ℕ in atTop, c n < epsilonFunction n := by
  have hm : (5:ℝ)*(1/100000) < 1/2+(502/625)/(2+502/625)-47*(502/625)/48 := by
    rw [construction_margin]
    norm_num
  filter_upwards [eventually_gt_atTop (1:ℕ),
    construction_of_matchings (by norm_num) hm hs hp] with n hn hc
  exact admissible_lt_sup hn hc

#print axioms smooth_gap_limit
#print axioms construction_margin
#print axioms construction_of_matchings
#print axioms conditional_8032
end Erdos688.Center
