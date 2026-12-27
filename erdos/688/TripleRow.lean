import TripleSparse
import RowBlock

/-!
# Energía de ternas por bloques de una fila

La familia S puede recortarse en cualquier escala. El parámetro K
mide cuántas continuaciones exigimos a una incidencia y W es el coste
lineal por posición al sumar las incidencias con suficientes ternas.
-/

namespace Erdos688.AP
open Finset PrimeBridge Energy

private theorem odd_mod {n p : ℕ} (hn : 8 ≤ n) (hp : Admissible n p) :
    Nat.Coprime 2 p := by
  apply coprime_of_distinct_primes (prime_iff_isPrime 2 |>.mp Nat.prime_two) hp.1
  intro he
  subst p
  have hh := Nat.pow_le_pow_left hn 9
  exact (not_le_of_gt hp.2.1) ((by decide : 2^25 ≤ 8^9).trans hh)

theorem row_uniq {n q : ℕ} {a : ℕ → ℕ} {A S : Finset ℕ}
    (hs : ∀ p ∈ S, Admissible n p) (hq : Admissible n q)
    (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q) :
    ∀ x ∈ A, ∀ y ∈ A, x ≠ y →
      ((S.erase q).filter fun p => x % p = y % p).card ≤ 1 := by
  intro x hx y hy hne
  let T := (S.erase q).filter fun p => x % p = y % p
  have he : (insert q T).card ≤ 2 := by
    apply Centers.one_center (hm x hx).1 (hm y hy).1 hne.symm
    intro p hp
    rcases mem_insert.mp hp with rfl|hp
    · exact ⟨hq,(hm x hx).2.symm.trans (hm y hy).2⟩
    exact ⟨hs p (mem_erase.mp (mem_filter.mp hp).1).2,(mem_filter.mp hp).2⟩
  rw [card_insert_of_notMem (show q ∉ T by simp [T])] at he
  change T.card ≤ 1
  omega

theorem degree_sum (P A : Finset ℕ) (a : ℕ → ℕ) :
    (∑ m ∈ A, degree P a m) = ∑ p ∈ P, (A.filter fun m => a p % p = m % p).card := by
  simp only [degree,card_filter]
  rw [sum_comm]

private theorem triple_row_good {n K W q : ℕ} {a : ℕ → ℕ} {A S : Finset ℕ}
    (hn : 8 ≤ n) (hk : 0 < K) (hS : S.card ≤ K*W^2) (ha : A.card ≤ K*W^2)
    (hs : ∀ p ∈ S, Admissible n p) (hq : Admissible n q)
    (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q) :
    (∑ p ∈ S.erase q, (A.filter fun m =>
      a p % p = m % p ∧ K ≤ (continuations A m p).card).card) ≤ 2*W*A.card := by
  let P := S.erase q
  let T := fun m => P.filter fun p => a p % p = m % p ∧ K ≤ (continuations A m p).card
  have hp (p : ℕ) (h : p ∈ P) := hs p (mem_erase.mp h).2
  have hc := triple_partial K P A a T (fun p h => ((prime_iff_isPrime p).mpr (hp p h).1).pos)
    (row_uniq hs hq hm) (fun p h => odd_mod hn (hp p h)) (fun _ _ _ h => mem_filter.mp h)
  have he : (∑ p ∈ S.erase q, (A.filter fun m =>
      a p % p = m % p ∧ K ≤ (continuations A m p).card).card) = ∑ m ∈ A, (T m).card := by
    simp only [T,P,card_filter]
    rw [sum_comm]
  rw [he]
  have hp' : P.card ≤ K*W^2 := card_erase_le.trans hS
  apply (Nat.pow_le_pow_iff_left (n := 2) (by decide)).mp
  apply Nat.le_of_mul_le_mul_left _ hk
  calc
    _ ≤ _ := hc
    _ ≤ A.card^2 * (4*(K*W^2)) := Nat.mul_le_mul_left _ (by omega)
    _ = _ := by ring

private theorem simultaneous {n q p : ℕ} (a : ℕ → ℕ)
    (hp : Admissible n p) (hq : Admissible n q) (hne : p ≠ q) :
    ∃ r : ℕ, ∀ m : ℕ, a p % p = m % p → a q % q = m % q → r % (p*q) = m % (p*q) := by
  have hc := coprime_of_distinct_primes hp.1 hq.1 hne
  obtain ⟨r,hrp,hrq⟩ := Nat.chineseRemainder hc (a p) (a q)
  exact ⟨r,fun _ h₁ h₂ =>
    (Nat.modEq_and_modEq_iff_modEq_mul hc).mp ⟨hrp.trans h₁,hrq.trans h₂⟩⟩

/-- Permite reutilizar la partición entre pocos y muchos pasos para distintas
familias de configuraciones. L limita el tamaño de A en la segunda estimación. -/
theorem row_transfer {α : Type} {n R K W L D C F b q : ℕ} {a : ℕ → ℕ} {A S : Finset ℕ}
    (stepsAt : ℕ → ℕ → Finset α)
    (hw : 0 < W) (hr : R ≤ W*L) (hc' : (C+1)*(K+1)*S.card ≤ R)
    (hdiv : (∑ p ∈ S, R/p) ≤ R)
    (hs : ∀ p ∈ S, Admissible n p) (hq : Admissible n q)
    (hA : A ⊆ Ico b (b+R*q))
    (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q)
    (hc : ∀ (H : Finset ℕ) (t r p : ℕ), 0 < t → p ∣ t → H ⊆ A →
      (∀ m ∈ H, r % t = m % t ∧ (stepsAt m p).card < K) →
      D*H.card ≤ (R*q)/t+C*(K+1))
    (hgood : A.card ≤ L → (∑ p ∈ S.erase q, (A.filter fun m =>
      a p % p = m % p ∧ K ≤ (stepsAt m p).card).card) ≤ (F+2)*W*A.card) :
    D * (∑ m ∈ A, degree S a m) ≤ 2*R + (F+3)*D*W*A.card := by
  let P := S.erase q
  let U := fun p => A.filter fun m => a p % p = m % p
  have hqp : 0 < q := ((prime_iff_isPrime _).mpr hq.1).pos
  have hu (p : ℕ) (h : p ∈ P) :
      ∃ r : ℕ, 0 < p*q ∧ ∀ m ∈ U p, r % (p*q) = m % (p*q) := by
    obtain ⟨hne,hp⟩ := mem_erase.mp h
    obtain ⟨r,hrr⟩ := simultaneous a (hs p hp) hq hne
    refine ⟨r,Nat.mul_pos ((prime_iff_isPrime _).mpr (hs p hp).1).pos hqp,?_⟩
    intro m h
    exact hrr m (mem_filter.mp h).2 (hm m (mem_filter.mp h).1).2
  have hd : (∑ p ∈ P, R/p) ≤ R := (sum_le_sum_of_subset (erase_subset _ _)).trans hdiv
  have hcp : C*(K+1)*P.card ≤ R :=
    (Nat.mul_le_mul (Nat.mul_le_mul_right _ (Nat.le_succ C)) card_erase_le).trans hc'
  have hp : P.card ≤ R := card_erase_le.trans
    ((Nat.le_mul_of_pos_left S.card (show 0 < (C+1)*(K+1) by positivity)).trans hc')
  have hed : (∑ m ∈ A, degree S a m) ≤ (∑ p ∈ P, (U p).card) + A.card := by
    rw [degree_sum]
    by_cases h : q ∈ S
    · have he := add_sum_erase S (fun p => (U p).card) h
      have hl : (U q).card ≤ A.card := card_filter_le _ _
      change (∑ p ∈ S, (U p).card) ≤ (∑ p ∈ S.erase q, (U p).card) + _
      omega
    · unfold P
      rw [erase_eq_of_notMem h]
      exact Nat.le_add_right _ _
  have hx : D * (∑ p ∈ P, (U p).card) ≤ 2*R + D*((F+2)*W*A.card) := by
    rcases le_total A.card L with ha|ha
    · let B := fun p => (U p).filter fun m => (stepsAt m p).card < K
      let G := fun p => A.filter fun m =>
        a p % p = m % p ∧ K ≤ (stepsAt m p).card
      have he (p : ℕ) : (U p).card = (B p).card + (G p).card := by
        simpa only [B,G,U,filter_filter,not_lt] using
          (card_filter_add_card_filter_not (s := U p) (fun m => (stepsAt m p).card < K)).symm
      have hb (p : ℕ) (h : p ∈ P) : D*(B p).card ≤ R/p + C*(K+1) := by
        obtain ⟨r,hpos,hu'⟩ := hu p h
        have hsub : B p ⊆ U p := filter_subset _ _
        have hh := hc (B p) (p*q) r p hpos (dvd_mul_right _ _)
          (Subset.trans hsub (filter_subset _ _))
          (fun m h => ⟨hu' m (hsub h),(mem_filter.mp h).2⟩)
        rwa [Nat.mul_div_mul_right _ _ hqp] at hh
      have hb' := sum_le_sum hb
      rw [← mul_sum, sum_add_distrib, sum_const, smul_eq_mul, Nat.mul_comm P.card] at hb'
      have hg : (∑ p ∈ P, (G p).card) ≤ (F+2)*W*A.card := hgood ha
      simp only [he,sum_add_distrib,Nat.mul_add]
      exact Nat.add_le_add (by omega) (Nat.mul_le_mul_left _ hg)
    · have hb (p : ℕ) (h : p ∈ P) : (U p).card ≤ R/p + 1 := by
        obtain ⟨r,hpos,hu'⟩ := hu p h
        have hsub : U p ⊆ (Ico b (b+R*q)).filter fun m => r % (p*q) = m % (p*q) :=
          fun m h => mem_filter.mpr ⟨hA (mem_filter.mp h).1,hu' m h⟩
        have hh := (card_le_card hsub).trans (class_card ..)
        rwa [Nat.mul_div_mul_right _ _ hqp] at hh
      have hb' := sum_le_sum hb
      rw [sum_add_distrib,sum_const,smul_eq_mul,Nat.mul_one] at hb'
      have hw' : R ≤ W*A.card := hr.trans (Nat.mul_le_mul_left _ ha)
      have hmax : (∑ p ∈ P, (U p).card) ≤ (F+2)*W*A.card := by
        have hmin : (∑ p ∈ P, (U p).card) ≤ 2*W*A.card := by rw [mul_assoc]; omega
        exact hmin.trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by omega)))
      exact (Nat.mul_le_mul_left D hmax).trans (Nat.le_add_left _ _)
  have he := Nat.mul_le_mul_left D hed
  rw [Nat.mul_add] at he
  have hf := Nat.mul_le_mul_left D (Nat.le_mul_of_pos_left A.card hw)
  rw [show (F+3)*D*W*A.card = D*((F+2)*W*A.card)+D*(W*A.card) by ring]
  omega

theorem triple_row (D : ℕ) :
    ∃ C : ℕ, ∀ (n R K W b q : ℕ) (a : ℕ → ℕ) (A S : Finset ℕ),
      8 ≤ n → 0 < K → 0 < W → R ≤ K*W^3 → S.card ≤ K*W^2 →
      C*(K+1)*S.card ≤ R → (∑ p ∈ S, R/p) ≤ R →
      (∀ p ∈ S, Admissible n p) → Admissible n q → A ⊆ Ico b (b+R*q) →
      (∀ m ∈ A, m ≤ n ∧ a q % q = m % q) →
      D * (∑ m ∈ A, degree S a m) ≤ 2*R + 3*D*W*A.card := by
  obtain ⟨C,hc⟩ := sparse_count D
  refine ⟨C+1,?_⟩
  intro n R K W b q a A S hn hk hw hr hS hc' hdiv hs hq hA hm
  refine row_transfer (L:=K*W^2) (C:=C) (F:=0) (continuations A) hw
    (hr.trans (le_of_eq (by ring))) hc' hdiv hs hq hA hm ?_ ?_
  · intro H t r p ht hd hsub ht'
    exact hc A H K b (R*q) t r p ht hd hsub hA ht'
  · intro ha
    exact triple_row_good hn hk hS ha hs hq hm

#print axioms row_transfer
#print axioms triple_row
end Erdos688.AP
