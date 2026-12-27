import RowMass
import Rows
import ColorTight
import CutBridge

/-!
# Erdős 688 · Cruces de grado conjunto a lo sumo cuatro

Contamos pares con multiplicidad. Los dos grupos de primos pueden depender
de los residuos. La hipótesis de abundancia de cruces queda abierta.
-/

open Filter
namespace Erdos688.CrossCut
open Finset Energy Window Redundancy PrimeBridge Peak Bands

/-- El corte de grado solo se aplica a A y B. -/
def low (n : ℕ) (A B : Finset ℕ) (a : ℕ → ℕ) :=
  ∑ x ∈ interval n, if degree A a x + degree B a x ≤ 4
    then degree A a x * degree B a x else 0

theorem point (j k : ℕ) :
    3 * (if j+k ≤ 4 then j*k else 0) ≤ 4 * (j+k-1) := by
  split
  next h =>
    have hl := RowMass.low_degree (T := 4) (by norm_num) j k (by exact_mod_cast h)
    norm_num [RowMass.coefficient] at hl
    have hh : (3:ℝ) * ((j:ℝ)*k) ≤ 4 * ↑(j+k-1) := by linarith
    exact_mod_cast hh
  next => simp

theorem low_le_lost (n : ℕ) {A B : Finset ℕ} (a : ℕ → ℕ)
    (hd : Disjoint A B) : 3 * low n A B a ≤ 4 * lost n (A ∪ B) a := by
  rw [low, lost, Finset.mul_sum, Finset.mul_sum]
  refine sum_le_sum fun x _ => ?_
  have h := Sync.degree_add A B a x
  rw [Finset.disjoint_iff_inter_eq_empty.mp hd] at h
  have he : degree ∅ a x = 0 := by simp [degree]
  rw [he, add_zero] at h
  rw [h]
  exact point _ _

theorem lost_le_total {n : ℕ} {S : Finset ℕ} (a : ℕ → ℕ)
    (hs : S ⊆ (primes n).toFinset) : lost n S a ≤ Rows.redundancy n a := by
  refine sum_le_sum fun x _ => Nat.sub_le_sub_right ?_ 1
  exact (Sync.degree_mono hs a x).trans_eq (degree_hits a x (primes_nodup n))

theorem low_le_budget {n : ℕ} {A B : Finset ℕ} (a : ℕ → ℕ)
    (hd : Disjoint A B) (hs : A ∪ B ⊆ (primes n).toFinset) :
    3 * low n A B a + 4 * n ≤ 4 * (capacity n + (holes n a).length) := by
  have h1 := low_le_lost n a hd
  have h2 := lost_le_total a hs
  have h3 := Rows.redundancy_le n a
  omega

/-- Toda cobertura hipotética impone esta cota superior para cada par de grupos. -/
theorem eventual_cover_bound :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ), Covers n a → ∀ A B : Finset ℕ,
      Disjoint A B → A ∪ B ⊆ (primes n).toFinset →
      3000000000 * low n A B a ≤ 86604992 * n := by
  filter_upwards [Color.eventually_capacity_precise] with n hc a ha A B hd hs
  have h := low_le_budget a hd hs
  rw [Stair.zero_holes ha, List.length_nil] at h
  omega

/-- El margen numérico da una cantidad lineal de huecos para cualquier asignación
que satisfaga la desigualdad inferior, incluso cuando hay más clases fuera de A y B. -/
theorem eventual_holes :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (A B : Finset ℕ),
      Disjoint A B → A ∪ B ⊆ (primes n).toFinset →
      29 * n ≤ 1000 * low n A B a →
      98752 * n ≤ 1000000000 * (holes n a).length := by
  filter_upwards [Color.eventually_capacity_precise] with n hc a A B hd hs hj
  have h := low_le_budget a hd hs
  omega

/-- Solo se exige la existencia de las dos familias en las hipotéticas coberturas. -/
theorem eventual_sup_of_low
    (h : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a → ∃ A B : Finset ℕ,
      Disjoint A B ∧ A ∪ B ⊆ (primes n).toFinset ∧ 29*n ≤ 1000 * low n A B a) :
    ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ (9:ℝ) / 25 := by
  filter_upwards [eventually_gt_atTop (1:ℕ), eventual_cover_bound, h] with n hn hb hj
  apply le_of_not_gt
  intro hgt
  obtain ⟨a, ha⟩ := (exists_covers_iff_lt_sup hn).mpr hgt
  obtain ⟨A,B,hd,hs,hlo⟩ := hj a ha
  have hhi := hb a ha A B hd hs
  omega

theorem limsup_of_low
    (h : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a → ∃ A B : Finset ℕ,
      Disjoint A B ∧ A ∪ B ⊆ (primes n).toFinset ∧ 29*n ≤ 1000 * low n A B a) :
    limsup epsilonFunction atTop ≤ (9:ℝ) / 25 := by
  refine limsup_le_of_le ?_ (eventual_sup_of_low h)
  refine ⟨0, fun x hx => ?_⟩
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1 : ℕ)).mono fun _ hn => sup_nonneg hn
  obtain ⟨_, hn, hnx⟩ := (hnn.and hx).exists
  exact hn.trans hnx

noncomputable def left (n : ℕ) := band n (9 / 25) (42 / 100)
noncomputable def right (n : ℕ) := band n (42 / 100) (57 / 100)

theorem split_disjoint (n : ℕ) : Disjoint (left n) (right n) := by
  refine Finset.disjoint_left.mpr fun p hp hq => ?_
  exact ((mem_band _ _ _ _).mp hq).1.1.not_ge ((mem_band _ _ _ _).mp hp).1.2

theorem split_subset {n : ℕ} (hn : 1 < n) :
    left n ∪ right n ⊆ (primes n).toFinset := by
  rw [primes_eq_band n hn]
  have h1 : (1:ℝ) ≤ n := by exact_mod_cast hn.le
  intro p hp
  apply (mem_band _ _ _ _).mpr
  rcases mem_union.mp hp with hp | hp
  · obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band _ _ _ _).mp hp
    exact ⟨⟨hl, hu.trans (Real.rpow_le_rpow_of_exponent_le h1 (by norm_num))⟩, hp'⟩
  · obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band _ _ _ _).mp hp
    exact ⟨⟨lt_of_le_of_lt (Real.rpow_le_rpow_of_exponent_le h1 (by norm_num)) hl,
      hu.trans (Real.rpow_le_rpow_of_exponent_le h1 (by norm_num))⟩, hp'⟩

/-- Implicación condicional para los dos intervalos (0.36,0.42] y (0.42,0.57]
de exponentes. No se presupone que los demás primos cubran sin repetición. -/
theorem limsup_of_split
    (h : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a →
      29*n ≤ 1000 * low n (left n) (right n) a) :
    limsup epsilonFunction atTop ≤ (9:ℝ) / 25 := by
  apply limsup_of_low
  filter_upwards [eventually_gt_atTop (1:ℕ), h] with n hn hj a ha
  exact ⟨left n, right n, split_disjoint n, split_subset hn, hj a ha⟩

#print axioms point
#print axioms low_le_lost
#print axioms lost_le_total
#print axioms low_le_budget
#print axioms eventual_cover_bound
#print axioms eventual_holes
#print axioms eventual_sup_of_low
#print axioms limsup_of_low
#print axioms split_disjoint
#print axioms split_subset
#print axioms limsup_of_split

end Erdos688.CrossCut
