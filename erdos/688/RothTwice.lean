import SixPattern
import Varnavides

/-!
# Dos aplicaciones de Roth

En un conjunto denso hay un origen con muchos pasos de progresiones de
tres términos. Si no lo hubiera, para algún paso auxiliar r bastaría
quitar pocos orígenes para que todas las ventanas de paso r fueran libres
de triples. Aplicamos Roth de nuevo a los pasos del origen elegido.
-/
namespace Erdos688.AP
open Finset

private def starts (F : Finset ℕ) (M x : ℕ) :=
  (range M).filter fun h => 0 < h ∧ x+h ∈ F ∧ x+2*h ∈ F

private def bad (F : Finset ℕ) (M N x : ℕ) :=
  (Icc 1 N ×ˢ starts F M x).image fun p => p.2/p.1

private theorem thin_starts (F : Finset ℕ) {D N R : ℕ} (hN : 0 < N) (hR : 0 < R)
    (hF : F ⊆ range (N*R))
    (hs : ∀ x ∈ F, 2*D*N*N*(starts F (N*R) x).card ≤ N*R) :
    ∃ r ∈ Icc 1 R, 2*D*(F.filter fun x => r ∈ bad F (N*R) N x).card ≤ N*R := by
  let B := bad F (N*R) N
  have hb (x : ℕ) (hx : x ∈ F) : 2*D*(B x).card ≤ R := by
    apply Nat.le_of_mul_le_mul_left _ hN
    calc
      _ ≤ N*(2*D*(Icc 1 N ×ˢ starts F (N*R) x).card) := Nat.mul_le_mul_left _
        (Nat.mul_le_mul_left _ card_image_le)
      _ = 2*D*N*N*(starts F (N*R) x).card := by
        rw [card_product, Nat.card_Icc, Nat.add_sub_cancel]
        ring
      _ ≤ _ := hs x hx
  have he : (∑ r ∈ Icc 1 R, 2*D*(F.filter fun x => r ∈ B x).card) ≤
      ∑ _r ∈ Icc 1 R, N*R := by
    rw [← mul_sum]
    simp only [card_filter]
    rw [sum_comm, mul_sum, sum_const, smul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel]
    calc
      _ ≤ ∑ _x ∈ F, R := by
        refine sum_le_sum fun x hx => ?_
        rw [sum_ite_mem, sum_const, smul_eq_mul, Nat.mul_one]
        exact (Nat.mul_le_mul_left _ (card_le_card inter_subset_right)).trans (hb x hx)
      _ = F.card * R := by simp
      _ ≤ (N*R)*R := Nat.mul_le_mul_right _ ((card_le_card hF).trans_eq (card_range _))
      _ = _ := Nat.mul_comm _ _
  exact exists_le_of_sum_le ⟨1,mem_Icc.mpr ⟨le_rfl,hR⟩⟩ he

private theorem many_starts (F : Finset ℕ) {D N R : ℕ} (hN : 0 < N) (hR : 0 < R)
    (hfree : ∀ B : Finset ℕ, B ⊆ range N → ThreeAPFree (B : Set ℕ) →
      4*D*B.card ≤ N)
    (hF : F ⊆ range (N*R))
    (hs : ∀ x ∈ F, 2*D*N*N*(starts F (N*R) x).card ≤ N*R) :
    D*F.card ≤ N*R := by
  obtain ⟨r,hr,hb⟩ := thin_starts F hN hR hF hs
  obtain ⟨hr₁,hr₂⟩ := mem_Icc.mp hr
  let B := F.filter fun x => r ∉ bad F (N*R) N x
  have hB : B ⊆ F := filter_subset _ _
  have hg (i : ℕ) (hi : 0 < i) (hiN : i ≤ N) : i*r ∉ steps B := by
    intro ht
    obtain ⟨_,x,hx,hy,hz⟩ := (mem_steps _ _).mp ht
    have hu := mem_range.mp (hF (hB hy))
    apply (mem_filter.mp hx).2
    refine mem_image.mpr ⟨(i,i*r),mem_product.mpr ⟨mem_Icc.mpr ⟨hi,hiN⟩,
      mem_filter.mpr ⟨mem_range.mpr (by omega),Nat.mul_pos hi hr₁,hB hy,hB hz⟩⟩,?_⟩
    exact Nat.mul_div_cancel_left _ hi
  let Y := range (N*R+N*r)
  have hy : ∀ i ∈ range N, ∀ x ∈ B, x+i*r ∈ Y := by
    intro i hi x hx
    exact mem_range.mpr (Nat.add_lt_add_of_lt_of_le (mem_range.mp (hF (hB hx)))
      (Nat.mul_le_mul_right _ (mem_range.mp hi).le))
  have hw (y : ℕ) (_ : y ∈ Y) : 4*D*(window B N r y).card ≤ N := by
    apply hfree _ (filter_subset _ _)
    intro i hi j hj k hk he
    rcases lt_trichotomy i j with hlt | h | hgt
    · exact (no_index_triple (Subset.refl B) hr₁ hg hi hj hk he hlt).elim
    · exact h
    · exact (no_index_triple (Subset.refl B) hr₁ hg hk hj hi (by omega) (by omega)).elim
  have h := sum_le_sum hw
  rw [← mul_sum, double_windows B Y N r hy, sum_const, smul_eq_mul,
    Nat.mul_left_comm (4*D) N, Nat.mul_comm Y.card N] at h
  have hc : 4*D*B.card ≤ (N*R+N*r) :=
    (Nat.le_of_mul_le_mul_left h hN).trans_eq (card_range _)
  have he := card_filter_add_card_filter_not (s := F) (fun x => r ∈ bad F (N*R) N x)
  rw [← he, Nat.mul_add]
  rw [Nat.mul_assoc 4] at hc
  rw [Nat.mul_assoc 2] at hb
  have := Nat.mul_le_mul_left N hr₂
  unfold B at hc
  omega

/-- Una longitud común suficiente para el patrón de seis índices. -/
theorem six_length (D : ℕ) :
    ∃ M : ℕ, 0 < M ∧ ∀ F : Finset ℕ, F ⊆ range M →
      (∀ h k l : ℕ, 0 < h → h < k → h+l = 2*k → l < M → ¬ SixAt F h k l 1) →
      D*F.card ≤ M := by
  obtain ⟨N,hN,hfree⟩ := window_length (4*D)
  let K := 2*D*N*N
  let δ : ℝ := ((K:ℝ)+1)⁻¹
  let R := cornersTheoremBound (δ/3) + 1
  have hR : 0 < R := Nat.succ_pos _
  refine ⟨N*R, Nat.mul_pos hN hR, ?_⟩
  intro F hF hf
  apply many_starts F hN hR hfree hF
  intro x hx
  let T := starts F (N*R) x
  have hf' : ∀ h ∈ T, ∀ k ∈ T, ∀ l ∈ T, h+l = k+k → h < k → False := by
    intro h hh k hk l hl he hlt
    obtain ⟨_,hh₁,hh₂,hh₃⟩ := mem_filter.mp hh
    obtain ⟨_,_,hk₂,hk₃⟩ := mem_filter.mp hk
    obtain ⟨hl₁,_,hl₂,_⟩ := mem_filter.mp hl
    apply hf h k l hh₁ hlt (by omega) (mem_range.mp hl₁)
    refine ⟨x,hx,?_⟩
    simp only [mul_one]
    exact ⟨hh₂,hh₃,hk₂,hk₃,hl₂⟩
  have ht : ThreeAPFree (T : Set ℕ) := by
    intro i hi j hj k hk he
    rcases lt_trichotomy i j with hlt | h | hgt
    · exact (hf' i hi j hj k hk he hlt).elim
    · exact h
    · exact (hf' k hk j hj i hi (by omega) (by omega)).elim
  have hδ : 0 < δ := by unfold δ; positivity
  have hn : cornersTheoremBound (δ/3) ≤ N*R :=
    (Nat.le_succ _).trans (Nat.le_mul_of_pos_left R hN)
  have hs : (T.card : ℝ) < δ * (N*R : ℕ) := by
    exact lt_of_not_ge (fun h => roth_3ap_theorem_nat δ hδ hn T (filter_subset _ _) h ht)
  rw [show δ = ((K:ℝ)+1)⁻¹ by rfl, lt_inv_mul_iff₀ (by positivity)] at hs
  have h : (K+1)*T.card < N*R := by exact_mod_cast hs
  rw [Nat.add_mul, Nat.one_mul] at h
  change K*T.card ≤ N*R
  omega

#print axioms six_length
end Erdos688.AP
