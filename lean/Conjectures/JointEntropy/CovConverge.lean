import Conjectures.JointEntropy.CovConditional

/-! Matching upper estimates for the constructed family. -/
open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Cov

/-- Concavity supplies the reverse of the mixing estimate, without a binary
entropy term. The displacements may be arbitrarily large. -/
theorem entropy_shift_lower {α : Type*} [MeasureSpace α] [AddGroup α]
    [MeasurableAdd α] [Measure.IsAddRightInvariant (volume : Measure α)]
    {f g : α → ℝ} {p : ℝ} (hp : 0 < p) (hp1 : p < 1) (hf : ∀ x, 0 < f x) (hg : ∀ x, 0 < g x)
    (ef : EntropyIntegrable f) (eg : EntropyIntegrable g) (d e : α)
    (hi : EntropyIntegrable (fun z => (1-p)*f (z-d) + p*g (z-e))) :
    (1-p)*entropy f + p*entropy g ≤ entropy (fun z => (1-p)*f (z-d) + p*g (z-e)) := by
  rw [← entropy_shift f d,← entropy_shift g e]
  have h₁ := (integrable_shift ef d).const_mul (1-p)
  have h₂ := (integrable_shift eg e).const_mul p
  unfold entropy
  rw [← integral_const_mul, ← integral_const_mul, ← integral_add h₁ h₂]
  apply integral_mono (h₁.add h₂) hi
  intro z
  have hh := Real.concaveOn_negMulLog.2 (Set.mem_Ici.mpr (hf (z-d)).le)
    (Set.mem_Ici.mpr (hg (z-e)).le) (sub_pos.mpr hp1).le hp.le (sub_add_cancel 1 p)
  simpa only [smul_eq_mul,Real.negMulLog_eq_neg,Pi.add_apply] using hh

def jointUpper (t : ℝ) := (1-t^2)*(vacEntropy - entropy (seedW t))
def marginalUpper (X Y C t : ℝ) :=
  information X Y C - log (factor (small X Y C) (internal t)) +
  log (2*internal t) + (1-t^2)*log (1+6*t) + 2*jointUpper t

theorem mixture_joint_upper {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T)
    (b : ℝ) (d e : ℝ × ℝ) :
    wignerDeficit (mixture a b t d e) ≤ jointUpper t := by
  have hs : EntropyIntegrable (component a b t) ∧
      entropy (component a b t) = entropy (seedW t) := body_entropy ha b (entropy_seed ht h).1
  have hg : EntropyIntegrable (component a b 0) ∧
      entropy (component a b 0) = vacEntropy := by
    unfold component
    rw [seed_zero]
    obtain ⟨hi,he⟩ := body_entropy ha b entropy_gauss.1
    exact ⟨hi, he.trans entropy_gauss.2⟩
  have he := entropy_shift_lower (sq_pos_of_pos ht) (weight_lt ht h)
    (component_pos ht.le h a b) (component_pos le_rfl (by norm_num [T]) a b)
    hs.1 hg.1 d e (mixture_joint ha ht h b d e).1
  rw [hs.2,hg.2] at he
  unfold jointUpper wignerDeficit mixture
  linarith only [he]

private theorem mixed_line_floor {s t : ℝ} (ht : 0 < t) (h : t ≤ T)
    {f g : ℝ → ℝ} {u v : ℝ} (hf : MarginalBound f u) (hg : MarginalBound g v)
    (lf : lineLower s t ≤ entropy f) (lg : lineLower s 0 ≤ entropy g)
    (d e : ℝ) (hi : EntropyIntegrable (fun z => (1-t^2)*f (z-d) + t^2*g (z-e))) :
    (vacEntropy + log s - (1-t^2)*log (1+6*t))/2 - jointUpper t ≤
      entropy (fun z => (1-t^2)*f (z-d) + t^2*g (z-e)) := by
  have hp := sq_pos_of_pos ht
  have hq := weight_lt ht h
  have he := entropy_shift_lower hp hq hf.pos hg.pos hf.entropyInt hg.entropyInt d e hi
  rw [lineLower,seed_zero,entropy_gauss.2,mul_zero,add_zero,log_one,vacEntropy] at lg
  unfold lineLower vacEntropy at lf
  unfold jointUpper vacEntropy
  linarith only [he, mul_le_mul_of_nonneg_left lf (sub_pos.mpr hq).le,
    mul_le_mul_of_nonneg_left lg hp.le]

theorem family_upper {t X Y C a b x y : ℝ} (ht : 0 < t) (h : t ≤ T)
    (s : Split X Y C (small X Y C) (internal t) a b x y) :
    let w := family a b t x y
    wignerDeficit w ≤ jointUpper t ∧ marginalDeficit w ≤ marginalUpper X Y C t := by
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have ha := s.scale
  have h₀ : 0 ≤ T := by norm_num [T]
  have hm := mixture_marginal ht h s d e
  have ix := hm.1
  have ip := hm.2.1
  rw [mixture_x ha] at ix
  rw [mixture_p ha ht.le h] at ip
  have l := component_lower ha ht.le h b
  have l₀ := component_lower ha le_rfl h₀ b
  have hx := mixed_line_floor ht h (component_bound_x ha ht.le h b)
    (component_bound_x ha le_rfl h₀ b) l.1 l₀.1 d.1 e.1 ix
  have hp := mixed_line_floor ht h (component_bound_p ha ht.le h b)
    (component_bound_p ha le_rfl h₀ b) l.2 l₀.2 d.2 e.2 ip
  have hl := internal_pos ht h
  have hf := factor_log hl s
  rw [← mul_assoc, ← mul_assoc, log_mul (by positivity) (sx_pos ha).ne',
    log_mul (by positivity) (sy_pos ha b).ne'] at hf
  refine ⟨mixture_joint_upper ha ht h b d e,?_⟩
  rw [marginalDeficit, (family_moments ht h s).corrected]
  change vacEntropy + information X Y C - entropy (posLaw (mixture a b t d e)) -
    entropy (momLaw (mixture a b t d e)) ≤ _
  rw [mixture_x ha, mixture_p ha ht.le h]
  unfold marginalUpper
  linarith only [hx,hp,hf]

end JointEntropy.Cov
