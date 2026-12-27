import ProposalBudget

/-!
# Puntuación verdadera y precio de mantener una familia bajo el umbral

La puntuación se almacena multiplicada por el peso del primo. La hipótesis
sobre el muestreo es agregada y la cota usa exactamente una vez el coste
de las incidencias de la segunda familia en la unión de la primera.
-/
namespace Erdos688.Proposal
open Finset

noncomputable def credit (w : Weight) (A : Pool) (R Z : Rows) (c : Weight)
    (b n : ℝ) (p : ℕ) :=
  (((fresh A R p).card:ℝ) - measured A R Z c p) / n - w p * fee w A b p

structure Stage (A B : Pool) (R Z : Rows) (w c : Weight) (b n e u : ℝ) : Prop where
  disjoint : Disjoint A B
  pos : 0 < n
  sampling : ∑ p ∈ A, measured A R Z c p ≤ overlap A B R + e
  scale : ∀ p ∈ A, 0 ≤ c p
  weight : ∀ p ∈ A, 0 ≤ w p
  massUpper : b ≤ mass w A + u
  cells : ∀ p ∈ A, n * w p - 1 ≤ ((R p).card:ℝ)

variable {A B F : Pool} {R Z : Rows} {w c : Weight} {b n e u d : ℝ}

theorem Stage.rows (h : Stage A B R Z w c b n e u) (hf : F ⊆ A) :
    n * mass w F - F.card ≤ ∑ p ∈ F, ((R p).card:ℝ) := by
  have hb := sum_le_sum (s:=F) (fun p hp => h.cells p (hf hp))
  simpa [sum_sub_distrib,← mul_sum,mass] using hb

noncomputable def toll (R : Rows) (A B F : Pool) (w : Weight) (n e u : ℝ) :=
  (waste (A ∪ B) R + e + F.card) / n + diag w F / 2 +
    mass w F * (mass w A - mass w F + u)

theorem Stage.charge (h : Stage A B R Z w c b n e u) (hf : F ⊆ A) :
    mass w F - mass w F ^ 2 / 2 - toll R A B F w n e u ≤
      ∑ p ∈ F, credit w A R Z c b n p := by
  have h₁ := budget hf h.disjoint h.scale h.sampling
  have h₂ : mass w F - (waste (A ∪ B) R + e + F.card) / n ≤
      (∑ p ∈ F, (((fresh A R p).card:ℝ) - measured A R Z c p)) / n := by
    rw [sub_le_iff_le_add, ← add_div, le_div_iff₀ h.pos]
    linarith only [h.rows hf,h₁]
  have h₃ := fee_total hf h.weight h.massUpper
  unfold credit toll
  rw [sum_sub_distrib, ← sum_div]
  linarith only [h₂,h₃]

theorem Stage.low (h : Stage A B R Z w c b n e u) (hf : F ⊆ A)
    (hd : ∀ p ∈ F, credit w A R Z c b n p ≤ d * w p) :
    (1-d) * mass w F - mass w F ^ 2 / 2 ≤ toll R A B F w n e u := by
  have he : ∑ p ∈ F, credit w A R Z c b n p ≤ d * mass w F := by
    rw [mass,mul_sum]
    exact sum_le_sum hd
  linarith only [h.charge hf,he]

theorem low_cap {r y d t : ℝ} (h : (1-d)*r-r^2/2 ≤ t)
    (hy : t < (1-d)*y-y^2/2) (hr : r ≤ 1-d) : r < y := by
  by_contra! hge
  have hp := mul_nonneg (sub_nonneg.mpr hge) (show 0 ≤ 2*(1-d)-r-y by linarith)
  nlinarith only [hp,h,hy]

#print axioms Stage.charge
#print axioms Stage.low
#print axioms low_cap
end Erdos688.Proposal
