import ForecastRent

/-!
# Precios de pruebas con plazo

El libro admite pruebas con signos y plazos distintos. El precio de una
prueba solo resulta pertinente hasta el turno indicado. El parámetro base
es la aportación inicial de esa prueba. Las entradas miden subconjuntos de
las posiciones libres de la partida en curso.
-/
namespace Erdos688.Forecast
open Finset Proposal

abbrev Ticket := ℕ × Pool

structure Book where
  tests : Finset Ticket
  stop : Ticket → ℕ
  start : Ticket → ℝ
  scale : Ticket → ℝ
  reverse : Ticket → Prop
  value : Ticket → ℕ → Pool → ℝ
  δ : ℝ
  rentRate : ℝ

namespace Book
open scoped Classical

variable (b : Book) (p : Play) {i : ℕ} {j : Ticket}

noncomputable def rate (j : Ticket) (i : ℕ) (U : Pool) :=
  if b.reverse j then -b.value j i U else b.value j i U

noncomputable def gain (j : Ticket) (i : ℕ) :=
  b.rate j i (p.A i) - b.rate j i (p.B i)

noncomputable def price (j : Ticket) (i : ℕ) :=
  b.start j * ∏ d ∈ range i, (1+b.δ*b.gain p j d/b.scale j)

def active (i : ℕ) := b.tests.filter fun j => i ≤ b.stop j

noncomputable def total (i : ℕ) :=
  b.rentRate * p.rent i + ∑ j ∈ b.active i, b.price p j i

noncomputable def score (i : ℕ) (U : Pool) :=
  b.rentRate * (∑ x ∈ U, p.coin i x) +
  ∑ j ∈ b.active (i+1), b.price p j i * (b.δ * b.rate j i U / b.scale j)

def Chooses : Prop := ∀ i < p.k,
  b.score p i (p.V i ∩ p.Q i) ≤ b.score p i (p.V i ∩ p.R i)

structure Admissible : Prop where
  positive : 0 < b.δ
  small : b.δ ≤ 1/2
  rent : 0 ≤ b.rentRate
  init : ∀ j ∈ b.tests, 0 < b.start j
  denom : ∀ j ∈ b.tests, 0 < b.scale j
  limit : ∀ j ∈ b.tests, b.stop j ≤ p.k
  guess : ∀ j ∈ b.tests, ∀ i < b.stop j, b.value j i (p.A i) ∈ Set.Icc (0:ℝ) (b.scale j)
  truth : ∀ j ∈ b.tests, ∀ i < b.stop j, b.value j i (p.B i) ∈ Set.Icc (0:ℝ) (b.scale j)

theorem signed (j : Ticket) :
    (∀ i, b.gain p j i = b.value j i (p.A i) - b.value j i (p.B i)) ∨
    (∀ i, b.gain p j i = b.value j i (p.B i) - b.value j i (p.A i)) := by
  by_cases h : b.reverse j
  · right
    intro i
    simp only [gain,rate,h,↓reduceIte]
    ring
  left
  intro i
  simp [gain,rate,h]

theorem price_zero (j : Ticket) : b.price p j 0 = b.start j := by simp [price]

theorem price_succ (j : Ticket) (i : ℕ) :
    b.price p j (i+1) = b.price p j i * (1+b.δ*b.gain p j i/b.scale j) := by
  rw [price,price,prod_range_succ,mul_assoc]

theorem price_pos (ha : b.Admissible p) (hj : j ∈ b.tests) (hi : i ≤ b.stop j) :
    0 < b.price p j i := by
  refine mul_pos (ha.init j hj) (prod_pos fun d hd => ?_)
  have hl := lt_of_lt_of_le (mem_range.mp hd) hi
  obtain ⟨hl1,hl2⟩ := ha.guess j hj d hl
  obtain ⟨hr1,hr2⟩ := ha.truth j hj d hl
  have hs := (b.signed p j).imp (fun h => h d) (fun h => h d)
  have he := factor_lower (ha.denom j hj) (signed_lower hl1 hr2 hl2 hr1 hs)
    ha.positive ha.small
  linarith only [he]

theorem deletion (ha : b.Admissible p) (i : ℕ) :
    ∑ j ∈ b.active (i+1), b.price p j i ≤ ∑ j ∈ b.active i, b.price p j i := by
  apply sum_le_sum_of_subset_of_nonneg
  · intro j hj
    obtain ⟨hj,hl⟩ := mem_filter.mp hj
    exact mem_filter.mpr ⟨hj,(Nat.le_succ i).trans hl⟩
  intro j hj _
  obtain ⟨hj,hl⟩ := mem_filter.mp hj
  exact (b.price_pos p ha hj hl).le

theorem price_diff (j : Ticket) (i : ℕ) :
    b.price p j (i+1) - b.price p j i =
      b.price p j i * (b.δ * b.rate j i (p.A i) / b.scale j) -
      b.price p j i * (b.δ * b.rate j i (p.B i) / b.scale j) := by
  rw [price_succ,gain]
  ring

theorem comparison (hc : b.Chooses p) (hi : i < p.k) :
    b.score p i (p.A i) ≤ b.score p i (p.B i) := by
  by_cases he : p.Q i = p.R i
  · simp [Play.A,Play.B,he]
  simpa only [Play.A,Play.B,he,↓reduceIte] using hc i hi

theorem no_increase (hv : p.Valid) (ha : b.Admissible p) (hc : b.Chooses p) (hi : i < p.k) :
    b.total p (i+1) ≤ b.total p i := by
  have he := sum_congr (s₁ := b.active (i+1)) rfl (fun j _ => b.price_diff p j i)
  rw [sum_sub_distrib,sum_sub_distrib] at he
  have hg := b.comparison p hc hi
  unfold score at hg
  unfold total
  linarith only [he,hg,b.deletion p ha i,
    mul_le_mul_of_nonneg_left (p.rent_step hv hi) ha.rent]

theorem budget (hv : p.Valid) (ha : b.Admissible p) (hc : b.Chooses p) (hi : i ≤ p.k) :
    b.total p i ≤ b.rentRate * (p.X.card:ℝ) + ∑ j ∈ b.tests, b.start j := by
  induction i with
  | zero => simp [total,active,price_zero,Play.rent_zero]
  | succ i ih => exact (b.no_increase p hv ha hc hi).trans (ih (Nat.le_of_succ_le hi))

#print axioms price_pos
#print axioms budget
end Book
end Erdos688.Forecast
