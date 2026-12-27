import UpperWitnessDeal
import WeightedBalance
import BandLoss

/-!
# Precio de los primos exteriores y peso de los huecos

Cada repetición cuesta al menos m. Guardamos el peso de los huecos
hasta aplicar la cota superior por las fibras de los testigos.
-/

namespace Erdos688.Witness
open Finset Repair Redundancy Weighted Energy

structure Prices (n : ℕ) (R : Finset ℕ) (w M : ℕ → ℝ) (m : ℝ) : Prop where
  nonneg : 0 ≤ m
  bounds : ∀ i ∈ Icc 1 n, m ≤ w i ∧ w i ≤ 1
  pos : ∀ p ∈ R, 0 < p
  cap : ∀ p ∈ R, ∀ r ∈ range p, row (Icc 1 n) w p r ≤ M p

/-- Al grupo T se le presupuesta un punto por primo. -/
noncomputable def saving (n : ℕ) (P T : Finset ℕ) (w M : ℕ → ℝ) : ℝ :=
  (∑ i ∈ Icc 1 n, w i) - ((∑ p ∈ P \ T, M p) + T.card)

variable {n : ℕ} {R P T D : Finset ℕ} {w M : ℕ → ℝ} {m : ℝ}

/-- Una cota no negativa para progresiones de paso p sirve para cada clase,
incluida la clase vacía. La longitud de la progresión es k+1. -/
theorem progression_price {p : ℕ} (hp : 0 < p) (h₀ : 0 ≤ M p)
    (h : ∀ i ∈ Icc 1 n, ∀ k : ℕ, i + k*p ≤ n → (∑ j ∈ range (k+1), w (i+j*p)) ≤ M p)
    (r : ℕ) : row (Icc 1 n) w p r ≤ M p := by
  let S := (Icc 1 n).filter fun i => i % p = r
  rw [row, ← sum_filter]
  change ∑ i ∈ S, w i ≤ M p
  rcases S.eq_empty_or_nonempty with he|he
  · rwa [he,sum_empty]
  let i := S.min' he
  let k := (n-i)/p
  have hi : i ∈ S := min'_mem S he
  obtain ⟨hb,hr⟩ := mem_filter.mp hi
  obtain ⟨hl,hu⟩ := mem_Icc.mp hb
  have hk : k*p ≤ n-i := Nat.div_mul_le_self _ _
  have hs : S = (range (k+1)).image (fun j => i+j*p) := by
    ext y
    constructor
    · intro hy
      have hyi : i ≤ y := min'_le S y hy
      have hyn := (mem_Icc.mp (mem_filter.mp hy).1).2
      have hd := (Nat.modEq_iff_dvd' hyi).mp (hr.trans (mem_filter.mp hy).2.symm)
      obtain ⟨j,hj⟩ := hd
      rw [mul_comm] at hj
      exact mem_image.mpr ⟨j,mem_range.mpr (Nat.lt_succ_of_le
        ((Nat.le_div_iff_mul_le hp).mpr (by omega))),by omega⟩
    · intro hy
      obtain ⟨j,hj,rfl⟩ := mem_image.mp hy
      have := (Nat.mul_le_mul_right p (Nat.le_of_lt_succ (mem_range.mp hj))).trans hk
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega,by omega⟩,by rwa [Nat.add_mul_mod_self_right]⟩
  have hinj : Set.InjOn (fun j => i+j*p) ↑(range (k+1)) :=
    fun _ _ _ _ heq => Nat.eq_of_mul_eq_mul_right hp (Nat.add_left_cancel heq)
  rw [hs,sum_image hinj]
  exact h i hb k (by omega)

theorem weight_le_card (hd : D ⊆ Icc 1 n) (hw : ∀ i ∈ Icc 1 n, w i ≤ 1) :
    ∑ i ∈ D, w i ≤ (D.card : ℝ) := by
  calc
    _ ≤ ∑ _i ∈ D, (1 : ℝ) := sum_le_sum fun i hi => hw i (hd hi)
    _ = _ := by simp

theorem single_degree (R : Finset ℕ) (a : ℕ → ℕ) (i : ℕ) :
    load R (single a) i = (degree R a i : ℝ) := by
  simp only [load, single, degree, card_filter, Nat.cast_sum, Nat.cast_ite,
    Nat.cast_zero, Nat.cast_one, eq_comm]

theorem no_hit (R : Finset ℕ) (a : ℕ → ℕ) (i : ℕ) :
    ¬ Hit R a i ↔ degree R a i = 0 := by
  simp only [Hit, degree, card_eq_zero, filter_eq_empty_iff, not_exists, not_and]

theorem repeat_cost (d : ℕ) {v : ℝ} (h : m ≤ v) :
    v + m * (↑(d-1) : ℝ) ≤ v * d + (if d = 0 then v else 0) := by
  cases d with
  | zero => simp
  | succ d =>
    simp only [Nat.succ_sub_one, Nat.cast_succ, Nat.succ_ne_zero, ite_false]
    linarith only [mul_le_mul_of_nonneg_right h (Nat.cast_nonneg (α := ℝ) d)]

theorem price_weight (a : ℕ → ℕ) (h : Prices n R w M m) :
    (∑ i ∈ Icc 1 n, w i) + m * lost n R a ≤
      (∑ p ∈ R, M p) + ∑ i ∈ missed (Icc 1 n) R a, w i := by
  classical
  have hi : (List.range' 1 n).toFinset = Icc 1 n := by
    ext x
    simp only [List.mem_toFinset, List.mem_range'_1, mem_Icc]
    omega
  have hh := sum_price (single_valid a h.pos) h.cap
  simp only [single_degree] at hh
  refine le_trans ?_ (add_le_add_left hh _)
  simp only [lost, hi, Nat.cast_sum, mul_sum, missed, sum_filter, no_hit,
    ← sum_add_distrib]
  exact sum_le_sum fun i hx => repeat_cost _ (h.bounds i hx).1

/-- La primera desigualdad de B-222, aún con la masa real de los huecos. -/
theorem before (a : ℕ → ℕ) (h : Prices n (P \ T) w M m) :
    (T.card : ℝ) + saving n P T w M + m * lost n (P \ T) a ≤
      ∑ i ∈ holes n P T a, w i := by
  unfold saving holes
  linarith only [price_weight a h]

theorem before_card (a : ℕ → ℕ) (h : Prices n (P \ T) w M m) :
    (T.card : ℝ) + saving n P T w M + m * lost n (P \ T) a ≤
      (holes n P T a).card :=
  (before a h).trans (weight_le_card holes_subset fun i hi => (h.bounds i hi).2)

#print axioms progression_price
#print axioms weight_le_card
#print axioms single_degree
#print axioms no_hit
#print axioms repeat_cost
#print axioms price_weight
#print axioms before
#print axioms before_card
end Erdos688.Witness
