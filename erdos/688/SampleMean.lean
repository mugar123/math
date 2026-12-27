import SampleMass

/-!
# Promedio de los puntos cubiertos y coste de muestras grandes

Los índices de los segmentos son distinguibles incluso si sus conjuntos
de puntos coinciden. Al contar la unión se cobra una vez por cada punto.
-/
namespace Erdos688.Sample
open Finset

noncomputable def count (Z : Pool) (A : Profile) (W : Pool) :=
  ∑ x ∈ W, (if Disjoint Z (A x) then (0:ℝ) else 1)

noncomputable def load (J : Pool) (A : Profile) (W : Pool) :=
  ∑ x ∈ W, ((J ∩ A x).card:ℝ)

noncomputable def potential (b : ℝ) (J : Pool) (A : Profile) (W : Pool) :=
  ∑ x ∈ W, val b (J ∩ A x).card

theorem count_card (Z : Pool) (A : Profile) (W : Pool) :
    count Z A W = ((W.filter fun x => ¬ Disjoint Z (A x)).card:ℝ) := by
  simpa [count] using (sum_filter (s:=W) (p:=fun x => ¬ Disjoint Z (A x))
    (f:=fun _ => (1:ℝ))).symm

theorem count_bounds (Z : Pool) (A : Profile) (W : Pool) :
    0 ≤ count Z A W ∧ count Z A W ≤ W.card := by
  rw [count_card]
  exact ⟨by positivity,by exact_mod_cast card_filter_le W (fun x => ¬ Disjoint Z (A x))⟩

theorem lower {b : ℝ} (hu : b ≤ 1) (J : Pool) (A : Profile) (W : Pool) :
    count J A W ≤ potential b J A W := by
  refine sum_le_sum fun x _ => ?_
  split_ifs with h
  · exact val_nonneg hu _
  · apply val_ge hu
    exact card_pos.mpr (not_disjoint_iff_nonempty_inter.mp h)

theorem upper {b : ℝ} (hb : 0 ≤ b) (hu : b ≤ 1) (J : Pool) (A : Profile) (W : Pool) :
    potential b J A W ≤ load J A W :=
  sum_le_sum fun _ _ => val_le hb hu _

theorem decreasing {b c : ℝ} (h : b ≤ c) (hu : c ≤ 1) (J : Pool) (A : Profile) (W : Pool) :
    potential c J A W ≤ potential b J A W :=
  sum_le_sum fun _ _ => val_anti h hu _

theorem mean (b : ℝ) (J : Pool) (A : Profile) (W : Pool) :
    ∑ Z ∈ J.powerset, prob b J Z * count Z A W = b * potential b J A W := by
  simp only [count,potential,mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun x _ => hit b J (A x)

theorem moment (b : ℝ) (J : Pool) :
    ∑ Z ∈ J.powerset, prob b J Z * 2^Z.card = (1+b)^J.card := by
  have he : b*2+(1-b) = 1+b := by ring
  have h := prod_add (fun _ : ℕ => b*2) (fun _ => 1-b) J
  simp only [prod_const, he, mul_pow] at h
  rw [h]
  exact sum_congr rfl fun Z _ => by unfold prob; ring

noncomputable def tail (b : ℝ) (J : Pool) (k : ℕ) :=
  (1+b)^J.card / 2^k

theorem tail_bound {b : ℝ} (hb : 0 ≤ b) (hu : b ≤ 1) (J : Pool) (k : ℕ) :
    ∑ Z ∈ J.powerset, prob b J Z * (if k ≤ Z.card then 1 else 0) ≤ tail b J k := by
  apply (le_div_iff₀ (by positivity : (0:ℝ) < 2^k)).mpr
  rw [sum_mul,← moment]
  refine sum_le_sum fun Z _ => ?_
  have hp := prob_nonneg hb hu J Z
  split_ifs with h
  · rw [mul_one]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) h) hp
  · rw [mul_zero,zero_mul]
    positivity

#print axioms mean
#print axioms tail_bound
end Erdos688.Sample
