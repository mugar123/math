import FanDefinitions
import RothTwice

/-!
# Orígenes escasos para seis índices posteriores

Se refleja la ventana de Varnavides, se retira su primer índice ocupado
y se aplica el patrón de Roth dos veces a los restantes.
-/
namespace Erdos688.AP
open Finset

private theorem after_min_length (D : ℕ) :
    ∃ M : ℕ, 0 < M ∧ ∀ F : Finset ℕ, F ⊆ range M →
      (∀ a ∈ F, ∀ t h k l : ℕ, 0 < t → 0 < h → h < k → h+l = 2*k → t+2*k ≤ M →
       a+t ∈ F → a+t+h ∈ F → a+t+2*h ∈ F → a+t+k ∈ F → a+t+2*k ∈ F → a+t+l ∈ F → False) →
      D*F.card ≤ M := by
  obtain ⟨M,hM,hfree⟩ := six_length (2*D)
  have hD : 2*D ≤ M := by
    have h := hfree {0} (singleton_subset_iff.mpr (mem_range.mpr hM))
    rw [card_singleton,mul_one] at h
    apply h
    rintro h k l hh _ _ _ ⟨x,_,hx,_⟩
    rw [mem_singleton,mul_one] at hx
    omega
  refine ⟨M,hM,?_⟩
  intro F hF hf
  by_cases hn : F.Nonempty
  · let a := F.min' hn
    have ha : a ∈ F := min'_mem F hn
    have h : 2*D*(F.erase a).card ≤ M := by
      apply hfree _ (Subset.trans (erase_subset _ _) hF)
      rintro h k l hh hk hl _ ⟨x,hx,h₁,h₂,h₃,h₄,h₅⟩
      simp only [mul_one,mem_erase] at hx h₁ h₂ h₃ h₄ h₅
      have hax : a ≤ x := min'_le F x hx.2
      have he := mem_range.mp (hF h₄.2)
      have eq : a+(x-a)=x := by omega
      apply hf a ha (x-a) h k l (by omega) hh hk hl (by omega)
      all_goals rw [eq]
      · exact hx.2
      · exact h₁.2
      · exact h₂.2
      · exact h₃.2
      · exact h₄.2
      · exact h₅.2
    rw [← card_erase_add_one ha, Nat.mul_add, Nat.mul_one]
    rw [Nat.mul_assoc] at h
    omega
  · simp [not_nonempty_iff_eq_empty.mp hn]


private theorem fan_window {A B : Finset ℕ} {M y u p : ℕ} (hB : B ⊆ A)
    (hu : 0 < u) (hp : p ∣ u) (hf : ∀ m ∈ B, u ∉ fanSteps A m p M)
    (F : Finset ℕ) (hF : F = (window B M u y).image (fun i => M-1-i)) :
    ∀ a ∈ F, ∀ t h k l : ℕ, 0 < t → 0 < h → h < k → h+l = 2*k → t+2*k ≤ M →
       a+t ∈ F → a+t+h ∈ F → a+t+2*h ∈ F → a+t+k ∈ F → a+t+2*k ∈ F → a+t+l ∈ F → False := by
  intro a ha t h k l ht hh hk hl hm h₀ h₁ h₂ h₃ h₄ h₅
  rw [hF] at ha
  obtain ⟨i,hi,hai⟩ := mem_image.mp ha
  obtain ⟨hiM,hx⟩ := mem_filter.mp hi
  obtain ⟨x,hx,hxy⟩ := mem_image.mp hx
  have hi' := mem_range.mp hiM
  have hit (j : ℕ) (hj : a+j ∈ F) : x+j*u ∈ A := by
    rw [hF] at hj
    obtain ⟨k,hk,hak⟩ := mem_image.mp hj
    obtain ⟨hkM,hz⟩ := mem_filter.mp hk
    obtain ⟨z,hz,hzy⟩ := mem_image.mp hz
    have hk' := mem_range.mp hkM
    have he : i = k+j := by omega
    rw [he,add_mul] at hxy
    rw [show x+j*u = z by omega]
    exact hB hz
  apply hf x hx
  simp only [Nat.add_assoc] at h₁ h₂ h₃ h₄ h₅
  exact mem_fanSteps.mpr ⟨hu,hp,t,h,k,l,ht,hh,hk,hl,hm,hit _ h₀,hit _ h₁,
    hit _ h₂,hit _ h₃,hit _ h₄,hit _ h₅⟩

private theorem fan_half_subset (H : Finset ℕ) (B : ℕ → Finset ℕ) (N : ℕ)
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


theorem fan_sparse (D : ℕ) :
    ∃ C M : ℕ, ∀ (A H : Finset ℕ) (K b L t a p : ℕ), 0 < t → p ∣ t →
      H ⊆ A → A ⊆ Ico b (b+L) →
      (∀ m ∈ H, a % t = m % t ∧ (fanSteps A m p M).card < K) →
      D * H.card ≤ L/t + C*(K+1) := by
  obtain ⟨M,hM,hfree⟩ := after_min_length (2*D)
  refine ⟨M*2+M+1,M,?_⟩
  intro A H K b L t a p ht hpt hH hA hs
  let bad := fun m => (fanSteps A m p M).image fun d => d/t
  have hb (m : ℕ) (hm : m ∈ H) : (bad m).card ≤ K :=
    card_image_le.trans (hs m hm).2.le
  obtain ⟨r,hr,hc⟩ := fan_half_subset H bad _ hb
  obtain ⟨hr₁,hr₂⟩ := mem_Icc.mp hr
  let B := H.filter fun m => r ∉ bad m
  have hB : B ⊆ H := filter_subset _ _
  have hgood (m : ℕ) (hm : m ∈ B) : r*t ∉ fanSteps A m p M := by
    intro he
    exact (mem_filter.mp hm).2 (mem_image.mpr ⟨r*t,he,Nat.mul_div_cancel _ ht⟩)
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

    let W := window B M (r*t) y
    let F := W.image (fun i => M-1-i)
    have hW : W ⊆ range M := filter_subset _ _
    have hc' : F.card = W.card := by
      refine card_image_of_injOn ?_
      intro i hi j hj he
      have := mem_range.mp (hW hi)
      have := mem_range.mp (hW hj)
      change M-1-i = M-1-j at he
      omega
    change 2*D * W.card ≤ M
    rw [← hc']
    apply hfree
    · intro i hi
      obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
      exact mem_range.mpr (by omega)
    exact fan_window (Subset.trans hB hH) (Nat.mul_pos hr₁ ht)
      (dvd_mul_of_dvd_right hpt r) hgood F rfl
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
    _ ≤ L/t + M*(2*K+1) + 1 := by gcongr
    _ ≤ _ := by
      rw [show (M*2+M+1)*(K+1) = M*(2*K+1)+1+M*2+(M+1)*K by ring]
      omega

#print axioms fan_sparse
end Erdos688.AP
