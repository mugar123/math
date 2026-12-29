import Conjectures.JointEntropy.BBMPair
import Mathlib.Analysis.Calculus.ParametricIntegral

/-! One-dimensional entropy production for the attenuated laws.
The input is the continuity equation and local domination for differentiating
under the integral. Joint amplitudes supply square integrability of both
scores, so no independent Fisher information estimates are required. -/

open Real MeasureTheory Set Filter
open scoped Topology
noncomputable section
namespace JointEntropy.BBM

/-- Functional derivative of the relative entropy. -/
def slope (f : ℝ → ℝ) (x : ℝ) := log (f x) + log π / 2 + x^2 + 1

/-- Flux for increasing transmission. Its space derivative is minus
the time derivative of the density. -/
def flux (t : ℝ) (f : ℝ → ℝ) (x : ℝ) := (deriv f x + 2*x*f x) / (4*t)

def timeDeriv (X : ℝ → ℝ → ℝ) (t x : ℝ) := deriv (fun u => X u x) t

variable {t : ℝ} {f g v : ℝ → ℝ} {X P : ℝ → ℝ → ℝ}

lemma flux_slope_deriv (ht : 0 < t) {x : ℝ} (hp : 0 < f x)
    (hd : DifferentiableAt ℝ f x) (hj : HasDerivAt (flux t f) (-v x) x) :
    HasDerivAt (fun y => flux t f y * slope f y)
      (score t f x ^ 2 * f x - v x * slope f x) x := by
  have hs : HasDerivAt (slope f) (deriv f x / f x + 2*x) x := by
    refine ((((hd.hasDerivAt.log hp.ne').add_const (log π/2)).fun_add
      ((hasDerivAt_id' x).pow 2)).add_const 1).congr_deriv ?_
    norm_num
  refine (hj.fun_mul hs).congr_deriv ?_
  rw [score, div_pow, mul_pow, mul_pow, Real.sq_sqrt ht.le, flux]
  field_simp
  ring

/-- Integration by parts gives the de Bruijn integrand. Integrability
of the boundary expression eliminates both boundary terms. -/
theorem entropy_production (ht : 0 < t) (hp : ∀ x, 0 < f x)
    (hd : Differentiable ℝ f) (hj : ∀ x, HasDerivAt (flux t f) (-v x) x)
    (hb : Integrable (fun x => flux t f x * slope f x))
    (hi : Integrable (fun x => v x * slope f x))
    (hr : Integrable (fun x => score t f x ^ 2 * f x)) :
    (∫ x, v x * slope f x) = rate t f := by
  have h := integral_eq_zero_of_hasDerivAt_of_integrable
    (fun x => flux_slope_deriv ht (hp x) (hd x) (hj x)) (hr.sub hi) hb
  rw [integral_sub hr hi, sub_eq_zero] at h
  exact h.symm

/-- Local regularity and the Fokker–Planck equation for a single path.
Positivity is imposed only on one-dimensional interior marginals. -/
structure RegularFlow (f : ℝ → ℝ) (X : ℝ → ℝ → ℝ) : Prop where
  initial : X 0 = g1
  final : X 1 = f
  law : ∀ t ∈ Icc (0:ℝ) 1, Law (X t)
  continuous : ContinuousOn (fun t => relative (X t)) (Icc (0:ℝ) 1)
  positive : ∀ t ∈ Ioo (0:ℝ) 1, ∀ x, 0 < X t x
  space : ∀ t ∈ Ioo (0:ℝ) 1, Differentiable ℝ (X t)
  time : ∀ t ∈ Ioo (0:ℝ) 1, ∀ x, DifferentiableAt ℝ (fun u => X u x) t
  measurable : ∀ t ∈ Ioo (0:ℝ) 1, AEStronglyMeasurable (timeDeriv X t) volume
  equation : ∀ t ∈ Ioo (0:ℝ) 1, ∀ x, HasDerivAt (flux t (X t)) (-(timeDeriv X t x)) x
  boundary : ∀ t ∈ Ioo (0:ℝ) 1, Integrable (fun x => flux t (X t) x * slope (X t) x)
  domination : ∀ t ∈ Ioo (0:ℝ) 1, ∃ s ∈ 𝓝 t, ∃ b : ℝ → ℝ, Integrable b ∧
    ∀ᵐ x, ∀ u ∈ s, ‖timeDeriv X u x * slope (X u) x‖ ≤ b x

theorem RegularFlow.deBruijn (h : RegularFlow f X) (ht : t ∈ Ioo (0:ℝ) 1)
    (hr : Integrable (fun x => score t (X t) x ^ 2 * X t x)) :
    HasDerivAt (fun u => relative (X u)) (rate t (X t)) t := by
  let L := fun (u x : ℝ) => X u x * (log (X u x) + log π / 2 + x^2)
  let J := fun (u x : ℝ) => timeDeriv X u x * slope (X u) x
  obtain ⟨s, hs, b, ib, hb⟩ := h.domination t ht
  have ho := isOpen_Ioo.mem_nhds ht
  have hm : ∀ᶠ u in 𝓝 t, AEStronglyMeasurable (L u) volume := by
    filter_upwards [ho] with u hu
    exact (h.law u (Ioo_subset_Icc_self hu)).relative_formula.1.aestronglyMeasurable
  have hl : AEStronglyMeasurable (J t) volume := by
    apply (h.measurable t ht).mul
    have hc := (h.space t ht).continuous
    have hn (x : ℝ) : X t x ≠ 0 := (h.positive t ht x).ne'
    exact (show Continuous (slope (X t)) by unfold slope; fun_prop).aestronglyMeasurable
  have hc : ∀ᵐ x, ∀ u ∈ s ∩ Ioo (0:ℝ) 1, ‖J u x‖ ≤ b x := by
    filter_upwards [hb] with x hx
    exact fun u hu => hx u hu.1
  have hd : ∀ᵐ x, ∀ u ∈ s ∩ Ioo (0:ℝ) 1, HasDerivAt (fun y => L y x) (J u x) u := by
    refine ae_of_all _ fun x u hu => ?_
    have d : HasDerivAt (fun y => X y x) (timeDeriv X u x) u := (h.time u hu.2 x).hasDerivAt
    have hp := h.positive u hu.2 x
    refine (d.fun_mul (((d.log hp.ne').add_const (log π/2)).add_const (x^2))).congr_deriv ?_
    unfold J slope
    field_simp
  obtain ⟨hi, de⟩ := hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := L) (F' := J) (inter_mem hs ho) hm
    (h.law t (Ioo_subset_Icc_self ht)).relative_formula.1 hl hc ib hd
  apply de.congr_deriv
  exact entropy_production ht.1 (h.positive t ht) (h.space t ht)
    (h.equation t ht) (h.boundary t ht) hi hr

theorem RegularFlow.flow (h : RegularFlow f X)
    (hr : ∀ t ∈ Ioo (0:ℝ) 1, Integrable (fun x => score t (X t) x ^ 2 * X t x)) :
    Flow f X :=
  ⟨h.initial, h.final, h.law, h.continuous, fun t ht => h.deBruijn ht (hr t ht)⟩

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] {W : ℝ}

theorem SplitAt.integrable (h : SplitAt E W t f g) (ht : t ∈ Ioo (0:ℝ) 1) :
    Integrable (fun x => score t f x ^ 2 * f x) ∧
    Integrable (fun p => score (1-t) g p ^ 2 * g p) := by
  obtain ⟨_, _, _, hσ, hF, hG, hx, hp, _⟩ := h
  obtain ⟨i, j, _⟩ := paired_rate ht hσ hF hG hx hp
  exact ⟨i, j⟩

theorem regular_uncertainty (hx : RegularFlow f X) (hp : RegularFlow g P)
    (hs : ∀ t ∈ Ioo (0:ℝ) 1, SplitAt E W t (X t) (P (1-t)))
    (he : W = Quantum.raw f 2 + Quantum.raw g 2 - 1) :
    vacEntropy ≤ entropy f + entropy g := by
  apply uncertainty (hx.flow fun t ht => ((hs t ht).integrable ht).1) (hp.flow ?_) hs he
  intro t ht
  have hu : 1-t ∈ Ioo (0:ℝ) 1 := ⟨sub_pos.mpr ht.2, sub_lt_self _ ht.1⟩
  simpa only [sub_sub_cancel] using ((hs (1-t) hu).integrable hu).2






end JointEntropy.BBM
