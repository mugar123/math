import Conjectures.JointEntropy.CovMatrix
import Conjectures.JointEntropy.Joint

/-!
The scalar specialization of Lian, Corollary 6.1, (14). These lemmas
check the comparison in the discussion of prior work. The all-state
proof in PathRevised does not import this module or use a weighted bound.
-/

open Real
noncomputable section
namespace JointEntropy.Weighted

def weight (m : ℝ) := 2*(1-4*m^2)/(1+4*m^2)
def vx (w : ℝ) := 1/√(4-w^2)
def vu (w : ℝ) := √((2-w)/(2+w))/2
def gaussianEntropy (v : ℝ) := (vacEntropy + log (2*v))/2

variable {m : ℝ}

theorem balanced_weights (hm : 0 < m) (hu : m < 1/2) :
    0 < weight m ∧ weight m < 2 ∧ 1 < (2+weight m)/2 ∧ weight m < (2+weight m)/2 := by
  have hp : 0 < weight m := div_pos (by nlinarith) (by positivity)
  have hq : weight m < 2 := (div_lt_iff₀ (by positivity : 0 < 1+4*m^2)).mpr (by nlinarith)
  exact ⟨hp,hq,by linarith,by linarith⟩

theorem variances (hm : 0 < m) :
    vx (weight m) = (m+1/(4*m))/2 ∧ vu (weight m) = m := by
  have h₁ : 4-weight m^2 = (8*m/(1+4*m^2))^2 := by
    unfold weight
    field_simp
    ring
  have h₂ : (2-weight m)/(2+weight m) = (2*m)^2 := by
    have dp : 0 < 2+weight m := by
      have ht : 2+weight m = 4/(1+4*m^2) := by unfold weight; field_simp; ring
      rw [ht]
      positivity
    rw [div_eq_iff dp.ne']
    unfold weight
    field_simp
    ring
  rw [vx, vu, h₁,h₂, sqrt_sq (by positivity), sqrt_sq (by positivity)]
  constructor
  · field_simp
    ring
  · ring

theorem pure_determinant (hm : 0 < m) :
    (vx (weight m))^2 - (vx (weight m) - m)^2 = 1/4 := by
  rw [(variances hm).1]
  field_simp
  ring

/-- The variance of (X - P)/√2 at equal diagonal entries v. -/
theorem third_variance (v c : ℝ) :
    (1/√2)^2*v + (-1/√2)^2*v + 2*(1/√2)*(-1/√2)*c = v-c := by
  have h : √2 ^ 2 = (2:ℝ) := sq_sqrt (by norm_num)
  field_simp
  rw [h]
  ring

/-- A scalar implication between the two inequalities, with entropies
as arbitrary real numbers. The first premise is the specialized weighted
comparison and the second is the Gaussian entropy ceiling. -/
theorem reduction (hm : 0 < m) (hu : m < 1/2) (x p z : ℝ) :
    2 * gaussianEntropy (vx (weight m)) + weight m * gaussianEntropy (vu (weight m))
      ≤ x + p + weight m * z →
    z ≤ gaussianEntropy m →
    vacEntropy + Cov.G m ≤ x+p := by
  intro h hz
  have h₁ := mul_le_mul_of_nonneg_left hz (balanced_weights hm hu).1.le
  rw [(variances hm).2, (variances hm).1] at h
  have ht : 2 * gaussianEntropy ((m+1/(4*m))/2) = vacEntropy + Cov.G m := by
    rw [gaussianEntropy, Cov.G, ite_eq_left hu, show (2:ℝ)*((m+1/(4*m))/2) = m+1/(4*m) by ring]
    ring
  rw [ht] at h
  linarith

end JointEntropy.Weighted
