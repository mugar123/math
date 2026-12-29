import Conjectures.JointEntropy.Current
import Conjectures.JointEntropy.Covariance
import Mathlib.Analysis.SpecialFunctions.Sqrt

/-! Sections 3–4. Comparison along a path of fixed determinant `A + 1/4`.
The barrier and the passage from individual marginal estimates to the sharp
sum are scalar arguments. The final theorems state their analytic inputs
explicitly. -/

open Real Set
noncomputable section
namespace JointEntropy.Barrier

/-- The common variance of the balanced path. -/
def V (A u : ℝ) : ℝ := √(A + 1/4 + u^2)

def m (A u : ℝ) : ℝ := V A u - u

/-- The smooth formula for the comparison function, including at `u = A`. -/
def T (A u : ℝ) : ℝ := log (1 + A / (m A u ^ 2 + 1/4))

def zT (A u : ℝ) : ℝ := (exp (T A u) - 1)/2

/-- The barrier derivative multiplied by the square of the variance. -/
def w (A u : ℝ) : ℝ := 4*A*m A u / (1 + 4*m A u ^ 2)

variable {A c u : ℝ}

lemma V_pos (hA : 0 ≤ A) (u : ℝ) : 0 < V A u := by
  unfold V
  positivity

lemma V_sq (hA : 0 ≤ A) (u : ℝ) : V A u ^ 2 = A + 1/4 + u^2 :=
  Real.sq_sqrt (by positivity)

lemma determinant (hA : 0 ≤ A) (u : ℝ) : A = V A u ^ 2 - u^2 - 1/4 := by
  rw [V_sq hA]
  ring

lemma m_pos (hA : 0 ≤ A) (u : ℝ) : 0 < m A u := by
  unfold m
  nlinarith only [hA, V_pos hA u, V_sq hA u]

lemma m_le (hA : 0 ≤ A) (hu : A ≤ u) : m A u ≤ 1/2 := by
  rw [m, sub_le_iff_le_add, V, Real.sqrt_le_iff]
  constructor <;> linarith

lemma m_ge (hu : u ≤ A) : 1/2 ≤ m A u := by
  rw [m, le_sub_iff_add_le, V]
  apply Real.le_sqrt_of_sq_le
  linarith

lemma m_initial (hA : 0 ≤ A) : m A A = 1/2 :=
  le_antisymm (m_le hA le_rfl) (m_ge le_rfl)

lemma product (hA : 0 ≤ A) (u : ℝ) :
    A + (m A u ^ 2 + 1/4) = 2*V A u*m A u := by
  unfold m
  linarith only [V_sq hA u]

/-- On the comparison interval the barrier measures the improvement
over the ordinary entropy bound given by the piecewise function `Cov.G`. -/
theorem T_eq (hA : 0 ≤ A) (hu : A ≤ u) :
    T A u = log (2*V A u) - Cov.G (m A u) := by
  have hv := V_pos hA u
  have hm := m_pos hA u
  have hg : Cov.G (m A u) = log (m A u + 1/(4*m A u)) := by
    rcases (m_le hA hu).eq_or_lt with h|h
    · rw [h]
      norm_num [Cov.G]
    · rw [Cov.G, ite_eq_left h]
  rw [T, hg, ← Real.log_div (by positivity) (by positivity)]
  congr 1
  calc
    _ = (A + (m A u ^ 2 + 1/4)) / (m A u ^ 2 + 1/4) := by field_simp; ring
    _ = _ := by rw [product hA u]; field_simp

theorem T_initial (hA : 0 ≤ A) : T A A = log (2*V A A) := by
  rw [T_eq hA le_rfl, m_initial hA]
  norm_num [Cov.G]

lemma V_deriv (hA : 0 ≤ A) (u : ℝ) :
    HasDerivAt (V A) (u / V A u) u := by
  have hd := ((hasDerivAt_id' u).fun_pow 2).const_add (A + 1/4)
  refine (hd.sqrt (by positivity)).congr_deriv ?_
  norm_num [V]
  ring

lemma m_deriv (hA : 0 ≤ A) (u : ℝ) :
    HasDerivAt (m A) (-m A u / V A u) u := by
  have hv := V_pos hA u
  refine ((V_deriv hA u).sub (hasDerivAt_id' u)).congr_deriv ?_
  unfold m
  field_simp
  ring

theorem T_deriv (hA : 0 ≤ A) (u : ℝ) :
    HasDerivAt (T A) (w A u / V A u ^ 2) u := by
  have hv := V_pos hA u
  have hm := m_pos hA u
  have hd := ((m_deriv hA u).fun_pow 2).add_const (1/4)
  have h := ((hasDerivAt_const u A).fun_div hd (by positivity)).const_add 1
  refine (h.log (by positivity)).congr_deriv ?_
  norm_num
  calc
    _ = 2*A*m A u ^ 2 /
        (V A u * (m A u ^ 2 + 1/4) * (A + (m A u ^ 2 + 1/4))) := by field_simp; ring
    _ = _ := by rw [product hA u, w]; field_simp; ring

lemma zT_eq (hA : 0 ≤ A) (u : ℝ) : zT A u = 2*A/(1 + 4*m A u ^ 2) := by
  rw [zT, T, Real.exp_log (by positivity)]
  field_simp
  ring

lemma zT_ge (hA : 0 ≤ A) (hu : A ≤ u) : A ≤ zT A u := by
  rw [zT_eq hA u, le_div_iff₀ (by positivity)]
  have h : 0 ≤ 1 - 4*m A u ^ 2 := by nlinarith only [m_pos hA u, m_le hA hu]
  linarith only [mul_nonneg hA h]

lemma w_nonneg (hA : 0 ≤ A) (u : ℝ) : 0 ≤ w A u := by
  have hm := m_pos hA u
  unfold w
  positivity

theorem T_semicircle (hA : 0 ≤ A) (u : ℝ) :
    w A u ^ 2 + (zT A u - A)^2 = A^2 := by
  rw [zT_eq hA u, w]
  field_simp
  ring







/-- Deficit of a measured entropy from the Gaussian maximum at the same variance. -/
def D (A : ℝ) (h : ℝ → ℝ) (u : ℝ) : ℝ :=
  log (2*π*exp 1*V A u)/2 - h u

/-- Local hypotheses for one measured entropy. `J` is Fisher information
and `K` the current-score integral. Their numerical role is all that is
needed here. No regularity of `J` or `K` in the parameter is required. -/
def MarginalAt (A u : ℝ) (h : ℝ → ℝ) : Prop :=
  ∃ J K : ℝ, HasDerivAt h (-K/(2*V A u)) u ∧
    exp (2*D A h u) ≤ V A u * J ∧
    (V A u * K + u)^2 + ((V A u * J - 1)/2 - A)^2 ≤ A^2

lemma MarginalAt.deficit {h : ℝ → ℝ} (hh : MarginalAt A u h) (hA : 0 ≤ A) :
    ∃ z p : ℝ, HasDerivAt (D A h) (p/(2*V A u ^ 2)) u ∧
      exp (2*D A h u) ≤ 1 + 2*z ∧ p^2 + (z-A)^2 ≤ A^2 := by
  obtain ⟨J,K,hd,hf,hs⟩ := hh
  refine ⟨(V A u * J - 1)/2, V A u * K + u,
    Current.deficit_deriv (V_pos hA u) (V_deriv hA u) hd rfl, ?_, hs⟩
  linarith only [hf]

variable {hX hP : ℝ → ℝ}

lemma gaussian_log {v : ℝ} (hv : 0 < v) :
    log (2*π*exp 1*v) = log (2*v) + vacEntropy := by
  rw [show 2*π*exp 1*v = 2*v*(π*exp 1) by ring,
      Real.log_mul (by positivity) (by positivity), Real.log_mul pi_pos.ne' (exp_pos _).ne',
      Real.log_exp, vacEntropy]

lemma gap_eq (hA : 0 ≤ A) (u : ℝ) :
    D A hX u + D A hP u - T A u =
      log (2*V A u) + vacEntropy - (hX u + hP u) - T A u := by
  rw [D, D, gaussian_log (V_pos hA u)]
  ring

/-- The scalar comparison on the nontrivial interval. Only the sum of
the measured entropies needs continuity at the endpoints. -/
theorem comparison (hA : 0 ≤ A) (hc : A ≤ c)
    (hcont : ContinuousOn (fun u => hX u + hP u) (Icc A c))
    (hbbm : vacEntropy ≤ hX A + hP A)
    (hb : ∀ u ∈ Ioo A c, MarginalAt A u hX ∧ MarginalAt A u hP) :
    D A hX c + D A hP c ≤ T A c := by
  rw [← sub_nonpos]
  apply entropy_comparison (f := fun u => D A hX u + D A hP u - T A u) hc
  · have hv : ContinuousOn (V A) (Icc A c) := fun u _ =>
      (V_deriv hA u).continuousAt.continuousWithinAt
    have ht : ContinuousOn (T A) (Icc A c) := fun u _ =>
      (T_deriv hA u).continuousAt.continuousWithinAt
    have hg : ContinuousOn (fun u => log (2*V A u) + vacEntropy) (Icc A c) :=
      ((hv.const_mul 2).log (fun u _ => (mul_pos (by norm_num) (V_pos hA u)).ne')).add
        continuousOn_const
    exact ((hg.sub hcont).sub ht).congr fun u _ => gap_eq hA u
  · rw [gap_eq hA, T_initial hA]
    linarith only [hbbm]
  · intro u hu
    obtain ⟨hx,hp⟩ := hb u hu
    obtain ⟨x,p,dx,fx,sx⟩ := hx.deficit hA
    obtain ⟨y,q,dy,fy,sy⟩ := hp.deficit hA
    have hv := V_pos hA u
    refine ⟨V A u,A,D A hX u,D A hP u,T A u,x,y,p,q,w A u,hv,rfl,?_,
      fx,fy,sx,sy,T_semicircle hA u,w_nonneg hA u,zT_ge hA hu.1.le⟩
    refine ((dx.add dy).sub (T_deriv hA u)).congr_deriv ?_
    field_simp

/-- Sharp bound at the measured endpoint. For `c ≤ A` only the ordinary
BBM bound at `c` is used. For `A < c` BBM is used only at `A`. The
degenerate determinant `1/4` is included. -/
theorem sharp (hA : 0 ≤ A)
    (hcont : ContinuousOn (fun u => hX u + hP u) (Icc A c))
    (hbbm : vacEntropy ≤ hX (min A c) + hP (min A c))
    (hb : ∀ u ∈ Ioo A c, MarginalAt A u hX ∧ MarginalAt A u hP) :
    vacEntropy + Cov.G (m A c) ≤ hX c + hP c := by
  rcases le_total c A with hc|hc
  · rw [min_eq_right hc] at hbbm
    rw [Cov.G, ite_eq_right (not_lt.mpr (m_ge hc)), add_zero]
    exact hbbm
  · rw [min_eq_left hc] at hbbm
    have h := sub_nonpos.mpr (comparison hA hc hcont hbbm hb)
    rw [gap_eq hA, T_eq hA hc] at h
    linarith only [h]




end JointEntropy.Barrier
