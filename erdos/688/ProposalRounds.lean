import ProposalScore
import ProposalFalse

/-!
# El umbral tras varias etapas y las propuestas erradas

La masa final se estima eligiendo una etapa de descenso pequeño.
Los primos que ya salieron de las etapas solo pueden dar un error
si el competidor falso supera el umbral en alguna puntuación.
-/
namespace Erdos688.Proposal
open Finset

theorem slow_step {m : ℕ → ℝ} {k : ℕ} {u : ℝ} (hk : 0 < k)
    (hu : m 0 ≤ k*u) (hm : 0 ≤ m k) :
    ∃ i < k, m i - m (i+1) ≤ u := by
  have ha : (∑ i ∈ range k, (m i - m (i+1))) ≤ ∑ _i ∈ range k, u := by
    rw [sum_range_sub',sum_const,nsmul_eq_mul]
    rw [card_range]
    linarith only [hu,hm]
  obtain ⟨i,hi,he⟩ := exists_le_of_sum_le (nonempty_range_iff.mpr hk.ne') ha
  exact ⟨i,mem_range.mp hi,he⟩

structure Rounds (w : Weight) (R A B : Rows) (Z : ℕ → Rows) (c : ℕ → Weight)
    (b : Weight) (k : ℕ) (n e u d : ℝ) : Prop where
  step : ∀ i < k, Stage (A i) (B i) R (Z i) w (c i) (b i) n e u
  update : ∀ i < k, A (i+1) = (A i).filter
    (fun p => credit w (A i) R (Z i) (c i) (b i) n p ≤ d * w p)

variable {w : Weight} {R A B : Rows} {Z : ℕ → Rows} {c : ℕ → Weight}
    {b : Weight} {k : ℕ} {n e u d : ℝ}

theorem Rounds.sub (h : Rounds w R A B Z c b k n e u d) {i : ℕ} (hi : i < k) :
    A (i+1) ⊆ A i := by
  rw [h.update i hi]
  exact filter_subset _ _

theorem Rounds.mono (h : Rounds w R A B Z c b k n e u d)
    {i j : ℕ} (hij : i ≤ j) (hj : j ≤ k) : mass w (A j) ≤ mass w (A i) := by
  induction j, hij using Nat.le_induction with
  | base => exact le_rfl
  | succ j _ ih =>
    have hjk : j < k := hj
    exact (sum_le_sum_of_subset_of_nonneg (h.sub hjk)
      fun p hp _ => (h.step j hjk).weight p hp).trans (ih hjk.le)

theorem Rounds.low (h : Rounds w R A B Z c b k n e u d) {i : ℕ} (hi : i < k) :
    (1-d)*mass w (A (i+1)) - mass w (A (i+1))^2/2 ≤
      toll R (A i) (B i) (A (i+1)) w n e u := by
  refine (h.step i hi).low (h.sub hi) fun p hp => ?_
  rw [h.update i hi] at hp
  exact (mem_filter.mp hp).2

theorem Rounds.bound (h : Rounds w R A B Z c b k n e u d)
    {a t y : ℝ} (hk : 0 < k) (hm : mass w (A 0) ≤ k*a)
    (hd : mass w (A 0) ≤ 1 - d)
    (ht : ∀ i < k, mass w (A i) - mass w (A (i+1)) ≤ a →
      toll R (A i) (B i) (A (i+1)) w n e u ≤ t)
    (hy : t < (1-d)*y-y^2/2) : mass w (A k) < y := by
  have hw : 0 ≤ mass w (A k) := by
    obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
    exact sum_nonneg fun p hp => (h.step j (Nat.lt_succ_self _)).weight p
      (h.sub (Nat.lt_succ_self _) hp)
  obtain ⟨i,hi,ha⟩ := slow_step (m:=fun i => mass w (A i)) hk hm hw
  have hb := (h.low hi).trans (ht i hi ha)
  exact lt_of_le_of_lt (h.mono (Nat.succ_le_of_lt hi) le_rfl)
    (low_cap hb hy ((h.mono (Nat.zero_le _) hi).trans hd))

/-- Los parámetros de la segunda fila de B-80, con márgenes explícitos
para las dos cotas cuadráticas y sus redondeos finitos. -/
theorem numerical {r t x : ℝ}
    (hr : r ≤ 34/100) (hl : (1-3/100)*r-r^2/2 ≤ 2167126/100000000)
    (hx : (299999/10000000)*t ≤ x)
    (hc : x^2 ≤ (20001/1000000000)*(x+t^2+1/100000000000)) :
    r + t < 23287/1000000 := by
  have h₁ : r < 2260495/100000000 := low_cap hl (by norm_num) (by linarith)
  have h₂ : t < 68204/100000000 := false_cap (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) hx hc
  linarith

#print axioms Rounds.bound
#print axioms numerical
end Erdos688.Proposal
