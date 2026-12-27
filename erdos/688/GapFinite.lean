import GapShift
import GapBudget

/-!
# Certificado finito de una pérdida en el exponente

Solo se necesita contar módulos para acotar los pesos y limitar el
precio de las clases que se añaden al bajar el corte.
-/

namespace Erdos688.Gap
open Finset Sync Bands Fractional

theorem weight_cap {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p)
    {w M : ℕ → ℝ} (hc : Certificate P X 1 w M)
    {b : ℝ} (hb : 1 ≤ (P.card:ℝ) * b) :
    ∀ i ∈ X, w i ≤ b := by
  intro i hi
  by_contra! h
  exact (cap_by_size pos hc hi).not_ge (hb.trans
    (mul_le_mul_of_nonneg_left h.le (Nat.cast_nonneg _)))

theorem critical_holes {n h : ℕ} (hn : 1 < n) (hh : 1 ≤ h)
    {S : Finset ℕ} (hs : ∀ p ∈ S, PrimeBridge.Admissible n p)
    (sub : S ⊆ band n (exponent n) 1) {b κ H : ℝ}
    (hb : 0 ≤ b) (hsize : 1 ≤ ((band n (exponent n) 1).card:ℝ) * b)
    (hk : 0 < κ)
    (hround : (S.card:ℝ)^2 ≤ h * (weight S * weight S - Sync.diag S - κ))
    (hcost : b * (h + H) * (b * (S.card:ℝ)^3 + 2*κ) ≤ κ^2) :
    ∀ a : ℕ → ℕ, H < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  intro a
  obtain ⟨w,M,hc⟩ := critical_certificate hn
  have pos := modules_pos n (exponent n)
  have he := finite_shift a hh hs sub pos hc (weight_cap pos hc hsize) hb hk hround
  by_contra! hle
  apply he.not_ge
  refine le_trans ?_ hcost
  gcongr

theorem pass_holes {n : ℕ} (hn : 1 ≤ n) {c d H L : ℝ} (hcd : c ≤ d) (hd : d ≤ 1)
    (hh : ∀ a : ℕ → ℕ, H < ((holes n (band n d 1) a).card:ℝ))
    (hb : L + 2 * (n:ℝ) * ((n:ℝ)^(d-c) - 1 + (n:ℝ)^(-c)) ≤ H) :
    ∀ e : ℝ, c ≤ e → ∀ a : ℕ → ℕ, L < ((holes n (band n e 1) a).card:ℝ) := by
  intro e hce a
  have h := (hb.trans_lt (hh a)).trans_le (slice_cost hn hcd hd a)
  exact (lt_of_add_lt_add_right h).trans_le (Nat.cast_le.mpr
    (card_le_card (subset_holes n (band_inside hn hce le_rfl) a)))

theorem integer_upper {n : ℕ} (hn : 1 ≤ n) {c L : ℝ} (hc : 0 ≤ c) (hl : 0 ≤ L)
    (hh : ∀ a : ℕ → ℕ, L < ((holes n (band n c 1) a).card:ℝ)) :
    epsilonFunction n ≤ c := by
  apply sup_le_of_no_cover hn hc
  intro he
  obtain ⟨a,ha⟩ := integer_empty he
  have hh' := hl.trans_lt (hh a)
  simp [ha] at hh'

#print axioms weight_cap
#print axioms critical_holes
#print axioms pass_holes
#print axioms integer_upper

end Erdos688.Gap
