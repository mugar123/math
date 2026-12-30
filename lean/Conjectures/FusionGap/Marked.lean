import Conjectures.FusionGap.Ceiling
import Mathlib.Data.Fintype.BigOperators

/-! Combining the two-plane transfer with the weighted experiment. -/
noncomputable section
open Finset
open scoped Classical

namespace FusionGap

/-- One residual occupation. The array m is squared modulus. The determinant
weights r are symmetric in the two marked modes k and l. The field average
is the inclusion identity with weights scaled by 36. -/
structure Marked (ι τ : Type*) [Fintype ι] [Fintype τ] (d : ℝ) where
  m : ι → ℝ
  p : ι → ℝ
  f : ι → ι → ℝ
  r : ι → ι → ι → ℝ
  y : ι → Plane ι
  B : ℝ
  hm : ∀ i, 0 ≤ m i
  hp : ∀ i, 0 ≤ p i
  hr : ∀ i k l, 0 ≤ r i k l
  trace : ∑ i, p i = 3
  rsymm : ∀ i k l, r i k l = r i l k
  first : ∀ i k, ∑ l, p l * r i k l = f i k
  second : ∀ i, ∑ k, p k * f i k = 2
  row : ∀ i, d * m i ≤ (y i).h
  hsymm : ∀ i k, (y i).s k = (y k).s i
  proj : ∀ i k, (y i).q k = p k * f i k
  bounds : ∀ k, (y k).Bounds (angle d)
  g : ι → ι → Groups τ d (angle d) (∑ i, (y i).h) (∑ i, (y i).E) B
  average : ∀ k l, (∑ c, (g k l).w c * (g k l).M c) =
    ∑ i, if i ∉ (y k).bad ∧ i ∉ (y l).bad then r i k l * m i else 0

namespace Marked

variable {ι τ κ : Type*} [Fintype ι] [Fintype τ] [Fintype κ]
    {d : ℝ} (v : Marked ι τ d)

def miss (k l : ι) : ℝ := v.p k * v.p l * ∑ i ∈ (v.y k).bad, v.r i k l * v.m i

def kept (k l : ι) : ℝ := v.p k * v.p l * ∑ c, (v.g k l).w c * (v.g k l).M c

theorem split (k l : ι) :
    (∑ i, v.p k * (v.p l * v.r i k l) * v.m i) ≤
      v.kept k l + v.miss k l + v.miss l k := by
  unfold kept miss
  rw [v.average]
  rw [← univ_inter (v.y k).bad, ← univ_inter (v.y l).bad]
  simp only [← filter_mem_eq_inter, sum_filter, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rw [v.rsymm i l k]
  have h := mul_nonneg (mul_nonneg (v.hp k) (v.hp l)) (mul_nonneg (v.hr i k l) (v.hm i))
  by_cases hk : i ∈ (v.y k).bad <;> by_cases hl : i ∈ (v.y l).bad <;>
    simp [hk, hl] <;> linarith only [h]

theorem miss_bound (hd : 3 ≤ d) :
    (∑ k, ∑ l, v.miss k l) ≤
      (8+12/angle d)*(∑ i, (v.y i).E)/d := by
  have hd' : 0 < d := by linarith
  have hd1 : 0 < d-1 := by linarith
  have ha : 0 < angle d := by unfold angle; positivity
  apply (le_div_iff₀ hd').mpr
  apply le_trans _ (Plane.bad_transfer v.y ha v.bounds v.hsymm v.p v.f v.proj)
  rw [sum_mul]
  apply sum_le_sum
  intro k _
  unfold miss
  simp only [mul_sum]
  rw [sum_comm, sum_mul]
  apply sum_le_sum
  intro i _
  have eq : (∑ l, v.p k * v.p l * (v.r i k l * v.m i)) =
      v.p k * (∑ l, v.p l * v.r i k l) * v.m i := by
    rw [mul_sum, sum_mul]
    exact sum_congr rfl fun _ _ => by ring
  rw [eq, v.first]
  have h := (v.y i).hq k
  rw [v.proj] at h
  linarith only [mul_le_mul_of_nonneg_right (v.row i) h]
theorem total_mass :
    (∑ k, ∑ l, ∑ i, v.p k * (v.p l * v.r i k l) * v.m i) = 2*∑ i, v.m i := by
  simp_rw [show ∀ k, (∑ l, ∑ i, v.p k * (v.p l * v.r i k l) * v.m i) =
      (∑ i, ∑ l, v.p k * (v.p l * v.r i k l) * v.m i) from fun k => sum_comm]
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  simp only [← sum_mul, ← mul_sum, v.first, v.second]

theorem retained (hd : 3 ≤ d) :
    2*(∑ i, v.m i) ≤
      (∑ k, ∑ l, v.kept k l) + (16+24/angle d)*(∑ i, (v.y i).E)/d := by
  have h := sum_le_sum (s := univ) fun k _ =>
    sum_le_sum (s := univ) fun l _ => v.split k l
  simp only [sum_add_distrib] at h
  rw [v.total_mass, sum_comm (f := fun k l => v.miss l k)] at h
  have hb := v.miss_bound hd
  simp only [div_eq_mul_inv] at hb ⊢
  linarith only [h,hb]

def cover (hd : 3 ≤ d) : Cover (ι × ι) τ d (angle d) where
  M := ∑ i, v.m i
  H := ∑ i, (v.y i).h
  A := ∑ i, (v.y i).E
  B := v.B
  nonneg := sum_nonneg fun i _ => sum_nonneg fun j _ => (v.y i).hs j
  w t := v.p t.1 * v.p t.2
  hw t := mul_nonneg (v.hp _) (v.hp _)
  weight := by
    rw [Fintype.sum_prod_type]
    simp only [← mul_sum, ← sum_mul, v.trace]
    norm_num
  group t := v.g t.1 t.2
  retained := by
    rw [Fintype.sum_prod_type]
    exact v.retained hd

theorem probability {P : ℝ} (u : κ → Marked ι τ d) (hd : 3 ≤ d)
    (hm : (∑ r, ∑ i, (u r).m i) = d-2)
    (hh : (∑ r, ∑ i, ((u r).y i).h) = d*(d-1)*(d-2))
    (ha : (∑ r, ∑ i, ((u r).y i).E) = d*(d-1)*(d-2)*(1-d*P))
    (hb : (∑ r, (u r).B) = d*(d-1)*(d-2)*(1-d*P)) :
    P ≤ (1 - 1 / (6400*d*(d-1)^2)) / d :=
  plane_ceiling (fun r => (u r).cover hd) hd hm hh ha hb

end Marked
end FusionGap
