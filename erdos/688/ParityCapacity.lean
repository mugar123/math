import ParityPopulation

/-!
# Capacidad en la paridad opuesta a un centro cualquiera

El número de posiciones expuestas admite una pérdida por hueco. En cada
primo libre se cuenta una posición y, hasta la mitad, a lo sumo otra.
-/
namespace Erdos688.Center.Side
open Finset PrimeBridge

variable {n b p : ℕ} {y : ℝ}

theorem one_row (a : ℕ) (H : Finset ℕ)
    (hH : H ⊆ Icc 1 n) (ho : ∀ m ∈ H, m % 2 = (b+1)%2)
    (hn : 8 ≤ n) (hp : p.Prime) (h : n/4 < p) :
    (H.filter fun m => a % p = m % p).card ≤ 1 + if p ≤ n/2 then 1 else 0 := by
  let S := H.filter fun m => a % p = m % p
  change S.card ≤ _
  by_cases hs : S.Nonempty
  · obtain ⟨x,hx⟩ := hs
    have hc : Nat.Coprime 2 p := (hp.coprime_iff_not_dvd.mpr
      fun hd => (show 2 < p by omega).not_ge (Nat.le_of_dvd (by decide) hd)).symm
    have hsub : S ⊆ (classMembers n (2*p) x).toFinset := by
      intro m hm
      obtain ⟨hm,he⟩ := mem_filter.mp hm
      obtain ⟨hx,he'⟩ := mem_filter.mp hx
      exact List.mem_toFinset.mpr ((mem_classMembers ..).mpr ⟨mem_Icc.mp (hH hm),
        (Nat.modEq_and_modEq_iff_modEq_mul hc).mp
          ⟨(ho _ hx).trans (ho _ hm).symm, he'.symm.trans he⟩⟩)
    have hpos : 0 < 2*p := by omega
    refine (card_le_card hsub).trans ((List.toFinset_card_le _).trans
      ((class_upper _ _ _ hpos).trans ?_))
    split <;> exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr (by omega))
  simp [not_nonempty_iff_eq_empty.mp hs]

theorem half_filter (n : ℕ) :
    ((high n n).filter fun p => p ≤ n/2) = high n (n/2) := by
  ext p
  simp only [mem_filter,mem_high]
  exact ⟨fun h => ⟨h.1.1,h.2,h.1.2.2⟩,fun h => ⟨⟨h.1,h.2.1.trans
    (by omega : n/2 ≤ n),h.2.2⟩,h.2.1⟩⟩

theorem capacity (hn : 8 ≤ n) (hb : b ≤ n) (y : ℝ) (a : ℕ → ℕ) :
    (exposed n b y).card ≤
    (holes n b y a).card + ((high n n).card + (high n (n/2)).card) := by
  classical
  let H := exposed n b y
  let row := fun p => H.filter fun x => a p % p = x % p
  have hs : H ⊆ holes n b y a ∪ (high n n).biUnion row := by
    intro x hx
    by_cases hc : covered n b y a x
    · obtain ⟨p,hp,he⟩ := exposed_high hn hb hx hc
      exact mem_union_right _ (mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hx,he⟩⟩)
    exact mem_union_left _ (mem_filter.mpr ⟨(exposed_spec hn hb hx).1,hc⟩)
  have he (p : ℕ) (hp : p ∈ high n n) :
      (row p).card ≤ 1 + if p ≤ n/2 then 1 else 0 := by
    obtain ⟨hl,_,hpr⟩ := mem_high.mp hp
    exact one_row (a p) H (fun _ hx => (exposed_spec hn hb hx).1)
      (fun _ hx => (exposed_spec hn hb hx).2.1) hn hpr hl
  have hh := sum_le_sum he
  rw [sum_add_distrib,←sum_filter,half_filter,sum_const,sum_const] at hh
  simp only [smul_eq_mul,mul_one] at hh
  exact ((card_le_card hs).trans (card_union_le _ _)).trans
    (Nat.add_le_add_left (card_biUnion_le.trans hh) _)

/-- Desigualdad (5), con la cota inferior de las distancias impares
expresada por dos cuentas de lisos en cada lado del centro. -/
theorem parity_cost (hn : 8 ≤ n) (hb : b ≤ n) (hy : ⌊y⌋₊ ≤ n/4) (a : ℕ → ℕ) :
    (smoothUpTo y b).card + (smoothUpTo y (n-b)).card +
      Nat.primeCounting (max b (n/4)) + Nat.primeCounting (max (n-b) (n/4)) ≤
    (smoothUpTo y (b/2)).card + (smoothUpTo y ((n-b)/2)).card +
      Nat.primeCounting n + Nat.primeCounting (n/2) + (holes n b y a).card + 1 := by
  have h₁ := high_count n n
  have h₂ := high_count n (n/2)
  rw [max_eq_left (by omega : n/4 ≤ n)] at h₁
  rw [max_eq_left (by omega : n/4 ≤ n/2)] at h₂
  have h₃ := side_count hy b
  have h₄ := side_count hy (n-b)
  have h₅ := exposed_count hn b y
  have h₆ := capacity hn hb y a
  omega

#print axioms one_row
#print axioms capacity
#print axioms parity_cost
end Erdos688.Center.Side
