import Conjectures.JointEntropy.HighEntropy

/-! Lower bounds and internal variance used in the small-energy construction. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Filter Topology

def internal (n : ℕ) (t : ℝ) := 1/2 + n*(1-t^2)*t

def jointLower (n : ℕ) (t : ℝ) :=
  (1-t^2)*wignerDeficit (highW n t) - binary (t^2)

def expense (n : ℕ) (m t : ℝ) := 2*binary (t^2) + log (Cov.factor m (internal n t))

def marginalLower (n : ℕ) (X Y C t : ℝ) :=
  Cov.information X Y C - expense n (Cov.small X Y C) t

theorem internal_pos (n : ℕ) {t : ℝ} (ht : 0 < t) (h : t ≤ T) : 0 < internal n t := by
  have hp := sub_pos.mpr (Cov.weight_lt ht h)
  unfold internal
  positivity

theorem joint_lower_limit {n : ℕ} (hn : 3 ≤ n) :
    Tendsto (fun t => jointLower n t / t) (𝓝[>] 0) (𝓝 (7/8*2^n-2*n)) := by
  have hc : ContinuousAt (fun t : ℝ => 1-t^2) 0 := by fun_prop
  have hw : Tendsto (fun t : ℝ => 1-t^2) (𝓝[>] 0) (𝓝 1) := by
    simpa using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)
  simpa only [one_mul,sub_zero,jointLower,← mul_div_assoc,← sub_div] using
    (hw.mul (tendsto_high_deficit hn)).sub tendsto_binary_sq_div

end JointEntropy.High
