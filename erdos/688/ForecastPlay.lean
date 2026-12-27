import ForecastLog

/-!
# Posiciones activas y actualizaciones de la regla

Un recorrido tiene k turnos, numerados desde cero. R es la respuesta real
y Q es la propuesta. Aquí solo se pide que en un fallo ambas sean disjuntas.
-/
namespace Erdos688.Forecast
open Finset Proposal

structure Play where
  X : Pool
  k : ℕ
  R : Rows
  Q : Rows

def mark (U : Pool) (x : ℕ) : ℝ := if x ∈ U then 1 else 0

theorem marked (U T : Pool) :
    ∑ x ∈ T, mark U x = ((T ∩ U).card:ℝ) := by
  simp [mark,sum_ite_mem]

namespace Play

def Valid (p : Play) : Prop :=
  ∀ i < p.k, p.R i ⊆ p.X ∧ (p.Q i = p.R i ∨ Disjoint (p.Q i) (p.R i))

def V (p : Play) (i : ℕ) := p.X \ (range i).biUnion p.R
def A (p : Play) (i : ℕ) := if p.Q i = p.R i then ∅ else p.V i ∩ p.Q i
def B (p : Play) (i : ℕ) := if p.Q i = p.R i then ∅ else p.V i ∩ p.R i
def bad (p : Play) := (range p.k).filter fun i => p.Q i ≠ p.R i
noncomputable def M (p : Play) (i x : ℕ) :=
  ∑ j ∈ range i, (mark (p.B j) x - mark (p.A j) x)

variable (p : Play) {i j x : ℕ}

theorem V_zero : p.V 0 = p.X := by simp [V]
theorem V_sub (i : ℕ) : p.V i ⊆ p.X := sdiff_subset

theorem V_succ (i : ℕ) : p.V (i+1) = p.V i \ p.R i := by
  ext x
  simp only [V,range_add_one,biUnion_insert,mem_sdiff,mem_union]
  tauto

theorem V_decr (h : i ≤ j) : p.V j ⊆ p.V i := by
  intro x hx
  obtain ⟨hx,hn⟩ := mem_sdiff.mp hx
  refine mem_sdiff.mpr ⟨hx,fun ht => hn ?_⟩
  obtain ⟨d,hd,hx⟩ := mem_biUnion.mp ht
  exact mem_biUnion.mpr ⟨d,mem_range.mpr (lt_of_lt_of_le (mem_range.mp hd) h),hx⟩

theorem sub_A (i : ℕ) : p.A i ⊆ p.V i ∩ p.Q i := by
  unfold A
  split <;> simp

theorem sub_B (i : ℕ) : p.B i ⊆ p.V i ∩ p.R i := by
  unfold B
  split <;> simp

theorem A_future (hv : p.Valid) (hi : i < p.k) : p.A i ⊆ p.V (i+1) := by
  rw [V_succ]
  intro x hx
  obtain ⟨hxv,hxq⟩ := mem_inter.mp (p.sub_A i hx)
  rcases (hv i hi).2 with he|hd
  · simp [A, he] at hx
  exact mem_sdiff.mpr ⟨hxv,disjoint_left.mp hd hxq⟩

theorem new_eq (hv : p.Valid) (hi : i < p.k) :
    p.V i ∩ p.R i = fresh (range p.k) p.R i := by
  have he : (range p.k).filter (· < i) = range i := by
    ext d
    simp only [mem_filter,mem_range,and_iff_right_iff_imp]
    exact fun h => h.trans hi
  rw [fresh,early,he,V]
  ext x
  simp only [mem_inter,mem_sdiff]
  exact ⟨fun h => ⟨h.2,h.1.2⟩,fun h => ⟨⟨(hv i hi).1 h.1,h.2⟩,h.1⟩⟩

theorem B_pairwise (p : Play) (l : ℕ) :
    (↑(range l) : Set ℕ).PairwiseDisjoint p.B := by
  have h (i j : ℕ) (hl : i < j) : Disjoint (p.B i) (p.B j) := by
    refine disjoint_left.mpr fun x hx hy => ?_
    have hm := (mem_inter.mp (p.sub_B i hx)).2
    have hn := (mem_inter.mp (p.sub_B j hy)).1
    exact (mem_sdiff.mp hn).2 (mem_biUnion.mpr ⟨i,mem_range.mpr hl,hm⟩)
  intro i _ j _ he
  rcases he.lt_or_gt with hl|hl
  · exact h i j hl
  · exact (h j i hl).symm

theorem B_total (p : Play) (l : ℕ) (T : Pool) :
    ∑ i ∈ range l, (((T ∩ p.B i).card):ℝ) ≤ (T.card : ℝ) := by
  have hd : (↑(range l) : Set ℕ).PairwiseDisjoint (fun i => T ∩ p.B i) :=
    fun i hi j hj hne => (p.B_pairwise l hi hj hne).mono inter_subset_right inter_subset_right
  rw [← Nat.cast_sum, ← card_biUnion hd]
  refine Nat.cast_le.mpr (card_le_card ?_)
  intro x hx
  obtain ⟨i,_,hx⟩ := mem_biUnion.mp hx
  exact (mem_inter.mp hx).1

theorem M_zero (x : ℕ) : p.M 0 x = 0 := by simp [M]

theorem M_succ (i x : ℕ) :
    p.M (i+1) x = p.M i x + (mark (p.B i) x - mark (p.A i) x) := by
  rw [M, M, sum_range_succ]

theorem M_stays (h : x ∉ p.V i) (hle : i ≤ j) : p.M j x = p.M i x := by
  induction j, hle using Nat.le_induction with
  | base => rfl
  | succ j hj ih =>
    have hv : x ∉ p.V j := fun hx => h (p.V_decr hj hx)
    have ha : x ∉ p.A j := fun hx => hv (mem_inter.mp (p.sub_A j hx)).1
    have hb : x ∉ p.B j := fun hx => hv (mem_inter.mp (p.sub_B j hx)).1
    simp only [M_succ,ih,mark,ha,hb,↓reduceIte,sub_zero,add_zero]

theorem M_active (hx : x ∈ p.V i) : p.M i x ≤ 0 := by
  apply sum_nonpos
  intro j hj
  have hb : x ∉ p.B j :=
    fun h => (mem_sdiff.mp hx).2 (mem_biUnion.mpr ⟨j,hj,(mem_inter.mp (p.sub_B j h)).2⟩)
  apply sub_nonpos.mpr
  simp only [mark,hb,↓reduceIte]
  split <;> norm_num

theorem M_le (i x : ℕ) : p.M i x ≤ 1 := by
  induction i with
  | zero => simp [M_zero]
  | succ i ih =>
    by_cases h : x ∈ p.V i
    · have he := p.M_active h
      rw [M_succ,mark,mark]
      split <;> split <;> linarith
    rw [p.M_stays h (Nat.le_succ i)]
    exact ih

theorem M_sum (i : ℕ) (T : Pool) :
    ∑ x ∈ T, p.M i x =
      ∑ j ∈ range i, (((T ∩ p.B j).card:ℝ) - (T ∩ p.A j).card) := by
  unfold M
  rw [sum_comm]
  exact sum_congr rfl fun j _ => by rw [sum_sub_distrib,marked,marked]

#print axioms B_total
#print axioms M_sum
end Play
end Erdos688.Forecast
