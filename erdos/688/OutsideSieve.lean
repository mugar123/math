import OutsideCharge
import SieveTransfer

/-!
# De los recuentos en progresiones a los huecos originales

Las bandas se describen por cualquier índice. A cada primo pequeño
desplazado se le asigna una banda, sin exigir que todas sean no vacías.
La estimación final supone el control analítico de las sumas por cofactor.
-/
namespace Erdos688.Outside
open Finset Sieve

variable {ι : Type*} [DecidableEq ι]

noncomputable def hits (r : Bool) (n a Z : ℕ) (P : Finset ℕ) (c : ℕ → ℕ)
    (band : ℕ → ι) (k l : ℕ) (i : ι) : ℕ := by
  classical
  exact (P.filter fun p => band p = i ∧ p ≤ Z ∧ ¬fixedAt r n a p (c p) ∧
    ¬p ∣ k ∧ mark r n a p (c p) (k*l)).card

noncomputable def family (K : Finset ℕ) (A : ℕ → Finset ℕ)
    (s : Finset ι) (v : ℕ → ℕ → ι → ℕ) : Finset Pair :=
  K.biUnion fun k => {k} ×ˢ filteredPrimes (A k) s (v k)

omit [DecidableEq ι] in
theorem family_count (K : Finset ℕ) (A : ℕ → Finset ℕ)
    (s : Finset ι) (v : ℕ → ℕ → ι → ℕ) :
    (family K A s v).card = ∑ k ∈ K, (filteredPrimes (A k) s (v k)).card := by
  unfold family
  rw [card_biUnion]
  · simp
  · intro j _ k _ hj
    refine disjoint_left.mpr fun u hu hv => hj ?_
    have he := mem_singleton.mp (mem_product.mp hu).1
    exact he.symm.trans (mem_singleton.mp (mem_product.mp hv).1)

variable {r : Bool} {n a Z : ℕ} {P K : Finset ℕ} {c : ℕ → ℕ}
    {s : Finset ι} {band : ℕ → ι} {A : ℕ → Finset ℕ}

structure Cofactors (r : Bool) (n a Z : ℕ) (P K : Finset ℕ) (c : ℕ → ℕ)
    (s : Finset ι) (band : ℕ → ι) (A : ℕ → Finset ℕ) : Prop where
  bounded : Z ≤ n
  primes : ∀ p ∈ P, p.Prime ∧ p ≤ n
  bands : ∀ p ∈ P, p ≤ Z → band p ∈ s
  lower : ∀ k ∈ K, 0 < k
  upper : ∀ k ∈ K, k ≤ Z
  factors : ∀ k ∈ K, ∀ p ∈ P, p ∣ k → ¬fixedAt r n a p (c p)
  support : ∀ k ∈ K, ∀ l ∈ A k, n < l ∧ k*l ∈ Ioc a (a+n)

theorem authorized (data : Cofactors r n a Z P K c s band A) {u : Pair}
    (hu : u ∈ family K A s (hits r n a Z P c band)) : Valid r n a Z P c u := by
  classical
  rcases u with ⟨k,l⟩
  obtain ⟨j,hj,hjl⟩ := mem_biUnion.mp hu
  obtain ⟨he,h⟩ := mem_product.mp hjl
  have he' : k=j := mem_singleton.mp he
  subst j
  obtain ⟨ha,hp,hv⟩ := mem_filter.mp h
  obtain ⟨hl,hi⟩ := data.support k hj l ha
  refine ⟨data.lower _ hj,data.upper _ hj,hl,hp,hi,data.factors _ hj,?_⟩
  intro p hP hs hf hk hm
  have hz := hv (band p) (data.bands p hP hs)
  unfold hits at hz
  have hn := card_eq_zero.mp hz
  have hh : p ∈ P.filter (fun q => band q = band p ∧ q ≤ Z ∧ ¬fixedAt r n a q (c q) ∧
      ¬q ∣ k ∧ mark r n a q (c q) (k*l)) :=
    mem_filter.mpr ⟨hP,rfl,hs,hf,hk,hm⟩
  rw [hn] at hh
  exact notMem_empty _ hh

theorem reach (data : Cofactors r n a Z P K c s band A) (target : ℕ → ℝ)
    (counts : ∀ k ∈ K, target k ≤
      (filteredPrimes (A k) s (hits r n a Z P c band k)).card) :
    (∑ k ∈ K, target k) ≤ (holes n P c).card + 2*n*weight (exceptions r n a Z P c) := by
  have hh := price_bound (family K A s (hits r n a Z P c band)) data.bounded data.primes
    (fun _ hu => authorized data hu)
  rw [family_count,Nat.cast_sum] at hh
  exact (sum_le_sum counts).trans hh

#print axioms family_count
#print axioms authorized
#print axioms reach
end Erdos688.Outside
