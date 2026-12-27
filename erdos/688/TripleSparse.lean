import TripleIncidence
import Varnavides

/-!
# Pocos orígenes con pocas continuaciones en una clase

Si cada origen tiene menos de K continuaciones, un paso auxiliar r
de tamaño O(K+1) evita todas las ternas cortas tras eliminar, a lo
sumo, la mitad de los orígenes. Se aplica Roth en ventanas de paso rt.
-/
namespace Erdos688.AP
open Finset

private theorem half_subset (H : Finset ℕ) (B : ℕ → Finset ℕ) (N : ℕ)
    (hb : ∀ x ∈ H, (B x).card ≤ N) :
    ∃ r ∈ Icc 1 (2*N+1), H.card ≤ 2*(H.filter fun x => r ∉ B x).card := by
  let R := Icc 1 (2*N+1)
  have he : (∑ r ∈ R, 2*(H.filter fun x => r ∈ B x).card) ≤ ∑ _r ∈ R, H.card := by
    rw [← mul_sum]
    simp only [card_filter]
    rw [sum_comm, mul_sum, sum_const, smul_eq_mul]
    calc
      _ ≤ ∑ _x ∈ H, 2*N := by
        refine sum_le_sum fun x hx => ?_
        rw [sum_ite_mem, sum_const, smul_eq_mul, Nat.mul_one]
        exact Nat.mul_le_mul_left _ ((card_le_card inter_subset_right).trans (hb x hx))
      _ = 2*N*H.card := by simp [Nat.mul_comm]
      _ ≤ _ := Nat.mul_le_mul_right _ (by unfold R; rw [Nat.card_Icc]; omega)
  obtain ⟨r,hr,h⟩ := exists_le_of_sum_le (show R.Nonempty from
    ⟨1,mem_Icc.mpr ⟨le_rfl,by omega⟩⟩) he
  refine ⟨r,hr,?_⟩
  have := card_filter_add_card_filter_not (s := H) (fun x => r ∈ B x)
  omega

theorem sparse_count (D : ℕ) :
    ∃ C : ℕ, ∀ (A H : Finset ℕ) (K b L t a p : ℕ), 0 < t → p ∣ t →
      H ⊆ A → A ⊆ Ico b (b+L) →
      (∀ m ∈ H, a % t = m % t ∧ (continuations A m p).card < K) →
      D * H.card ≤ L/t + C*(K+1) := by
  obtain ⟨M,hM,hfree⟩ := window_length (2*D)
  refine ⟨M*2*M+M+1,?_⟩
  intro A H K b L t a p ht hpt hH hA hs
  let bad := fun m => (Icc 1 M ×ˢ continuations A m p).image fun z => (z.2.1-m)/(z.1*t)
  have hb (m : ℕ) (hm : m ∈ H) : (bad m).card ≤ M*K := by
    refine card_image_le.trans ?_
    rw [card_product,Nat.card_Icc,Nat.add_sub_cancel]
    exact Nat.mul_le_mul_left _ (hs m hm).2.le
  obtain ⟨r,hr,hc⟩ := half_subset H bad _ hb
  obtain ⟨hr₁,hr₂⟩ := mem_Icc.mp hr
  let B := H.filter fun m => r ∉ bad m
  have hB : B ⊆ H := filter_subset _ _
  have hgood (i : ℕ) (hi : 0 < i) (hiM : i ≤ M) : i*(r*t) ∉ steps B := by
    intro he
    obtain ⟨hu,x,hx,hy,hz⟩ := (mem_steps _ _).mp he
    apply (mem_filter.mp hx).2
    let u := i*(r*t)
    have hdiv : p ∣ u := dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hpt r) i
    have hu' : x%p = (x+u)%p := (Nat.modEq_iff_dvd' (Nat.le_add_right _ _)).mpr
      (by rwa [Nat.add_sub_cancel_left])
    have hm : (x+u,x+2*u) ∈ continuations A x p := by
      refine mem_filter.mpr ⟨mem_filter.mpr
        ⟨mem_product.mpr ⟨hH (hB hy),hH (hB hz)⟩,?_⟩,?_,hu'⟩
      · dsimp; ring
      · change x ≠ x + i*(r*t)
        omega
    refine mem_image.mpr ⟨(i,x+u,x+2*u),mem_product.mpr ⟨mem_Icc.mpr ⟨hi,hiM⟩,hm⟩,?_⟩
    change (x+i*(r*t)-x)/(i*t) = r
    rw [Nat.add_sub_cancel_left, Nat.mul_left_comm, Nat.mul_div_cancel _ (Nat.mul_pos hi ht)]
  let Y := (Ico b (b + (L + M*r*t))).filter fun m => a % t = m % t
  have hy : ∀ i ∈ range M, ∀ x ∈ B, x+i*(r*t) ∈ Y := by
    intro i hi x hx
    obtain ⟨hl,hu⟩ := mem_Ico.mp (hA (hH (hB hx)))
    have hle := Nat.mul_le_mul_right (r*t) (mem_range.mp hi).le
    rw [← Nat.mul_assoc M r t] at hle
    refine mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega,by omega⟩, ?_⟩
    rw [← Nat.mul_assoc, Nat.add_mul_mod_self_right]
    exact (hs x (hB hx)).1
  have hw (y : ℕ) (_ : y ∈ Y) : 2*D * (window B M (r*t) y).card ≤ M := by
    apply hfree _ (filter_subset _ _)
    intro i hi j hj k hk he
    rcases lt_trichotomy i j with hlt | h | hgt
    · exact (no_index_triple (Subset.refl B) (Nat.mul_pos hr₁ ht) hgood hi hj hk he hlt).elim
    · exact h
    · exact (no_index_triple (Subset.refl B) (Nat.mul_pos hr₁ ht) hgood hk hj hi
        (by omega) (by omega)).elim
  have h := Finset.sum_le_sum hw
  rw [← mul_sum, double_windows B Y M (r*t) hy, sum_const, smul_eq_mul,
    Nat.mul_left_comm (2*D) M, Nat.mul_comm Y.card M] at h
  have hu : 2*D * B.card ≤ Y.card := Nat.le_of_mul_le_mul_left h hM
  have hy' : Y.card ≤ L/t + M*r + 1 := by
    rw [← Nat.add_mul_div_right L (M*r) ht]
    exact class_card b _ t a
  calc
    _ ≤ D*(2*B.card) := Nat.mul_le_mul_left _ hc
    _ = 2*D*B.card := by ring
    _ ≤ L/t + M*r + 1 := hu.trans hy'
    _ ≤ L/t + M*(2*(M*K)+1) + 1 := by gcongr
    _ ≤ _ := by
      rw [show (M*2*M+M+1)*(K+1) = M*(2*(M*K)+1)+1+M*2*M+(M+1)*K by ring]
      omega

#print axioms sparse_count
end Erdos688.AP
