import PackWeights

/-!
# Puntuaciones enteras y congruencias de las fracciones

Una arista vecina permite elegir un paso positivo acotado entre el origen
y la llegada. El desplazamiento módulo el primo final es común a todas
las aristas y no se anula cuando existe una de ellas.
-/
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge

def score (j : Edge → ℕ) (z : Ticket) : ℕ :=
  z.2.1*j z.1.1 + z.2.2*j z.1.2

private theorem neighbor_step {n K x r : ℕ} {S E : Finset ℕ}
    (a : ℕ → ℕ) (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n)
    (hk : ∀ p ∈ S, ∀ q ∈ S, n ≤ K*(p*q)) (e : Edge) :
    ∃ j : ℕ, e ∈ neighbors S E a x r →
      j ≤ K ∧ (j : ZMod r) * side e = (a r : ZMod r) - x := by
  by_cases h : e ∈ neighbors S E a x r
  · obtain ⟨he,_,y,hy,hxy,ha,he'⟩ := mem_filter.mp h
    obtain ⟨⟨hx₁,hx₂⟩,hne⟩ := mem_edges.mp he
    obtain ⟨⟨hy₁,hy₂⟩,_⟩ := mem_edges.mp he'
    obtain ⟨hp₁,ha₁⟩ := mem_through.mp hx₁
    obtain ⟨hp₂,ha₂⟩ := mem_through.mp hx₂
    have hc := coprime_of_distinct_primes (hp _ hp₁).1 (hp _ hp₂).1 hne
    have hm : x ≡ y [MOD side e] := (Nat.modEq_and_modEq_iff_modEq_mul hc).mp
      ⟨ha₁.symm.trans (mem_through.mp hy₁).2,ha₂.symm.trans (mem_through.mp hy₂).2⟩
    obtain ⟨j,hj⟩ := (Nat.modEq_iff_dvd' hxy.le).mp hm
    have heq : j * side e + x = y := by rw [mul_comm, ← hj, Nat.sub_add_cancel hxy.le]
    have hn := (List.mem_range'_1.mp (List.mem_toFinset.mp (hE hy))).2
    have hpos : 0 < side e := Nat.mul_pos
      ((prime_iff_isPrime _).mpr (hp _ hp₁).1).pos ((prime_iff_isPrime _).mpr (hp _ hp₂).1).pos
    refine ⟨j,fun _ => ⟨Nat.le_of_mul_le_mul_right ?_ hpos,?_⟩⟩
    · exact le_trans (by omega : j * side e ≤ n) (hk _ hp₁ _ hp₂)
    · apply eq_sub_iff_add_eq.mpr
      rw [← Nat.cast_mul, ← Nat.cast_add, heq]
      exact ((ZMod.natCast_eq_natCast_iff _ _ _).mpr ha).symm
  · exact ⟨0,fun he => (h he).elim⟩

private theorem score_mul_den {r U : ℕ} {Y : Finset Edge}
    (j : Edge → ℕ) (b : ZMod r)
    (hj : ∀ e ∈ Y, j e ≤ U ∧ (j e : ZMod r)*side e = b)
    {z : Ticket} {W : ℕ} (hz : z ∈ tickets Y W) :
    (score j z : ZMod r) * den z = b * num z := by
  obtain ⟨⟨⟨he,hf⟩,_⟩,_⟩ := mem_tickets.mp hz
  simp only [score,den,num,Nat.cast_mul,Nat.cast_add]
  calc
    _ = z.2.1 * ((j z.1.1 : ZMod r) * side z.1.1) * side z.1.2 +
      z.2.2 * ((j z.1.2 : ZMod r) * side z.1.2) * side z.1.1 := by ring
    _ = _ := by rw [(hj _ he).2,(hj _ hf).2]; ring

theorem neighbor_scores {n U K x r : ℕ} {S E : Finset ℕ} (a : ℕ → ℕ)
    (hp : ∀ p ∈ S, Admissible n p) (hE : E ⊆ interval n) (hr : r ∈ S)
    (hk : ∀ p ∈ S, ∀ q ∈ S, n ≤ K*(p*q)) :
    ∃ f : Ticket → ℕ, (∀ z ∈ tickets (neighbors S E a x r) U, f z ≤ 2*U*K) ∧
      (∀ z ∈ tickets (neighbors S E a x r) U, ∀ t ∈ tickets (neighbors S E a x r) U,
        f z = f t → num z * den t ≡ num t * den z [MOD r]) := by
  let : Fact r.Prime := ⟨(prime_iff_isPrime _).mpr (hp _ hr).1⟩
  choose j hj using neighbor_step (x := x) (r := r) a hp hE hk
  refine ⟨score j,?_,?_⟩
  · intro z hz
    obtain ⟨⟨⟨he,hf⟩,_⟩,ha,hb⟩ := mem_tickets.mp hz
    rw [two_mul, add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul ha.2 (hj _ he).1)
      (Nat.mul_le_mul hb.2 (hj _ hf).1)
  · intro z hz t ht heq
    have hne : (a r : ZMod r) - x ≠ 0 := by
      have h := (mem_filter.mp (mem_tickets.mp hz).1.1.1).2.1
      exact sub_ne_zero.mpr fun h' => h ((ZMod.natCast_eq_natCast_iff _ _ _).mp h')
    apply (ZMod.natCast_eq_natCast_iff _ _ _).mp
    rw [Nat.cast_mul, Nat.cast_mul]
    apply mul_left_cancel₀ hne
    rw [← mul_assoc, ← score_mul_den j _ hj hz, heq,
      ← mul_assoc _ (num t : ZMod r), ← score_mul_den j _ hj ht]
    ring

#print axioms neighbor_scores
end Erdos688.Pack
