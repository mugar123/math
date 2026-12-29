import Conjectures.JointEntropy.GaussMoments

/-!
# Displacements and covariance of the explicit mixture

We track mass, two first moments and three raw second moments. Translation
acts on the integrands by a change of variables in Lebesgue measure. Both
components are centered before the translations, and the final weighted
first moments cancel.
-/

open MeasureTheory Real

namespace JointEntropy
noncomputable section

def sep : ℝ := 1 / Real.sqrt (P * (1-P))
def shift0 : ℝ := -P * sep
def shift1 : ℝ := (1-P) * sep

def mixW (z : ℝ × ℝ) : ℝ :=
  (1-P) * seedW T (z-(shift0,shift0)) + P * gauss (z-(shift1,shift1))

theorem mixW_pos (z : ℝ × ℝ) : 0 < mixW z :=
  add_pos
    (mul_pos (by norm_num [P]) (seedW_pos (by norm_num [T]) le_rfl _))
    (mul_pos (by norm_num [P]) (gauss_pos _))

theorem sep_sq : P * (1-P) * sep^2 = 1 := by
  have hp : 0 < P * (1-P) := by norm_num [P]
  unfold sep
  rw [div_pow, Real.sq_sqrt hp.le, one_pow, mul_one_div, div_self hp.ne']

/-- Agreement with the two signed square-root displacements of the witness. -/
theorem shifts_explicit :
    shift0 = -Real.sqrt (P/(1-P)) ∧ shift1 = Real.sqrt ((1-P)/P) := by
  have hp : 0 < P := by norm_num [P]
  have hq : 0 < 1-P := by norm_num [P]
  have hs : 0 < sep := by unfold sep; positivity
  constructor
  · unfold shift0
    rw [neg_mul, neg_inj]
    symm
    apply (Real.sqrt_eq_iff_eq_sq (by positivity) (by positivity)).mpr
    rw [div_eq_iff hq.ne', mul_pow]
    linear_combination -P * sep_sq
  · unfold shift1
    symm
    apply (Real.sqrt_eq_iff_eq_sq (by positivity) (by positivity)).mpr
    rw [div_eq_iff hp.ne', mul_pow]
    linear_combination -(1-P) * sep_sq

theorem shift_moments :
    (1-P)*shift0 + P*shift1 = 0 ∧ (1-P)*shift0^2 + P*shift1^2 = 1 :=
  between_means sep_sq

theorem HasMoment.translate {f : ℝ × ℝ → ℝ} {a : ℝ} (h : HasMoment f a) (u : ℝ × ℝ) :
    HasMoment (fun z => f (z-u)) a :=
  ⟨((measurePreserving_sub_right volume u).integrable_comp h.1.aestronglyMeasurable).mpr h.1,
    (integral_sub_right_eq_self f u).trans h.2⟩

private structure PhaseData (f : ℝ × ℝ → ℝ) (m v c : ℝ) : Prop where
  mass : HasMoment f 1
  x : HasMoment (fun z => f z * z.1) m
  p : HasMoment (fun z => f z * z.2) m
  xx : HasMoment (fun z => f z * z.1^2) v
  pp : HasMoment (fun z => f z * z.2^2) v
  xp : HasMoment (fun z => f z * (z.1*z.2)) c

private theorem seedW_data (t : ℝ) : PhaseData (seedW t) 0 (1/2+3*t) 0 :=
  ⟨seedW_mass t, seedW_x t, seedW_p t, seedW_xx t, seedW_pp t, seedW_xp t⟩

private theorem gauss_data : PhaseData gauss 0 (1/2) 0 := by
  have h : seedW 0 = gauss := by
    funext z
    simp [seedW, seedZ]
  simpa only [h, mul_zero, add_zero] using seedW_data 0

private theorem PhaseData.translate {f : ℝ × ℝ → ℝ} {v c : ℝ} (h : PhaseData f 0 v c)
    (s : ℝ) : PhaseData (fun z => f (z-(s,s))) s (v+s^2) (c+s^2) := by
  refine ⟨h.mass.translate (s,s), ?_, ?_, ?_, ?_, ?_⟩
  · have hx := (h.x.add (h.mass.const_mul s)).translate (s,s)
    simp only [mul_one, zero_add] at hx
    refine hx.congr ?_
    intro z
    simp only [Prod.fst_sub]
    ring
  · have hp := (h.p.add (h.mass.const_mul s)).translate (s,s)
    simp only [mul_one, zero_add] at hp
    refine hp.congr ?_
    intro z
    simp only [Prod.snd_sub]
    ring
  · have hx := ((h.xx.add (h.x.const_mul (2*s))).add
      (h.mass.const_mul (s^2))).translate (s,s)
    simp only [mul_one, mul_zero, add_zero] at hx
    refine hx.congr ?_
    intro z
    simp only [Prod.fst_sub]
    ring
  · have hp := ((h.pp.add (h.p.const_mul (2*s))).add
      (h.mass.const_mul (s^2))).translate (s,s)
    simp only [mul_one, mul_zero, add_zero] at hp
    refine hp.congr ?_
    intro z
    simp only [Prod.snd_sub]
    ring
  · have hc := ((h.xp.add ((h.x.add h.p).const_mul s)).add
      (h.mass.const_mul (s^2))).translate (s,s)
    simp only [mul_one, mul_zero, add_zero] at hc
    refine hc.congr ?_
    intro z
    simp only [Prod.fst_sub, Prod.snd_sub]
    ring

private theorem PhaseData.mix {f g : ℝ × ℝ → ℝ} {m v c n w d : ℝ}
    (h : PhaseData f m v c) (k : PhaseData g n w d) (p : ℝ) :
    PhaseData (fun z => (1-p)*f z + p*g z)
      ((1-p)*m + p*n) ((1-p)*v + p*w) ((1-p)*c + p*d) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · simpa only [mul_one, sub_add_cancel] using
      (h.mass.const_mul (1-p)).add (k.mass.const_mul p)
  · exact ((h.x.const_mul (1-p)).add (k.x.const_mul p)).congr (by intro z; ring)
  · exact ((h.p.const_mul (1-p)).add (k.p.const_mul p)).congr (by intro z; ring)
  · exact ((h.xx.const_mul (1-p)).add (k.xx.const_mul p)).congr (by intro z; ring)
  · exact ((h.pp.const_mul (1-p)).add (k.pp.const_mul p)).congr (by intro z; ring)
  · exact ((h.xp.const_mul (1-p)).add (k.xp.const_mul p)).congr (by intro z; ring)

private theorem mixW_data : PhaseData mixW 0 (b+1) 1 := by
  have h := ((seedW_data T).translate shift0).mix (gauss_data.translate shift1) P
  have hv : (1-P)*(1/2+3*T+shift0^2) + P*(1/2+shift1^2) = b+1 := by
    unfold b
    linear_combination shift_moments.2
  rw [shift_moments.1, hv, zero_add, zero_add, shift_moments.2] at h
  exact h

theorem mixW_mass : HasMoment mixW 1 := mixW_data.mass

theorem mixW_x : HasMoment (fun z => mixW z * z.1) 0 := mixW_data.x

theorem mixW_p : HasMoment (fun z => mixW z * z.2) 0 := mixW_data.p

theorem mixW_xx : HasMoment (fun z => mixW z * z.1^2) (b+1) := mixW_data.xx

theorem mixW_pp : HasMoment (fun z => mixW z * z.2^2) (b+1) := mixW_data.pp

theorem mixW_xp : HasMoment (fun z => mixW z * (z.1*z.2)) 1 := mixW_data.xp

/-- Mean photon number in the convention [X,P] = i. -/
theorem mixW_energy :
    HasMoment (fun z => mixW z * ((z.1^2 + z.2^2 - 1)/2)) (1 + 3*(1-P)*T) := by
  have h := ((mixW_xx.add mixW_pp).sub mixW_mass).const_mul (1/2)
  have he : 1/2*(b+1+(b+1)-1) = 1 + 3*(1-P)*T := by unfold b; ring
  rw [he] at h
  exact h.congr (by intro z; ring)

end
end JointEntropy
