import Conjectures.JointEntropy.HighSeed

/-! Parameter conversion for the two-level family in He, arXiv:2609.13312v2,
Eq. (3) and the variable-coherence display of Appendix B.3. Here t denotes
population, u is the amplitude called t there, and Δ has the opposite sign
from the Wigner deficit. -/

open Real InnerProductSpace
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.He
open Quantum High

def a (t : ℝ) := t / (1-t)
def l2 (t : ℝ) := 7 / (8*(1-t))
def amplitude (t : ℝ) := √(a t)
def fraction (t : ℝ) := √(l2 t)

lemma parameters {t : ℝ} (ht : 0 < t) (hc : t < 1/8) :
    0 < amplitude t ∧ 0 < fraction t ∧ fraction t < 1 ∧
    amplitude t ^ 2 = a t ∧ fraction t ^ 2 = l2 t := by
  have h : 0 < 1-t := by linarith
  have ha : 0 < a t := div_pos ht h
  have hl : 0 < l2 t := by unfold l2; positivity
  refine ⟨sqrt_pos.mpr ha, sqrt_pos.mpr hl, ?_, sq_sqrt ha.le, sq_sqrt hl.le⟩
  have hi : l2 t < 1 := (div_lt_one (by positivity : 0 < 8*(1-t))).mpr (by linarith)
  nlinarith [show (fraction t)^2 = l2 t from sq_sqrt hl.le]

theorem entries {t : ℝ} (ht : 0 < t) (hc : t < 1/8) :
    1 / (1 + amplitude t ^ 2) = 1-t ∧
    amplitude t ^ 2 / (1 + amplitude t ^ 2) = t ∧
    fraction t * amplitude t / (1 + amplitude t ^ 2) = √(7*t/8) := by
  obtain ⟨hu,hl,_,ha,hs⟩ := parameters ht hc
  have h : 0 < 1-t := by linarith
  have hi : 1 + amplitude t ^ 2 = 1 / (1-t) := by rw [ha,a]; field_simp; ring
  rw [hi]
  refine ⟨by field_simp, by rw [ha,a]; field_simp, ?_⟩
  apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
  rw [div_pow,mul_pow,ha,hs,sq_sqrt (by positivity),a,l2]
  field_simp

def deltaBound (a l : ℝ) :=
  a * (6-8*l+(-110+488*l)*a+86348/3*a^2) / (1+a)^3

/-- Equality of the two polynomial certificates, without any equality
claim for the true entropy. -/
theorem cubic_identity {t : ℝ} (hc : t < 1) :
    -deltaBound (a t) (l2 t) = seedBound t := by
  have h : 0 < 1-t := by linarith
  have hi : 1 + a t = 1/(1-t) := by unfold a; field_simp; ring
  rw [deltaBound,hi,a,l2,seedBound]
  field_simp
  ring

/-- Matrix elements of the actual L² operator, in He's parameters. -/
theorem state (n : ℕ) {t : ℝ} (ht : 0 < t) (hc : t < 1/8) (f g : H) :
    ⟪f, (highState n t).op g⟫_ℂ =
    (↑(1 / (1 + amplitude t ^ 2) : ℝ) : ℂ) * (⟪vacuum.ket,g⟫_ℂ * ⟪f,vacuum.ket⟫_ℂ) +
    Complex.ofReal (fraction t * amplitude t / (1 + amplitude t ^ 2)) *
      (⟪vacuum.ket,g⟫_ℂ * ⟪f,(level n).ket⟫_ℂ + ⟪(level n).ket,g⟫_ℂ * ⟪f,vacuum.ket⟫_ℂ) +
    Complex.ofReal (amplitude t ^ 2 / (1 + amplitude t ^ 2)) *
      (⟪(level n).ket,g⟫_ℂ * ⟪f,(level n).ket⟫_ℂ) := by
  obtain ⟨hv,he,hc'⟩ := entries ht hc
  rw [high_matrix n ht hc.le,hv,he,hc',Complex.ofReal_sub,Complex.ofReal_one]

theorem level_three : level 3 = third := by
  have hs : √(weight 3) = 4*√3 := by
    apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
    rw [sq_sqrt (weight_pos _).le, mul_pow, sq_sqrt (by norm_num : (0:ℝ) ≤ 3)]
    norm_num [weight,Nat.factorial]
  have he : (fun x => (↑(phi 3 x / √(weight 3)) : ℂ)) = (fun x => (↑(v3 x) : ℂ)) := by
    funext x
    rw [hs]
    congr 1
    norm_num [phi,v3,h3]
    field_simp
    ring
  unfold level third normalized
  congr

theorem same_seed (t : ℝ) : highState 3 t = seed t := by
  rw [highState,level_zero,level_three,seed]

end JointEntropy.He
