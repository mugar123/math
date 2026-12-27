import FixedUnion
import KatzTao

/-!
# Erdős 688 · Pasos distintos en bloques disjuntos

Cada bloque de longitud 6Q contiene tres términos consecutivos de cada
clase de paso q en (Q, 2Q]. Así se puede aplicar la desigualdad exacta
para tres proyecciones a la unión restringida a cada bloque.
-/

namespace Erdos688.Local
open Finset Bands

def block (V : Finset ℕ) (Q i : ℕ) :=
  V.filter fun m => (m-1) / (6*Q) = i

private theorem offset (r A q : ℕ) (hq : 0 < q) :
    ∃ x : ℕ, A ≤ x ∧ x < A+q ∧ r % q = x % q := by
  let y := (r+(q-1)*A)%q
  have hy : y < q := Nat.mod_lt _ hq
  refine ⟨y+A,by omega,by omega,?_⟩
  have he : r+(q-1)*A+A = r+q*A := by
    rw [add_assoc, ← Nat.succ_mul, show (q-1).succ = q by omega]
  unfold y
  rw [Nat.mod_add_mod,he,Nat.add_mul_mod_self_left]

private theorem block_hit {L q Q i m : ℕ} (b : ℕ → ℕ)
    (hq : q ∈ band L (3/4) (99/100))
    (hi : i < L / (6*Q)) (hQ : 0 < Q)
    (hl : i*(6*Q)+1 ≤ m) (hu : m ≤ i*(6*Q)+6*Q)
    (hm : b q % q = m % q) :
    m ∈ block (target L b) Q i := by
  have hpos : 0 < 6*Q := by omega
  have he : (i+1)*(6*Q) ≤ L := (Nat.le_div_iff_mul_le hpos).mp hi
  rw [Nat.succ_mul] at he
  refine mem_filter.mpr ⟨?_,?_⟩
  · unfold target
    simp only [mem_filter]
    exact ⟨mem_Icc.mpr ⟨by omega,by omega⟩,q,hq,hm⟩
  exact le_antisymm (Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr
    (by rw [Nat.succ_mul]; omega))) ((Nat.le_div_iff_mul_le hpos).mpr (by omega))

theorem all_steps {L Q i : ℕ} (b : ℕ → ℕ) (hi : i < L/(6*Q))
    (hs : mods (2*Q) Q ⊆ band L (3/4) (99/100)) :
    mods (2*Q) Q ⊆ AP.steps (block (target L b) Q i) := by
  intro q hq
  obtain ⟨hlo,hup⟩ := mem_Ioc.mp (mem_filter.mp hq).1
  have hp := (mem_filter.mp hq).2.pos
  have hQ : 0 < Q := by omega
  obtain ⟨x,hl,hu,he⟩ := offset (b q) (i*(6*Q)+1) q hp
  have hit := @block_hit L q Q i
  refine (AP.mem_steps ..).mpr ⟨hp,x,hit b (hs hq) hi hQ hl (by omega) he,?_,?_⟩
  · exact hit b (hs hq) hi hQ (by omega) (by omega) (by rw [Nat.add_mod_right]; exact he)
  · exact hit b (hs hq) hi hQ (by omega) (by omega)
      (by rw [Nat.add_mul_mod_self_right]; exact he)

theorem block_card {L Q i : ℕ} (b : ℕ → ℕ) (hi : i < L/(6*Q))
    (hs : mods (2*Q) Q ⊆ band L (3/4) (99/100)) :
    (mods (2*Q) Q).card^6 ≤ (block (target L b) Q i).card^11 :=
  (Nat.pow_le_pow_left (card_le_card (all_steps b hi hs)) _).trans (AP.projection_exact _)

theorem sum_blocks (V : Finset ℕ) (Q N : ℕ) :
    (∑ i ∈ range N, (block V Q i).card) ≤ V.card := by
  unfold block
  rw [sum_card_fiberwise_eq_card_filter V (range N) (fun m => (m-1)/(6*Q))]
  exact card_filter_le _ _

/-- La desigualdad es uniforme en las clases y no tiene término de error. -/
theorem union_blocks {L Q : ℕ} (b : ℕ → ℕ)
    (hs : mods (2*Q) Q ⊆ band L (3/4) (99/100)) :
    ((L/(6*Q):ℕ):ℝ) * ((mods (2*Q) Q).card:ℝ)^((6:ℝ)/11) ≤
      ((target L b).card:ℝ) := by
  let N := L/(6*Q)
  let s := (mods (2*Q) Q).card
  have each (i : ℕ) (hi : i ∈ range N) :
      (s:ℝ)^((6:ℝ)/11) ≤ ((block (target L b) Q i).card:ℝ) := by
    have hc : s^6 ≤ (block (target L b) Q i).card^11 := block_card b (mem_range.mp hi) hs
    apply le_of_pow_le_pow_left₀ (n := 11) (by decide) (by positivity)
    rw [← Real.rpow_mul_natCast (Nat.cast_nonneg s), show (6:ℝ)/11*(11:ℕ) = 6 by norm_num,
      show (6:ℝ) = ((6:ℕ):ℝ) by norm_num, Real.rpow_natCast]
    exact_mod_cast hc
  calc
    _ = ∑ _i ∈ range N, (s:ℝ)^((6:ℝ)/11) := by rw [sum_const, nsmul_eq_mul,card_range]
    _ ≤ ∑ i ∈ range N, ((block (target L b) Q i).card:ℝ) := sum_le_sum each
    _ ≤ _ := by exact_mod_cast sum_blocks (target L b) Q N

#print axioms all_steps
#print axioms block_card
#print axioms sum_blocks
#print axioms union_blocks
end Erdos688.Local
