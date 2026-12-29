import Conjectures.JointEntropy.BBMSplitLimit
import Conjectures.JointEntropy.MixedEntropy

/-! Sharp entropic uncertainty for finite and countable mixed states.
A finite family is normalized in total, so a zero vector contributes a
zero weight. The two measured entropies are concave with the same weights.
The simultaneous oscillator approximants then give the inequality for every
density operator of finite mean number. -/

open Real MeasureTheory Set Filter Topology
noncomputable section
namespace JointEntropy.BBM

open Quantum Quantum.Mixed
variable {ι : Type} [Fintype ι] {u : ι → H}

/-- Concavity of differential entropy under a finite convex combination
of nonnegative densities. The identity of densities need hold only a.e. -/
theorem entropy_mixture_le {w : ι → ℝ} {f : ι → ℝ → ℝ} {g : ℝ → ℝ}
    (hw : ∀ i, 0 ≤ w i) (hm : ∑ i, w i = 1) (hf : ∀ i x, 0 ≤ f i x)
    (hi : ∀ i, EntropyIntegrable (f i)) (hg : EntropyIntegrable g)
    (he : g =ᵐ[volume] fun x => ∑ i, w i * f i x) :
    ∑ i, w i * entropy (f i) ≤ entropy g := by
  have I (i : ι) (_ : i ∈ Finset.univ) :
      Integrable (fun x => w i * -(f i x * log (f i x))) := (hi i).const_mul _
  simp only [entropy, ← integral_const_mul]
  rw [← integral_finsetSum _ I]
  apply integral_mono_ae (integrable_finsetSum _ I) hg
  filter_upwards [he] with x hx
  rw [hx]
  simpa only [smul_eq_mul, negMulLog_eq_neg] using
    concaveOn_negMulLog.le_map_sum (fun i _ => hw i) hm
      (fun i _ => mem_Ici.mpr (hf i x))

/-- The vacuum is an arbitrary unit representative of a zero-weight term. -/
private def representative (v : H) : H := by
  classical
  exact if v = 0 then vacuum.ket else ((‖v‖⁻¹ : ℝ) : ℂ) • v

private lemma representative_data {v : H} (hv : Fock.FiniteEnergy v) :
    Fock.FiniteEnergy (representative v) ∧ ‖representative v‖^2 = 1 := by
  by_cases h : v = 0
  · rw [representative, ite_eq_left h]
    refine ⟨(Fock.wave_forms Wave.vacuum_domain).finiteEnergy, ?_⟩
    rw [← inner_self_eq_norm_sq (𝕜 := ℂ), vacuum_norm, RCLike.one_re]
  rw [representative, ite_eq_right h]
  refine ⟨(hv.graph.smul _).finiteEnergy, ?_⟩
  rw [norm_smul, Complex.norm_real, Real.norm_eq_abs,
    abs_of_pos (inv_pos.mpr (norm_pos_iff.mpr h)),
    inv_mul_cancel₀ (norm_ne_zero_iff.mpr h), one_pow]

private lemma representative_scale (v : H) : (‖v‖ : ℂ) • representative v = v := by
  by_cases h : v = 0
  · simp [h]
  rw [representative, ite_eq_right h, Complex.ofReal_inv]
  exact smul_inv_smul₀ (Complex.ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr h)) _

private lemma measured_ae_mixture (U : H ≃ₗᵢ[ℂ] H) (u : ι → H) :
    measured U u =ᵐ[volume] fun x => ∑ i, ‖u i‖^2 * ‖U (representative (u i)) x‖^2 := by
  have h (i : ι) : ⇑(U (u i)) =ᵐ[volume] (‖u i‖ : ℂ) • ⇑(U (representative (u i))) := by
    have e := Lp.coeFn_smul (‖u i‖ : ℂ) (U (representative (u i)))
    rw [← map_smul, representative_scale] at e
    exact e
  filter_upwards [ae_all_iff.mpr h] with x hx
  simp only [measured, law, tsum_fintype, hx, Pi.smul_apply, norm_smul, mul_pow,
    Complex.norm_real, Real.norm_eq_abs, sq_abs]

private lemma entropy_congr {f g : ℝ → ℝ} (h : f =ᵐ[volume] g) :
    entropy f = entropy g := by
  apply integral_congr_ae
  filter_upwards [h] with x hx using by rw [hx]

private lemma entropyIntegrable_congr {f g : ℝ → ℝ} (h : f =ᵐ[volume] g)
    (hf : EntropyIntegrable f) : EntropyIntegrable g := by
  apply hf.congr
  filter_upwards [h] with x hx using by rw [hx]

/-- Sharp uncertainty for an arbitrary finite ensemble of form-domain
vectors. Every vector carries its own weight through its squared norm. -/
theorem finite_mixed_BBM (hf : ∀ i, Fock.FiniteEnergy (u i))
    (hm : ∑ i, ‖u i‖^2 = 1) :
    vacEntropy ≤ entropy (measured positionRep u) + entropy (measured momentumRep u) := by
  have hs : HasSum (fun i => ‖u i‖^2) 1 := hm ▸ hasSum_fintype _
  have hex := expansion_op hs
  have he : HasEnergy (Mixed.op u) (∑ i, Fock.energy (u i)) :=
    hex.hasEnergy_iff.mpr ⟨hf, hasSum_fintype _⟩
  obtain ⟨Ix, Ip⟩ := hex.isDensity.finite_entropies he
  have hb (i : ι) := (representative_data (hf i)).elim finiteEnergy_BBM
  have hw (i : ι) := sq_nonneg ‖u i‖
  have hx := entropy_mixture_le hw hm
    (f := fun i x => ‖positionRep (representative (u i)) x‖^2)
    (fun _ _ => sq_nonneg _) (fun i => (hb i).1)
    (entropyIntegrable_congr (hex.born_eq _) Ix) (measured_ae_mixture _ u)
  have hp := entropy_mixture_le hw hm
    (f := fun i x => ‖momentumRep (representative (u i)) x‖^2)
    (fun _ _ => sq_nonneg _) (fun i => (hb i).2.1)
    (entropyIntegrable_congr (hex.born_eq _) Ip) (measured_ae_mixture _ u)
  refine le_trans ?_ (add_le_add hx hp)
  rw [← Finset.sum_add_distrib]
  calc
    vacEntropy = ∑ i, ‖u i‖^2 * vacEntropy := by rw [← Finset.sum_mul, hm, one_mul]
    _ ≤ _ := Finset.sum_le_sum fun i _ => by
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left (hb i).2.2 (hw i)

/-- The finite ensemble statement in the wavefunction convention. -/
theorem ensemble_BBM {n : ℕ} {w : Ensemble n} (hw : ∀ i, (w i).InDomain)
    (hm : ∑ i, ‖(w i).ket‖^2 = 1) :
    vacEntropy ≤ entropy w.bornX + entropy w.bornP := by
  rw [← entropy_congr w.measured_position, ← entropy_congr (w.measured_momentum hw)]
  exact finite_mixed_BBM (fun i => (Fock.wave_forms (hw i)).finiteEnergy) hm

/-- Sharp entropic uncertainty for the actual Born laws of every
finite-energy density operator, with no restriction on its rank. -/
theorem mixed_BBM {ρ : H →L[ℂ] H} {E : ℝ} (hd : IsDensity ρ) (he : HasEnergy ρ E) :
    vacEntropy ≤ entropy (born ρ positionRep) + entropy (born ρ momentumRep) := by
  have h := hd.columns_expansion
  obtain ⟨hx, hp⟩ := h.approx_entropies he
  exact ge_of_tendsto' (hx.add hp) fun n => ensemble_BBM (approx_domain _ n) (h.approx_mass n)

/-- An equivalent version directly for a countable ensemble, without a
choice of operator decomposition. -/
theorem countable_mixed_BBM {κ : Type} [Countable κ] {v : κ → H}
    (hf : ∀ i, Fock.FiniteEnergy (v i)) (hm : HasSum (fun i => ‖v i‖^2) 1)
    (he : Summable (fun i => Fock.energy (v i))) :
    vacEntropy ≤ entropy (measured positionRep v) + entropy (measured momentumRep v) := by
  have hex := expansion_op hm
  rw [← entropy_congr (hex.born_eq positionRep), ← entropy_congr (hex.born_eq momentumRep)]
  exact mixed_BBM hex.isDensity (hex.hasEnergy_iff.mpr ⟨hf, he.hasSum⟩)







end JointEntropy.BBM
