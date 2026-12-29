import Conjectures.JointEntropy.FockDomain

/-!
# Evaluation of position and momentum

The unique pair in the joint graph gives two functions on the spectral
form domain. Outside that domain the functions are assigned zero. Every
physical assertion below uses finite energy or the graph itself.
-/

open Real MeasureTheory InnerProductSpace Filter Topology FourierTransform
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Fock
open Quantum

private def images (f : H) : H × H := by
  classical
  exact if h : ∃ q : H × H, Quadratures f q.1 q.2 then h.choose else (0,0)

/-- Position on the common form domain. -/
def X (f : H) := (images f).1

/-- Momentum on the common form domain. -/
def P (f : H) := (images f).2

variable {f x p : H}

theorem Quadratures.eval (h : Quadratures f x p) : X f = x ∧ P f = p := by
  have he : ∃ q : H × H, Quadratures f q.1 q.2 := ⟨(x,p),h⟩
  unfold X P images
  simp only [he]
  exact (Quadratures.unique he.choose_spec h)

theorem FiniteEnergy.graph (h : FiniteEnergy f) : Quadratures f (X f) (P f) := by
  obtain ⟨x,p,hx⟩ := (finiteEnergy_iff f).mp h
  rw [hx.eval.1,hx.eval.2]
  exact hx

theorem FiniteEnergy.identity (h : FiniteEnergy f) :
    ‖X f‖^2 + ‖P f‖^2 = 2 * energy f + ‖f‖^2 := h.graph.energy_identity

theorem wave_eval {w : Wave} (h : w.InDomain) : X w.ket = h.xKet ∧ P w.ket = h.pKet :=
  (wave_forms h).eval

private theorem outside (h : ¬ FiniteEnergy f) : X f = 0 ∧ P f = 0 := by
  have hn : ¬ ∃ q : H × H, Quadratures f q.1 q.2 :=
    fun ⟨_,hq⟩ => h hq.finiteEnergy
  unfold X P images
  simp [hn]

theorem eval_zero : X 0 = 0 ∧ P 0 = 0 := by
  have h : Quadratures 0 0 0 := by
    simpa using (wave_forms Wave.vacuum_domain).smul 0
  exact h.eval

theorem eval_smul (a : ℂ) (f : H) : X (a • f) = a • X f ∧ P (a • f) = a • P f := by
  by_cases hf : FiniteEnergy f
  · exact (hf.graph.smul a).eval
  by_cases ha : a = 0
  · simpa only [ha,zero_smul] using eval_zero
  have hn : ¬ FiniteEnergy (a • f) := by
    intro h
    apply hf
    simpa only [inv_smul_smul₀ ha] using (h.graph.smul a⁻¹).finiteEnergy
  rw [(outside hn).1,(outside hn).2,(outside hf).1,(outside hf).2,smul_zero]
  trivial

theorem eval_sub {g : H} (hf : FiniteEnergy f) (hg : FiniteEnergy g) :
    X (f-g) = X f - X g ∧ P (f-g) = P f - P g :=
  (hf.graph.sub hg.graph).eval

theorem eval_add {g : H} (hf : FiniteEnergy f) (hg : FiniteEnergy g) :
    X (f+g) = X f + X g ∧ P (f+g) = P f + P g :=
  (hf.graph.add hg.graph).eval

theorem eval_proj (n : ℕ) (f : H) : X (proj n f) = projX n f ∧ P (proj n f) = projP n f :=
  (proj_forms n f).eval

/-- The three vector-valued factors needed to form all first and second moments. -/
inductive Factor : (H → H) → Prop
  | identity : Factor id
  | position : Factor X
  | momentum : Factor P

namespace Factor

variable {A : H → H}

theorem zero (h : Factor A) : A 0 = 0 := by
  cases h
  · rfl
  · exact eval_zero.1
  · exact eval_zero.2

theorem smul (h : Factor A) (a : ℂ) (f : H) : A (a • f) = a • A f := by
  cases h
  · rfl
  · exact (eval_smul _ _).1
  · exact (eval_smul _ _).2

theorem norm_bound (h : Factor A) (hf : FiniteEnergy f) :
    ‖A f‖^2 ≤ 2 * energy f + ‖f‖^2 := by
  cases h
  · exact le_add_of_nonneg_left (mul_nonneg (by norm_num) (energy_nonneg f))
  · rw [← hf.identity]
    exact le_add_of_nonneg_right (sq_nonneg _)
  · rw [← hf.identity]
    exact le_add_of_nonneg_left (sq_nonneg _)

theorem symmetric {g : H} (h : Factor A) (hf : FiniteEnergy f) (hg : FiniteEnergy g) :
    ⟪f, A g⟫_ℂ = ⟪A f, g⟫_ℂ := by
  cases h
  · rfl
  · exact hf.graph.inner_X hg.graph
  · exact hf.graph.inner_P hg.graph

theorem proj_tendsto (h : Factor A) (hf : FiniteEnergy f) :
    Tendsto (fun n => A (proj n f)) atTop (𝓝 (A f)) := by
  cases h
  · exact Fock.proj_tendsto f
  · exact hf.graph.proj_tendsto.1.congr' (Eventually.of_forall fun n => (eval_proj n f).1.symm)
  · exact hf.graph.proj_tendsto.2.congr' (Eventually.of_forall fun n => (eval_proj n f).2.symm)

end Factor






end JointEntropy.Fock
