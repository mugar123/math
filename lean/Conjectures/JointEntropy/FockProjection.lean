import Conjectures.JointEntropy.FockBasis

/-!
# Number projections and energy tails

The cutoff is inclusive, so the first projection retains the vacuum.
Both convergence assertions apply to vectors with no regularity imposed
on their representatives.
-/

open Real MeasureTheory InnerProductSpace Filter Topology
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Fock
open Quantum High

def coeff (f : H) (k : ℕ) : ℂ := ⟪(level k).ket, f⟫_ℂ

theorem repr_eq_coeff (f : H) (k : ℕ) : basis.repr f k = coeff f k := by
  rw [basis.repr_apply_apply, basis_apply, coeff]

theorem ext {f g : H} (h : ∀ k, coeff f k = coeff g k) : f = g := by
  apply sub_eq_zero.mp
  apply eq_zero_of_inner_zero
  intro k
  rw [inner_sub_right, sub_eq_zero]
  exact h k

theorem expansion (f : H) : HasSum (fun k => coeff f k • (level k).ket) f := by
  simpa only [repr_eq_coeff,basis_apply] using basis.hasSum_repr f

theorem parseval (f : H) : HasSum (fun k => ‖coeff f k‖^2) (‖f‖^2) := by
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ)]
  refine (Complex.hasSum_re (basis.hasSum_inner_mul_inner f f)).congr_fun ?_
  intro k
  rw [basis_apply, ← inner_conj_symm f (level k).ket, coeff,
    ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_conj_mul_self, Complex.ofReal_re]

/-- The span of levels 0 through n. -/
def subspace (n : ℕ) : Submodule ℂ H :=
  Submodule.span ℂ (Set.range (fun k : Fin (n+1) => (level k).ket))

instance subspace_finite (n : ℕ) : FiniteDimensional ℂ (subspace n) :=
  FiniteDimensional.span_of_finite ℂ (Set.finite_range _)

theorem subspace_finrank (n : ℕ) : Module.finrank ℂ (subspace n) = n+1 := by
  have h : LinearIndependent ℂ (fun k : Fin (n+1) => (level k).ket) :=
    orthonormal.linearIndependent.comp Fin.val Fin.val_injective
  rw [subspace,finrank_span_eq_card h,Fintype.card_fin]

/-- Orthogonal projection onto the finite number subspace. -/
def proj (n : ℕ) : H →L[ℂ] H := (subspace n).starProjection

theorem proj_norm_le (n : ℕ) (f : H) : ‖proj n f‖ ≤ ‖f‖ :=
  (subspace n).norm_starProjection_apply_le f

theorem proj_inner (n : ℕ) (f g : H) :
    ⟪proj n f,g⟫_ℂ = ⟪f,proj n g⟫_ℂ :=
  (subspace n).inner_starProjection_left_eq_right f g

theorem proj_idem (n : ℕ) (f : H) : proj n (proj n f) = proj n f :=
  Submodule.starProjection_eq_self_iff.mpr (Submodule.coe_mem _)

theorem proj_apply (n : ℕ) (f : H) :
    proj n f = ∑ k ∈ Finset.range (n+1), coeff f k • (level k).ket := by
  apply Submodule.eq_starProjection_of_mem_of_inner_eq_zero
  · apply Submodule.sum_mem
    intro k hk
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨⟨k, Finset.mem_range.mp hk⟩,rfl⟩)
  · intro v hv
    rw [inner_eq_zero_symm]
    induction hv using Submodule.span_induction with
    | mem v hv =>
      obtain ⟨k,rfl⟩ := hv
      rw [inner_sub_right, orthonormal.inner_right_sum (coeff f) (Finset.mem_range.mpr k.isLt)]
      exact sub_self _
    | zero => simp
    | add x y _ _ hx hy => rw [inner_add_left,hx,hy,add_zero]
    | smul a x _ hx => rw [inner_smul_left,hx,mul_zero]

theorem coeff_proj (n : ℕ) (f : H) (k : ℕ) :
    coeff (proj n f) k = if k ≤ n then coeff f k else 0 := by
  rw [coeff, proj_apply, inner_sum]
  simp [inner_smul_right, orthonormal_iff_ite.mp orthonormal]

theorem proj_level (n k : ℕ) :
    proj n (level k).ket = if k ≤ n then (level k).ket else 0 := by
  rw [proj_apply]
  simp [coeff, orthonormal_iff_ite.mp orthonormal, ite_smul]

theorem proj_tendsto (f : H) : Tendsto (fun n => proj n f) atTop (𝓝 f) := by
  simp_rw [proj_apply]
  exact (expansion f).tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)

theorem norm_sq_proj (n : ℕ) (f : H) :
    ‖proj n f‖^2 = ∑ k ∈ Finset.range (n+1), ‖coeff f k‖^2 := by
  rw [← (parseval _).tsum_eq]
  refine Eq.trans (tsum_eq_sum (s := Finset.range (n+1)) (fun k hk => ?_)) ?_
  · simp [coeff_proj, show ¬ k ≤ n by simp only [Finset.mem_range] at hk; omega]
  · exact Finset.sum_congr rfl fun k hk => by
      simp [coeff_proj, Nat.le_of_lt_succ (Finset.mem_range.mp hk)]

/-- Spectral form domain of the number operator. -/
def FiniteEnergy (f : H) : Prop := Summable fun k : ℕ => (k:ℝ) * ‖coeff f k‖^2

/-- Number form, used on its form domain. -/
def energy (f : H) : ℝ := ∑' k : ℕ, (k:ℝ) * ‖coeff f k‖^2

theorem energy_nonneg (f : H) : 0 ≤ energy f :=
  tsum_nonneg fun k => by positivity

theorem proj_finite (n : ℕ) (f : H) : FiniteEnergy (proj n f) := by
  unfold FiniteEnergy
  apply summable_of_ne_finset_zero (s := Finset.range (n+1))
  intro k hk
  simp [coeff_proj, show ¬ k ≤ n by simp only [Finset.mem_range] at hk; omega]

theorem energy_proj (n : ℕ) (f : H) :
    energy (proj n f) = ∑ k ∈ Finset.range (n+1), (k:ℝ) * ‖coeff f k‖^2 := by
  unfold energy
  refine Eq.trans (tsum_eq_sum (s := Finset.range (n+1)) (fun k hk => ?_)) ?_
  · simp [coeff_proj, show ¬ k ≤ n by simp only [Finset.mem_range] at hk; omega]
  · exact Finset.sum_congr rfl fun k hk => by
      simp [coeff_proj, Nat.le_of_lt_succ (Finset.mem_range.mp hk)]

variable {f : H}

theorem FiniteEnergy.proj_le (h : FiniteEnergy f) (n : ℕ) : energy (proj n f) ≤ energy f := by
  rw [energy_proj,energy]
  exact Summable.sum_le_tsum _ (fun _ _ => by positivity) h

theorem FiniteEnergy.proj_tendsto (h : FiniteEnergy f) :
    Tendsto (fun n => energy (proj n f)) atTop (𝓝 (energy f)) := by
  simp_rw [energy_proj]
  exact (Summable.hasSum h).tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)

private theorem tail_weight (n k : ℕ) (f : H) :
    (k:ℝ) * ‖coeff (f - proj n f) k‖^2 =
      (k:ℝ) * ‖coeff f k‖^2 - (k:ℝ) * ‖coeff (proj n f) k‖^2 := by
  have he : coeff (f - proj n f) k = coeff f k - coeff (proj n f) k :=
    inner_sub_right _ _ _
  rw [he,coeff_proj]
  split_ifs <;> simp

theorem FiniteEnergy.tail (h : FiniteEnergy f) (n : ℕ) : FiniteEnergy (f - proj n f) := by
  unfold FiniteEnergy
  simp_rw [tail_weight]
  exact Summable.sub h (proj_finite n f)

theorem FiniteEnergy.energy_tail (h : FiniteEnergy f) (n : ℕ) :
    energy (f - proj n f) = energy f - energy (proj n f) := by
  unfold energy
  simp_rw [tail_weight]
  exact Summable.tsum_sub h (proj_finite n f)

theorem FiniteEnergy.tail_tendsto (h : FiniteEnergy f) :
    Tendsto (fun n => energy (f - proj n f)) atTop (𝓝 0) := by
  simp_rw [h.energy_tail]
  simpa only [sub_self] using (tendsto_const_nhds (x := energy f)).sub h.proj_tendsto







end JointEntropy.Fock
