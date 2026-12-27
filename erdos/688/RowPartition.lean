import Moderate
import Steps

/-!
# Erdős 688 · Filas y bloques para contar el exceso en un subconjunto

La fila q contiene las posiciones seleccionadas de la clase del primo q.
Dividimos el eje original en intervalos de longitud Rq, con R fijo en cada n.
-/

open Filter
namespace Erdos688.AP

open Window PrimeBridge Bands Finset

def row (a : ℕ → ℕ) (H : Finset ℕ) (q : ℕ) := H.filter fun m => a q % q = m % q

def chunk (a : ℕ → ℕ) (H : Finset ℕ) (q R i : ℕ) :=
  (row a H q).filter fun m => m / (R*q) = i

def countChunks (n q R : ℕ) := n / (R*q) + 1

theorem chunk_inside (a : ℕ → ℕ) (H : Finset ℕ) (q R i : ℕ) (h : 0 < R*q) :
    chunk a H q R i ⊆ Ico (i*(R*q)) (i*(R*q) + R*q) := by
  intro m hm
  obtain ⟨_,rfl⟩ := mem_filter.mp hm
  exact mem_Ico.mpr ⟨Nat.div_mul_le_self _ _, Nat.lt_div_mul_add h⟩

theorem chunk_property {n : ℕ} (a : ℕ → ℕ) {H : Finset ℕ} (q R i : ℕ)
    (hh : H ⊆ interval n) :
    ∀ m ∈ chunk a H q R i, m ≤ n ∧ a q % q = m % q := by
  intro m hm
  obtain ⟨hp,he⟩ := mem_filter.mp (mem_filter.mp hm).1
  have := List.mem_range'_1.mp (List.mem_toFinset.mp (hh hp))
  exact ⟨by omega,he⟩

theorem chunk_sum {n : ℕ} (a : ℕ → ℕ) {H : Finset ℕ} (q R : ℕ)
    (f : ℕ → ℕ) (hh : H ⊆ interval n) :
    (∑ i ∈ range (countChunks n q R), ∑ m ∈ chunk a H q R i, f m) =
      ∑ m ∈ row a H q, f m := by
  refine sum_fiberwise_of_maps_to (g := fun m => m/(R*q)) ?_ f
  intro m hm
  have := List.mem_range'_1.mp (List.mem_toFinset.mp (hh (mem_filter.mp hm).1))
  exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (by omega)))

theorem row_sum (n : ℕ) (a : ℕ → ℕ) (H : Finset ℕ) (f : ℕ → ℕ) :
    (∑ q ∈ (smallPrimes n).toFinset, ∑ m ∈ row a H q, f m) =
      ∑ m ∈ H, d n a m * f m := by
  simp only [row, sum_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro m _
  rw [← sum_filter, sum_const, smul_eq_mul]
  have h : ((smallPrimes n).toFinset.filter fun q => a q % q = m % q).card = d n a m := by
    exact (Energy.degree_hits a m (smallPrimes_nodup n)).trans (by rw [d, smallHits_eq])
  rw [h]

theorem row_bound {n : ℕ} (a : ℕ → ℕ) {H : Finset ℕ} (q R D F : ℕ) (f : ℕ → ℕ)
    (hh : H ⊆ interval n)
    (hl : ∀ i, D * (∑ m ∈ chunk a H q R i, f m) ≤ 2*R + F*(chunk a H q R i).card) :
    D * (∑ m ∈ row a H q, f m) ≤ countChunks n q R * (2*R) + F*(row a H q).card := by
  have hu := sum_le_sum (s := range (countChunks n q R)) (fun i _ => hl i)
  rw [← mul_sum, chunk_sum a q R f hh, sum_add_distrib, sum_const, smul_eq_mul, card_range,
    ← mul_sum] at hu
  have hi := chunk_sum a q R (fun _ => 1) hh
  simp only [sum_const, smul_eq_mul, Nat.mul_one] at hi
  rwa [hi] at hu

theorem countChunks_le (n q R : ℕ) :
    countChunks n q R * R ≤ n/q + R := by
  rw [countChunks, Nat.add_mul, Nat.one_mul]
  apply Nat.add_le_add_right
  by_cases h : q = 0
  · simp [h]
  apply (Nat.le_div_iff_mul_le (Nat.pos_of_ne_zero h)).mpr
  rw [Nat.mul_assoc]
  exact Nat.div_mul_le_self _ _

theorem total_chunks_le (n R : ℕ) (hs : simpleSum n ≤ n)
    (ht : (smallPrimes n).length * R ≤ n) :
    ∑ q ∈ (smallPrimes n).toFinset, countChunks n q R * (2*R) ≤ 4*n := by
  have hq (q : ℕ) :
      countChunks n q R * (2*R) ≤ 2*(n/q + R) := by
    rw [Nat.mul_left_comm]
    exact Nat.mul_le_mul_left _ (countChunks_le n q R)
  have he := sum_le_sum (s := (smallPrimes n).toFinset) (fun q _ => hq q)
  rw [← mul_sum, sum_add_distrib, sum_const, smul_eq_mul,
    List.toFinset_card_of_nodup (smallPrimes_nodup n),
    List.sum_toFinset (fun p => n / p) (smallPrimes_nodup n)] at he
  unfold simpleSum at hs
  omega

theorem all_rows_bound {n : ℕ} (a : ℕ → ℕ) {H : Finset ℕ} (R D F : ℕ) (f : ℕ → ℕ)
    (hh : H ⊆ interval n) (hs : simpleSum n ≤ n) (ht : (smallPrimes n).length * R ≤ n)
    (hl : ∀ q ∈ (smallPrimes n).toFinset, ∀ i,
      D * (∑ m ∈ chunk a H q R i, f m) ≤ 2*R + F*(chunk a H q R i).card) :
    D * (∑ m ∈ H, d n a m * f m) ≤ 4*n + F*(∑ m ∈ H, d n a m) := by
  have hu := sum_le_sum (s := (smallPrimes n).toFinset)
    (fun q hq => row_bound a q R D F f hh (hl q hq))
  rw [← mul_sum, row_sum, sum_add_distrib, ← mul_sum] at hu
  have hi := row_sum n a H (fun _ => 1)
  simp only [sum_const, smul_eq_mul, Nat.mul_one] at hi
  rw [hi] at hu
  exact hu.trans (Nat.add_le_add_right (total_chunks_le n R hs ht) _)

#print axioms row_sum
#print axioms chunk_sum
#print axioms total_chunks_le
#print axioms all_rows_bound
end Erdos688.AP
