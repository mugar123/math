import Conjectures.Kahle.CompactHull
import Conjectures.Kahle.DetDirection
import Conjectures.Kahle.DetBound

/-!
# Kiefer–Wolfowitz equivalence for information matrices

A point of the design space contributes a positive semidefinite matrix.
The attainable matrices of finite mixtures are exactly their convex hull.
The determinant criterion compares against the whole hull. The inverse in
the variance criterion is used only at nonsingular matrices.
-/

noncomputable section
namespace Kahle.Optimal
open Matrix Set

variable {X ι : Type*} [Fintype ι] [DecidableEq ι]
variable {A : X → Matrix ι ι ℝ} {M N : Matrix ι ι ℝ}

/-- Information matrices of arbitrary finite mixtures of experimental settings. -/
def feasible (A : X → Matrix ι ι ℝ) : Set (Matrix ι ι ℝ) :=
  convexHull ℝ (range A)

/-- Maximize the determinant over all competitors, including singular matrices. -/
def DMax (A : X → Matrix ι ι ℝ) (M : Matrix ι ι ℝ) : Prop :=
  ∀ N ∈ feasible A, N.det ≤ M.det

/-- Unnormalized sensitivity of a point with information B at the design M. -/
def dispersion (M B : Matrix ι ι ℝ) : ℝ := (M⁻¹ * B).trace

/-- The maximum is attained for compact families, as proved in `worst_greatest`. -/
def worst (A : X → Matrix ι ι ℝ) (M : Matrix ι ι ℝ) : ℝ :=
  sSup (range fun x => dispersion M (A x))

/-- Minimize the maximum variance over nonsingular competitors. -/
def GMin (A : X → Matrix ι ι ℝ) (M : Matrix ι ι ℝ) : Prop :=
  IsUnit M ∧ ∀ N ∈ feasible A, IsUnit N → worst A M ≤ worst A N

omit [Fintype ι] [DecidableEq ι] in
theorem feasible_psd (hA : ∀ x, (A x).PosSemidef) (hm : M ∈ feasible A) : M.PosSemidef := by
  refine mem_convexHull_iff.mp hm {B | B.PosSemidef} (range_subset_iff.mpr hA) ?_
  intro U hU V hV a b ha hb _
  exact ((show U.PosSemidef from hU).smul ha).add ((show V.PosSemidef from hV).smul hb)

theorem det_pos (hA : ∀ x, (A x).PosSemidef) (hm : M ∈ feasible A) (hu : IsUnit M) :
    0 < M.det :=
  lt_of_le_of_ne (feasible_psd hA hm).det_nonneg
    ((Matrix.isUnit_iff_isUnit_det M).mp hu).ne_zero.symm

/-- Existence of one nonsingular design excludes every singular D-maximizer. -/
theorem DMax.isUnit (h : DMax A M) (hA : ∀ x, (A x).PosSemidef)
    (hn : N ∈ feasible A) (hv : IsUnit N) : IsUnit M :=
  (Matrix.isUnit_iff_isUnit_det M).mpr <| isUnit_iff_ne_zero.mpr
    (lt_of_lt_of_le (det_pos hA hn hv) (h N hn)).ne'

/-- The bound on elementary experiments extends by linearity to every mixture. -/
theorem dispersion_le {c : ℝ} (h : ∀ x, dispersion M (A x) ≤ c) (hn : N ∈ feasible A) :
    dispersion M N ≤ c := by
  refine mem_convexHull_iff.mp hn {B | dispersion M B ≤ c} (range_subset_iff.mpr h) ?_
  intro U hU V hV a b ha hb hab
  change dispersion M U ≤ c at hU
  change dispersion M V ≤ c at hV
  change dispersion M (a • U + b • V) ≤ c
  calc
    _ = a * dispersion M U + b * dispersion M V := by
      rw [dispersion, mul_add, Matrix.mul_smul, Matrix.mul_smul, trace_add, trace_smul,
        trace_smul, smul_eq_mul, smul_eq_mul]
      rfl
    _ ≤ a * c + b * c := add_le_add (mul_le_mul_of_nonneg_left hU ha)
      (mul_le_mul_of_nonneg_left hV hb)
    _ = c := by rw [← add_mul, hab, one_mul]

theorem dispersion_self (hu : IsUnit M) : dispersion M M = (Fintype.card ι : ℝ) := by
  rw [dispersion, nonsing_inv_mul _ ((Matrix.isUnit_iff_isUnit_det _).mp hu), trace_one]

variable [Nonempty ι]

/-- Kiefer–Wolfowitz sensitivity criterion. There is no finiteness or
compactness assumption on the set of possible settings. -/
theorem kieferWolfowitz (hA : ∀ x, (A x).PosSemidef) (hm : M ∈ feasible A) (hu : IsUnit M) :
    DMax A M ↔ ∀ x, dispersion M (A x) ≤ (Fintype.card ι : ℝ) := by
  constructor
  · intro h x
    apply trace_le_of_max (det_pos hA hm hu)
    intro t ht ht'
    exact h _ (convex_convexHull ℝ _ hm (subset_convexHull ℝ _ (mem_range_self x))
      (sub_nonneg.mpr ht') ht (sub_add_cancel _ _))
  · intro h N hn
    exact det_le_of_trace_le (feasible_psd hA hm) hu (feasible_psd hA hn) (dispersion_le h hn)

/-- With an estimable model the criterion detects singular candidates too. -/
theorem kieferWolfowitz_all (hA : ∀ x, (A x).PosSemidef) (hm : M ∈ feasible A)
    (hn : N ∈ feasible A) (hv : IsUnit N) :
    DMax A M ↔ IsUnit M ∧ ∀ x, dispersion M (A x) ≤ (Fintype.card ι : ℝ) := by
  constructor
  · intro h
    have hu := h.isUnit hA hn hv
    exact ⟨hu, (kieferWolfowitz hA hm hu).mp h⟩
  · exact fun ⟨hu, h⟩ => (kieferWolfowitz hA hm hu).mpr h

omit [Nonempty ι] in
theorem worst_greatest (hc : IsCompact (range A)) (hm : M ∈ feasible A) :
    IsGreatest (range fun x => dispersion M (A x)) (worst A M) := by
  have hc' : Continuous (dispersion M) := (continuous_const.matrix_mul continuous_id).matrix_trace
  have hd : IsCompact (range fun x => dispersion M (A x)) := by
    rw [show (fun x => dispersion M (A x)) = dispersion M ∘ A from rfl, range_comp]
    exact hc.image hc'
  obtain ⟨_, x, rfl⟩ := (convexHull_nonempty_iff (𝕜 := ℝ)).mp ⟨M, hm⟩
  exact hd.isGreatest_sSup ⟨_, mem_range_self x⟩

omit [Nonempty ι] in
theorem card_le_worst (hc : IsCompact (range A)) (hm : M ∈ feasible A) (hu : IsUnit M) :
    (Fintype.card ι : ℝ) ≤ worst A M := by
  rw [← dispersion_self hu]
  exact dispersion_le (fun x => (worst_greatest hc hm).2 (mem_range_self x)) hm

omit [Nonempty ι] in
/-- A compact information family admitting a nonsingular design has a
nonsingular determinant maximizer. -/
theorem exists_DMax (hc : IsCompact (range A)) (hA : ∀ x, (A x).PosSemidef)
    (hm : M ∈ feasible A) (hu : IsUnit M) :
    ∃ B ∈ feasible A, IsUnit B ∧ DMax A B := by
  obtain ⟨B, hb, hd⟩ := (compact_hull hc).exists_isMaxOn ⟨M, hm⟩
    continuous_id.matrix_det.continuousOn
  have h : DMax A B := fun _ hN => hd hN
  exact ⟨B, hb, h.isUnit hA hm hu, h⟩

theorem dMax_iff_worst (hc : IsCompact (range A)) (hA : ∀ x, (A x).PosSemidef)
    (hm : M ∈ feasible A) (hu : IsUnit M) :
    DMax A M ↔ worst A M = (Fintype.card ι : ℝ) := by
  rw [kieferWolfowitz hA hm hu]
  constructor
  · intro h
    obtain ⟨x, hx⟩ := (worst_greatest hc hm).1
    exact le_antisymm (hx ▸ h x : worst A M ≤ _) (card_le_worst hc hm hu)
  · intro he x
    exact ((worst_greatest hc hm).2 (mem_range_self x)).trans he.le

/-- In a compact information family, maximizing determinant and minimizing
the worst variance are equivalent. The common optimum has worst variance p. -/
theorem kieferWolfowitz_G (hc : IsCompact (range A)) (hA : ∀ x, (A x).PosSemidef)
    (hm : M ∈ feasible A) (hu : IsUnit M) :
    DMax A M ↔ GMin A M := by
  rw [dMax_iff_worst hc hA hm hu]
  constructor
  · exact fun h => ⟨hu, fun _ hn hv => h.le.trans (card_le_worst hc hn hv)⟩
  · intro h
    obtain ⟨B, hb, hv, hd⟩ := exists_DMax hc hA hm hu
    exact le_antisymm ((h.2 _ hb hv).trans ((dMax_iff_worst hc hA hb hv).mp hd).le)
      (card_le_worst hc hm hu)

/-- When at least one design is nonsingular, the D and G comparisons agree
for every feasible candidate, including singular ones. -/
theorem kieferWolfowitz_G_all (hc : IsCompact (range A)) (hA : ∀ x, (A x).PosSemidef)
    (hm : M ∈ feasible A) (hn : N ∈ feasible A) (hv : IsUnit N) :
    DMax A M ↔ GMin A M :=
  ⟨fun h => (kieferWolfowitz_G hc hA hm (h.isUnit hA hn hv)).mp h,
   fun h => (kieferWolfowitz_G hc hA hm h.1).mpr h⟩

end Kahle.Optimal
