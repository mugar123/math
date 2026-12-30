import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite inequalities for the projection and cap argument in qudit fusion.
The physical reduction and the existence of the cap weights are separate
inputs to the result in this file. -/

noncomputable section
open Finset
open scoped Classical
namespace FusionGap

/-- A finite law on sets inside I, with a common inclusion probability.
The diameter condition represents squared chordal distance. -/
structure CapLaw {ι : Type*} [Fintype ι] (I : Finset ι) (q : ι → ι → ℝ) (t : ℝ) where
  w : Finset ι → ℝ
  nonneg : ∀ C, 0 ≤ w C
  total : ∑ C, w C = 1
  incl : ∀ i ∈ I, ∑ C : Finset ι, (if i ∈ C then w C else 0) = t^2 / 16
  inside : ∀ C, 0 < w C → C ⊆ I
  diam : ∀ C, 0 < w C → ∀ i ∈ C, ∀ j ∈ C, q i j ≤ t

/-- Local data at an occupation of size d-3. The fields m and p are squared
moduli. The arrays a and b are the row sums of the two nonnegative errors. -/
structure Slice (ι : Type*) [Fintype ι] where
  m : ι → ℝ
  p : ι → ℝ
  a : ι → ℝ
  b : ι → ℝ
  h : ι → ℝ
  F : ι → ι → ℝ
  q : ι → ι → ℝ
  hm : ∀ i, 0 ≤ m i
  hp : ∀ i, 0 ≤ p i
  ha : ∀ i, 0 ≤ a i
  hb : ∀ i, 0 ≤ b i
  hh : ∀ i, 0 ≤ h i
  trace : ∑ i, p i = 3
  row : ∀ i, h i = (∑ j, F i j) + a i
  single : ∀ i, 3 * m i ≤ (∑ j, F i j) + b i
  prod : ∀ i j, F i j ≤ p i * h j
  sep : ∀ i j, 0 < p i → 0 < p j → F i j ≤ q i j * p i * h j
  pair : ∀ C : Finset ι, 2 * (∑ i ∈ C, p i) * (∑ i ∈ C, m i) ≤
    (∑ i ∈ C, ∑ j ∈ C, F i j) + ∑ i ∈ C, b i
  caps : ∀ (I : Finset ι), (∀ i ∈ I, 0 < p i) →
    ∀ t : ℝ, 0 < t → t < 1 → Nonempty (CapLaw I q t)

namespace Slice
variable {ι : Type*} [Fintype ι] (s : Slice ι)

def H : ℝ := ∑ i, s.h i
def M : ℝ := ∑ i, s.m i
def EA : ℝ := ∑ i, s.a i
def EB : ℝ := ∑ i, s.b i

theorem H_nonneg : 0 ≤ s.H := sum_nonneg (fun i _ => s.hh i)
theorem EA_nonneg : 0 ≤ s.EA := sum_nonneg (fun i _ => s.ha i)
theorem EB_nonneg : 0 ≤ s.EB := sum_nonneg (fun i _ => s.hb i)

theorem row_le (i : ι) : (∑ j, s.F i j) ≤ s.p i * s.H := by
  unfold H
  rw [mul_sum]
  exact sum_le_sum fun j _ => s.prod i j

theorem single_le (i : ι) : 3 * s.m i ≤ s.p i * s.H + s.b i :=
  (s.single i).trans (add_le_add_left (s.row_le i) _)

theorem h_le (C : Finset ι) :
    (∑ i ∈ C, s.h i) ≤ (∑ i ∈ C, s.p i) * s.H + ∑ i ∈ C, s.a i := by
  rw [sum_mul, ← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  rw [s.row]
  exact add_le_add_left (s.row_le i) _

def band (t : ℝ) : Finset ι := by
  classical
  exact univ.filter fun i => t * s.p i * s.H ≤ s.m i ∧ s.m i < 4 * t * s.p i * s.H

def mass (t : ℝ) : ℝ := ∑ i ∈ s.band t, s.m i

theorem mem_band {t : ℝ} {i : ι} : i ∈ s.band t ↔
    t * s.p i * s.H ≤ s.m i ∧ s.m i < 4 * t * s.p i * s.H := by
  classical
  simp [band]

theorem pos_band {t : ℝ} (i : ι) (hi : i ∈ s.band t) : 0 < s.p i := by
  refine (s.hp i).lt_of_ne ?_
  intro e
  have h := (s.mem_band.mp hi).2
  rw [← e, mul_zero, zero_mul] at h
  exact (s.hm i).not_gt h

end Slice
end FusionGap
