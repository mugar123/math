import Conjectures.JointEntropy.BarrierFisher
import Conjectures.JointEntropy.MetaCCR
import Mathlib.Analysis.Calculus.FDeriv.Measurable

/-! A paired Fisher information bound for a beam splitter. The two output
scores are projections of the real and imaginary parts of one complex
current. The projections use ordinary L² inner products on sections. No
conditional probability kernel or positivity of the joint density is needed.
The last step compares the relative entropies at complementary times.

Scope of the result. The Fisher bound requires only square integrability
of the two amplitudes and the stated marginal identities. The sharp
entropy bound is conditional on constructing the two flows and their
common amplitudes with the given energy. No such construction for
arbitrary Schrödinger waves is asserted here. -/

open Real MeasureTheory Set
open Complex (I)
open scoped InnerProductSpace
noncomputable section
namespace JointEntropy.BBM

open Quantum

/-- Relative entropy with respect to the vacuum, for a unit-mass density. -/
def relative (f : ℝ → ℝ) : ℝ :=
  ∫ x, f x * (log (f x) + log π / 2 + x ^ 2)

/-- The relative score divided by twice the square root of the transmission.
Its value on the zero set plays no role. -/
def score (t : ℝ) (f : ℝ → ℝ) (x : ℝ) : ℝ :=
  (deriv f x + 2*x*f x) / (2*√t*f x)

def rate (t : ℝ) (f : ℝ → ℝ) : ℝ := ∫ x, score t f x ^ 2 * f x

variable {t : ℝ} {f g : ℝ → ℝ}

lemma score_meas (t : ℝ) (hf : AEStronglyMeasurable f volume) :
    AEStronglyMeasurable (score t f) volume := by
  have hd := (measurable_deriv f).aestronglyMeasurable (μ := volume)
  have hm := hf.aemeasurable
  have hd' := hd.aemeasurable
  unfold score
  apply AEMeasurable.aestronglyMeasurable
  fun_prop

/-- A section of the squared score is bounded by the energy in the
corresponding real component of the current. This covers zero sections. -/
lemma section_bound (ht : 0 < t) {x : ℝ} {u v : ℝ → ℝ}
    (hu : MemLp u 2 volume) (hv : MemLp v 2 volume)
    (hf : f x = ∫ y, u y ^ 2)
    (hd : HasDerivAt f (2*√t*(∫ y, u y * v y) - 2*x*f x) x) :
    score t f x ^ 2 * f x ≤ ∫ y, v y ^ 2 := by
  have hn : 0 ≤ f x := hf.symm ▸ integral_nonneg (fun _ => sq_nonneg _)
  rcases hn.eq_or_lt with hz|hp
  · rw [← hz, mul_zero]
    exact integral_nonneg (fun _ => sq_nonneg _)
  have h := real_inner_mul_inner_self_le (hu.toLp u) (hv.toLp v)
  rw [Current.pair_sq, Current.pair_sq, Current.pairing, ← hf] at h
  have he : score t f x = (∫ y, u y * v y) / f x := by
    rw [score, hd.deriv, sub_add_cancel]
    field_simp
  rw [he]
  field_simp
  linarith only [h]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- The scalar component of the current along the unit amplitude.
It is set to zero wherever the amplitude vanishes. -/
def component (a b : E) : ℝ := (⟪a,b⟫_ℂ).re / ‖a‖

lemma norm_mul_component (a b : E) : ‖a‖ * component a b = (⟪a,b⟫_ℂ).re := by
  by_cases hn : a = 0
  · simp [hn]
  rw [component, mul_div_cancel₀ _ (norm_ne_zero_iff.mpr hn)]

/-- The two orthogonal scalar components cost at most the squared norm
of the annihilation amplitude. Both choices of Fourier orientation work. -/
lemma components_bound (a b : E) {σ : ℂ} (hσ : σ = I ∨ σ = -I) :
    component a b ^ 2 + component a (σ • b) ^ 2 ≤ ‖b‖ ^ 2 := by
  have h := Current.pointwise (σ := 1) (by norm_num) a b
  simp only [Current.score, Current.velocity, one_mul, mul_div_assoc] at h
  rcases hσ with rfl|rfl <;>
    simp only [component, inner_smul_right, neg_mul, Complex.I_mul_re, Complex.neg_re, neg_neg, neg_div, neg_sq] <;>
    linarith only [h]

variable {F G : ℝ × ℝ → E}

lemma component_mem (hF : MemLp F 2 volume) (hG : MemLp G 2 volume) :
    MemLp (fun z => component (F z) (G z)) 2 volume := by
  have hi := hF.aestronglyMeasurable.inner (𝕜 := ℂ) hG.aestronglyMeasurable
  have hn := hF.aestronglyMeasurable.norm
  have hr := Complex.continuous_re.comp_aestronglyMeasurable hi
  refine hG.norm.mono' (hr.aemeasurable.div hn.aemeasurable).aestronglyMeasurable
    (ae_of_all _ fun z => ?_)
  rw [Real.norm_eq_abs]
  apply (sq_le_sq₀ (abs_nonneg _) (norm_nonneg _)).mp
  rw [sq_abs]
  exact (le_add_of_nonneg_right (sq_nonneg _)).trans
    (components_bound (F z) (G z) (Or.inl rfl))

/-- Marginal mass and its spatial derivative. For the other output apply
this definition after swapping the coordinates and multiplying G by ±i. -/
structure Marginal (t : ℝ) (f : ℝ → ℝ) (F G : ℝ × ℝ → E) : Prop where
  density : ∀ᵐ x, f x = ∫ y, ‖F (x,y)‖ ^ 2
  derivative : ∀ᵐ x, HasDerivAt f
    (2*√t*(∫ y, (⟪F (x,y),G (x,y)⟫_ℂ).re) - 2*x*f x) x

lemma mem_sections {v : ℝ × ℝ → ℝ} (hv : MemLp v 2 volume) :
    ∀ᵐ x, MemLp (fun y => v (x,y)) 2 volume := by
  rw [Measure.volume_eq_prod] at hv
  filter_upwards [hv.aestronglyMeasurable.prodMk_left, hv.integrable_sq.prod_right_ae]
    with x hm hi using (memLp_two_iff_integrable_sq hm).mpr hi

theorem Marginal.rate_bound (h : Marginal t f F G) (ht : 0 < t)
    (hF : MemLp F 2 volume) (hG : MemLp G 2 volume) :
    Integrable (fun x => score t f x ^ 2 * f x) ∧
    rate t f ≤ ∫ z, component (F z) (G z) ^ 2 := by
  let v := fun z => component (F z) (G z)
  have hv : MemLp v 2 volume := component_mem hF hG
  have hb : ∀ᵐ x, score t f x ^ 2 * f x ≤ ∫ y, v (x,y) ^ 2 := by
    filter_upwards [mem_sections hF.norm, mem_sections hv, h.density, h.derivative]
      with x hu hw hf hd
    apply section_bound ht hu hw hf
    simpa only [v, norm_mul_component] using hd
  have hi := hF.norm.integrable_sq
  have hj := hv.integrable_sq
  rw [Measure.volume_eq_prod] at hi hj
  have hf : Integrable f := hi.integral_prod_left.congr (ae_eq_symm h.density)
  have hm := hf.aestronglyMeasurable
  have hs := score_meas t hm
  have hk : Integrable (fun x => score t f x ^ 2 * f x) := by
    refine hj.integral_prod_left.mono_nonneg (by fun_prop) ?_ hb
    filter_upwards [h.density] with x hx
    exact mul_nonneg (sq_nonneg _) (hx.symm ▸ integral_nonneg (fun _ => sq_nonneg _))
  refine ⟨hk, ?_⟩
  rw [Measure.volume_eq_prod, integral_prod _ hj]
  exact integral_mono_ae hk hj.integral_prod_left hb





/-- Marginal Fisher information at complementary times, bounded by the
energy of one common annihilation amplitude. The two integrability
conclusions are useful for differentiating entropy by parts. -/
theorem paired_rate (ht : t ∈ Ioo (0:ℝ) 1) {σ : ℂ} (hσ : σ = I ∨ σ = -I)
    (hF : MemLp F 2 volume) (hG : MemLp G 2 volume)
    (hx : Marginal t f F G)
    (hp : Marginal (1-t) g (fun z => F z.swap) (fun z => σ • G z.swap)) :
    Integrable (fun x => score t f x ^ 2 * f x) ∧
    Integrable (fun p => score (1-t) g p ^ 2 * g p) ∧
    rate t f + rate (1-t) g ≤ ∫ z, ‖G z‖ ^ 2 := by
  have hr : MemLp (fun z => σ • G z) 2 volume := hG.const_smul _
  have swap {H : ℝ × ℝ → E} (hh : MemLp H 2 volume) :
      MemLp (fun z : ℝ × ℝ => H z.swap) 2 volume := by
    rw [Measure.volume_eq_prod] at *
    exact hh.comp_measurePreserving Measure.measurePreserving_swap
  obtain ⟨ix, bx⟩ := hx.rate_bound ht.1 hF hG
  obtain ⟨ip, bp⟩ := hp.rate_bound (sub_pos.mpr ht.2) (swap hF) (swap hr)
  have he : (∫ z : ℝ × ℝ, component (F z.swap) (σ • G z.swap) ^ 2) =
      ∫ z, component (F z) (σ • G z) ^ 2 := by
    rw [Measure.volume_eq_prod]
    exact integral_prod_swap (fun z => component (F z) (σ • G z) ^ 2)
  rw [he] at bp
  have i := (component_mem hF hG).integrable_sq
  have j := (component_mem hF hr).integrable_sq
  refine ⟨ix, ip, (add_le_add bx bp).trans ?_⟩
  rw [← integral_add i j]
  exact integral_mono (i.add j) hG.norm.integrable_sq (fun z => components_bound _ _ hσ)



/-- One joint amplitude and its transformed annihilation amplitude. The
momentum coordinate may have either orientation. -/
def SplitAt (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (W t : ℝ) (f g : ℝ → ℝ) : Prop :=
  ∃ (F G : ℝ × ℝ → E) (σ : ℂ), (σ = I ∨ σ = -I) ∧
    MemLp F 2 volume ∧ MemLp G 2 volume ∧
    Marginal t f F G ∧ Marginal (1-t) g (fun z => F z.swap) (fun z => σ • G z.swap) ∧
    (∫ z, ‖G z‖ ^ 2) = W

variable {W : ℝ}

theorem SplitAt.bound (h : SplitAt E W t f g) (ht : t ∈ Ioo (0:ℝ) 1) :
    rate t f + rate (1-t) g ≤ W := by
  obtain ⟨_, _, _, hσ, hF, hG, hx, hp, he⟩ := h
  exact (paired_rate ht hσ hF hG hx hp).2.2.trans_eq he

/-- Finite second moment and absolutely integrable entropy, allowing
zeros of either endpoint density. -/
structure Law (f : ℝ → ℝ) : Prop where
  nonneg : ∀ᵐ x, 0 ≤ f x
  integrable : Integrable f
  mass : (∫ x, f x) = 1
  second : Integrable (fun x => f x * x ^ 2)
  entropyInt : EntropyIntegrable f

lemma Law.relative_formula (h : Law f) :
    Integrable (fun x => f x * (log (f x) + log π / 2 + x ^ 2)) ∧
    relative f = -entropy f + log π / 2 + raw f 2 := by
  have he : (fun x => f x * (log (f x) + log π / 2 + x ^ 2)) =
      fun x => f x * log (f x) + f x * (log π / 2) + f x * x ^ 2 := by
    funext x
    ring
  have hi : Integrable (fun x => f x * log (f x)) := integrable_neg_iff.mp h.entropyInt
  have hj := h.integrable.mul_const (log π / 2)
  unfold relative entropy raw
  rw [he]
  refine ⟨(hi.add hj).add h.second, ?_⟩
  erw [integral_add (hi.add hj) h.second, integral_add hi hj, integral_mul_const, h.mass,
    one_mul, integral_neg, neg_neg]

lemma relative_g1 : relative g1 = 0 := by
  have h : Law g1 :=
    ⟨ae_of_all _ (fun x => (g1_pos x).le), g1_integrable, g1_integral,
      g1_monomial_integrable 2, entropy_g1.1⟩
  rw [h.relative_formula.2, entropy_g1.2, raw, g1_monomial_integral]
  norm_num [gm]
  ring

/-- The one-dimensional de Bruijn equation is an analytic input here.
Only continuity of relative entropy is required at the pure endpoints. -/
structure Flow (f : ℝ → ℝ) (X : ℝ → ℝ → ℝ) : Prop where
  initial : X 0 = g1
  final : X 1 = f
  law : ∀ t ∈ Icc (0:ℝ) 1, Law (X t)
  continuous : ContinuousOn (fun t => relative (X t)) (Icc (0:ℝ) 1)
  deBruijn : ∀ t ∈ Ioo (0:ℝ) 1, HasDerivAt (fun s => relative (X s)) (rate t (X t)) t

variable {X P : ℝ → ℝ → ℝ}

lemma Flow.final_law (h : Flow f X) : Law f :=
  h.final ▸ h.law 1 (right_mem_Icc.mpr zero_le_one)

/-- Compare K_X(t) − K_P(1−t) between 0 and 1. Mean value comparison
avoids any regularity condition on the family of joint amplitudes in t. -/
theorem comparison (hx : Flow f X) (hp : Flow g P)
    (hs : ∀ t ∈ Ioo (0:ℝ) 1, SplitAt E W t (X t) (P (1-t))) :
    relative f + relative g ≤ W := by
  let K := fun t => relative (X t) - relative (P (1-t))
  let R := fun t => rate t (X t) + rate (1-t) (P (1-t))
  have hm : MapsTo (fun t => 1-t) (Icc (0:ℝ) 1) (Icc 0 1) := by
    rintro t ⟨hl,hu⟩
    exact ⟨sub_nonneg.mpr hu, sub_le_self _ hl⟩
  have hc : ContinuousOn K (Icc 0 1) :=
    hx.continuous.sub (hp.continuous.comp (by fun_prop) hm)
  have hd (t : ℝ) (ht : t ∈ Ioo (0:ℝ) 1) : HasDerivAt K (R t) t := by
    have ht' : 1-t ∈ Ioo (0:ℝ) 1 := ⟨sub_pos.mpr ht.2, sub_lt_self _ ht.1⟩
    have dh := (hp.deBruijn (1-t) ht').comp t ((hasDerivAt_id' t).const_sub 1)
    refine ((hx.deBruijn t ht).sub dh).congr_deriv ?_
    unfold R
    ring
  obtain ⟨t,ht,he⟩ := exists_hasDerivAt_eq_slope K R zero_lt_one hc hd
  have hb : R t ≤ W := (hs t ht).bound ht
  simpa only [he, K, sub_zero, sub_self, hx.initial, hp.initial, hx.final, hp.final,
    relative_g1, zero_sub, sub_neg_eq_add, div_one] using hb

/-- Sharp one-dimensional entropic uncertainty bound conditional on the
two flows and realization of both marginal derivatives in a common
beam splitter with the specified total energy. -/
theorem uncertainty (hx : Flow f X) (hp : Flow g P)
    (hs : ∀ t ∈ Ioo (0:ℝ) 1, SplitAt E W t (X t) (P (1-t)))
    (he : W = raw f 2 + raw g 2 - 1) :
    vacEntropy ≤ entropy f + entropy g := by
  have h := comparison hx hp hs
  rw [hx.final_law.relative_formula.2, hp.final_law.relative_formula.2, he] at h
  unfold vacEntropy
  linarith only [h]






end JointEntropy.BBM
