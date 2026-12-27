import CenterExample

/-!
# Valor exacto del supremo en 71

Los primos desde 5 tienen una capacidad nominal de 75 posiciones.
Se descuentan primero las intersecciones con la clase de 5. Con el
mejor residuo para 5, la clase de 7 ya no puede aportar nueve puntos
nuevos. El total restante no llega a 71.
-/

namespace Erdos688.Center
open Finset PrimeBridge

def quota71 (r p : ℕ) :=
  if p = 5 then (if r = 1 then 15 else 14)
  else if p = 7 then (if r = 1 then 8 else 9)
  else if p = 11 then 6 else if p = 13 then 5 else (71+p-1)/p

def fresh71 (r p s : ℕ) : Finset ℕ :=
  (Icc 1 71).filter fun m =>
    if p = 5 then r = m%5 else s = m%p ∧ r ≠ m%5

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem initial71 :
    ∀ r ∈ range 5, ∀ p ∈ eligible 13 4, ∀ s ∈ range p,
      (fresh71 r p s).card ≤ quota71 r p := by
  decide +kernel

theorem quota_bound71 (a : ℕ → ℕ) (p : ℕ) (hp : p ∈ eligible 71 4) :
    (fresh71 (a 5 % 5) p (a p % p)).card ≤ quota71 (a 5 % 5) p := by
  obtain ⟨hl,hh⟩ := mem_filter.mp hp
  by_cases hu : p ≤ 13
  · have hs : p ∈ eligible 13 4 := mem_filter.mpr
      ⟨mem_Ioc.mpr ⟨(mem_Ioc.mp hl).1,hu⟩,hh⟩
    exact initial71 _ (mem_range.mpr (Nat.mod_lt _ (by decide))) _ hs _
      (mem_range.mpr (Nat.mod_lt _ hh.pos))
  have hsub : fresh71 (a 5 % 5) p (a p % p) ⊆ (classMembers 71 p (a p)).toFinset := by
    intro m hm
    obtain ⟨hm,he⟩ := mem_filter.mp hm
    rw [ite_eq_right (by omega : p ≠ 5)] at he
    exact List.mem_toFinset.mpr ((mem_classMembers ..).mpr ⟨mem_Icc.mp hm,he.1⟩)
  have he : quota71 (a 5 % 5) p = (71+p-1)/p := by
    unfold quota71
    split_ifs <;> omega
  rw [he]
  exact (card_le_card hsub).trans ((List.toFinset_card_le _).trans (class_upper _ _ _ hh.pos))

set_option maxRecDepth 8192 in
theorem no_cover71_from_five :
    ¬∃ a : ℕ → ℕ, ∀ m ∈ Icc 1 71, ∃ p ∈ eligible 71 4, a p % p = m % p := by
  rintro ⟨a,ha⟩
  let r := a 5 % 5
  let R := fun p => fresh71 r p (a p % p)
  have hs : Icc 1 71 ⊆ (eligible 71 4).biUnion R := by
    intro m hm
    by_cases h : r = m % 5
    · exact mem_biUnion.mpr ⟨5,by decide +kernel,mem_filter.mpr ⟨hm,by simpa using h⟩⟩
    obtain ⟨p,hp,he⟩ := ha m hm
    have hn : p ≠ 5 := by rintro rfl; exact h he
    exact mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hm,by simpa only [ite_eq_right hn] using And.intro he h⟩⟩
  have hc : ∀ t ∈ range 5, (∑ p ∈ eligible 71 4, quota71 t p) = 70 := by decide +kernel
  have ht := (card_le_card hs).trans (card_biUnion_le.trans (sum_le_sum (quota_bound71 a)))
  have hb := hc _ (mem_range.mpr (Nat.mod_lt (a 5) (by decide)))
  have hm : (Icc 1 71 : Finset ℕ).card = 71 := by decide +kernel
  omega

theorem admissible71_iff (c : ℝ) :
    Erdos688Prop 71 c ↔ c < Real.log 3 / Real.log 71 := by
  have hc : c < Real.log 3 / Real.log 71 ↔ (71:ℝ)^c < 3 := by
    rw [lt_div_iff₀ (Real.log_pos (by norm_num : (1:ℝ) < 71)),
      Real.rpow_lt_iff_lt_log (by norm_num : (0:ℝ) < 71) (by norm_num : (0:ℝ) < 3)]
  rw [hc]
  constructor
  · intro h
    by_contra! hcut
    obtain ⟨a,ha⟩ := h
    apply no_cover71_from_five
    refine ⟨a,?_⟩
    intro m hm
    obtain ⟨p,hp,hl,hu,he⟩ := ha m (mem_Icc.mp hm).1 (mem_Icc.mp hm).2
    have h₃ : 3 < p := by exact_mod_cast hcut.trans_lt hl
    have h₄ : p ≠ 4 := by rintro rfl; exact (by decide : ¬ Nat.Prime 4) hp
    exact ⟨p,mem_filter.mpr ⟨mem_Ioc.mpr ⟨by omega,hu⟩,hp⟩,he⟩
  intro h
  refine ⟨example71,?_⟩
  intro m hl hu
  obtain ⟨p,hp,he⟩ := realize71 m (mem_Icc.mpr ⟨hl,hu⟩)
  obtain ⟨hi,hp⟩ := mem_filter.mp hp
  have h₃ : 3 ≤ p := (mem_Ioc.mp hi).1
  exact ⟨p,hp,h.trans_le (by exact_mod_cast h₃),(mem_Ioc.mp hi).2,he⟩

theorem exact71 : epsilonFunction 71 = Real.log 3 / Real.log 71 := by
  have h0 : 0 ≤ Real.log 3 / Real.log 71 :=
    div_nonneg (Real.log_nonneg (by norm_num)) (Real.log_nonneg (by norm_num))
  apply le_antisymm
  · exact sup_le_of_no_cover (by decide) h0 (fun h => (lt_irrefl _) ((admissible71_iff _).mp h))
  by_contra! h
  obtain ⟨c,hl,hu⟩ := exists_between h
  exact hl.not_ge (exponent_le_sup (by decide) ((admissible71_iff c).mpr hu))

#print axioms initial71
#print axioms quota_bound71
#print axioms no_cover71_from_five
#print axioms admissible71_iff
#print axioms exact71
end Erdos688.Center
