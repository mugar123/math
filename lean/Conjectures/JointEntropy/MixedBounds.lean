import Conjectures.JointEntropy.MixedLimit
import Conjectures.JointEntropy.Continuity

/-! Bounds for the two measured densities. The Fourier estimate and its
inverse use the same normalization. No constraint on the number of terms in an
ensemble enters the resulting bound. -/
open Real MeasureTheory Filter Topology Set FourierTransform
open scoped ENNReal
noncomputable section
namespace JointEntropy.Quantum
open Cov Barrier

lemma amplitude_L1 {f : ℝ → ℂ}
    (h : Integrable (fun x => ‖f x‖^2))
    (h2 : Integrable (fun x => ‖f x‖^2*x^2)) :
    Integrable (fun x => ‖f x‖) ∧
    (∫ x, ‖f x‖)^2 ≤ 4 * ((∫ x, ‖f x‖^2) + ∫ x, ‖f x‖^2*x^2) := by
  have hs := integral_sqrt_of_second_moment (by norm_num : (0:ℝ) < 1)
    (ae_of_all _ fun x => sq_nonneg ‖f x‖) h h2
  simp only [sqrt_sq (norm_nonneg _),mul_one,div_one] at hs
  have ha : 0 ≤ ∫ x, ‖f x‖^2 := integral_nonneg (fun x => sq_nonneg ‖f x‖)
  have hb : 0 ≤ ∫ x, ‖f x‖^2 * x^2 := integral_nonneg (fun x => mul_nonneg (sq_nonneg ‖f x‖) (sq_nonneg x))
  refine ⟨hs.1, (pow_le_pow_left₀ (integral_nonneg (fun x => norm_nonneg (f x))) hs.2 2).trans ?_⟩
  rw [← add_mul,mul_pow,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  set A := ∫ x, ‖f x‖^2
  set B := ∫ x, ‖f x‖^2*x^2
  nlinarith only [sq_nonneg (√A-√B), Real.sq_sqrt ha, Real.sq_sqrt hb]

variable {f : Wave}

lemma Wave.InDomain.position_second (h : f.InDomain) :
    Integrable (fun x => ‖f.ψ x‖^2 * x^2) ∧
    (∫ x, ‖f.ψ x‖^2 * x^2) = ‖h.xKet‖^2 := by
  have e : (fun x => ‖f.ψ x‖^2 * x^2) = fun x => ‖Xop f.ψ x‖^2 := by
    funext x
    rw [Xop,norm_mul,Complex.norm_real,Real.norm_eq_abs,mul_pow,sq_abs,mul_comm]
  rw [e]
  exact ⟨(memLp_two_iff_integrable_sq_norm h.2.1.aestronglyMeasurable).mp h.2.1,
    (ket_norm_integral h.2.1.coeFn_toLp).symm⟩

private lemma momentum_sup (f : Wave) (p : ℝ) :
    ‖f.momentum p‖ ≤ ∫ x, ‖f.ψ x‖ := by
  rw [Wave.momentum,norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (sqrt_nonneg _)]
  refine (div_le_self (norm_nonneg _) (Real.one_le_sqrt.mpr (by linarith [Real.two_le_pi]))).trans ?_
  refine (norm_integral_le_integral_norm _).trans_eq (integral_congr_ae ?_)
  exact ae_of_all _ fun y => by simp [Wave.modulated,Complex.norm_exp]

private lemma position_sup (h : f.InDomain) (x : ℝ) :
    ‖f.ψ x‖ ≤ ∫ p, ‖f.momentum p‖ := by
  have hp : 0 < 2*π := by positivity
  have hm := (amplitude_L1 (momentum_mass h).1 (momentum_second h).1).1
  have ht : (fun ξ => ‖𝓕 f.ψ ξ‖) =
      fun ξ => √(2*π) * ‖f.momentum (2*π*ξ)‖ := by
    funext ξ
    rw [momentum_scale,norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (sqrt_nonneg _),
      mul_div_cancel₀ _ (sqrt_pos_of_pos hp).ne']
  have hi : Integrable (𝓕 f.ψ) := by
    refine ((integrable_norm_iff (domain_fourier_cont h).aestronglyMeasurable).mp ?_)
    rw [ht]
    exact (hm.comp_mul_left' hp.ne').const_mul _
  have he := (domain_L1 h).fourierInv_fourier_eq hi (f.continuous.continuousAt (x := x))
  rw [fourierInv_eq_fourier_neg] at he
  rw [← he]
  refine (Real.norm_fourier_le_integral_norm _ _).trans ?_
  change (∫ ξ, (fun t => ‖𝓕 f.ψ t‖) ξ) ≤ _
  rw [ht,integral_const_mul, Measure.integral_comp_mul_left (fun p => ‖f.momentum p‖) (2*π),abs_of_pos (inv_pos.mpr hp),
    smul_eq_mul, ← mul_assoc, ← div_eq_mul_inv]
  have h1 : √(2*π) ≤ 2*π := by
    rw [sqrt_le_iff]
    have hπ := Real.two_le_pi
    exact ⟨hp.le, by nlinarith⟩
  exact mul_le_of_le_one_left (integral_nonneg fun p => norm_nonneg (f.momentum p))
    ((div_le_one hp).mpr h1)

theorem Wave.InDomain.density_bounds (h : f.InDomain) (x : ℝ) :
    ‖f.ψ x‖^2 ≤ 4*(‖f.ket‖^2+‖h.pKet‖^2) ∧
    ‖f.momentum x‖^2 ≤ 4*(‖f.ket‖^2+‖h.xKet‖^2) := by
  have hx := (amplitude_L1
    ((memLp_two_iff_integrable_sq_norm f.mem.aestronglyMeasurable).mp f.mem) h.position_second.1).2
  have hp := (amplitude_L1 (momentum_mass h).1 (momentum_second h).1).2
  rw [h.position_second.2,← ket_norm_integral f.ae_ket] at hx
  change _ ≤ 4*((∫ p, ‖f.momentum p‖^2) + ∫ p, kineticDensity f p) at hp
  rw [(momentum_second h).2,(momentum_mass h).2,← ket_norm_integral f.ae_ket] at hp
  exact ⟨(pow_le_pow_left₀ (norm_nonneg _) (position_sup h x) 2).trans hp,
    (pow_le_pow_left₀ (norm_nonneg _) (momentum_sup f x) 2).trans hx⟩

open Mixed

/-- Uniform bound and second-moment control for one measured density. -/
structure EnergyBounds (f : ℝ → ℝ) (E : ℝ) : Prop where
  density : ∀ᵐ x ∂volume, f x ∈ Icc 0 (4*(2*E+2))
  integrable : Integrable f
  second : Integrable (fun x => f x * x^2)
  bound : (∫ x, f x * x^2) ≤ 2*E+1

theorem EnergyBounds.mono {f : ℝ → ℝ} {E M : ℝ} (h : EnergyBounds f E) (he : E ≤ M) :
    EnergyBounds f M := by
  refine ⟨?_,h.integrable,h.second,h.bound.trans (by linarith)⟩
  filter_upwards [h.density] with x hx
  exact ⟨hx.1,hx.2.trans (by linarith)⟩

theorem Ensemble.energy_bounds {n : ℕ} (w : Ensemble n)
    (hw : ∀ i, (w i).InDomain) {E : ℝ} (hd : IsDensity w.op) (he : HasEnergy w.op E) :
    EnergyBounds w.bornX E ∧ EnergyBounds w.bornP E := by
  have hex := w.isExpansion hd
  have hm : ∑ i, ‖(w i).ket‖^2 = 1 := (hasSum_fintype _).unique hex.mass
  have hsum : ∑ i, Fock.energy (w i).ket = E :=
    (hasSum_fintype _).unique (hex.hasEnergy_iff.mp he).2
  let X i := ‖(hw i).xKet‖^2
  let P i := ‖(hw i).pKet‖^2
  have htot : ∑ i, X i + ∑ i, P i = 2*E+1 := by
    rw [← Finset.sum_add_distrib]
    simp only [X,P,Fock.wave_energy,Finset.sum_add_distrib,← Finset.mul_sum,hm,hsum]
  have hx : ∑ i, X i ≤ 2*E+1 := by
    rw [← htot]
    exact le_add_of_nonneg_right (Finset.sum_nonneg fun _ _ => sq_nonneg _)
  have hp : ∑ i, P i ≤ 2*E+1 := by
    rw [← htot]
    exact le_add_of_nonneg_left (Finset.sum_nonneg fun _ _ => sq_nonneg _)
  have ix : Integrable (fun x => w.bornX x * x^2) ∧
      (∫ x, w.bornX x * x^2) = ∑ i, X i := by
    simp only [bornX,Finset.sum_mul]
    have hi (i : Fin n) (_ : i ∈ Finset.univ) := (hw i).position_second.1
    refine ⟨integrable_finsetSum _ hi, ?_⟩
    rw [integral_finsetSum _ hi]
    exact Finset.sum_congr rfl fun i _ => (hw i).position_second.2
  have ip : Integrable (fun x => w.bornP x * x^2) ∧
      (∫ x, w.bornP x * x^2) = ∑ i, P i := by
    simp only [bornP,Finset.sum_mul]
    have hi (i : Fin n) (_ : i ∈ Finset.univ) :
        Integrable (fun x => ‖(w i).momentum x‖^2*x^2) := (momentum_second (hw i)).1
    refine ⟨integrable_finsetSum _ hi, ?_⟩
    rw [integral_finsetSum _ hi]
    exact Finset.sum_congr rfl fun i _ => (momentum_second (hw i)).2
  refine ⟨⟨?_,(hd.born_integrable positionRep).congr (w.born_position hd),
      ix.1,ix.2.trans_le hx⟩,
    ⟨?_,(hd.born_integrable momentumRep).congr (w.born_momentum hd hw),
      ip.1,ip.2.trans_le hp⟩⟩
  · refine ae_of_all _ fun x => ⟨Finset.sum_nonneg fun _ _ => sq_nonneg _, ?_⟩
    have h1 : w.bornX x ≤ ∑ i, 4*(‖(w i).ket‖^2+P i) :=
      Finset.sum_le_sum fun i _ => ((hw i).density_bounds x).1
    rw [← Finset.mul_sum,Finset.sum_add_distrib,hm] at h1
    linarith
  · refine ae_of_all _ fun x => ⟨Finset.sum_nonneg fun _ _ => sq_nonneg _, ?_⟩
    have h1 : w.bornP x ≤ ∑ i, 4*(‖(w i).ket‖^2+X i) :=
      Finset.sum_le_sum fun i _ => ((hw i).density_bounds x).2
    rw [← Finset.mul_sum,Finset.sum_add_distrib,hm] at h1
    linarith

end JointEntropy.Quantum
