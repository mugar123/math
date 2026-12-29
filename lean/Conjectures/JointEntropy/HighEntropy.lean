import Conjectures.JointEntropy.HighMoments
import Conjectures.JointEntropy.EntropyLimit

/-! The exact first-order joint entropy deficit for each fixed n ≥ 3. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Filter Topology

def harmonic (n : ℕ) (z : ℝ × ℝ) := √(7/8:ℝ) * (2 * interference n z)

theorem harmonic_sq {n : ℕ} (hn : 0 < n) :
    HasMoment (fun z => gauss z * harmonic n z ^ 2) (7/8 * 2^(n+1)) := by
  refine ((harmonic_variance hn).const_mul (7/8)).congr ?_
  intro z
  rw [harmonic,mul_pow (√(7/8:ℝ)),Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 7/8)]
  ring

@[fun_prop] theorem continuous_harmonic (n : ℕ) : Continuous (harmonic n) := by
  unfold harmonic interference B
  fun_prop

@[fun_prop] theorem continuous_radial (n : ℕ) : Continuous (radial n) := by
  unfold radial
  fun_prop

theorem highZ_split (n : ℕ) (t : ℝ) (z : ℝ × ℝ) :
    highZ n t z = t*radial n z + √t*harmonic n z := by
  rw [highZ,coherence,harmonic]
  ring

theorem highW_split (n : ℕ) (t : ℝ) :
    perturbedGauss (radial n) (harmonic n) t = highW n t := by
  funext z
  rw [perturbedGauss, highW, highZ_split]

theorem high_radius {n : ℕ} (hn : 3 ≤ n) (t : ℝ) :
    HasMoment (fun z => highW n t z * (z.1^2+z.2^2)) (1 + 2*n*t) := by
  have hm := high_moments hn t
  have hr := hm.xx.add hm.pp
  rw [show (1/2+n*t+(1/2+n*t):ℝ) = 1+2*n*t by ring] at hr
  exact hr.congr fun z => by ring

theorem high_data {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ t : ℝ in 𝓝[>] 0,
    (∀ z, 0 < 1+(t*radial n z + √t*harmonic n z)) ∧
    HasMoment (perturbedGauss (radial n) (harmonic n) t) 1 ∧
    HasMoment (fun z => perturbedGauss (radial n) (harmonic n) t z * (z.1^2+z.2^2))
      (1+2*n*t) := by
  filter_upwards [high_positive (n := n) (by omega)] with t ht
  rw [highW_split]
  refine ⟨?_,(high_moments hn t).mass,high_radius hn t⟩
  intro z
  rw [← highZ_split]
  exact pos_of_mul_pos_right (ht z) (gauss_pos z).le

theorem entropy_high {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, EntropyIntegrable (highW n t) := by
  filter_upwards [high_data hn,Ioc_mem_nhdsGT (show (0:ℝ) < 1 by norm_num)] with t hh ht
  rw [← highW_split]
  exact (entropy_perturbation (continuous_radial n) (continuous_harmonic n)
    (radial_sq_integrable n) (harmonic_sq (n := n) (by omega)).1
    ht.1 ht.2 hh.1 hh.2.1 hh.2.2).1

theorem tendsto_high_deficit {n : ℕ} (hn : 3 ≤ n) :
    Tendsto (fun t => wignerDeficit (highW n t) / t) (𝓝[>] 0)
      (𝓝 (7/8*2^n-2*n)) := by
  have hb := harmonic_sq (n := n) (by omega)
  have he := tendsto_entropy_perturbation (continuous_radial n) (continuous_harmonic n)
    (radial_sq_integrable n) hb.1 (high_data hn)
  simpa only [wignerDeficit,vacEntropy,highW_split,hb.2,
    show (7/8*2^(n+1):ℝ)/2 = 7/8*2^n by ring] using he

theorem deficit_rate_pos {n : ℕ} (hn : 3 ≤ n) : 0 < 7/8 * (2:ℝ)^n - 2*n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    rw [pow_succ]
    push_cast
    have hc : (3:ℝ) ≤ k := by exact_mod_cast hk
    linarith

theorem high_violation {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < wignerDeficit (highW n t) := by
  filter_upwards [self_mem_nhdsWithin,
    (tendsto_high_deficit hn).eventually_const_lt (deficit_rate_pos hn)] with t ht hh
  have hp := (lt_div_iff₀ (show 0 < t from ht)).mp hh
  simpa only [zero_mul] using hp

end JointEntropy.High
