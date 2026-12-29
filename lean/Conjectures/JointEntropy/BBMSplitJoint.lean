import Conjectures.JointEntropy.BBMSplitLine

/-! The two real outputs of the finite beam splitter are a position
measurement on one mode and a momentum measurement on the other.
Changing which index is summed first exhibits both marginals of a
single complex amplitude. -/

open Real MeasureTheory Set Finset
open Complex (I)
open scoped InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum High

def joint (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (a : ℂ) (z : ℝ × ℝ) : ℂ :=
  synth N (fun k => a^k * row N c t k z.1) z.2

def sectionKet (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (a : ℂ) (x : ℝ) : H :=
  vector N (fun k => a^k * row N c t k x)

variable {N : ℕ} {c : ℕ → ℂ} {t : ℝ} {a : ℂ}

theorem transpose (N : ℕ) (c : ℕ → ℂ) (t : ℝ) :
    joint N (turn c) (1-t) I = fun z => joint N c t (-I) z.swap := by
  funext z
  simp only [joint, row, synth, mul_sum, sum_mul, Prod.fst_swap, Prod.snd_swap]
  rw [sum_comm]
  refine sum_congr rfl fun k _ => sum_congr rfl fun j _ => ?_
  rw [← mul_assoc, entry_turn]
  ring

theorem transpose_lower (N : ℕ) (c : ℕ → ℂ) (t : ℝ) :
    joint N (lower (turn c)) (1-t) I = fun z => -I • joint N (lower c) t (-I) z.swap := by
  trans (fun z => -I • joint N (turn (lower c)) (1-t) I z)
  swap
  · rw [transpose]
  funext z
  simp only [joint, row, synth, mul_sum, sum_mul, smul_eq_mul]
  refine sum_congr rfl fun k _ => sum_congr rfl fun j _ => ?_
  rw [entry, entry, lower_turn]
  ring

theorem joint_dx (h : Cut N c) (t : ℝ) (a : ℂ) (x p : ℝ) :
    HasDerivAt (fun y => joint N c t a (y,p))
      (↑(√t) * joint N (lower c) t a (x,p) - (x:ℂ) * joint N c t a (x,p)) x := by
  refine (HasDerivAt.fun_sum (u := range (N+1)) (fun k _ =>
    ((row_deriv h t k x).const_mul (a^k)).mul_const ((level k).ψ p))).congr_deriv ?_
  simp only [joint, synth, mul_sum, ← sum_sub_distrib]
  exact sum_congr rfl fun k _ => by ring

/-- The factor −i follows from the sign of the physical Fourier kernel. -/
theorem joint_dp (h : Cut N c) (t : ℝ) (x p : ℝ) :
    HasDerivAt (fun q => joint N c t (-I) (x,q))
      (↑(√(1-t)) * (-I * joint N (lower c) t (-I) (x,p)) -
        (p:ℂ) * joint N c t (-I) (x,p)) p := by
  simpa only [transpose, transpose_lower, Prod.swap_prod_mk, smul_eq_mul] using
    joint_dx h.turn (1-t) I p x

theorem section_ae (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (a : ℂ) (x : ℝ) :
    ⇑(sectionKet N c t a x) =ᵐ[volume] fun y => joint N c t a (x,y) :=
  vector_ae _ _

theorem section_norm (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (ha : ‖a‖ = 1) (x : ℝ) :
    ‖sectionKet N c t a x‖ ^ 2 = law N c t x := by
  simp only [sectionKet, vector_norm, mass, law, norm_mul, norm_pow, ha, one_pow, one_mul]

theorem section_deriv (h : Cut N c) (t : ℝ) (a : ℂ) (x : ℝ) :
    HasDerivAt (sectionKet N c t a)
      ((↑(√t):ℂ) • sectionKet N (lower c) t a x - (x:ℂ) • sectionKet N c t a x) x := by
  refine (HasDerivAt.fun_sum (u := range (N+1)) (fun k _ =>
    ((row_deriv h t k x).const_mul (a^k)).smul_const (level k).ket)).congr_deriv ?_
  simp only [sectionKet, vector, smul_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun k _ => ?_
  rw [smul_smul, smul_smul, ← sub_smul]
  congr 1
  ring

theorem marginal (h : Cut N c) (t : ℝ) (ha : ‖a‖ = 1) :
    Marginal t (law N c t) (joint N c t a) (joint N (lower c) t a) :=
  Marginal.of_rows (ae_of_all _ (section_ae N c t a))
    (ae_of_all _ (section_ae N (lower c) t a))
    (funext fun x => (section_norm N c t ha x).symm)
    (ae_of_all _ (section_deriv h t a))

theorem momentum_marginal (h : Cut N c) (t : ℝ) :
    Marginal (1-t) (law N (turn c) (1-t))
      (fun z => joint N c t (-I) z.swap)
      (fun z => -I • joint N (lower c) t (-I) z.swap) := by
  simpa only [transpose, transpose_lower] using marginal h.turn (1-t) Complex.norm_I

/-- The marginal identities hold pointwise, including at a possible
zero of the joint amplitude or of the marginal. -/
theorem integral_section (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (ha : ‖a‖ = 1) (x : ℝ) :
    (∫ y, ‖joint N c t a (x,y)‖ ^ 2) = law N c t x :=
  (Cov.ket_norm_integral (section_ae N c t a x)).symm.trans (section_norm N c t ha x)

theorem integral_momentum (N : ℕ) (c : ℕ → ℂ) (t p : ℝ) :
    (∫ x, ‖joint N c t (-I) (x,p)‖ ^ 2) = law N (turn c) (1-t) p := by
  simpa only [transpose, Prod.swap_prod_mk] using
    integral_section N (turn c) (1-t) Complex.norm_I p

theorem joint_mem (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (ha : ‖a‖ = 1) :
    MemLp (joint N c t a) 2 volume := by
  have hc : Continuous (joint N c t a) := by unfold joint synth row; fun_prop
  rw [Measure.volume_eq_prod, memLp_two_iff_integrable_sq_norm hc.aestronglyMeasurable]
  refine (integrable_prod_iff (by fun_prop)).mpr ⟨?_, ?_⟩
  · exact ae_of_all _ fun x =>
      (synth_mem N (fun k => a^k * row N c t k x)).norm.integrable_sq
  · simp only [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg (_:ℝ)), integral_section N c t ha]
    exact law_integrable N c t

theorem joint_mass (h : Cut N c) (ht : t ∈ Icc (0:ℝ) 1) (ha : ‖a‖ = 1) :
    (∫ z, ‖joint N c t a z‖ ^ 2) = mass N c := by
  have hi := (joint_mem N c t ha).norm.integrable_sq
  rw [Measure.volume_eq_prod] at hi ⊢
  rw [integral_prod _ hi]
  simp_rw [integral_section N c t ha]
  exact law_mass h ht

/-- The two marginals of every finite superposition admit the paired
Fisher estimate with energy exactly twice the mean occupation number. -/
theorem splitAt (h : Cut N c) (ht : t ∈ Icc (0:ℝ) 1) :
    SplitAt ℂ (cost N c) t (law N c t) (law N (turn c) (1-t)) := by
  have hu : ‖-I‖ = 1 := by simp
  exact ⟨_, _, -I, Or.inr rfl, joint_mem N c t hu, joint_mem N (lower c) t hu,
    marginal h t hu, momentum_marginal h t, (joint_mass h.lower ht hu).trans (lower_mass h)⟩

theorem paired_bound (h : Cut N c) (ht : t ∈ Ioo (0:ℝ) 1) :
    rate t (law N c t) + rate (1-t) (law N (turn c) (1-t)) ≤ cost N c :=
  (splitAt h (Ioo_subset_Icc_self ht)).bound ht








end JointEntropy.BBM.Split
