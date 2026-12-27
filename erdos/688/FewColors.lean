import ColorTight
import FourFinite
import Crowded

/-!
# Erdős 688 · Huecos para uno a cuatro colores

El peso de un par pequeño vale 2k si sus primos tienen el mismo color
y uno en caso contrario. Cada par que cruza la raíz tiene peso dos.
El coste local fuera de las excepciones se controla por 4k veces el
número de incidencias redundantes. La pérdida de hasta K√n excepciones
se estima por energía. Solo se colorean los primos pequeños.
-/

open Filter
namespace Erdos688.FewColors
open PrimeBridge Peak Bands Color Stair Finset

variable {k : ℕ}

def monoAt (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (m : ℕ) :=
  ∑ i : Fin k, pairs (colorHits n a χ m i).length

noncomputable def weight (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (m : ℕ) :=
  pairs (smallHits n a m).length + (2*k - 1) * monoAt n a χ m +
    2 * atPoint (1/2) n 128 a m

theorem monoAt_le (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (m : ℕ) :
    monoAt n a χ m ≤ pairs (smallHits n a m).length := by
  unfold monoAt
  have h : ∀ i : Fin k, (colorHits n a χ m i).length ≤ (smallHits n a m).length :=
    fun i => List.length_filter_le _ _
  apply le_trans (b := ∑ i : Fin k, (colorHits n a χ m i).length *
    ((smallHits n a m).length - 1))
  · exact sum_le_sum fun i _ => Nat.mul_le_mul_left _ (Nat.sub_le_sub_right (h i) 1)
  · rw [← Finset.sum_mul, colorHits_sum]
    exact le_rfl

theorem monoAt_cost (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (m : ℕ)
    (h : ∀ i, (colorHits n a χ m i).length ≤ 2) :
    monoAt n a χ m ≤ (smallHits n a m).length ∧ (smallHits n a m).length ≤ 2*k := by
  constructor
  · unfold monoAt
    rw [← colorHits_sum n a χ m]
    exact sum_le_sum fun i _ => (Nat.mul_le_mul_left (colorHits n a χ m i).length
      (show (colorHits n a χ m i).length - 1 ≤ 1 by have := h i; omega)).trans
        (Nat.mul_one _).le
  · rw [← colorHits_sum n a χ m]
    apply (sum_le_sum (fun i (_ : i ∈ (univ : Finset (Fin k))) => h i)).trans
    simp [Nat.mul_comm]

/-- Para d ≥ 2 la holgura al sustituir s por d es (d−2)(2k−d). -/
theorem local_cost {d s : ℕ} (hk : 0 < k) (h : s ≤ pairs d) (hs : s ≤ d)
    (hd : d ≤ 2*k) : pairs d + (2*k-1)*s ≤ 4*k*(d-1) := by
  by_cases hsmall : d ≤ 1
  · have hz : pairs d = 0 := by rw [pairs, Nat.sub_eq_zero_of_le hsmall, Nat.mul_zero]
    have hs0 : s = 0 := by omega
    rw [hz, hs0, Nat.mul_zero, add_zero]
    exact Nat.zero_le _
  refine (Nat.add_le_add_left (Nat.mul_le_mul_left (2*k-1) hs) _).trans ?_
  unfold pairs
  have he := Nat.sub_add_cancel (by omega : 1 ≤ d)
  have he' := Nat.sub_add_cancel (by omega : 1 ≤ 2*k)
  nlinarith [Nat.mul_le_mul_right (d-2) hd, Nat.sub_add_cancel (by omega : 2 ≤ d)]

theorem weight_global (hk : 0 < k) (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (m : ℕ) :
    weight n a χ m ≤ 2*k * pairs (smallHits n a m).length + 2 * atPoint (1/2) n 128 a m := by
  unfold weight
  apply Nat.add_le_add_right
  refine (Nat.add_le_add_left (Nat.mul_le_mul_left _ (monoAt_le n a χ m)) _).trans ?_
  rw [Nat.add_comm, ← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega : 1 ≤ 2*k)]

theorem weight_local (hk : 0 < k) {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ)
    (χ : ℕ → Fin k) (m : ℕ) (h : ∀ i, (colorHits n a χ m i).length ≤ 2) :
    weight n a χ m ≤ 4*k * (total (primes n) a m - 1) := by
  obtain ⟨hs,hd⟩ := monoAt_cost n a χ m h
  have h₁ := local_cost hk (monoAt_le n a χ m) hs hd
  have h₂ := (point_bound a m (by norm_num : (9:ℝ)/25 < 1/2) le_rfl
    (by decide : 0 < 128) hn).1
  have h₃ := counts_eq (1/2) n a m
  rw [leftCount_half] at h₂ h₃
  unfold weight
  by_cases hz : (smallHits n a m).length = 0
  · rw [hz, Nat.zero_mul] at h₂
    rw [hz, Nat.zero_sub, Nat.mul_zero] at h₁
    rw [hz, Nat.eq_zero_of_le_zero h₂, Nat.mul_zero, add_zero]
    exact h₁.trans (Nat.zero_le _)
  have hr := Nat.mul_le_mul_left 2
    (h₂.trans (Nat.mul_le_mul_right (rightCount (1/2) n a m) hd))
  rw [← Nat.mul_assoc, ← Nat.mul_assoc] at hr
  refine (Nat.add_le_add h₁ hr).trans ?_
  rw [← Nat.mul_add]
  exact Nat.mul_le_mul_left _ (by omega)

theorem weight_sum (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) :
    ((List.range' 1 n).map (weight n a χ)).sum =
      pairCount n a + (2*k-1) * same n a χ + 2 * jointCount n a (stair (1/2) n 128) := by
  unfold weight
  rw [List.sum_map_add, List.sum_map_add, List.sum_map_mul_left, List.sum_map_mul_left]
  rfl

theorem eventually_pairCount_precise :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 107914922 * n ≤ 1000000000 * pairCount n a := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    tendsto_pairFloor.eventually_const_lt log_small_sq_precise] with n hn h a
  have hh := (div_lt_div_iff₀ (by norm_num) (Nat.cast_pos.mpr hn)).mp h
  rw [mul_comm _ (1000000000:ℝ)] at hh
  have hf : 107914922 * n ≤ 1000000000 * pairFloor n := by exact_mod_cast hh.le
  exact hf.trans (Nat.mul_le_mul_left _ (square_bounds n a).1)

/-- C es el número de huecos garantizados por cada mil millones de posiciones. -/
def Margin (k C : ℕ) : Prop :=
  4*k*k*(C + 21651248) + 10*k*(3*(2*k) + 2) ≤
    107914922*k + 107914922*(2*k-1) + 88100000*k

private theorem combine {n P S J M H C : ℕ} (hk : 0 < k) (hc : Margin k C)
    (hp : 107914922 * n ≤ 1000000000 * P)
    (hs : 107914922 * n ≤ 1000000000 * (k * S))
    (hj : 4405 * n ≤ 100000 * J)
    (hm : 1000000000 * M ≤ 1021651248 * n)
    (hw : 100000000 * (P + (2*k-1)*S + 2*J + 4*k*n) ≤
      100000000 * (4*k*M + 4*k*H) + (3*(2*k)+2)*n) :
    C*n ≤ 1000000000*H := by
  unfold Margin at hc
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 4*k*k by positivity)
  have hc' := Nat.mul_le_mul_right n hc
  have hp' := Nat.mul_le_mul_left k hp
  have hs' := Nat.mul_le_mul_left (2*k-1) hs
  have hj' := Nat.mul_le_mul_left (20000*k) hj
  have hm' := Nat.mul_le_mul_left (4*k*k) hm
  have hw' := Nat.mul_le_mul_left (10*k) hw
  linarith only [hc',hp',hs',hj',hm',hw']

/-- Se admiten hasta K√n excepciones elegidas después de fijar todos los residuos. -/
theorem eventual_holes_colors (k K C : ℕ) (hk : 0 < k) (hc : Margin k C) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin k) (Z : Finset ℕ),
      Z.card*Z.card ≤ K*K*n →
      (∀ m ≤ n, m ∉ Z → ∀ i, (colorHits n a χ m i).length ≤ 2) →
      C * n ≤ 1000000000 * (holes n a).length := by
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_pairCount_precise,
    eventually_same_precise k hk, half_joint, eventually_capacity_precise,
    eventual_weighted_bound K 100000000 (2*k) 2 (4*k)] with n hn hp hs hj hm hw a χ Z hz h
  let Y := Z.filter (fun m => m ≤ n)
  have hY : ∀ m ∈ Y, m ≤ n := fun _ h => (mem_filter.mp h).2
  have hy : Y.card ≤ Z.card := card_filter_le _ _
  have hout : ∀ m ≤ n, m ∉ Y → ∀ i, (colorHits n a χ m i).length ≤ 2 :=
    fun m hmn hmy => h m hmn (fun hmz => hmy (mem_filter.mpr ⟨hmz,hmn⟩))
  have hb := hw a Y (weight n a χ) hY ((Nat.mul_le_mul hy hy).trans hz)
    (weight_global hk n a χ) (fun m hmn hmy => weight_local hk hn a χ m (hout m hmn hmy))
  rw [weight_sum] at hb
  exact combine hk hc (hp a) (hs a χ) (hj a) hm hb

/-- El color de cada primo pequeño codifica un centro por el que pasa su clase. -/
theorem choose_colors (hk : 0 < k) {n : ℕ} {a : ℕ → ℕ} {B : Finset ℕ}
    (hc : B.card ≤ k) (hb : ∀ b ∈ B, b ≤ n) (ha : Located n a B) :
    ∃ χ : ℕ → Fin k, ∀ m ≤ n, m ∉ B → ∀ i, (colorHits n a χ m i).length ≤ 2 := by
  obtain ⟨f⟩ : Nonempty (↥B ↪ Fin k) :=
    Function.Embedding.nonempty_of_card_le (by simpa using hc)
  have pick : ∀ p : ℕ, ∃ i : Fin k, Admissible n p → p*p ≤ n →
      ∃ b : ↥B, f b = i ∧ a p % p = b.val % p := by
    intro p
    by_cases h : Admissible n p ∧ p*p ≤ n
    · obtain ⟨b,hb',he⟩ := ha p h.1 h.2
      exact ⟨f ⟨b,hb'⟩,fun _ _ => ⟨⟨b,hb'⟩,rfl,he⟩⟩
    · exact ⟨⟨0,hk⟩,fun h' h'' => (h ⟨h',h''⟩).elim⟩
  choose χ hχ using pick
  refine ⟨χ,?_⟩
  intro m hm hz i
  have nd : (colorHits n a χ m i).Nodup := (smallHits_nodup n a m).filter _
  rw [← List.toFinset_card_of_nodup nd]
  let S := (colorHits n a χ m i).toFinset
  have color : ∀ p ∈ S, Admissible n p ∧ ∃ b : ↥B, f b = i ∧ b.val % p = m % p := by
    intro p hp
    obtain ⟨h,hi⟩ := List.mem_filter.mp (List.mem_toFinset.mp hp)
    obtain ⟨⟨had,he⟩,hle⟩ := (mem_smallHits n a m p).mp h
    obtain ⟨b,hf,he'⟩ := hχ p had hle
    exact ⟨had,b,hf.trans (of_decide_eq_true hi),he'.symm.trans he⟩
  change S.card ≤ 2
  rcases S.eq_empty_or_nonempty with h | ⟨p,hp⟩
  · simp [h]
  obtain ⟨b,hf,_⟩ := (color p hp).2
  refine Centers.one_center (hb b b.property) hm (fun e => hz (e.symm ▸ b.property)) ?_
  intro q hq
  obtain ⟨had,c,hc',he'⟩ := color q hq
  have eq := f.injective (hc'.trans hf.symm)
  exact ⟨had,eq ▸ he'⟩

/-- La condición de centros solo afecta a los primos pequeños. -/
theorem eventual_holes_centers (k C : ℕ) (hk : 0 < k) (hc : Margin k C) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ k →
      (∀ b ∈ B, b ≤ n) → Located n a B → C*n ≤ 1000000000 * (holes n a).length := by
  filter_upwards [eventually_ge_atTop (1:ℕ), eventual_holes_colors k k C hk hc] with n hn h a B hz hb ha
  obtain ⟨χ,hχ⟩ := choose_colors hk hz hb ha
  exact h a χ B ((Nat.mul_le_mul hz hz).trans (Nat.le_mul_of_pos_right _ hn)) hχ

/-- El mismo margen se conserva como coste de apartarse de los centros
    en una cobertura completa. -/
theorem eventual_cost_centers (k C : ℕ) (hk : 0 < k) (hc : Margin k C) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ) (ps : List ℕ), B.Nonempty →
      B.card ≤ k → (∀ b ∈ B, b ≤ n) → Covers n a →
      (∀ p : ℕ, Admissible n p → p*p ≤ n → (∀ b ∈ B, a p % p ≠ b % p) → p ∈ ps) →
      C*n ≤ 1000000000 * exceptionCost n ps := by
  filter_upwards [eventual_holes_centers k C hk hc] with n h a B ps hne hz hb ha hex
  obtain ⟨a',hr,hu⟩ := move_to_centers hne ha hex
  exact (h a' B hz hb hr).trans (Nat.mul_le_mul_left _ hu)

theorem eventual_one_color (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 1) (Z : Finset ℕ),
      Z.card*Z.card ≤ K*K*n →
      (∀ m ≤ n, m ∉ Z → ∀ i, (colorHits n a χ m i).length ≤ 2) →
      54331193 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_colors 1 K 54331193 (by decide) (by unfold Margin; decide)

theorem eventual_one_center :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 1 →
      (∀ b ∈ B, b ≤ n) → Located n a B → 54331193 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_centers 1 54331193 (by decide) (by unfold Margin; decide)

theorem eventual_two_colors (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 2) (Z : Finset ℕ),
      Z.card*Z.card ≤ K*K*n →
      (∀ m ≤ n, m ∉ Z → ∀ i, (colorHits n a χ m i).length ≤ 2) →
      23084647 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_colors 2 K 23084647 (by decide) (by unfold Margin; decide)

theorem eventual_two_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 2 →
      (∀ b ∈ B, b ≤ n) → Located n a B → 23084647 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_centers 2 23084647 (by decide) (by unfold Margin; decide)

theorem eventual_three_colors (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 3) (Z : Finset ℕ),
      Z.card*Z.card ≤ K*K*n →
      (∀ m ≤ n, m ∉ Z → ∀ i, (colorHits n a χ m i).length ≤ 2) →
      9671495 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_colors 3 K 9671495 (by decide) (by unfold Margin; decide)

theorem eventual_three_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 3 →
      (∀ b ∈ B, b ≤ n) → Located n a B → 9671495 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_centers 3 9671495 (by decide) (by unfold Margin; decide)

theorem eventual_four_colors (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4) (Z : Finset ℕ),
      Z.card*Z.card ≤ K*K*n →
      (∀ m ≤ n, m ∉ Z → ∀ i, (colorHits n a χ m i).length ≤ 2) →
      2402862 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_colors 4 K 2402862 (by decide) (by unfold Margin; decide)

theorem eventual_four_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 4 →
      (∀ b ∈ B, b ≤ n) → Located n a B → 2402862 * n ≤ 1000000000 * (holes n a).length :=
  eventual_holes_centers 4 2402862 (by decide) (by unfold Margin; decide)

#print axioms local_cost
#print axioms weight_local
#print axioms eventual_holes_colors
#print axioms eventual_holes_centers
#print axioms eventual_cost_centers
#print axioms eventual_one_color
#print axioms eventual_one_center
#print axioms eventual_two_colors
#print axioms eventual_two_centers
#print axioms eventual_three_colors
#print axioms eventual_three_centers
#print axioms eventual_four_colors
#print axioms eventual_four_centers

end Erdos688.FewColors
