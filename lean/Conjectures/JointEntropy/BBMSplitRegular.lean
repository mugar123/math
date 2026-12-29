import Conjectures.JointEntropy.BBMSplitBounds

/-! Continuity of relative entropy up to both endpoints, and local
domination of its time derivative on the open interval. The highest
occupied oscillator level supplies a quantitative vacuum lower bound.
Zeros of the original unsmoothed density need no separate convention. -/

open Real MeasureTheory Set Finset Filter
open scoped InnerProductSpace Topology
noncomputable section
namespace JointEntropy.BBM.Split

variable {N : ℕ} {c : ℕ → ℂ} {t : ℝ}

@[fun_prop] theorem law_continuous (N : ℕ) (c : ℕ → ℂ) (t : ℝ) :
    Continuous (law N c t) := by
  unfold law row
  fun_prop

@[fun_prop] theorem law_time_continuous (N : ℕ) (c : ℕ → ℂ) (x : ℝ) :
    Continuous (fun t => law N c t x) := by
  unfold law row synth
  fun_prop

theorem law_nonneg (N : ℕ) (c : ℕ → ℂ) (t x : ℝ) : 0 ≤ law N c t x :=
  sum_nonneg fun _ _ => sq_nonneg _

theorem normalized_law (h : Cut N c) (hm : mass N c = 1) (ht : t ∈ Icc (0:ℝ) 1) :
    Law (law N c t) := by
  obtain ⟨M, b, hb, _, h₂, hf⟩ := law_envelope N c
  have hr (x : ℝ) : law N c t x ∈ Icc 0 M :=
    ⟨law_nonneg _ _ _ _, (le_abs_self _).trans ((hf t ht x).trans (hb x).2)⟩
  have hi := law_integrable N c t
  have hs : Integrable (fun x => law N c t x * x ^ 2) := by
    refine h₂.mono' (by fun_prop) (ae_of_all _ fun x => ?_)
    rw [norm_mul, Real.norm_eq_abs (x^2), abs_of_nonneg (sq_nonneg _)]
    exact mul_le_mul_of_nonneg_right (hf t ht x) (sq_nonneg _)
  exact ⟨ae_of_all _ (law_nonneg N c t), hi, (law_mass h ht).trans hm, hs,
    entropyIntegrable_of_bounded_second_moment (ae_of_all _ hr) hi hs⟩

theorem relative_continuous (h : Cut N c) (hm : mass N c = 1) :
    ContinuousOn (fun t => relative (law N c t)) (Icc (0:ℝ) 1) := by
  obtain ⟨M, b, hb, hi, h₂, hf⟩ := law_envelope N c
  have hM := (hb 0).1.trans (hb 0).2
  have hs := (integral_sqrt_of_second_moment zero_lt_one
    (ae_of_all _ fun x => (hb x).1) hi h₂).1
  have hc : ContinuousOn (fun t => entropy (law N c t)) (Icc (0:ℝ) 1) := by
    refine continuousOn_of_dominated (F := fun t x => -(law N c t x * log (law N c t x)))
      (fun t ht => (normalized_law h hm ht).entropyInt.aestronglyMeasurable)
      ?_ (hs.const_mul (2+M*√M)) ?_
    · intro t ht
      refine ae_of_all _ fun x => ?_
      have hl := (le_abs_self _).trans (hf t ht x)
      rw [Real.norm_eq_abs, abs_neg]
      exact (abs_mul_log_le_sqrt ⟨law_nonneg _ _ _ _, hl.trans (hb x).2⟩).trans
        (mul_le_mul_of_nonneg_left (sqrt_le_sqrt hl) (by positivity))
    · refine ae_of_all _ fun x => ?_
      simpa only [Function.comp_def, negMulLog_eq_neg] using
        (continuous_negMulLog.comp (law_time_continuous N c x)).continuousOn
          (s := Icc (0:ℝ) 1)
  have hc₂ : ContinuousOn (fun t => Quantum.raw (law N c t) 2) (Icc (0:ℝ) 1) := by
    refine continuousOn_of_dominated (F := fun t x => law N c t x * x^2)
      (fun _ _ => by fun_prop) ?_ h₂ (ae_of_all _ fun _ => by fun_prop)
    intro t ht
    refine ae_of_all _ fun x => ?_
    rw [norm_mul, Real.norm_eq_abs (x^2), abs_of_nonneg (sq_nonneg _)]
    exact mul_le_mul_of_nonneg_right (hf t ht x) (sq_nonneg _)
  exact ((hc.neg.add (continuousOn_const (c := log π/2))).add hc₂).congr
    fun t ht => (normalized_law h hm ht).relative_formula.2

private lemma slope_bound (h : Cut N c) (hn : c N ≠ 0) {b : ℝ} (hb : b < 1) :
    ∃ C ≥ 0, ∀ t ∈ Icc 0 b, ∀ x, ‖slope (law N c t) x‖ ≤ C + x ^ 2 := by
  obtain ⟨M, hM, hU⟩ := (law_envelope N c).bound
  let L := (√(1-b))^(2*N) * ‖c N‖^2
  have hb' := sub_pos.mpr hb
  have hL : 0 < L := by unfold L; positivity
  refine ⟨|log L| + M + |log π / 2|, by positivity, ?_⟩
  intro t ht x
  have hlow : L*g1 x ≤ law N c t x := by
    refine le_trans ?_ (law_lower h t x)
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
      (pow_le_pow_left₀ (sqrt_nonneg _) (sqrt_le_sqrt (sub_le_sub_left ht.2 _)) _)
      (sq_nonneg _)) (g1_pos x).le
  have hl := Real.log_le_log (mul_pos hL (g1_pos x)) hlow
  rw [Real.log_mul hL.ne' (g1_pos x).ne', g1, Real.log_div (exp_pos _).ne'
    (sqrt_pos.mpr pi_pos).ne', Real.log_exp, Real.log_sqrt pi_pos.le] at hl
  have hf := (mul_pos hL (g1_pos x)).trans_le hlow
  have hmax := (le_abs_self _).trans (hU t ⟨ht.1, ht.2.trans hb.le⟩ x)
  have hu := Real.log_le_sub_one_of_pos hf
  rw [slope, Real.norm_eq_abs, abs_le]
  constructor
  · linarith only [hl, neg_le_abs (log L), hM, abs_nonneg (log π /2), sq_nonneg x]
  · linarith only [hu, hmax, le_abs_self (log π/2), abs_nonneg (log L)]

private lemma weighted {s : Set ℝ} {F : ℝ → ℝ → ℝ} (he : Envelope s F)
    (h : Cut N c) (hn : c N ≠ 0) {b : ℝ} (hb : b < 1) (hs : s ⊆ Icc 0 b) :
    ∃ u : ℝ → ℝ, Integrable u ∧
      ∀ᵐ x, ∀ t ∈ s, ‖F t x * slope (law N c t) x‖ ≤ u x := by
  obtain ⟨_, a, _, hi, h₂, ha⟩ := he
  obtain ⟨C, _, hc⟩ := slope_bound h hn hb
  refine ⟨fun x => a x*(C+x^2), ?_, ?_⟩
  · simp only [mul_add]
    exact (hi.mul_const C).add h₂
  · apply ae_of_all
    intro x t ht
    rw [norm_mul]
    have ha' := ha t ht x
    have hc' := hc t (hs ht) x
    exact mul_le_mul ha' hc' (norm_nonneg _) ((norm_nonneg _).trans ha')

theorem time_continuous (N : ℕ) (c : ℕ → ℂ) (ht : t ∈ Ioo (0:ℝ) 1) :
    Continuous (timeDeriv (law N c) t) := by
  rw [show timeDeriv (law N c) t = _ from funext (timeDeriv_eq N c ht)]
  unfold counted row
  fun_prop

theorem boundary (h : Cut N c) (hn : c N ≠ 0) (ht : t ∈ Ioo (0:ℝ) 1) :
    Integrable (fun x => flux t (law N c t) x * slope (law N c t) x) := by
  have hs : ({t} : Set ℝ) ⊆ Ioo (0:ℝ) 1 := singleton_subset_iff.mpr ht
  obtain ⟨_, hi, hu⟩ := weighted (flux_envelope h isCompact_singleton hs) h hn ht.2
    (singleton_subset_iff.mpr ⟨ht.1.le, le_rfl⟩)
  refine hi.mono' ?_ (hu.mono fun _ hx => hx t rfl)
  have hp (x : ℝ) : law N c t x ≠ 0 := (law_pos h hn ht.2 x).ne'
  apply Continuous.aestronglyMeasurable
  rw [flux_eq h]
  unfold residual slope row
  fun_prop

theorem domination (h : Cut N c) (hn : c N ≠ 0) (ht : t ∈ Ioo (0:ℝ) 1) :
    ∃ s ∈ 𝓝 t, ∃ u : ℝ → ℝ, Integrable u ∧
      ∀ᵐ x, ∀ v ∈ s, ‖timeDeriv (law N c) v x * slope (law N c v) x‖ ≤ u x := by
  let a := t/2
  let b := (1+t)/2
  have ha : 0 < a := half_pos ht.1
  have hb : b < 1 := by unfold b; linarith only [ht.2]
  have hs : Icc a b ⊆ Ioo (0:ℝ) 1 := fun _ hx =>
    ⟨ha.trans_le hx.1, hx.2.trans_lt hb⟩
  refine ⟨Icc a b, Icc_mem_nhds (half_lt_self ht.1) (by unfold b; linarith only [ht.2]), ?_⟩
  exact weighted (time_envelope N c isCompact_Icc hs) h hn hb
    (fun _ hx => ⟨ha.le.trans hx.1, hx.2⟩)

theorem regular (h : Cut N c) (hm : mass N c = 1) (hn : c N ≠ 0) :
    RegularFlow (law N c 1) (law N c) where
  initial := law_initial hm
  final := rfl
  law := fun _ ht => normalized_law h hm ht
  continuous := relative_continuous h hm
  positive := fun _ ht => law_pos h hn ht.2
  space := fun t _ x => (law_dx h t x).differentiableAt
  time := fun _ ht x => (law_dt N c ht x).differentiableAt
  measurable := fun _ ht => (time_continuous N c ht).aestronglyMeasurable
  equation := fun _ ht => Split.equation h ht
  boundary := fun _ ht => Split.boundary h hn ht
  domination := fun _ ht => Split.domination h hn ht







end JointEntropy.BBM.Split
