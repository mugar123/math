import JointBands

/-!
# Concordancia simultánea de varias familias

En el conjunto seleccionado, la familia de referencia y todas las
familias de comparación tienen más de K aciertos. La tolerancia se mide
en relación con la redundancia de la primera familia.
-/
namespace Erdos688.Sync
open Finset Window Energy Redundancy PrimeBridge
open scoped Classical

noncomputable def coherent (n K : ℕ) (S : Finset ℕ) (X : Finset (Finset ℕ))
    (a : ℕ → ℕ) (τ D : ℝ) : Finset ℕ :=
  (interval n).filter fun m => K < degree S a m ∧ charge S a m ≤ D ∧
    ∀ T ∈ X, K < degree T a m ∧
      |weight T*charge S a m - weight S*charge T a m| ≤ τ*charge S a m

noncomputable def energy (H S : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  ∑ m ∈ H, charge S a m ^ 2

noncomputable def errors (X : Finset (Finset ℕ)) (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) : ℝ :=
  ∑ T ∈ X, (weight T*charge S a m - weight S*charge T a m)^2

theorem errors_nonneg (X : Finset (Finset ℕ)) (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :
    0 ≤ errors X S a m := sum_nonneg fun _ _ => sq_nonneg _

theorem degree_of_charge {K : ℕ} {S : Finset ℕ} {a : ℕ → ℕ} {m : ℕ}
    (h : (K:ℝ) < charge S a m) : K < degree S a m := by
  have hh : K < degree S a m - 1 := Nat.cast_lt.mp h
  omega

theorem large_companion {K : ℕ} {τ s t u v : ℝ} (ht : 2*τ ≤ t) (hs : s ≤ 2)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hu' : 2*K < τ*u) (hf : |t*u - s*v| ≤ τ*u) :
    (K:ℝ) < v := by
  have hg := (abs_le.mp hf).2
  linarith only [hg,hu',mul_le_mul_of_nonneg_right ht hu,mul_le_mul_of_nonneg_right hs hv]

theorem coherent_of_error {n K m : ℕ} {S : Finset ℕ} {X : Finset (Finset ℕ)}
    {a : ℕ → ℕ} {τ D : ℝ} (hm : m ∈ interval n)
    (hs : weight S ≤ 2) (ht : ∀ T ∈ X, 2*τ ≤ weight T)
    (hl : (K:ℝ) < charge S a m) (hk : 2*K < τ*charge S a m)
    (hd : charge S a m ≤ D) (he : errors X S a m ≤ (τ*charge S a m)^2) :
    m ∈ coherent n K S X a τ D := by
  refine mem_filter.mpr ⟨hm,degree_of_charge hl,hd,?_⟩
  intro T hT
  have h : (weight T*charge S a m - weight S*charge T a m)^2 ≤ errors X S a m :=
    single_le_sum (f:=fun T => (weight T*charge S a m - weight S*charge T a m)^2)
      (fun _ _ => sq_nonneg _) hT
  have hf := (sq_le_sq.mp (h.trans he))
  rw [abs_of_pos (lt_of_le_of_lt (by positivity) hk)] at hf
  exact ⟨degree_of_charge (large_companion (ht T hT) hs (charge_nonneg ..)
    (charge_nonneg ..) hk hf),hf⟩

theorem coherent_point {n K m : ℕ} {S P : Finset ℕ} {X : Finset (Finset ℕ)}
    {a : ℕ → ℕ} {τ D R : ℝ} (hm : m ∈ interval n) (hsp : S ⊆ P)
    (hs : weight S ≤ 2) (ht : ∀ T ∈ X, 2*τ ≤ weight T)
    (hτ : 0 < τ) (hD : 0 < D) (hR : (K:ℝ) ≤ R) (hR' : 2*K ≤ τ*R) :
    charge S a m^2 ≤
      (if m ∈ coherent n K S X a τ D then charge S a m^2 else 0) +
      (R*charge P a m + charge S a m^3/D + errors X S a m/τ^2) := by
  have hu := charge_nonneg S a m
  have hp := charge_nonneg P a m
  have hr := (Nat.cast_nonneg K).trans hR
  have he := errors_nonneg X S a m
  split_ifs with hc
  · exact le_add_of_nonneg_right (by positivity)
  rw [zero_add]
  by_cases hl : charge S a m ≤ R
  · refine le_trans ?_ ((le_add_of_nonneg_right
      (by positivity : 0 ≤ charge S a m^3/D)).trans (le_add_of_nonneg_right (by positivity)))
    rw [sq]
    exact mul_le_mul hl (charge_mono hsp a m) hu hr
  by_cases hd : charge S a m ≤ D
  · have hf : (τ*charge S a m)^2 < errors X S a m :=
      lt_of_not_ge (fun h => hc (coherent_of_error hm hs ht (hR.trans_lt (lt_of_not_ge hl))
        (hR'.trans_lt (mul_lt_mul_of_pos_left (lt_of_not_ge hl) hτ)) hd h))
    refine le_trans ?_ (le_add_of_nonneg_left (by positivity))
    rw [le_div_iff₀ (by positivity),mul_comm,← mul_pow]
    exact hf.le
  · refine le_trans ?_ ((le_add_of_nonneg_left
      (by positivity : 0 ≤ R*charge P a m)).trans (le_add_of_nonneg_right (by positivity)))
    rw [le_div_iff₀ hD, pow_succ (charge S a m) 2]
    exact mul_le_mul_of_nonneg_left (le_of_not_ge hd) (sq_nonneg _)

#print axioms coherent_of_error
#print axioms coherent_point
end Erdos688.Sync
