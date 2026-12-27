import DilationDeal
import RecycleLimit

/-!
# Sucesos de liberación agrupados por longitud de fila

Las hipótesis de distribución se formulan por separado. La segunda solo
exige un promedio sobre los primos de cada franja, uniformemente en la
elección previa de sus clases.
-/

namespace Erdos688.Dilation
open Finset Repair Center Bands Filter Topology

theorem free_union {R S : Finset ℕ} (h : Disjoint R S) (D : Deal) (P : Finset ℕ)
    (A : ℕ → Finset ℕ) :
    free D (R ∪ S) P A = free D R P A + free D S P A := by
  have he (i : ℕ) : ((released (R ∪ S) P (D.useClass i) A).card:ℝ) =
      ((released R P (D.useClass i) A).card:ℝ) +
        ((released S P (D.useClass i) A).card:ℝ) := by
    have hd : Disjoint (released R P (D.useClass i) A) (released S P (D.useClass i) A) :=
      h.mono (filter_subset _ _) (filter_subset _ _)
    rw [show released (R ∪ S) P (D.useClass i) A =
      released R P (D.useClass i) A ∪ released S P (D.useClass i) A from filter_union ..,
      card_union_of_disjoint hd,Nat.cast_add]
  simp only [free,avg,he,mul_add,sum_add_distrib]

noncomputable def target (s : ℝ) (k : ℕ) :=
  (((k:ℝ)+1)⁻¹-((k:ℝ)+2)⁻¹) * (1-s)^(k+2)

theorem free_sum {n K : ℕ} (D : Deal) (P : Finset ℕ) (A : ℕ → Finset ℕ)
    {s e : ℝ} (h : ∀ k < K, target s k ≤ normFactor n * free D (layer n k) P A + e) :
    series K (1-s) ≤ normFactor n * free D (layers n K) P A + K * e := by
  induction K with
  | zero =>
    have he : layers n 0 = ∅ := by
      refine eq_empty_iff_forall_notMem.mpr fun p hp => ?_
      obtain ⟨hl,hu⟩ := mem_sdiff.mp hp
      exact hu (mem_lower.mpr (by simpa using Nat.mem_primesLE.mp hl))
    simp [series,he,free,avg,released]
  | succ k ih =>
    have hh := add_le_add (ih (fun j hj => h j (Nat.lt_succ_of_lt hj))) (h k k.lt_succ_self)
    rw [series,sum_range_succ,layers_succ,free_union (layers_disjoint n k),Nat.cast_succ]
    unfold series target at hh
    linarith only [hh]

/-- Las dos condiciones sobre la ley de los nuevos residuos. En particular
    se permite elegir una ley diferente para cada reserva finita y tolerancia. -/
def Estimates (a b s : ℝ) : Prop :=
  ∀ K : ℕ, ∀ e : ℝ, 0 < e → ∀ᶠ n : ℕ in atTop, ∀ f : ℕ → ℕ, ∃ D : Deal,
    (∀ x ∈ Icc 1 n, avg D (fun i => survive (band n b a) (D.useClass i) x) ≤ s+e) ∧
    ∀ k < K, target s k ≤ normFactor n *
      free D (layer n k) (band n b a) (cells (Icc 1 n) f) + e

theorem band_union {n : ℕ} (hn : 1 < n) {a b : ℝ} (hba : b < a) (ha : a < 1) :
    band n a 1 ∪ band n b a = band n b 1 := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have h₁ := Real.rpow_le_rpow_of_exponent_le hn' hba.le
  have h₂ := Real.rpow_le_rpow_of_exponent_le hn' ha.le
  ext p
  simp only [mem_union,mem_band]
  constructor
  · rintro (⟨⟨hl,hu⟩,hp⟩|⟨⟨hl,hu⟩,hp⟩)
    · exact ⟨⟨h₁.trans_lt hl,hu⟩,hp⟩
    · exact ⟨⟨hl,hu.trans h₂⟩,hp⟩
  · rintro ⟨⟨hl,hu⟩,hp⟩
    rcases lt_or_ge ((n:ℝ)^a) (p:ℝ) with h|h
    · exact Or.inl ⟨⟨h,hu⟩,hp⟩
    · exact Or.inr ⟨⟨hl,h⟩,hp⟩

theorem factor_pos {n : ℕ} (hn : 1 < n) : 0 < normFactor n := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  exact div_pos (Real.log_pos hn') (zero_lt_one.trans hn')

end Erdos688.Dilation
