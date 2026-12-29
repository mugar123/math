import Conjectures.JointEntropy.SymplecticMoments
import Conjectures.JointEntropy.PathBalanceAction

/-!
Conjugating a density by a displacement, reciprocal squeeze or quarter
turn gives exact changes of its two Born laws, even at infinite energy.
For finite-energy states the entropy shifts are finite and cancel.
-/

open Real MeasureTheory Filter Topology
open Complex (I)
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed Cov

variable {a : ℝ} {ρ : Operator} {E : ℝ}

theorem fourier_scale (ha : 0 < a) (v : H) :
    momentumRep (triangularUnitary ha 0 v) =
      triangularUnitary (inv_pos.mpr ha) 0 (momentumRep v) := by
  have hh (n : ℕ) :
      momentumRep (triangularUnitary ha 0 (Fock.proj n v)) =
        triangularUnitary (inv_pos.mpr ha) 0 (momentumRep (Fock.proj n v)) := by
    rw [← Fock.projSchwartz_ket, ← Path.tri_toLp, ← Path.physical_toLp,
      Path.Balance.physical_tri, Path.tri_toLp, Path.physical_toLp]
  have hv := Fock.proj_tendsto v
  have hl := (momentumRep.continuous.comp (triangularUnitary ha 0).continuous).tendsto v
  have hr := ((triangularUnitary (inv_pos.mpr ha) 0).continuous.comp momentumRep.continuous).tendsto v
  exact tendsto_nhds_unique (hl.comp hv) ((hr.comp hv).congr fun n => (hh n).symm)

private theorem born_transform (h : IsDensity ρ) (U V W : UnitaryMap) (r : ℝ) (g : ℝ → ℝ)
    (hu : ∀ v : H, ∀ᵐ x : ℝ, ‖V (U v) x‖^2 = r*‖W v (g x)‖^2) :
    born (transport U ρ) V =ᵐ[volume] fun x => r*born ρ W (g x) := by
  refine ((transport_expansion U h.columns_expansion).born_eq V).trans ?_
  filter_upwards [ae_all_iff.mpr (fun n => hu (columns ρ n))] with x hx
  simp only [born, measured, law, hx, tsum_mul_left]

theorem quarter_laws (h : IsDensity ρ) :
    born (transport momentumRep ρ) positionRep =ᵐ[volume] born ρ momentumRep ∧
    born (transport momentumRep ρ) momentumRep =ᵐ[volume] fun t => born ρ positionRep (-t) := by
  refine ⟨(transport_expansion momentumRep h.columns_expansion).born_eq positionRep, ?_⟩
  have ht (v : H) : ∀ᵐ t : ℝ, ‖momentumRep (momentumRep v) t‖^2 =
      1*‖positionRep v (-t)‖^2 := by
    rw [fourier_twice]
    filter_upwards [reflection_ae v] with t ht
    rw [ht, one_mul]
    rfl
  simpa only [one_mul] using born_transform h momentumRep momentumRep positionRep 1 Neg.neg ht

private theorem scale_norm (ha : 0 < a) (v : H) :
    ∀ᵐ t : ℝ, ‖triangularUnitary ha 0 v t‖^2 = a*‖v (a*t)‖^2 := by
  filter_upwards [triangularUnitary_ae ha 0 v] with t ht
  simp only [ht, triangularAction, norm_mul, phase_norm, mul_one, mul_pow, Complex.norm_real,
    Real.norm_eq_abs, sq_abs, Real.sq_sqrt ha.le]

theorem squeeze_laws (ha : 0 < a) (h : IsDensity ρ) :
    born (transport (reciprocal ha) ρ) positionRep =ᵐ[volume]
      (fun t => a⁻¹*born ρ positionRep (a⁻¹*t)) ∧
    born (transport (reciprocal ha) ρ) momentumRep =ᵐ[volume]
      fun t => a*born ρ momentumRep (a*t) := by
  constructor
  · exact born_transform h (reciprocal ha) positionRep positionRep _ _
      (scale_norm (inv_pos.mpr ha))
  · apply born_transform h (reciprocal ha) momentumRep momentumRep a (fun t => a*t)
    intro v
    rw [reciprocal, fourier_scale]
    simpa only [inv_inv] using scale_norm (inv_pos.mpr (inv_pos.mpr ha)) (momentumRep v)

theorem displacement_laws (h : IsDensity ρ) (q k : ℝ) :
    born (transport (displacement q k) ρ) positionRep =ᵐ[volume]
      (fun t => born ρ positionRep (t-q)) ∧
    born (transport (displacement q k) ρ) momentumRep =ᵐ[volume]
      fun t => born ρ momentumRep (t-k) := by
  have hx (v : H) : ∀ᵐ t : ℝ, ‖positionRep (displacement q k v) t‖^2 =
      1*‖positionRep v (t-q)‖^2 := by
    filter_upwards [displacement_apply q k v] with t ht
    change ‖displacement q k v t‖^2 = 1*‖v (t-q)‖^2
    simp [ht, Complex.norm_exp]
  have hp (v : H) : ∀ᵐ t : ℝ, ‖momentumRep (displacement q k v) t‖^2 =
      1*‖momentumRep v (t-k)‖^2 := by
    rw [fourier_displacement]
    filter_upwards [Lp.coeFn_smul (Complex.exp (I*k*q))
      (displacement k (-q) (momentumRep v)), displacement_apply k (-q) (momentumRep v)]
        with t ht hu
    simp [ht, hu, Complex.norm_exp]
  simpa only [one_mul] using And.intro
    (born_transform h (displacement q k) positionRep positionRep 1 (fun t => t-q) hx)
    (born_transform h (displacement q k) momentumRep momentumRep 1 (fun t => t-k) hp)

theorem entropy_congr {f g : ℝ → ℝ} (h : f =ᵐ[volume] g) : entropy f = entropy g := by
  apply integral_congr_ae
  filter_upwards [h] with t ht
  rw [ht]

def sumEntropy (ρ : Operator) := entropy (born ρ positionRep) + entropy (born ρ momentumRep)

theorem quarter_sum (h : IsDensity ρ) :
    sumEntropy (transport momentumRep ρ) = sumEntropy ρ := by
  obtain ⟨hx,hp⟩ := quarter_laws h
  have hh : entropy (fun x => born ρ positionRep (-x)) = entropy (born ρ positionRep) :=
    integral_neg_eq_self (fun x => -(born ρ positionRep x * log (born ρ positionRep x))) volume
  rw [sumEntropy, sumEntropy, entropy_congr hx, entropy_congr hp, hh, add_comm]

theorem squeeze_sum (ha : 0 < a) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    sumEntropy (transport (reciprocal ha) ρ) = sumEntropy ρ := by
  obtain ⟨hx,hp⟩ := squeeze_laws ha h
  obtain ⟨ex, ep⟩ := h.finite_entropies he
  rw [sumEntropy, sumEntropy, entropy_congr hx, entropy_congr hp,
    Path.Balance.entropy_scale (inv_pos.mpr ha) (h.born_integrable _) (h.born_mass _) ex,
    Path.Balance.entropy_scale ha (h.born_integrable _) (h.born_mass _) ep, Real.log_inv]
  ring

theorem displacement_sum (h : IsDensity ρ) (q k : ℝ) :
    sumEntropy (transport (displacement q k) ρ) = sumEntropy ρ := by
  obtain ⟨hx,hp⟩ := displacement_laws h q k
  rw [sumEntropy, sumEntropy, entropy_congr hx, entropy_congr hp, entropy_shift, entropy_shift]









end JointEntropy.Symplectic
