import Conjectures.JointEntropy.BarrierFisher
import Mathlib.Analysis.InnerProductSpace.PiL2

/-! Two measured laws on the balanced path. A pointwise Sobolev estimate
supplies the common bound used for passage to the limit. -/

open Real MeasureTheory Set
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.Barrier
open Current

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- Sobolev bound for a normalized vector of amplitudes. No division by
the density is needed, so this also applies at its zeros. -/
theorem sobolev {F G : ℝ → E} {v : ℝ} (hd : ∀ x, HasDerivAt F (G x) x)
    (hg : Continuous G) (hm : (∫ x, ‖F x‖^2) = 1)
    (ik : Integrable (fun x => ‖G x‖^2)) (hk : (∫ x, ‖G x‖^2) ≤ v) (y : ℝ) :
    ‖F y‖^2 ≤ 2*√v := by
  have hc : Continuous F := continuous_iff_continuousAt.mpr fun x => (hd x).continuousAt
  have hi : Integrable (fun x => ‖F x‖^2) := Integrable.of_integral_ne_zero (by rw [hm]; norm_num)
  have hf := (memLp_two_iff_integrable_sq hc.norm.aestronglyMeasurable).mpr hi
  have hg' := (memLp_two_iff_integrable_sq hg.norm.aestronglyMeasurable).mpr ik
  have hs := real_inner_mul_inner_self_le (hf.toLp _) (hg'.toLp _)
  rw [pair_sq, pair_sq, pairing, hm, one_mul, ← sq] at hs
  let r := fun x => 2*(⟪F x,G x⟫_ℂ).re
  let b := fun x => 2*(‖F x‖ * ‖G x‖)
  have ib : Integrable b := (hf.integrable_mul hg').const_mul _
  have hb (x : ℝ) : |r x| ≤ b x := by
    rw [show |r x| = 2*|(⟪F x,G x⟫_ℂ).re| by unfold r; rw [abs_mul, abs_of_pos (by norm_num)]]
    exact mul_le_mul_of_nonneg_left
      ((Complex.abs_re_le_norm _).trans (norm_inner_le_norm _ _)) (by norm_num)
  have ir : Integrable r := ib.mono' (by unfold r; fun_prop)
    (ae_of_all _ fun x => (Real.norm_eq_abs _).trans_le (hb x))
  have dr : ∀ x ∈ Iic y, HasDerivAt (fun t => ‖F t‖^2) (r x) x :=
    fun x _ => density_deriv (hd x)
  have ht := tendsto_zero_of_hasDerivAt_of_integrableOn_Iic dr ir.integrableOn hi.integrableOn
  have he := integral_Iic_of_hasDerivAt_of_tendsto' dr ir.integrableOn ht
  rw [sub_zero] at he
  calc
    _ = ∫ x in Iic y, r x := he.symm
    _ ≤ ∫ x in Iic y, b x := integral_mono ir.integrableOn ib.integrableOn
      (fun x => (le_abs_self _).trans (hb x))
    _ ≤ ∫ x, b x := setIntegral_le_integral ib (ae_of_all _ fun x => (abs_nonneg _).trans (hb x))
    _ ≤ _ := by
      rw [show (∫ x, b x) = _ from integral_const_mul _ _]
      exact mul_le_mul_of_nonneg_left (le_sqrt_of_sq_le (hs.trans hk)) (by norm_num)

variable {A c u σ : ℝ}

def law (F : ℝ → ℝ → E) (u x : ℝ) : ℝ := ‖F u x‖^2
def H (F : ℝ → ℝ → E) (u : ℝ) : ℝ := entropy (law F u)

/-- Measured position and momentum amplitudes `X, P` with spatial
derivatives `X', P'`. The entropy derivative is in the path variable.
Both the BBM condition at the initial state and these derivative
identities remain analytic inputs. -/
structure WavePath (A c : ℝ) (X P X' P' : ℝ → ℝ → E) : Prop where
  continuous : ContinuousOn (fun u => H X u + H P u) (Icc A c)
  initial : vacEntropy ≤ H X (min A c) + H P (min A c)
  position : ∀ u ∈ Ioo A c, Measurement A u 1 (X u) (X' u)
  momentum : ∀ u ∈ Ioo A c, Measurement A u (-1) (P u) (P' u)
  dx : ∀ u ∈ Ioo A c, HasDerivAt (H X) (-currentScore 1 (X u) (X' u)/(2*V A u)) u
  dp : ∀ u ∈ Ioo A c, HasDerivAt (H P) (-currentScore (-1) (P u) (P' u)/(2*V A u)) u

theorem WavePath.sharp {X P X' P' : ℝ → ℝ → E} (p : WavePath A c X P X' P')
    (hA : 0 ≤ A) (bbm : PositiveBBM) :
    vacEntropy + Cov.G (m A c) ≤ entropy (law X c) + entropy (law P c) := by
  apply Barrier.sharp hA p.continuous p.initial
  intro u hu
  exact ⟨(p.position u hu).marginalAt hA (by norm_num) bbm rfl (p.dx u hu),
    (p.momentum u hu).marginalAt hA (by norm_num) bbm rfl (p.dp u hu)⟩

/-- Bounds for a single measured law at the endpoint. -/
structure EndpointLaw (v : ℝ) (f : ℝ → ℝ) : Prop where
  range : ∀ x, f x ∈ Icc 0 (2*√v)
  integrable : Integrable f
  mass : (∫ x, f x) = 1
  integrable₂ : Integrable (fun x => f x*x^2)
  second : (∫ x, f x*x^2) = v

lemma Measurement.endpoint {F G : ℝ → E} (q : Measurement A u σ F G)
    (hA : 0 ≤ A) : EndpointLaw (V A u) (fun x => ‖F x‖^2) := by
  have hs : (∫ x, ‖F x‖^2*x^2) = V A u := by
    simp_rw [mul_comm (‖F _‖^2), ← mul_pow]
    exact q.variance
  exact ⟨fun x => ⟨sq_nonneg _, sobolev q.derivative q.regular q.mass q.kinetic q.bound x⟩,
    Integrable.of_integral_ne_zero (q.mass.trans_ne one_ne_zero), q.mass,
    Integrable.of_integral_ne_zero (hs.trans_ne (V_pos hA u).ne'), hs⟩

/-- Regular approximating pairs have finitely many vector components.
The endpoint laws are actual squared norms, and endpoint kinetic and
moment bounds are included for use in the approximation argument. -/
def RegularPair (A c : ℝ) (f g : ℝ → ℝ) : Prop :=
  ∃ (n : ℕ) (X P X' P' : ℝ → ℝ → EuclideanSpace ℂ (Fin n)),
    WavePath A c X P X' P' ∧ Measurement A c 1 (X c) (X' c) ∧
    Measurement A c (-1) (P c) (P' c) ∧ f = law X c ∧ g = law P c

theorem RegularPair.bounds {f g : ℝ → ℝ} (q : RegularPair A c f g)
    (hA : 0 ≤ A) (bbm : PositiveBBM) :
    EndpointLaw (V A c) f ∧ EndpointLaw (V A c) g ∧
    vacEntropy + Cov.G (m A c) ≤ entropy f + entropy g := by
  obtain ⟨_,X,P,X',P',path,hx,hp,rfl,rfl⟩ := q
  exact ⟨hx.endpoint hA, hp.endpoint hA, path.sharp hA bbm⟩





end JointEntropy.Barrier
