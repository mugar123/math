import Conjectures.JointEntropy.BarrierPath
import Conjectures.JointEntropy.Continuity

/-! Section 4. The revised inequality is closed under L¹ limits of the
two measured laws and limits of the covariance parameters. We also undo
reciprocal changes of scale and translations. Existence of the smooth
paths and approximations is left explicit. -/

open Real MeasureTheory Filter Topology Set
noncomputable section
namespace JointEntropy.Barrier

variable {A c X Y C : ℝ} {f g : ℝ → ℝ}

/-- Continuity also holds at the junction of the two branches. -/
lemma G_continuousAt {x : ℝ} (hx : 0 < x) : ContinuousAt Cov.G x := by
  have hc : ContinuousAt (fun r => Cov.factor r (1/2)) x := by
    unfold Cov.factor
    fun_prop (disch := exact hx.ne')
  apply (hc.log (Cov.factor_pos hx (by norm_num)).ne').congr
  filter_upwards [Ioi_mem_nhds hx] with y hy
  exact (Cov.G_eq hy).symm

/-- The approximating second moments converge, so both uniform bounds
in the entropy continuity theorem follow from the endpoint estimates. -/
lemma endpoint_limit {v : ℝ} {v' : ℕ → ℝ} {F : ℕ → ℝ → ℝ}
    (hv : Tendsto v' atTop (𝓝 v)) (hq : ∀ n, EndpointLaw (v' n) (F n))
    (hi : Integrable f) (ht : Tendsto (fun n => ∫ x, |F n x - f x|) atTop (𝓝 0)) :
    EntropyIntegrable f ∧ Tendsto (fun n => entropy (F n)) atTop (𝓝 (entropy f)) := by
  obtain ⟨K,hK⟩ := hv.bddAbove_range
  have hb (n) : v' n ≤ K := hK (mem_range_self n)
  have hF (n) : ∀ᵐ x, F n x ∈ Icc 0 (2*√K) :=
    ae_of_all _ fun x => ⟨((hq n).range x).1, ((hq n).range x).2.trans
      (mul_le_mul_of_nonneg_left (sqrt_le_sqrt (hb n)) (by norm_num))⟩
  have h := tendsto_entropy_of_tendsto_L1 hF (fun n => (hq n).integrable)
    (fun n => (hq n).integrable₂) (fun n => (hq n).second.trans_le (hb n)) hi ht
  exact ⟨h.2.1,h.2.2.2⟩

/-- Balanced approximation requires convergence of the determinant excess
and cross covariance, and L¹ convergence of both actual endpoint laws.
It asks for neither entropy convergence nor estimates on the limiting law. -/
def Approximable (A c : ℝ) (f g : ℝ → ℝ) : Prop :=
  ∃ (a b : ℕ → ℝ) (F G : ℕ → ℝ → ℝ),
    Tendsto a atTop (𝓝 A) ∧ Tendsto b atTop (𝓝 c) ∧
    Tendsto (fun n => ∫ x, |F n x - f x|) atTop (𝓝 0) ∧
    Tendsto (fun n => ∫ x, |G n x - g x|) atTop (𝓝 0) ∧
    ∀ n, 0 ≤ a n ∧ RegularPair (a n) (b n) (F n) (G n)

theorem Approximable.sharp (q : Approximable A c f g) (bbm : PositiveBBM)
    (hf : Integrable f) (hg : Integrable g) :
    EntropyIntegrable f ∧ EntropyIntegrable g ∧
    vacEntropy + Cov.G (m A c) ≤ entropy f + entropy g := by
  obtain ⟨a,b,F,G,ha,hb,hF,hG,hq⟩ := q
  have hA : 0 ≤ A := ge_of_tendsto' ha fun n => (hq n).1
  have hv : Tendsto (fun n => V (a n) (b n)) atTop (𝓝 (V A c)) :=
    ((ha.add_const (1/4)).add (hb.pow 2)).sqrt
  have hs (n) := (hq n).2.bounds (hq n).1 bbm
  obtain ⟨if',hf'⟩ := endpoint_limit hv (fun n => (hs n).1) hf hF
  obtain ⟨ig',hg'⟩ := endpoint_limit hv (fun n => (hs n).2.1) hg hG
  have hm : Tendsto (fun n => Cov.G (m (a n) (b n))) atTop (𝓝 (Cov.G (m A c))) :=
    (G_continuousAt (m_pos hA c)).tendsto.comp (hv.sub hb)
  exact ⟨if',ig',le_of_tendsto_of_tendsto' (hm.const_add vacEntropy)
    (hf'.add hg') (fun n => (hs n).2.2)⟩

/-- The density pushed forward by `x ↦ x/a + d`.
Negative scale also accounts for a reflection. -/
def changeLaw (a d : ℝ) (f : ℝ → ℝ) (x : ℝ) : ℝ := |a| * f (a*(x-d))

lemma changeLaw_integrable {a : ℝ} (ha : a ≠ 0) (d : ℝ) (hf : Integrable f) :
    Integrable (changeLaw a d f) :=
  integrable_shift ((hf.comp_mul_left' ha).const_mul |a|) d

/-- Pull back both finiteness and the numerical value of entropy.
The formula permits the density to vanish. -/
theorem entropy_changeLaw {a d : ℝ} (ha : a ≠ 0) (hf : Integrable f) (hm : (∫ x, f x) = 1)
    (he : EntropyIntegrable (changeLaw a d f)) :
    EntropyIntegrable f ∧ entropy f = entropy (changeLaw a d f) + log |a| := by
  let k := fun x => |a| * f (a*x)
  let u := fun x => -(|a| * f x * log (|a| * f x))
  have h : entropy (changeLaw a d f) = |a|⁻¹ * ∫ x, u x := by
    rw [show entropy (changeLaw a d f) = entropy k from entropy_shift k d]
    change (∫ x, u (a*x)) = _
    rw [Measure.integral_comp_mul_left, abs_inv, smul_eq_mul]
  have iu : Integrable u := by
    apply (integrable_comp_mul_left_iff u ha).mp
    simpa only [changeLaw, sub_neg_eq_add, add_sub_cancel_right, u] using integrable_shift he (-d)
  have heq : (fun x => -(f x * log (f x))) =
      fun x => |a|⁻¹ * u x + f x * log |a| := by
    funext x
    have hpos := (abs_pos.mpr ha).ne'
    by_cases hz : f x = 0
    · simp [u,hz]
    unfold u
    rw [log_mul hpos hz]
    field_simp
    ring
  unfold EntropyIntegrable entropy
  rw [heq]
  refine ⟨(iu.const_mul _).add (hf.mul_const _), ?_⟩
  rw [integral_add (iu.const_mul _) (hf.mul_const _), integral_const_mul,
    integral_mul_const, hm, one_mul]
  exact congrArg (· + log |a|) h.symm






lemma covariance_endpoint (X Y C : ℝ) :
    m (X*Y-C^2-1/4) |C| = Cov.small X Y C := by
  rw [m, V, sq_abs, sub_add_cancel, sub_add_cancel, Cov.small]

/-- Reciprocal scalings, arbitrary translations and a possible exchange
of axes relate the given laws to a balanced approximation. -/
def BalancedApproximation (X Y C : ℝ) (f g : ℝ → ℝ) : Prop :=
  ∃ a b d e : ℝ, |a| * |b| = 1 ∧
    (Approximable (X*Y-C^2-1/4) |C| (changeLaw a d f) (changeLaw b e g) ∨
     Approximable (X*Y-C^2-1/4) |C| (changeLaw b e g) (changeLaw a d f))

/-- The measured entropy inequality for unbalanced covariances and
either sign of the cross covariance, conditional on smooth approximation
with the specified path data and the real-amplitude uncertainty input. -/
theorem BalancedApproximation.revised (q : BalancedApproximation X Y C f g)
    (bbm : PositiveBBM) (hf : Integrable f) (mf : (∫ x, f x) = 1)
    (hg : Integrable g) (mg : (∫ x, g x) = 1) :
    EntropyIntegrable f ∧ EntropyIntegrable g ∧
    vacEntropy + Cov.G (Cov.small X Y C) ≤ entropy f + entropy g := by
  obtain ⟨a,b,d,e,hab,h⟩ := q
  have ha : a ≠ 0 := by rintro rfl; simp at hab
  have hb : b ≠ 0 := by rintro rfl; simp at hab
  have ia := changeLaw_integrable ha d hf
  have ib := changeLaw_integrable hb e hg
  have hl : log |a| + log |b| = 0 := by
    rw [← log_mul (abs_pos.mpr ha).ne' (abs_pos.mpr hb).ne', hab, log_one]
  have hs : EntropyIntegrable (changeLaw a d f) ∧ EntropyIntegrable (changeLaw b e g) ∧
      vacEntropy + Cov.G (Cov.small X Y C) ≤
        entropy (changeLaw a d f) + entropy (changeLaw b e g) := by
    rw [← covariance_endpoint]
    rcases h with h|h
    · exact h.sharp bbm ia ib
    · obtain ⟨h₁,h₂,h₃⟩ := h.sharp bbm ib ia
      exact ⟨h₂,h₁,by rwa [add_comm (entropy _)]⟩
  obtain ⟨if',ef⟩ := entropy_changeLaw ha hf mf hs.1
  obtain ⟨ig',eg⟩ := entropy_changeLaw hb hg mg hs.2.1
  exact ⟨if',ig',by linarith only [hl,ef,eg,hs.2.2]⟩

open Quantum

/-- Conditional equality for both existing finite classes. The two
lower bounds are supplied by the rank-three construction. The hypotheses
for the other direction concern only the two measurement laws. -/
theorem suprema_of_approximation (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2)
    (bbm : PositiveBBM)
    (approx : ∀ (n : ℕ) (u : Ensemble n) (W : ℝ × ℝ → ℝ), Cov.FiniteAt u W X Y C →
      BalancedApproximation X Y C u.bornX u.bornP) :
    sSup (Cov.finiteValues X Y C) = Cov.optimum X Y C ∧
    sSup (Cov.values X Y C) = Cov.optimum X Y C := by
  have hrev (n : ℕ) (u : Ensemble n) (W : ℝ × ℝ → ℝ) (h : Cov.FiniteAt u W X Y C) :
      vacEntropy + Cov.G (Cov.small X Y C) ≤ entropy (posLaw W) + entropy (momLaw W) := by
    have q := approx n u W h
    rw [h.position,h.momentum] at q
    obtain ⟨_,_,hm⟩ := h.moments
    obtain ⟨hi,he⟩ := hm.mass
    rw [Measure.volume_eq_prod] at hi he
    exact (q.revised bbm hi.integral_prod_left ((integral_prod _ hi).symm.trans he)
      hi.integral_prod_right ((integral_prod_symm _ hi).symm.trans he)).2.2
  exact ⟨Cov.finite_sup_eq_of_revised hx hc hd hrev,
    Cov.fixed_covariance_sup_eq_of_revised hx hc hd fun u W h => hrev 3 u W h.finiteAt⟩





end JointEntropy.Barrier
