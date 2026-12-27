import OutsideRows

/-!
# Un único residuo no nulo para cada cofactor compatible

Si el primo no divide al cofactor k, el cambio de variable d = k ℓ
induce una permutación de los residuos. En ambos sentidos el primo
desplazado excluye exactamente un residuo reducido de ℓ.
-/
namespace Erdos688.Outside
open Finset

variable {r : Bool} {n a p c k : ℕ}

theorem residue_surj (f : ℕ → ℕ) (hp : 0 < p)
    (hinj : ∀ i j, f i ≡ f j [MOD p] → i ≡ j [MOD p]) (t : ℕ) :
    ∃ i < p, f i ≡ t [MOD p] := by
  let g (i : ℕ) := f i % p
  have he : (range p).image g = range p := by
    refine eq_of_subset_of_card_le (image_subset_iff.mpr fun i _ =>
      mem_range.mpr (Nat.mod_lt _ hp)) ?_
    suffices ((range p).image g).card = (range p).card from this.ge
    refine card_image_of_injOn ?_
    intro i hi j hj hij
    have hc : i%p = j%p := hinj i j hij
    rw [Nat.mod_eq_of_lt (mem_range.mp hi), Nat.mod_eq_of_lt (mem_range.mp hj)] at hc
    exact hc
  have ht : t%p ∈ (range p).image g := he.symm ▸ (mem_range.mpr (Nat.mod_lt _ hp))
  obtain ⟨i,hi,hu⟩ := mem_image.mp ht
  exact ⟨i,mem_range.mp hi,hu⟩

theorem mark_lift (hp : p.Prime) (hk : ¬p ∣ k) :
    ∃ i < p, mark r n a p c (k*i) := by
  have hc := (hp.coprime_iff_not_dvd.mpr hk).gcd_eq_one
  cases r with
  | false =>
    exact residue_surj (fun i => k*i) hp.pos
      (fun _ _ h => Nat.ModEq.cancel_left_of_coprime hc h) (a+c)
  | true =>
    exact residue_surj (fun i => k*i+c) hp.pos
      (fun _ _ h => Nat.ModEq.cancel_left_of_coprime hc
        (Nat.ModEq.add_right_cancel' c h)) (a+n+1)

theorem one_residue (hp : p.Prime) (hk : ¬p ∣ k) (hm : ¬fixedAt r n a p c) :
    ∃ i, 0 < i ∧ i < p ∧ ∀ l, mark r n a p c (k*l) ↔ l % p = i := by
  obtain ⟨i,hi,he⟩ := mark_lift (r:=r) (n:=n) (a:=a) (c:=c) hp hk
  have hx : i ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at he
    exact hm he
  refine ⟨i,Nat.pos_of_ne_zero hx,hi,?_⟩
  intro l
  have hc := (hp.coprime_iff_not_dvd.mpr hk).gcd_eq_one
  constructor
  · intro h
    have hi' : l%p = i%p := Nat.ModEq.cancel_left_of_coprime hc (mark_same h he)
    exact hi'.trans (Nat.mod_eq_of_lt hi)
  · intro h
    have hl : l ≡ i [MOD p] := h.trans (Nat.mod_eq_of_lt hi).symm
    exact (mark_move (hl.mul_left k)).mpr he

#print axioms residue_surj
#print axioms mark_lift
#print axioms one_residue
end Erdos688.Outside
