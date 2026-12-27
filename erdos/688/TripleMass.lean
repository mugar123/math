import TripleBands

/-!
# De las filas al producto de grados en un conjunto pequeño

Aplicamos el argumento de ternas con los dos primos en la misma banda.
Después, Cauchy permite incluir los primos restantes hasta la raíz de n
sin pagar el coste de sus filas más cortas.
-/

open Filter
namespace Erdos688.AP
open Window Bands PrimeBridge Finset
open Energy (degree)

theorem subfamily_sum (S : Finset ℕ) (a : ℕ → ℕ) (H : Finset ℕ) (f : ℕ → ℕ) :
    (∑ q ∈ S, ∑ m ∈ row a H q, f m) = ∑ m ∈ H, degree S a m * f m := by
  simp only [row, sum_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro m _
  rw [← sum_filter, sum_const, smul_eq_mul]
  rfl

theorem subfamily_chunks {n R : ℕ} {S : Finset ℕ} (hs : (∑ q ∈ S, n/q) ≤ n)
    (ht : S.card*R ≤ n) : ∑ q ∈ S, countChunks n q R * (2*R) ≤ 4*n := by
  have hq (q : ℕ) :
      countChunks n q R * (2*R) ≤ 2*(n/q + R) := by
    rw [Nat.mul_left_comm]
    exact Nat.mul_le_mul_left _ (countChunks_le n q R)
  have he := sum_le_sum (s := S) (fun q _ => hq q)
  rw [← mul_sum, sum_add_distrib, sum_const, smul_eq_mul] at he
  omega

theorem subfamily_square (D : ℕ) :
    ∃ C : ℕ, ∀ {n W : ℕ} {S H : Finset ℕ} (a : ℕ → ℕ), 8 ≤ n → 0 < W →
      S.card ≤ W*W^2 → C*(W+1)*S.card ≤ W^4 → S.card*W^4 ≤ n →
      (∀ R : ℕ, (∑ p ∈ S, R/p) ≤ R) → (∀ p ∈ S, Admissible n p) → H ⊆ interval n →
      D * (∑ m ∈ H, (degree S a m)^2) ≤ 4*n + 3*D*W*(∑ m ∈ H, degree S a m) := by
  obtain ⟨C,hc⟩ := triple_row D
  refine ⟨C,?_⟩
  intro n W S H a hn hw hs hm ht hf hp hh
  have hl (q : ℕ) (hq : q ∈ S) (i : ℕ) :=
    hc n (W^4) W W (i*(W^4*q)) q a (chunk a H q (W^4) i) S hn hw hw
      (by exact le_of_eq (by ring)) hs hm (hf _) hp (hp q hq)
      (chunk_inside a H q (W^4) i (Nat.mul_pos (by positivity)
        ((prime_iff_isPrime q).mpr (hp q hq).1).pos))
      (chunk_property a q (W^4) i hh)
  have hu := sum_le_sum (s := S)
    (fun q hq => row_bound a q (W^4) D (3*D*W) (degree S a) hh (hl q hq))
  rw [← mul_sum, subfamily_sum, sum_add_distrib, ← mul_sum] at hu
  have hi := subfamily_sum S a H (fun _ => 1)
  simp only [sum_const, smul_eq_mul, Nat.mul_one] at hi
  rw [hi] at hu
  simp only [sq]
  exact hu.trans (Nat.add_le_add_right (subfamily_chunks (hf n) ht) _)

theorem eventual_low_square (D : ℕ) {w b : ℝ} (hw : 0 < w) (hw' : 7*w ≤ 1)
    (hb : b < 1-2*w) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b →
      D * (∑ m ∈ H, (degree (band n (9/25) (3*w)) a m)^2) ≤ n := by
  obtain ⟨C,hc⟩ := subfamily_square (5*D)
  filter_upwards [eventually_ge_atTop (8:ℕ),eventual_row_sizes hw hw' C,
    eventual_floors,short_sum_weight (3*(5*D)) hw.le hb] with n hn hs hf he a H hh hH
  let S := band n (9/25) (3*w)
  let W := ⌈(n:ℝ)^w⌉₊
  obtain ⟨hw0,hsize,hc',ht⟩ := hs
  have hsub : S ⊆ (smallPrimes n).toFinset := low_subset (by omega) hw'
  have hp (p : ℕ) (h : p ∈ S) : Admissible n p :=
    (mem_primes n p).mp (List.mem_filter.mp (List.mem_toFinset.mp (hsub h))).1
  have hb' := hc a hn hw0 hsize hc' ht (hf S hsub) hp hh
  have hx : 3*(5*D)*W*(∑ m ∈ H, degree S a m) ≤ n := by
    refine le_trans (Nat.mul_le_mul ?_ ?_) (he a H hh hH)
    · exact Nat.le_add_right _ _
    · exact sum_le_sum fun m _ => degree_small_le hsub a m
  rw [Nat.mul_assoc 5 D] at hb'
  exact Nat.le_of_mul_le_mul_left (le_trans hb'
    ((Nat.add_le_add_left hx _).trans (le_of_eq (by ring)))) (by decide : 0 < 5)

theorem eventual_low_mixed (D : ℕ) {w b : ℝ} (hw : 0 < w) (hw' : 7*w ≤ 1)
    (hb : b < 1-2*w) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b →
      D * (∑ m ∈ H, d n a m * degree (band n (9/25) (3*w)) a m) ≤ n := by
  filter_upwards [eventual_low_square (2*D^2) hw hw' hb,eventually_d_sq]
    with n hs he a H hh hH
  let S := band n (9/25) (3*w)
  have hd : (∑ m ∈ H, (d n a m)^2) ≤ 2*n := (sum_le_sum_of_subset hh).trans (he a)
  have hcs := sum_mul_sq_le_sq_mul_sq H (d n a) (degree S a)
  apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
  rw [mul_pow]
  calc
    _ ≤ D^2 * ((2*n) * ∑ m ∈ H, (degree S a m)^2) :=
      Nat.mul_le_mul_left _ (hcs.trans (Nat.mul_le_mul_right _ hd))
    _ = n * (2*D^2 * ∑ m ∈ H, (degree S a m)^2) := by ring
    _ ≤ n*n := Nat.mul_le_mul_left n (hs a H hh hH)
    _ = n^2 := (sq _).symm

#print axioms subfamily_sum
#print axioms subfamily_chunks
#print axioms subfamily_square
#print axioms eventual_low_square
#print axioms eventual_low_mixed
end Erdos688.AP
