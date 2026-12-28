import RowFractionBands
import BandLoss
import OutsideResidue

/-!
# Erdős 688 · Cobrar las filas en la familia elegida

En un sitio con aciertos se excluye exactamente el primo mayor. La suma
de los cobros es por tanto la pérdida de la misma familia P.

Se usa la longitud M = ⌊n/p⌋ + 1. Para p ≤ n^v y v ≤ a/(1+a)
se tiene p ≤ M^a incluso en el extremo. El último índice puede salirse
de la fila real. Basta descontar un sitio en total por fila.
-/

namespace Erdos688.RowFraction
open Bands Finset Redundancy

/-- Sitios de la clase de p en los que ya acertó algún q de P mayor que p. -/
def charged (n : ℕ) (P : Finset ℕ) (z : ℕ → ℕ) (p : ℕ) : ℕ :=
  ((List.range' 1 n).toFinset.filter fun m =>
    z p % p = m % p ∧ ∃ q ∈ P, p < q ∧ z q % q = m % q).card

/-- El orden es decreciente. Varios socios mayores cuentan una sola vez. -/
theorem sum_charged (n : ℕ) (P : Finset ℕ) (z : ℕ → ℕ) :
    ∑ p ∈ P, charged n P z p = lost n P z := by
  simp only [charged, lost, card_filter]
  rw [sum_comm]
  refine sum_congr rfl fun m _ => ?_
  rw [← card_filter]
  let T := P.filter fun p => z p % p = m % p
  let U := P.filter fun p => z p % p = m % p ∧ ∃ q ∈ P, p < q ∧ z q % q = m % q
  change U.card = T.card - 1
  rcases T.eq_empty_or_nonempty with ht | ht
  · have hs : U ⊆ T := fun _ h => mem_filter.mpr
      ⟨(mem_filter.mp h).1,(mem_filter.mp h).2.1⟩
    have := card_le_card hs
    rw [ht, card_empty] at this ⊢
    omega
  · have he : U = T.erase (T.max' ht) := by
      ext p
      constructor
      · intro hp
        obtain ⟨hp',hm,q,hq,hlt,hqm⟩ := mem_filter.mp hp
        exact mem_erase.mpr ⟨(hlt.trans_le (T.le_max' q (mem_filter.mpr ⟨hq,hqm⟩))).ne,
          mem_filter.mpr ⟨hp',hm⟩⟩
      · intro hp
        obtain ⟨hne,hp'⟩ := mem_erase.mp hp
        obtain ⟨hp'',hm⟩ := mem_filter.mp hp'
        obtain ⟨hq,hqm⟩ := mem_filter.mp (T.max'_mem ht)
        exact mem_filter.mpr ⟨hp'',hm,_,hq,(T.le_max' p hp').lt_of_ne hne,hqm⟩
    rw [he,card_erase_of_mem (T.max'_mem ht)]

/-- La longitud mínima depende únicamente del extremo superior v. -/
theorem length_bounds {n p : ℕ} {v : ℝ} (hn : 1 ≤ n) (hp : p.Prime)
    (hpv : (p:ℝ) ≤ (n:ℝ)^v) :
    (n:ℝ)^(1-v) ≤ (n:ℝ)/p ∧ (n:ℝ)/p < ((n/p+1:ℕ) : ℝ) := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  have hp' : 0 < (p:ℝ) := Nat.cast_pos.mpr hp.pos
  have h₁ : (n:ℝ)^(1-v) ≤ (n:ℝ)/p := by
    apply (le_div_iff₀ hp').mpr
    refine (mul_le_mul_of_nonneg_left hpv (Real.rpow_nonneg (Nat.cast_nonneg n) _)).trans_eq ?_
    rw [← Real.rpow_add (zero_lt_one.trans_le hn'),sub_add_cancel,Real.rpow_one]
  have h₂ : (n:ℝ)/p < ((n/p+1:ℕ) : ℝ) := by
    rw [div_lt_iff₀ hp',mul_comm]
    exact_mod_cast Nat.lt_mul_div_succ n hp.pos
  exact ⟨h₁,h₂⟩

/-- La escala inferior es uniforme en p y el extremo superior local puede valer uno. -/
theorem scale {n p : ℕ} {a b v : ℝ} (hn : 1 ≤ n) (hp : p.Prime)
    (hpv : (p:ℝ) ≤ (n:ℝ)^v) (ha : 0 < a) (hb : b ≤ 1) (hv : v ≤ a/(1+a)) :
    (n:ℝ)^(1-v) ≤ (n:ℝ)/p ∧ (n:ℝ)/p < ((n/p+1:ℕ) : ℝ) ∧
      ∀ q ∈ band (n/p+1) a b, p < q ∧ q ≤ n := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  obtain ⟨h₁,h₂⟩ := length_bounds hn hp hpv
  refine ⟨h₁,h₂,?_⟩
  intro q hq
  obtain ⟨⟨hl,hu⟩,_⟩ := (mem_band ..).mp hq
  have hexp : v ≤ (1-v)*a := by
    linarith only [(le_div_iff₀ (by positivity : 0 < 1+a)).mp hv]
  have hlow : (p:ℝ) ≤ ((n/p+1:ℕ) : ℝ)^a := by
    refine (hpv.trans (Real.rpow_le_rpow_of_exponent_le hn' hexp)).trans ?_
    rw [Real.rpow_mul (Nat.cast_nonneg n)]
    exact Real.rpow_le_rpow (by positivity) (h₁.trans h₂.le) ha.le
  have hM : 1 ≤ ((n/p+1:ℕ) : ℝ) := by exact_mod_cast Nat.succ_pos (n/p)
  have htop : (q:ℝ) ≤ ((n/p+1:ℕ) : ℝ) := by
    simpa only [Real.rpow_one] using hu.trans (Real.rpow_le_rpow_of_exponent_le hM hb)
  exact ⟨Nat.cast_lt.mp (hlow.trans_lt hl),
    (Nat.cast_le.mp htop).trans (Nat.div_lt_self hn hp.one_lt)⟩

/-- Variante de Local.transfer sin corte fijo. Todo primo local es mayor
    que p y pertenece a la familia en la que se mide la pérdida. -/
theorem transfer {n p : ℕ} {P Q : Finset ℕ} (z : ℕ → ℕ)
    (hp : 0 < p) (hQ : ∀ q ∈ Q, q.Prime ∧ p < q ∧ q ∈ P) :
    ∃ y : ℕ → ℕ, ((Icc 1 (n/p+1)).filter fun i => ∃ q ∈ Q, y q % q = i % q).card ≤
      charged n P z p + 1 := by
  classical
  let r := (z p + (p-1)) % p + 1
  let f := fun i : ℕ => p*(i-1) + r
  have he (q : ℕ) : ∃ t : ℕ, q ∈ Q →
      ∀ i : ℕ, 1 ≤ i → t % q = i % q → z q % q = f i % q := by
    by_cases h : q ∈ Q
    · have hq := (hQ q h).1
      have hc := (Nat.coprime_of_lt_prime hp.ne' (hQ q h).2.1 hq).gcd_eq_one
      obtain ⟨k,_,hk⟩ := Outside.residue_surj (fun j => p*j+r) hq.pos
        (fun _ _ h' => Nat.ModEq.cancel_left_of_coprime hc
          (Nat.ModEq.add_right_cancel' r h')) (z q)
      refine ⟨k+1,fun _ i hi hh => ?_⟩
      have hj : k+1-1 ≡ i-1 [MOD q] := Nat.ModEq.sub_right (Nat.le_add_left _ _) hi hh
      rw [Nat.add_sub_cancel] at hj
      exact hk.symm.trans ((hj.mul_left p).add_right r)
    · exact ⟨0,fun h' => (h h').elim⟩
  choose y hy using he
  let U := (Icc 1 (n/p+1)).filter fun i => ∃ q ∈ Q, y q % q = i % q
  have hinj : (U.erase (n/p+1)).card ≤ charged n P z p := by
    refine card_le_card_of_injOn f ?_ ?_
    · intro i hi
      obtain ⟨hne,hui⟩ := mem_erase.mp hi
      obtain ⟨hi',q,hq,heq⟩ := mem_filter.mp hui
      obtain ⟨hil,hiu⟩ := mem_Icc.mp hi'
      refine mem_filter.mpr ⟨List.mem_toFinset.mpr (List.mem_range'_1.mpr ?_),?_,
        q,(hQ q hq).2.2,(hQ q hq).2.1,hy q hq i hil heq⟩
      · have hb := (Nat.mul_le_mul_left p (show i ≤ n/p by omega)).trans (Nat.mul_div_le n p)
        have hi1 : p*(i-1)+p = p*i := by rw [← Nat.mul_succ, show (i-1).succ = i by omega]
        have hr := Nat.mod_lt (z p + (p-1)) hp
        unfold f r
        omega
      · unfold f r
        rw [add_comm, Nat.add_mul_mod_self_left, Nat.mod_add_mod,
          show z p + (p-1) + 1 = z p + p by omega, Nat.add_mod_right]
    · intro i hi j hj hij
      have hl := (mem_Icc.mp (mem_filter.mp (mem_erase.mp hi).2).1).1
      have hl' := (mem_Icc.mp (mem_filter.mp (mem_erase.mp hj).2).1).1
      have heq : i-1 = j-1 := Nat.eq_of_mul_eq_mul_left hp (Nat.add_right_cancel hij)
      omega
  refine ⟨y,?_⟩
  change U.card ≤ charged n P z p + 1
  by_cases hm : n/p+1 ∈ U
  · rw [card_erase_of_mem hm] at hinj
    omega
  · rw [erase_eq_of_notMem hm] at hinj
    omega

#print axioms sum_charged
#print axioms length_bounds
#print axioms scale
#print axioms transfer
end Erdos688.RowFraction
