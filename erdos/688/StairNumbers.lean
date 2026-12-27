import Staircase

/-!
# Erdős 688 · Certificados racionales para las franjas de pares

Se conservan los dos primeros términos no negativos de la serie logarítmica.
La comparación racional final se reduce por el núcleo de Lean.
-/

namespace Erdos688.Stair

def cut (b : ℚ) (N i : ℕ) : ℚ := b + (1 - 9 / 25 - b) * i / N

def rel (x y : ℚ) : ℚ :=
  let z := (x-y)/(x+y)
  2 * z + 2 / 3 * z ^ 3

def certificate (b : ℚ) (N : ℕ) : ℚ :=
  ∑ i ∈ Finset.range (N - 1),
    rel (min b (1 - cut b N (i+1))) (9 / 25) * rel (cut b N (i+1)) (cut b N i)

theorem rel_bounds {x y : ℚ} (hy : 0 < (y : ℝ)) (h : (y : ℝ) ≤ x) :
    0 ≤ (rel x y : ℝ) ∧ (rel x y : ℝ) ≤ Real.log ((x : ℝ) / y) := by
  let a := (x : ℝ) / y - 1
  have ha : 0 ≤ a := sub_nonneg.mpr ((one_le_div hy).mpr h)
  have he : a / (a + 2) = ((x:ℝ)-y)/(x+y) := by
    have hu : 0 < (x:ℝ)+y := by linarith
    have hu' : 0 < a+2 := by linarith
    apply (div_eq_div_iff hu'.ne' hu.ne').mpr
    unfold a
    field_simp
    ring
  have hs := Real.hasSum_log_one_add ha
  have ht := hs.summable.sum_le_tsum (Finset.range 2) (fun k _ => by positivity)
  rw [hs.tsum_eq, show 1+a = (x:ℝ)/y by unfold a; ring] at ht
  norm_num [Finset.sum_range_succ,he] at ht
  unfold rel
  push_cast
  constructor
  · have := sub_nonneg.mpr h
    have hx := hy.trans_le h
    positivity
  · linarith only [ht]

theorem cut_cast (b : ℚ) (N i : ℕ) : (cut b N i : ℝ) = edge (b : ℝ) N i := by
  unfold cut edge
  push_cast
  rfl

theorem certificate_le {b : ℚ} {N : ℕ} (hb : 9/25 < (b:ℝ))
    (hb' : (b:ℝ) ≤ 1/2) (hN : 0 < N) : (certificate b N : ℝ) ≤ constant b N := by
  unfold certificate constant
  rw [Rat.cast_sum]
  apply Finset.sum_le_sum
  intro i hi
  have hi' := Finset.mem_range.mp hi
  have hm := edge_strictMono b N hb' hN
  have he := hm.monotone (show i + 1 ≤ N by omega)
  rw [edge_last _ _ hN] at he
  have hy : 0 < edge b N i := by
    have h := hm.monotone (Nat.zero_le i)
    rw [edge_zero] at h
    linarith
  have h₁ := rel_bounds (x := min b (1 - cut b N (i+1))) (y := 9/25)
    (by norm_num) (by push_cast; rw [cut_cast]; exact le_min hb.le (by linarith))
  have h₂ := rel_bounds (x := cut b N (i+1)) (y := cut b N i) (by rw [cut_cast]; exact hy)
    (by rw [cut_cast, cut_cast]; exact (hm (Nat.lt_succ_self _)).le)
  rw [Rat.cast_mul]
  have h := mul_le_mul h₁.2 h₂.2 h₂.1 (h₁.1.trans h₁.2)
  push_cast at h
  simpa only [cut_cast] using h

set_option maxHeartbeats 2400000 in
theorem lower_crossing : (622 : ℝ)/10000 < constant (89/200) 64 := by
  have h : (622/10000 : ℚ) < certificate (89/200) 64 := by decide +kernel
  have hh := lt_of_lt_of_le (Rat.cast_lt (K := ℝ) |>.mpr h)
    (certificate_le (by norm_num) (by norm_num) (by decide))
  push_cast at hh
  exact hh

set_option maxHeartbeats 2400000 in
set_option maxRecDepth 8192 in
theorem lower_half : (4405 : ℝ)/100000 < constant (1/2) 128 := by
  have h : (4405/100000 : ℚ) < certificate (1/2) 128 := by decide +kernel
  have hh := lt_of_lt_of_le (Rat.cast_lt (K := ℝ) |>.mpr h)
    (certificate_le (by norm_num) (by norm_num) (by decide))
  push_cast at hh
  exact hh

#print axioms lower_crossing
#print axioms lower_half
end Erdos688.Stair
