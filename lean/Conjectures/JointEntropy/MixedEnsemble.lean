import Conjectures.JointEntropy.QuantumWave
import Mathlib.Analysis.CStarAlgebra.ContinuousLinearMap
import Mathlib.Analysis.InnerProductSpace.StarOrder
import Mathlib.Analysis.SpecialFunctions.ContinuousFunctionalCalculus.Rpow.Basic

open MeasureTheory InnerProductSpace
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

/-!
An ensemble consists of arbitrary subnormalized L² vectors. The series of
rank-one operators converges in operator norm. No regularity of the
vectors or boundedness of quadrature moments is required.
-/

variable {ι κ : Type} {ρ : H →L[ℂ] H} {u : ι → H}

/-- An expansion of the given operator by subnormalized pure states. -/
structure IsExpansion (ρ : H →L[ℂ] H) (u : ι → H) : Prop where
  mass : HasSum (fun i => ‖u i‖ ^ 2) 1
  op : HasSum (fun i => rankOne ℂ (u i) (u i)) ρ

namespace Mixed

/-- A normalized ensemble determines an absolutely summable series of operators. -/
theorem norm_rankOne_sum (h : HasSum (fun i => ‖u i‖ ^ 2) 1) :
    HasSum (fun i => ‖rankOne ℂ (u i) (u i)‖) 1 := by
  simpa only [norm_rankOne, sq] using h

/-- Sum of the rank-one operators of a family of L² vectors. -/
def op (u : ι → H) : H →L[ℂ] H := ∑' i, rankOne ℂ (u i) (u i)

theorem expansion_op (h : HasSum (fun i => ‖u i‖ ^ 2) 1) : IsExpansion (op u) u :=
  ⟨h, (norm_rankOne_sum h).summable.of_norm.hasSum⟩

/-- Parseval in real norm form, derived from the complex Hilbert basis identity. -/
theorem parseval (b : HilbertBasis κ ℂ H) (x : H) :
    HasSum (fun j => ‖⟪b j, x⟫_ℂ‖ ^ 2) (‖x‖ ^ 2) := by
  have hs : HasSum (fun j => (↑(‖⟪b j, x⟫_ℂ‖ ^ 2) : ℂ)) ⟪x, x⟫_ℂ := by
    refine (b.hasSum_inner_mul_inner x x).congr_fun ?_
    intro j
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self, inner_conj_symm]
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ) x]
  exact (Complex.hasSum_re hs).congr_fun fun _ => rfl

/-- Trace follows by summing Parseval's identity over the ensemble.
The nonnegative double sum permits exchanging the two indices. -/
theorem trace_parseval {m : ℝ} (h : HasSum (fun i => ‖u i‖ ^ 2) m) (b : HilbertBasis κ ℂ H) :
    HasSum (fun j => ∑' i, ‖⟪b j, u i⟫_ℂ‖ ^ 2) m := by
  let f (i : ι) (j : κ) := ‖⟪b j, u i⟫_ℂ‖ ^ 2
  have row (i) : HasSum (f i) (‖u i‖ ^ 2) := parseval b (u i)
  have total : HasSum (fun i => ∑' j, f i j) m := h.congr_fun fun i => (row i).tsum_eq
  have hs : Summable (Function.uncurry f) :=
    (summable_prod_of_nonneg (fun _ => sq_nonneg _)).mpr
      ⟨fun i => (row i).summable, total.summable⟩
  exact hs.prod_symm.prod.hasSum_iff.mpr (hs.tsum_comm.trans total.tsum_eq)

end Mixed

namespace IsExpansion

theorem apply (h : IsExpansion ρ u) (x : H) :
    HasSum (fun i => ⟪u i, x⟫_ℂ • u i) (ρ x) :=
  h.op.mapL (ContinuousLinearMap.apply ℂ H x)

/-- Diagonal elements of the operator in arbitrary directions. -/
theorem diagonal (h : IsExpansion ρ u) (x : H) :
    HasSum (fun i => (↑(‖⟪x, u i⟫_ℂ‖ ^ 2) : ℂ)) ⟪x, ρ x⟫_ℂ := by
  refine ((h.apply x).mapL (innerSL ℂ x)).congr_fun ?_
  intro i
  rw [innerSL_apply_apply, inner_smul_right, ← Complex.normSq_eq_norm_sq,
    Complex.normSq_eq_conj_mul_self, inner_conj_symm]

theorem diagonal_re (h : IsExpansion ρ u) (x : H) :
    HasSum (fun i => ‖⟪x, u i⟫_ℂ‖ ^ 2) (⟪x, ρ x⟫_ℂ).re :=
  (Complex.hasSum_re (h.diagonal x)).congr_fun fun _ => rfl

theorem diagonal_eq (h : IsExpansion ρ u) (x : H) :
    ⟪x, ρ x⟫_ℂ = ↑(∑' i, ‖⟪x, u i⟫_ℂ‖ ^ 2) := by
  rw [Complex.ofReal_tsum]
  exact (h.diagonal x).tsum_eq.symm

theorem positive (h : IsExpansion ρ u) : ρ.IsPositive := by
  rw [ContinuousLinearMap.isPositive_iff_complex]
  intro x
  rw [← inner_conj_symm, h.diagonal_eq, Complex.conj_ofReal]
  exact ⟨rfl, tsum_nonneg fun _ => sq_nonneg _⟩

theorem trace (h : IsExpansion ρ u) (b : HilbertBasis κ ℂ H) :
    HasSum (fun j => ⟪b j, ρ (b j)⟫_ℂ) 1 := by
  have ht := Complex.hasSum_ofReal.mpr (Mixed.trace_parseval h.mass b)
  rw [Complex.ofReal_one] at ht
  exact ht.congr_fun fun j => h.diagonal_eq (b j)

/-- This implication uses neither countability of the ambient basis nor
any spectral property of the chosen expansion. -/
theorem isDensity (h : IsExpansion ρ u) : IsDensity ρ :=
  ⟨h.positive, fun b => h.trace b⟩

end IsExpansion

theorem Mixed.op_isDensity (h : HasSum (fun i => ‖u i‖ ^ 2) 1) : IsDensity (Mixed.op u) :=
  (Mixed.expansion_op h).isDensity

/-- Finite ensembles agree with the countable-ensemble convention. -/
theorem Ensemble.isExpansion {n : ℕ} (v : Ensemble n) (hv : IsDensity v.op) :
    IsExpansion v.op (fun i => (v i).ket) := by
  obtain ⟨_, b, _⟩ := exists_hilbertBasis ℂ H
  have ht := (v.trace_eq b).unique (hv.2 b)
  have hs : HasSum (fun i => ⟪(v i).ket, (v i).ket⟫_ℂ) 1 :=
    ht ▸ hasSum_fintype _
  refine ⟨?_, hasSum_fintype _⟩
  exact (Complex.hasSum_re hs).congr_fun fun i =>
    (inner_self_eq_norm_sq (𝕜 := ℂ) (v i).ket).symm

namespace Mixed

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]

/-- Continuous functional calculus on complex Hilbert space. Defining the
root before specializing to L² fixes the real module via restriction of
scalars. -/
def root (T : E →L[ℂ] E) : E →L[ℂ] E := CFC.sqrt T

theorem root_positive (T : E →L[ℂ] E) : (root T).IsPositive :=
  ContinuousLinearMap.nonneg_iff_isPositive.mp (CFC.sqrt_nonneg T)

theorem root_apply_root {T : E →L[ℂ] E} (h : T.IsPositive) (x : E) :
    root T (root T x) = T x :=
  congrArg (fun S : E →L[ℂ] E => S x) (CFC.sqrt_mul_sqrt_self T (ContinuousLinearMap.nonneg_iff_isPositive.mpr h))

end Mixed

namespace IsDensity
open Mixed

/-- The squared column norms of the positive square root give the
original operator's diagonal. -/
theorem sqrt_diagonal (h : IsDensity ρ) (x : H) :
    ⟪x, ρ x⟫_ℂ = ↑(‖root ρ x‖ ^ 2) := by
  rw [← root_apply_root h.1, ← (root_positive ρ).inner_left_eq_inner_right,
    inner_self_eq_norm_sq_to_K, ← RCLike.ofReal_pow]
  rfl

theorem sqrt_mass (h : IsDensity ρ) (b : HilbertBasis ι ℂ H) :
    HasSum (fun i => ‖root ρ (b i)‖ ^ 2) 1 := by
  apply Complex.hasSum_ofReal.mp
  rw [Complex.ofReal_one]
  exact (h.2 b).congr_fun fun i => (h.sqrt_diagonal (b i)).symm

/-- Apply the positive square root to the orthogonal expansion of
`ρ^(1/2) x`. -/
theorem sqrt_apply_sum (h : IsDensity ρ) (b : HilbertBasis ι ℂ H) (x : H) :
    HasSum (fun i => ⟪root ρ (b i), x⟫_ℂ • root ρ (b i)) (ρ x) := by
  have hs := (b.hasSum_repr (root ρ x)).mapL (root ρ)
  rw [root_apply_root h.1] at hs
  refine hs.congr_fun ?_
  intro i
  rw [map_smul, b.repr_apply_apply, (root_positive ρ).inner_left_eq_inner_right]

/-- Every density operator is an absolutely convergent sum of rank-one
operators. An arbitrary Hilbert basis works, including the number basis. -/
theorem sqrt_expansion (h : IsDensity ρ) (b : HilbertBasis ι ℂ H) :
    IsExpansion ρ (fun i => root ρ (b i)) := by
  have hu := Mixed.expansion_op (h.sqrt_mass b)
  have he : Mixed.op (fun i => root ρ (b i)) = ρ := by
    apply ContinuousLinearMap.ext
    intro x
    exact (hu.apply x).unique (h.sqrt_apply_sum b x)
  have hs := hu.op
  rw [he] at hs
  exact ⟨hu.mass, hs⟩

end IsDensity

/-- Zero padding a family indexed by its support preserves all sums of
observables that vanish at zero. -/
private theorem pad_support {A : Type} [AddCommMonoid A] [TopologicalSpace A] {a : A}
    (F : H → A) (hF : F 0 = 0) (h : HasSum (fun i => F (u i)) a)
    {e : Function.support u → ℕ} (he : Function.Injective e) :
    HasSum (fun n => F (Function.extend e (fun i => u i.val) 0 n)) a := by
  apply (he.hasSum_iff ?_).mp
  · have hs : Function.support (fun i => F (u i)) ⊆ Function.support u := by
      intro i hi
      exact fun hz => hi ((congrArg F hz).trans hF)
    refine ((hasSum_subtype_iff_of_support_subset hs).mpr h).congr_fun ?_
    intro i
    simp only [Function.comp_apply, he.extend_apply]
  · intro n hn
    rw [Function.extend_apply' _ _ n hn, Pi.zero_apply, hF]

theorem IsExpansion.exists_nat (h : IsExpansion ρ u) : ∃ v : ℕ → H, IsExpansion ρ v := by
  have hc : (Function.support u).Countable := by
    apply h.mass.summable.countable_support.mono
    intro i hi
    exact pow_ne_zero _ (norm_ne_zero_iff.mpr hi)
  let _ := hc.to_subtype
  obtain ⟨e, he⟩ := Countable.exists_injective_nat (Function.support u)
  refine ⟨Function.extend e (fun i => u i.val) 0, ?_, ?_⟩
  · exact pad_support (fun x => ‖x‖ ^ 2) (by simp) h.mass he
  · exact pad_support (fun x => rankOne ℂ x x) (by simp) h.op he

/-- An unconditional equivalence. The countable indexing follows from
summability, even without a preselected countable Hilbert basis. -/
theorem isDensity_iff_exists_expansion (ρ : H →L[ℂ] H) :
    IsDensity ρ ↔ ∃ u : ℕ → H, IsExpansion ρ u := by
  constructor
  · intro h
    obtain ⟨_, b, _⟩ := exists_hilbertBasis ℂ H
    exact (h.sqrt_expansion b).exists_nat
  · rintro ⟨u, hu⟩
    exact hu.isDensity

/-- Explicit operator identity and mass, with convergence in operator norm. -/
theorem isDensity_iff_rankOne_sum (ρ : H →L[ℂ] H) :
    IsDensity ρ ↔ ∃ u : ℕ → H,
      HasSum (fun i => ‖u i‖ ^ 2) 1 ∧ HasSum (fun i => rankOne ℂ (u i) (u i)) ρ := by
  rw [isDensity_iff_exists_expansion]
  exact exists_congr fun _ => ⟨fun h => ⟨h.mass, h.op⟩, fun h => ⟨h.1, h.2⟩⟩






end JointEntropy.Quantum
