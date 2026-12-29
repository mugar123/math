import Conjectures.JointEntropy.Quantum

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

/-! Momentum Born rule from the Wigner integral by Fubini.
The wavefunctions need only be continuous, in L² and in L¹. -/

namespace Wave

def modulated (f : Wave) (p x : ℝ) : ℂ := Complex.exp (-I * p * x) * f.ψ x

def momentum (f : Wave) (p : ℝ) : ℂ := (∫ x, f.modulated p x) / ↑(√(2*π))

def pair (f : Wave) (x p y : ℝ) : ℂ :=
  Complex.exp (I * (-2 * p) * y) * (f.ψ (x+y) * conj (f.ψ (x-y)))

@[fun_prop] lemma modulated_cont (f : Wave) (p : ℝ) : Continuous (f.modulated p) := by
  unfold modulated
  fun_prop

lemma modulated_int {f : Wave} (hi : Integrable f.ψ) (p : ℝ) :
    Integrable (f.modulated p) := by
  apply hi.bdd_mul (c := 1) (by fun_prop)
  exact ae_of_all _ fun x => by simp [Complex.norm_exp]

lemma pair_int (f : Wave) (x p : ℝ) : Integrable (f.pair x p) := by
  unfold pair
  simpa only [Ensemble.kernel, Fin.sum_univ_one] using
    (Ensemble.wigner_integrable (n := 1) (fun _ => f) x p)

lemma pair_rescale (f : Wave) (x p : ℝ) :
    (∫ y, f.pair x p y) =
      ∫ t, f.modulated p t * conj (f.modulated p (2*x-t)) := by
  rw [← integral_sub_right_eq_self (f.pair x p) x]
  apply integral_congr_ae
  refine ae_of_all _ fun t => ?_
  simp only [pair, modulated,
    show x-(t-x) = 2*x-t by ring, show x+(t-x) = t by ring,
    map_mul, ← Complex.exp_conj, Complex.conj_I, map_neg, Complex.conj_ofReal]
  rw [mul_mul_mul_comm (Complex.exp _) (f.ψ t), ← Complex.exp_add]
  push_cast
  ring_nf

end Wave

private theorem two_scale {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (g : ℝ → E) (t : ℝ) :
    (∫ x : ℝ, g (2*x-t)) = (1/2 : ℝ) • ∫ x, g x := by
  rw [Measure.integral_comp_mul_left (fun x => g (x-t)), integral_sub_right_eq_self]
  norm_num

private theorem corr_int {g : ℝ → ℂ} (hc : Continuous g) (hi : Integrable g) :
    Integrable (Function.uncurry (fun x t => g t * conj (g (2*x-t))))
      ((volume : Measure ℝ).prod volume) := by
  refine (integrable_prod_iff' ?_).mpr ?_
  · unfold Function.uncurry; fun_prop
  constructor
  · refine ae_of_all _ fun t => ?_
    simp only [Function.uncurry_apply_pair]
    apply Integrable.const_mul
    rw [← integrable_norm_iff (by fun_prop)]
    simp only [Complex.norm_conj]
    exact (hi.norm.comp_sub_right t).comp_mul_left' (by norm_num)
  · simp only [Function.uncurry_apply_pair, norm_mul, Complex.norm_conj, integral_const_mul]
    simp_rw [two_scale (fun x => ‖g x‖)]
    exact hi.norm.mul_const _

theorem Wave.int_pair_outer {f : Wave} (hi : Integrable f.ψ) (p : ℝ) :
    Integrable fun x => ∫ y, f.pair x p y := by
  simp_rw [pair_rescale]
  exact (corr_int (f.modulated_cont p) (modulated_int hi p)).integral_prod_left

theorem Wave.int_pair {f : Wave} (hi : Integrable f.ψ) (p : ℝ) :
    (∫ x, ∫ y, f.pair x p y) / π = ↑(‖f.momentum p‖^2) := by
  simp_rw [pair_rescale]
  rw [integral_integral_swap (corr_int (f.modulated_cont p) (modulated_int hi p))]
  simp_rw [integral_const_mul, two_scale (fun x => conj (f.modulated p x)),
    integral_conj, integral_mul_const, Complex.real_smul]
  unfold momentum
  rw [Complex.sq_norm, ← Complex.mul_conj, map_div₀, Complex.conj_ofReal, div_mul_div_comm,
    ← sq, c_sqrt_sq (by positivity)]
  push_cast
  ring

namespace Ensemble

variable {n : ℕ} (u : Ensemble n)

/-- Born rule with the convention ψ̂(p) = ∫ exp(-ipx) ψ(x) dx / √(2π). -/
def bornP (p : ℝ) : ℝ := ∑ i, ‖(u i).momentum p‖^2

lemma wigner_sum (x p : ℝ) :
    u.wigner x p = (∑ i, ∫ y, (u i).pair x p y) / π := by
  unfold wigner kernel
  simp_rw [Finset.mul_sum]
  exact congrArg (fun z : ℂ => z / π)
    (integral_finsetSum _ fun i _ => (u i).pair_int x p)

theorem momentum_marginal (hi : ∀ i, Integrable (u i).ψ) (p : ℝ) :
    (∫ x, u.wigner x p) = ↑(u.bornP p) := by
  simp_rw [u.wigner_sum, integral_div]
  rw [integral_finsetSum _ (fun i _ => Wave.int_pair_outer (hi i) p), Finset.sum_div,
    bornP, Complex.ofReal_sum]
  exact Finset.sum_congr rfl fun i _ => Wave.int_pair (hi i) p

end Ensemble

private theorem int_monomial (n : ℕ) : Integrable fun x => x^n * v0 x := by
  have h := integrable_rpow_mul_exp_neg_mul_sq
    (by norm_num : (0:ℝ) < 1/2)
    (show (-1:ℝ) < n by linarith [Nat.cast_nonneg (α := ℝ) n])
  simp only [Real.rpow_natCast] at h
  refine (h.div_const (√(√π))).congr (ae_of_all _ fun x => ?_)
  dsimp only [v0]
  ring_nf

theorem vacuum_L1 : Integrable vacuum.ψ := by
  have h := int_monomial 0
  simp only [pow_zero, one_mul] at h
  exact h.ofReal

theorem third_L1 : Integrable third.ψ := by
  have h := (((int_monomial 3).const_mul 2).sub ((int_monomial 1).const_mul 3)).div_const (√3)
  refine h.ofReal.congr (ae_of_all _ fun x => ?_)
  simp only [Pi.sub_apply, third, normalized, v3, h3]
  apply congrArg Complex.ofReal
  change (2 * (x^3 * v0 x) - 3 * (x^1 * v0 x)) / √3 = _
  ring

theorem Wave.scale_L1 {f : Wave} (h : Integrable f.ψ) (a : ℝ) : Integrable (f.scale a).ψ :=
  h.const_mul _

theorem Wave.plus_L1 {f g : Wave} (h : Integrable f.ψ) (h' : Integrable g.ψ) :
    Integrable (f.plus g).ψ := h.add h'

theorem Wave.shift_L1 {f : Wave} (h : Integrable f.ψ) (q k : ℝ) :
    Integrable (f.shift q k).ψ := by
  exact (h.comp_sub_right q).bdd_mul (c := 1) (by fun_prop)
    (ae_of_all _ fun x => by simp [Complex.norm_exp])

theorem witness_L1 (t ε q₀ k₀ q₁ k₁ : ℝ) (i : Fin 3) :
    Integrable (witness t ε q₀ k₀ q₁ k₁ i).ψ := by
  fin_cases i
  · exact Wave.scale_L1 (Wave.shift_L1 (Wave.scale_L1 vacuum_L1 _) _ _) _
  · exact Wave.scale_L1 (Wave.shift_L1 (Wave.plus_L1
      (Wave.scale_L1 vacuum_L1 _) (Wave.scale_L1 third_L1 _)) _ _) _
  · exact Wave.scale_L1 (Wave.shift_L1 vacuum_L1 _ _) _

end JointEntropy.Quantum
