import TierWeights

/-!
# Masa ponderada de las posiciones y sus variaciones

Para cualquier función de nivel f, la variación se suma solo sobre
las propuestas fallidas y se retira la masa de los aciertos nuevos.
-/
namespace Erdos688.Forecast.Play
open Finset Proposal Tier

def level (p : Play) (i x : ℕ) : ℕ :=
  ∑ l ∈ range i, if x ∈ p.A l then 1 else 0

noncomputable def points (p : Play) (f : Weight) (i : ℕ) (T : Pool) :=
  ∑ x ∈ T, f (p.level i x)

variable (p : Play) {q : Play} {i j : ℕ} {f g : Weight} {T U : Pool}

theorem level_zero (x : ℕ) : p.level 0 x = 0 := by simp [level]

theorem level_succ (i x : ℕ) :
    p.level (i+1) x = p.level i x + if x ∈ p.A i then 1 else 0 := by
  rw [level,level,sum_range_succ]

theorem same_level (h : p.Agrees q i) (x : ℕ) : p.level i x = q.level i x := by
  refine sum_congr rfl fun l hl => ?_
  rw [h.first (mem_range.mp hl)]

theorem same_points (h : p.Agrees q i) (f : Weight) (T : Pool) :
    p.points f i T = q.points f i T := by
  exact sum_congr rfl fun x _ => congrArg f (p.same_level h x)

theorem points_zero (f : Weight) (T : Pool) : p.points f 0 T = T.card*f 0 := by
  simp [points,level_zero]

theorem points_empty (f : Weight) (i : ℕ) : p.points f i ∅ = 0 := by simp [points]

theorem points_cap (i : ℕ) (T : Pool) {C : ℝ} (h : ∀ l, f l ≤ C) :
    p.points f i T ≤ C*T.card := by
  rw [mul_comm,← nsmul_eq_mul]
  exact sum_le_card_nsmul _ _ _ (fun x _ => h (p.level i x))

theorem points_nonneg (i : ℕ) (T : Pool) (h : ∀ l, 0 ≤ f l) : 0 ≤ p.points f i T :=
  sum_nonneg fun x _ => h (p.level i x)

theorem points_mono (i : ℕ) (h : T ⊆ U) (hf : ∀ l, 0 ≤ f l) :
    p.points f i T ≤ p.points f i U :=
  sum_le_sum_of_subset_of_nonneg h (fun x _ _ => hf (p.level i x))

theorem points_weight (i : ℕ) (T : Pool) (h : ∀ l, f l ≤ g l) :
    p.points f i T ≤ p.points g i T := sum_le_sum fun x _ => h (p.level i x)

theorem points_scale (i : ℕ) (T : Pool) {C : ℝ} (h : ∀ l, f l ≤ C*g l) :
    p.points f i T ≤ C*p.points g i T := by
  unfold points
  rw [mul_sum]
  exact sum_le_sum fun x _ => h (p.level i x)

theorem points_inc (hv : p.Valid) (hi : i < p.k) (T : Pool) (f : Weight) :
    p.points f (i+1) (T ∩ p.V (i+1)) =
    p.points f i (T ∩ p.V i) + p.points (inc f) i (T ∩ p.A i) -
      p.points f i (T ∩ (p.V i ∩ p.R i)) := by
  have he (x : ℕ) (_ : x ∈ T ∩ p.V (i+1)) :
      f (p.level (i+1) x) =
        f (p.level i x) + if x ∈ p.A i then inc f (p.level i x) else 0 := by
    rw [level_succ]
    by_cases h : x ∈ p.A i <;> simp [h,inc]
  have hs : T ∩ p.V (i+1) ∩ p.A i = T ∩ p.A i := by
    rw [inter_assoc, inter_eq_right.mpr (p.A_future hv hi)]
  unfold points
  rw [sum_congr rfl he, sum_add_distrib, sum_ite_mem, hs,
    p.sum_after T i (fun x => f (p.level i x))]
  ring

theorem points_gain (hv : p.Valid) (hi : i < p.k) (T : Pool) (J : ℕ) :
    p.points (v J) (i+1) (T ∩ p.V (i+1)) - p.points (v J) i (T ∩ p.V i) ≤
      p.points (v J) i (T ∩ p.A i) - p.points (v J) i (T ∩ p.B i) := by
  have hx : T ∩ p.B i ⊆ T ∩ (p.V i ∩ p.R i) := inter_subset_inter (Subset.refl _) (p.sub_B i)
  rw [p.points_inc hv hi]
  linarith only [p.points_weight i (T ∩ p.A i) (v_inc J),
    p.points_mono i hx (fun l => (v_pos J l).le)]

theorem points_loss (hv : p.Valid) (hi : i < p.k) (j : ℕ) :
    p.points (w j) i (p.V i) - p.points (w j) (i+1) (p.V (i+1)) =
    p.points (w j) i (p.V i ∩ p.R i) - p.points (change j) i (p.A i) := by
  have he := p.points_inc hv hi p.X (w j)
  have ha := ((p.sub_A i).trans inter_subset_left).trans (p.V_sub i)
  rw [inter_eq_right.mpr (p.V_sub (i+1)),inter_eq_right.mpr (p.V_sub i),
      inter_eq_right.mpr ha,inter_eq_right.mpr (inter_subset_left.trans (p.V_sub i)),
      funext (w_inc j)] at he
  linarith only [he]

theorem points_split (j i : ℕ) (T : Pool) :
    p.points (w j) i T = 2 * p.points (v j) i T + p.points (change j) i T := by
  unfold points
  rw [mul_sum,←sum_add_distrib]
  exact sum_congr rfl fun x _ => w_formula j _

#print axioms points_inc
#print axioms points_gain
#print axioms points_loss
end Erdos688.Forecast.Play
