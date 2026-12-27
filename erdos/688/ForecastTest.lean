import ForecastLedger

/-!
# Probar una fila sin conocer cuándo se usará

El control tiene efecto para toda prueba y se aplica en su propio plazo.
Se usa una cota inicial común, sin suponer cotas para pasos intermedios.
-/
namespace Erdos688.Forecast.Book
open Finset Proposal

variable (b : Book) (p : Play) {K H : ℝ} {j : Ticket}

structure Funded (K H : ℝ) : Prop where
  positive : 0 < K
  unit : 0 < H
  high : 1 ≤ K*H
  stake : ∀ j ∈ b.tests, 1 ≤ H*b.start j
  initial : b.rentRate * (p.X.card:ℝ) + ∑ j ∈ b.tests, b.start j ≤ K

theorem rent_le (hv : p.Valid) (ha : b.Admissible p) (hc : b.Chooses p)
    (hf : b.Funded p K H) :
    b.rentRate * p.rent p.k ≤ K := by
  refine le_trans ?_ ((b.budget p hv ha hc le_rfl).trans hf.initial)
  refine le_add_of_nonneg_right (sum_nonneg fun j hj => ?_)
  obtain ⟨hj,hl⟩ := mem_filter.mp hj
  exact (b.price_pos p ha hj hl).le

theorem price_end (hv : p.Valid) (ha : b.Admissible p) (hc : b.Chooses p)
    (hf : b.Funded p K H) (hj : j ∈ b.tests) :
    b.price p j (b.stop j) ≤ K := by
  refine le_trans ?_ ((b.budget p hv ha hc (ha.limit j hj)).trans hf.initial)
  have he : 0 ≤ p.rent (b.stop j) := sum_nonneg fun x _ => (Real.exp_pos _).le
  refine le_trans ?_ (le_add_of_nonneg_left (mul_nonneg ha.rent he))
  have hm : j ∈ b.active (b.stop j) := mem_filter.mpr ⟨hj,le_rfl⟩
  apply single_le_sum (f := fun t => b.price p t (b.stop j)) _ hm
  intro t ht
  obtain ⟨ht,hl⟩ := mem_filter.mp ht
  exact (b.price_pos p ha ht hl).le

theorem gain_le (hv : p.Valid) (ha : b.Admissible p) (hc : b.Chooses p)
    (hf : b.Funded p K H) (hj : j ∈ b.tests) {t : ℝ} (ht : 0 ≤ t)
    (hb : ∑ i ∈ range (b.stop j), b.value j i (p.B i) ≤ t) :
    ∑ i ∈ range (b.stop j), b.gain p j i ≤
      fee b.δ (Real.log (K*H)) (b.scale j) t := by
  refine net_fee (F := b.price p j) (ha.denom j hj) ha.positive ha.small ht
    (Real.log_nonneg hf.high) (ha.guess j hj) (ha.truth j hj) ?_ hb
    (fun i hi => b.price_pos p ha hj hi.le) (fun i _ => b.price_succ p j i) ?_
  · exact (b.signed p j).imp (fun h i _ => h i) (fun h i _ => h i)
  rw [price_zero,← Real.log_div (b.price_pos p ha hj le_rfl).ne' (ha.init j hj).ne']
  refine Real.log_le_log (div_pos (b.price_pos p ha hj le_rfl) (ha.init j hj))
    ((div_le_iff₀ (ha.init j hj)).mpr ?_)
  rw [mul_assoc]
  exact (b.price_end p hv ha hc hf hj).trans
    (le_mul_of_one_le_right hf.positive.le (hf.stake j hj))

#print axioms rent_le
#print axioms gain_le
end Erdos688.Forecast.Book
