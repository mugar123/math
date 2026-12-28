module

public import Rainbow.Energy
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

/-! The logarithmic potential accounts for changes in the proportion of rows
with a retained cell of a specified colour. This file treats the scalar and
partition estimates independently of the rainbow hypothesis. -/

variable {X Y : Type} [Fintype X] [Fintype Y]

namespace Rows

omit [Fintype Y] in
lemma avg_range (P : Rows X) {F : Mat X Y} (h : ∀ x y, F x y ∈ Set.Icc (0:ℝ) 1)
    (x : X) (y : Y) : P.avg F x y ∈ Set.Icc (0:ℝ) 1 := by
  have hm : 0 < ((P.part (P.lab x)).card:ℝ) := by
    exact_mod_cast card_pos.mpr ⟨x, P.mem_part.mpr rfl⟩
  refine ⟨div_nonneg (sum_nonneg fun u _ => (h u y).1) hm.le, (div_le_iff₀ hm).mpr ?_⟩
  have hb := sum_le_sum (s := P.part (P.lab x)) (fun u _ => (h u y).2)
  simpa only [sum_const, nsmul_eq_mul, mul_one, one_mul] using hb

lemma total_avg (P : Rows X) (F : Mat X Y) :
    ∑ x, ∑ y, P.avg F x y = ∑ x, ∑ y, F x y := by
  have ht : P.Flat (fun _ _ => (1:ℝ) : Mat X Y) := fun _ _ _ _ => rfl
  simpa only [dot, mul_one] using dot_avg F ht

end Rows

def logRatio (t a : ℝ) : ℝ := Real.log (a+t) - Real.log t

private lemma log_gap {p q t : ℝ} (hp : p ∈ Set.Icc (0:ℝ) 1)
    (hq : q ∈ Set.Icc (0:ℝ) 1) (ht : 0 < t) (ht' : t ≤ 1) :
    (q-p)^2/(p+t) ≤ 8*(logRatio t p - logRatio t q + (q-p)/(p+t)) := by
  have ha : 0 < p+t := add_pos_of_nonneg_of_pos hp.1 ht
  have hb : 0 < q+t := add_pos_of_nonneg_of_pos hq.1 ht
  let a := Real.sqrt (p+t)
  let b := Real.sqrt (q+t)
  have ea : a^2 = p+t := Real.sq_sqrt ha.le
  have eb : b^2 = q+t := Real.sq_sqrt hb.le
  have hl := Real.log_le_sub_one_of_pos (Real.sqrt_pos.mpr (div_pos hb ha))
  rw [Real.log_sqrt (div_pos hb ha).le, Real.log_div hb.ne' ha.ne',
    Real.sqrt_div hb.le] at hl
  change _ ≤ b/a - 1 at hl
  have hpa : 0 < a := Real.sqrt_pos.mpr ha
  have hl' : (Real.log (q+t) - Real.log (p+t)) * (p+t) ≤ 2*(a*b - (p+t)) := by
    have hh := mul_le_mul_of_nonneg_right hl (_root_.sq_nonneg a)
    have ee : (b/a-1)*a^2 = a*b - a^2 := by field_simp
    rw [ee, ea] at hh
    linarith
  have hd : (b-a)^2 ≤ (logRatio t p - logRatio t q)*(p+t) + (q-p) := by
    unfold logRatio
    nlinarith only [ea, eb, hl']
  have hu : (b+a)^2 ≤ 8 := by
    nlinarith only [ea,eb,hp.2,hq.2,ht',_root_.sq_nonneg (b-a)]
  apply (div_le_iff₀ ha).mpr
  rw [mul_assoc, add_mul, div_mul_cancel₀ _ ha.ne']
  calc
    _ = ((b-a)*(b+a))^2 := by congr 1; nlinarith only [ea,eb]
    _ ≤ 8*((b-a)^2) := by
      rw [mul_pow,mul_comm (8:ℝ)]
      exact mul_le_mul_of_nonneg_left hu (_root_.sq_nonneg _)
    _ ≤ _ := by gcongr

def logPotential (F : Mat X Y) (P : Rows X) (t : ℝ) : ℝ :=
  (∑ x, ∑ y, logRatio t (P.avg F x y)) / (Fintype.card X : ℝ)^2

lemma logPotential_nonneg {F : Mat X Y} (h : ∀ x y, F x y ∈ Set.Icc (0:ℝ) 1)
    (P : Rows X) {t : ℝ} (ht : 0 < t) : 0 ≤ logPotential F P t := by
  refine div_nonneg (sum_nonneg fun x _ => sum_nonneg fun y _ => ?_) (_root_.sq_nonneg _)
  exact sub_nonneg.mpr (Real.log_le_log ht (le_add_of_nonneg_left (P.avg_range h x y).1))

lemma logPotential_drop [Nonempty X] {F : Mat X Y} (h : ∀ x y, F x y ∈ Set.Icc (0:ℝ) 1)
    {P Q : Rows X} (g : P.Finer Q) {t : ℝ} (ht : 0 < t) (ht' : t ≤ 1) :
    (∑ x, ∑ y, (Q.avg F x y-P.avg F x y)^2/(P.avg F x y+t)) ≤
      8*(logPotential F P t-logPotential F Q t)*(Fintype.card X : ℝ)^2 := by
  have hc : P.Flat (fun x y => (P.avg F x y+t)⁻¹) :=
    fun _ _ e y => by dsimp; rw [P.flat_avg F e y]
  have hz : (∑ x, ∑ y, (Q.avg F x y-P.avg F x y)/(P.avg F x y+t)) = 0 := by
    simp only [div_eq_mul_inv]
    change dot (Q.avg F-P.avg F) (fun x y => (P.avg F x y+t)⁻¹) = 0
    rw [dot_sub, Rows.dot_avg F (Rows.flat_finer hc g), Rows.dot_avg F hc, sub_self]
  have hb := sum_le_sum (s := univ) (fun x _ => sum_le_sum (s := univ) fun y _ =>
    log_gap (P.avg_range h x y) (Q.avg_range h x y) ht ht')
  simp only [← mul_sum, sum_add_distrib, sum_sub_distrib] at hb
  rw [hz, add_zero] at hb
  unfold logPotential
  rw [← sub_div, mul_assoc, div_mul_cancel₀ _ (by positivity)]
  exact hb

def smoothing (C K : ℕ) : ℝ := 1/(8*(C:ℝ)*K)

lemma smoothing_range {C K : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K) :
    0 < smoothing C K ∧ smoothing C K ≤ 1 := by
  have hc : (1:ℝ) ≤ C := by exact_mod_cast hC
  have hk : (1:ℝ) ≤ K := by exact_mod_cast hK
  unfold smoothing
  refine ⟨by positivity, (div_le_iff₀ (by positivity)).mpr ?_⟩
  nlinarith only [hc,hk,mul_le_mul hc hk (by norm_num) (by positivity)]

lemma logRatio_le {C K : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K) {b : ℝ} (hb : 0 ≤ b) :
    logRatio (smoothing C K) b ≤ Real.log (1+8*K) + C*b := by
  have ht := (smoothing_range hC hK).1
  have he : b/smoothing C K = 8*C*K*b := by
    unfold smoothing
    rw [div_div_eq_mul_div]
    ring
  have hk : (0:ℝ) < K := by positivity
  have hc : (0:ℝ) < C := by positivity
  unfold logRatio
  rw [← Real.log_div (by positivity) ht.ne']
  calc
    _ ≤ Real.log ((1+8*(K:ℝ))*(1+C*b)) := by
      apply Real.log_le_log (by positivity)
      rw [add_div, he, div_self ht.ne']
      nlinarith only [mul_nonneg hc.le hb,hk]
    _ ≤ _ := by
      rw [Real.log_mul (by positivity) (by positivity)]
      linarith only [Real.log_le_sub_one_of_pos (by positivity : 0 < 1+C*b)]

lemma logPotential_le [Nonempty X] {C K : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Y ≤ C * Fintype.card X)
    {F : Mat X Y} (h : ∀ x y, F x y ∈ Set.Icc (0:ℝ) 1)
    (tot : ∑ x, ∑ y, F x y ≤ (Fintype.card X:ℝ)^2) (P : Rows X) :
    logPotential F P (smoothing C K) ≤ C*(1+Real.log (1+8*(K:ℝ))) := by
  apply (div_le_iff₀ (by positivity : 0 < (Fintype.card X:ℝ)^2)).mpr
  have he := sum_le_sum (s := univ) (fun x _ => sum_le_sum (s := univ) fun y _ =>
    logRatio_le hC hK (P.avg_range h x y).1)
  simp only [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at he
  rw [P.total_avg] at he
  refine he.trans ?_
  have hp : (Fintype.card Y:ℝ) ≤ C*(Fintype.card X:ℝ) := by exact_mod_cast pal
  have hl := Real.log_nonneg (by simp : (1:ℝ) ≤ 1+8*(K:ℝ))
  have hb := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hp hl)
    (Nat.cast_nonneg (α := ℝ) (Fintype.card X))
  linarith only [hb,mul_le_mul_of_nonneg_left tot (Nat.cast_nonneg (α := ℝ) C)]

namespace Table

variable {Z : Type} (T : Table X Z) (K : ℕ)

def incident : Mat X Z := fun x z => if (T.kept K x z).Nonempty then 1 else 0

lemma incident_range (x : X) (z : Z) : T.incident K x z ∈ Set.Icc (0:ℝ) 1 := by
  unfold incident
  split <;> norm_num

lemma incident_total [Fintype Z] : ∑ x, ∑ z, T.incident K x z ≤ (Fintype.card X:ℝ)^2 := by
  calc
    _ ≤ ∑ _x : X, (Fintype.card X:ℝ) := by
      refine sum_le_sum fun x _ => le_trans ?_ (T.sum_row_card x)
      refine sum_le_sum fun z _ => ?_
      unfold incident
      split
      · rename_i h
        obtain ⟨y,hy⟩ := h
        have hne : (T.row x z).Nonempty := ⟨y,(T.mem_kept.mp hy).1⟩
        exact_mod_cast card_pos.mpr hne
      · positivity
    _ = _ := by simp [pow_two]

end Table

end
end Rainbow

end
