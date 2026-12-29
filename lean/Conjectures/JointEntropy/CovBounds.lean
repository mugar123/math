import Conjectures.JointEntropy.CovMarginal

/-! Section 2, inequality (1) and the companion lower bound on D_W.
All entropy integrals are absolutely convergent. -/

open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Cov

def jointLower (t : ℝ) :=
  (1-t^2)*(vacEntropy - entropy (seedW t)) - binary (t^2)

def expense (m t : ℝ) := 2*binary (t^2) + log (factor m (internal t))
def marginalLower (X Y C t : ℝ) :=
  information X Y C - expense (small X Y C) t

theorem internal_pos {t : ℝ} (ht : 0 < t) (h : t ≤ T) : 0 < internal t := by
  have hp := sub_pos.mpr (weight_lt ht h)
  unfold internal
  positivity

theorem mixture_joint {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T)
    (b : ℝ) (d e : ℝ × ℝ) :
    EntropyIntegrable (mixture a b t d e) ∧ jointLower t ≤ wignerDeficit (mixture a b t d e) := by
  have hs : EntropyIntegrable (component a b t) ∧
      entropy (component a b t) = entropy (seedW t) := body_entropy ha b (entropy_seed ht h).1
  have hg : EntropyIntegrable (component a b 0) ∧
      entropy (component a b 0) = vacEntropy := by
    unfold component
    rw [seed_zero]
    obtain ⟨hi,he⟩ := body_entropy ha b entropy_gauss.1
    exact ⟨hi, he.trans entropy_gauss.2⟩
  have ms := (component_moments ha b t).mass
  have mg := (component_moments ha b 0).mass
  have he := entropy_mix_shift (sq_pos_of_pos ht) (weight_lt ht h)
    (component_pos ht.le h a b) (component_pos le_rfl (by norm_num [T]) a b)
    ms.1 mg.1 ms.2 mg.2 hs.1 hg.1 d e
  refine ⟨he.1, ?_⟩
  rw [hs.2,hg.2] at he
  unfold jointLower wignerDeficit mixture
  linarith only [he.2]

private lemma log_tangent {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    y * (log x - log y) ≤ x - y := by
  have h := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos hx hy)) hy.le
  rwa [log_div hx.ne' hy.ne', mul_sub y (x/y), mul_div_cancel₀ _ hy.ne', mul_one] at h

/-- Concavity of log charges only for the average internal variance. -/
theorem log_average {u v p : ℝ} (hu : 0 < u) (hv : 0 < v) (hp : 0 < p) (hp1 : p < 1) :
    (1-p)*log u + p*log v ≤ log ((1-p)*u+p*v) := by
  have hq := sub_pos.mpr hp1
  have hy : 0 < (1-p)*u+p*v := by positivity
  apply le_of_mul_le_mul_left _ hy
  linarith only [mul_le_mul_of_nonneg_left (log_tangent hu hy) hq.le,
    mul_le_mul_of_nonneg_left (log_tangent hv hy) hp.le]

theorem line_bound {f g : ℝ → ℝ} {u v p : ℝ} (hu : 0 < u) (hv : 0 < v)
    (hp : 0 < p) (hp1 : p < 1) (hf : MarginalBound f u) (hg : MarginalBound g v) (d e : ℝ) :
    let l := fun x => (1-p)*f (x-d) + p*g (x-e)
    EntropyIntegrable l ∧
    entropy l ≤ (vacEntropy + log ((1-p)*u+p*v))/2 + binary p := by
  have hm := entropy_mix_shift hp hp1 hf.pos hg.pos hf.integrable hg.integrable
    hf.mass hg.mass hf.entropyInt hg.entropyInt d e
  refine ⟨hm.1, hm.2.trans ?_⟩
  unfold vacEntropy
  linarith only [mul_le_mul_of_nonneg_left hf.entropy_le (sub_pos.mpr hp1).le,
    mul_le_mul_of_nonneg_left hg.entropy_le hp.le, log_average hu hv hp hp1]

private theorem weighted_line {f g : ℝ → ℝ} {s t : ℝ} (hs : 0 < s) (ht : 0 < t) (h : t ≤ T)
    (hf : MarginalBound f ((1+6*t)*s)) (hg : MarginalBound g ((1+6*0)*s)) (d e : ℝ) :
    let l := fun x => (1-t^2)*f (x-d) + t^2*g (x-e)
    EntropyIntegrable l ∧ entropy l ≤ (vacEntropy + log (2*(internal t*s)))/2 + binary (t^2) := by
  have hh := line_bound (by positivity) (by positivity) (sq_pos_of_pos ht) (weight_lt ht h) hf hg d e
  rw [show (1-t^2)*((1+6*t)*s)+t^2*((1+6*0)*s) = 2*(internal t*s) by unfold internal; ring] at hh
  exact hh

theorem factor_log {X Y C m ℓ a b x y : ℝ} (hl : 0 < ℓ)
    (s : Split X Y C m ℓ a b x y) :
    log (2*(ℓ*sx a)) + log (2*(ℓ*sy a b)) = 2*log (factor m ℓ) := by
  have hx := sx_pos s.scale
  have hy := sy_pos s.scale b
  rw [← log_mul (by positivity) (by positivity),
    show 2*(ℓ*sx a) * (2*(ℓ*sy a b)) = 4*(ℓ*sx a)*(ℓ*sy a b) by ring, s.product, log_pow]
  norm_num

/-- Inequality (1), with the exact two branches encoded by `factor`. -/
theorem mixture_marginal {t X Y C m a b x y : ℝ} (ht : 0 < t) (h : t ≤ T)
    (s : Split X Y C m (internal t) a b x y) (d e : ℝ × ℝ) :
    let w := mixture a b t d e
    EntropyIntegrable (posLaw w) ∧ EntropyIntegrable (momLaw w) ∧
    entropy (posLaw w) + entropy (momLaw w) - vacEntropy ≤ expense m t := by
  have h₀ : 0 ≤ T := by norm_num [T]
  have hx := weighted_line (sx_pos s.scale) ht h
    (component_bound_x s.scale ht.le h b) (component_bound_x s.scale le_rfl h₀ b) d.1 e.1
  have hp := weighted_line (sy_pos s.scale b) ht h
    (component_bound_p s.scale ht.le h b) (component_bound_p s.scale le_rfl h₀ b) d.2 e.2
  dsimp only
  rw [mixture_x s.scale, mixture_p s.scale ht.le h]
  refine ⟨hx.1,hp.1,?_⟩
  unfold expense
  linarith only [hx.2, hp.2, factor_log (internal_pos ht h) s]

theorem family_bounds {t X Y C a b x y : ℝ} (ht : 0 < t) (h : t ≤ T)
    (s : Split X Y C (small X Y C) (internal t) a b x y) :
    let w := family a b t x y
    EntropyIntegrable w ∧ EntropyIntegrable (posLaw w) ∧ EntropyIntegrable (momLaw w) ∧
    jointLower t ≤ wignerDeficit w ∧ marginalLower X Y C t ≤ marginalDeficit w := by
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have hw := mixture_joint s.scale ht h b d e
  have hx := mixture_marginal ht h s d e
  refine ⟨hw.1,hx.1,hx.2.1,hw.2,?_⟩
  rw [marginalDeficit, (family_moments ht h s).corrected]
  change marginalLower X Y C t ≤ vacEntropy + information X Y C -
    entropy (posLaw (mixture a b t d e)) - entropy (momLaw (mixture a b t d e))
  unfold marginalLower
  linarith only [hx.2.2]

end JointEntropy.Cov
