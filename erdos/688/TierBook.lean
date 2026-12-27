import TierMass

/-!
# Un presupuesto compartido por los niveles y las filas

Las fichas de fila vencen justo antes del turno de la fila. Las fichas
de nivel tienen todas el mismo plazo final y el signo opuesto.
-/
namespace Erdos688.Forecast.Menu
open Finset Proposal Tier

def tokens (X : Pool) (k J : ℕ) : Finset Ticket :=
  (Icc 1 J).image (fun j => (k+j,X))

noncomputable def tiered (d : Menu) (X : Pool) (k J : ℕ) (p : Play) : Book where
  tests := d.cells k ∪ tokens X k J
  stop u := min k u.1
  start u := if u.1 < k then 1/(X.card:ℝ)^2 else 1/J
  scale u := if u.1 < k then 2^J * d.m u.1 else 2^(u.1-k) * d.peak
  reverse u := k ≤ u.1
  value u i U := if u.1 < k then p.points (v J) i (u.2 ∩ U)
    else p.points (change (u.1-k)) i U
  δ := d.δ
  rentRate := 0

variable (d : Menu) (p : Play) {J : ℕ}

theorem token_high {u : Ticket} {X : Pool} {k : ℕ} (ht : u ∈ tokens X k J) :
    k ≤ u.1 := by
  obtain ⟨j,_,rfl⟩ := mem_image.mp ht
  exact Nat.le_add_right k j

theorem token_count (X : Pool) (k J : ℕ) : (tokens X k J).card ≤ J := by
  refine card_image_le.trans ?_
  simp

theorem tiered_init (h : d.Legal p) (hj : 1 ≤ J) :
    ∑ u ∈ (d.tiered p.X p.k J p).tests, (d.tiered p.X p.k J p).start u ≤ 2 := by
  let b := d.tiered p.X p.k J p
  have hn : 0 < (p.X.card:ℝ)^2 := lt_of_lt_of_le zero_lt_one (d.n_sq p h)
  have hg : (0:ℝ) < J := Nat.cast_pos.mpr hj
  have hd : Disjoint (d.cells p.k) (tokens p.X p.k J) := by
    refine disjoint_left.mpr fun u hu ht => ?_
    exact (not_lt.mpr (token_high ht)) ((d.cell_iff _ _).mp hu).1
  have hr (u : Ticket) (hu : u ∈ d.cells p.k) :
      b.start u = 1/(p.X.card:ℝ)^2 :=
    ite_eq_left ((d.cell_iff _ _).mp hu).1
  have ht (u : Ticket) (hu : u ∈ tokens p.X p.k J) :
      b.start u = 1/(J:ℝ) :=
    ite_eq_right (not_lt.mpr (token_high hu))
  change ∑ u ∈ d.cells p.k ∪ tokens p.X p.k J, b.start u ≤ _
  rw [sum_union hd,sum_congr rfl hr,sum_congr rfl ht,sum_const,sum_const,
    nsmul_eq_mul,nsmul_eq_mul,mul_one_div,mul_one_div]
  have hc : ((d.cells p.k).card:ℝ) ≤ (p.X.card:ℝ)^2 := by exact_mod_cast d.cards p h
  have he : ((tokens p.X p.k J).card:ℝ) ≤ J := Nat.cast_le.mpr (token_count _ _ _)
  linarith only [(div_le_one hn).mpr hc,(div_le_one hg).mpr he]

theorem tiered_funded (h : d.Legal p) (hj : 1 ≤ J) (hn : J ≤ p.X.card) :
    (d.tiered p.X p.k J p).Funded p 2 ((p.X.card:ℝ)^2) := by
  have hl := d.n_sq p h
  have hg : 0 < (p.X.card:ℝ)^2 := lt_of_lt_of_le zero_lt_one hl
  have he : (0:ℝ) < J := Nat.cast_pos.mpr hj
  refine ⟨by norm_num,hg,one_le_mul_of_one_le_of_one_le (by norm_num) hl,?_,?_⟩
  · intro u _
    dsimp only [tiered]
    split
    · rw [mul_one_div,div_self hg.ne']
    rw [mul_one_div]
    refine (one_le_div he).mpr ((Nat.cast_le.mpr hn).trans ?_)
    rw [sq]
    exact le_mul_of_one_le_right (Nat.cast_nonneg _) (d.n_pos p h)
  change 0 * (p.X.card:ℝ) + _ ≤ _
  rw [zero_mul,zero_add]
  exact d.tiered_init p h hj

#print axioms tiered_init
#print axioms tiered_funded
end Erdos688.Forecast.Menu
