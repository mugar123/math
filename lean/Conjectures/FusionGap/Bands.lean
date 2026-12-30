import Conjectures.FusionGap.Caps

/-! Mass in a factor-four band, from the finite cap experiment. -/
noncomputable section
open Finset
open scoped Classical
namespace FusionGap

variable {ι : Type*} [Fintype ι]

theorem CapLaw.average {I : Finset ι} {q : ι → ι → ℝ} {t : ℝ}
    (c : CapLaw I q t) (f : ι → ℝ) :
    (∑ C, c.w C * ∑ i ∈ C, f i) = (t^2 / 16) * ∑ i ∈ I, f i := by
  calc
    _ = ∑ C, ∑ i ∈ I, (if i ∈ C then c.w C else 0) * f i := by
      refine sum_congr rfl fun C _ => ?_
      rcases (c.nonneg C).eq_or_lt with hw|hw
      · simp [← hw]
      have hs := c.inside C hw
      rw [mul_sum, ← sum_subset hs]
      · refine sum_congr rfl fun i hi => ?_
        simp [hi]
      · intro i _ hi
        simp [hi]
    _ = _ := by
      rw [sum_comm, mul_sum]
      refine sum_congr rfl fun i hi => ?_
      rw [← sum_mul, c.incl i hi]

namespace Slice
variable (s : Slice ι) {C : Finset ι} {t : ℝ}

theorem F_on_cap (ht : 0 < t) (hC : C ⊆ s.band t)
    (hd : ∀ i ∈ C, ∀ j ∈ C, s.q i j ≤ t) :
    (∑ i ∈ C, ∑ j ∈ C, s.F i j) ≤
      t * (∑ i ∈ C, s.p i) * ((∑ i ∈ C, s.p i) * s.H + ∑ i ∈ C, s.a i) := by
  have hp := sum_nonneg (s := C) fun i _ => s.hp i
  apply le_trans _ (mul_le_mul_of_nonneg_left (s.h_le C) (mul_nonneg ht.le hp))
  rw [mul_sum _ _ t, sum_mul]
  refine sum_le_sum fun i hi => ?_
  rw [mul_sum]
  refine sum_le_sum fun j hj => ?_
  exact (s.sep i j (s.pos_band _ (hC hi)) (s.pos_band _ (hC hj))).trans
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
      (hd i hi j hj) (s.hp i)) (s.hh j))


theorem mass_on_cap (ht : 0 < t) (ht' : t < 1) (hC : C ⊆ s.band t)
    (hd : ∀ i ∈ C, ∀ j ∈ C, s.q i j ≤ t) :
    (∑ i ∈ C, s.m i)^2 ≤
      4*t*s.H * (3 * (∑ i ∈ C, s.a i) + ∑ i ∈ C, s.b i) := by
  have hp := sum_nonneg (s := C) fun i _ => s.hp i
  have ha := sum_nonneg (s := C) fun i _ => s.ha i
  have hm := sum_nonneg (s := C) fun i _ => s.hm i
  have h3 : (∑ i ∈ C, s.p i) ≤ 3 :=
    (sum_le_univ_sum_of_nonneg (fun i => s.hp i)).trans_eq s.trace
  have lo : t * (∑ i ∈ C, s.p i) * s.H ≤ ∑ i ∈ C, s.m i := by
    rw [mul_sum, sum_mul]
    exact sum_le_sum fun i hi => (s.mem_band.mp (hC hi)).1
  have up : (∑ i ∈ C, s.m i) ≤ 4 * t * (∑ i ∈ C, s.p i) * s.H := by
    rw [mul_sum, sum_mul]
    exact sum_le_sum fun i hi => (s.mem_band.mp (hC hi)).2.le
  have he := (s.pair C).trans (add_le_add_left (s.F_on_cap ht hC hd) _)
  have htp : t * (∑ i ∈ C, s.p i) ≤ 3 :=
    (mul_le_of_le_one_left hp ht'.le).trans h3
  have absorb : (∑ i ∈ C, s.p i) * (∑ i ∈ C, s.m i) ≤
      3 * (∑ i ∈ C, s.a i) + ∑ i ∈ C, s.b i := by
    linarith only [he, mul_le_mul_of_nonneg_left lo hp, mul_le_mul_of_nonneg_right htp ha]
  calc
    _ ≤ 4 * t * (∑ i ∈ C, s.p i) * s.H * (∑ i ∈ C, s.m i) := by
      rw [sq]
      exact mul_le_mul_of_nonneg_right up hm
    _ = 4*t*s.H * ((∑ i ∈ C, s.p i) * ∑ i ∈ C, s.m i) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left absorb
      (mul_nonneg (by positivity) s.H_nonneg)


theorem band_bound (ht : 0 < t) (ht' : t < 1) :
    t * s.mass t ^ 2 ≤ 64 * s.H * (3*s.EA+s.EB) := by
  obtain ⟨c⟩ := s.caps (s.band t) s.pos_band t ht ht'
  let U (C : Finset ι) := ∑ i ∈ C, s.m i
  have hv : (∑ C, c.w C * U C)^2 ≤ ∑ C, c.w C * U C ^ 2 := by
    have hv' := sum_sq_le_sum_mul_sum_of_sq_le_mul (R := ℝ)
      (r := fun C => c.w C * U C) (f := c.w) (g := fun C => c.w C * U C ^ 2)
      univ (fun C _ => c.nonneg C)
      (fun C _ => mul_nonneg (c.nonneg C) (sq_nonneg _))
      (fun C _ => le_of_eq (by ring))
    rwa [c.total, one_mul] at hv'
  have hs : (∑ C, c.w C * U C ^ 2) ≤
      4*t*s.H * (3 * (∑ C, c.w C * ∑ i ∈ C, s.a i) +
                       (∑ C, c.w C * ∑ i ∈ C, s.b i)) := by
    rw [mul_sum _ _ 3, ← sum_add_distrib, mul_sum]
    apply sum_le_sum
    intro C _
    rcases (c.nonneg C).eq_or_lt with hw|hw
    · simp [← hw]
    have hh := mul_le_mul_of_nonneg_left
      (s.mass_on_cap ht ht' (c.inside C hw) (c.diam C hw)) hw.le
    unfold U
    exact hh.trans_eq (by ring)
  have main := hv.trans hs
  unfold U at main
  rw [c.average, c.average, c.average] at main
  have a' : (∑ i ∈ s.band t, s.a i) ≤ s.EA :=
    sum_le_univ_sum_of_nonneg s.ha
  have b' : (∑ i ∈ s.band t, s.b i) ≤ s.EB :=
    sum_le_univ_sum_of_nonneg s.hb
  have hh := mul_le_mul_of_nonneg_left
    (add_le_add (mul_le_mul_of_nonneg_left a' (by norm_num : (0:ℝ) ≤ 3)) b')
    (mul_nonneg (pow_nonneg ht.le 3) s.H_nonneg)
  apply le_of_mul_le_mul_left _ (pow_pos ht 3)
  unfold mass
  linarith only [main,hh]

end Slice
end FusionGap
