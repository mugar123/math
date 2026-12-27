import ReturnStarts
import RothPattern

/-!
# Segunda aplicación de Roth

La familia de diferencias para el patrón de seis índices es común a
todas las parejas de primos. Cada elemento de esa familia se puede
cargar de nuevo a lo sumo dos veces. El exponente pasa a 4/7.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

theorem subcharges {n : ℕ} (a : ℕ → ℕ) (hn : 1 < n) {S T : Finset ℕ}
    (hs : S ⊆ interval n) (ht : T ⊆ AP.steps S) :
    (∑ e ∈ pool n a, (T.filter fun t => period e ∣ t).card) ≤ 2*T.card := by
  simp only [card_filter]
  rw [sum_comm]
  calc
    _ ≤ ∑ _t ∈ T, 2 := by
      refine sum_le_sum fun t hh => ?_
      rw [← card_filter]
      exact two_orders a hn (step_bound hs (ht hh)).1 (step_bound hs (ht hh)).2
    _ = _ := by simp [Nat.mul_comm]

theorem mass_six (D : ℕ) : ∃ C : ℕ,
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (S : Finset ℕ), S ⊆ interval n →
      n ≤ D*(∑ x ∈ S, (links n a x).card) → n^4 ≤ C*S.card^7 := by
  obtain ⟨M,P,hM⟩ := AP.pattern_count (3*D)
  refine ⟨(M*2)^4*P,?_⟩
  filter_upwards [eventually_gt_atTop (1:ℕ),few_pairs M,pool_length] with
    n hn hc hl a S hs hm
  obtain ⟨T,ht,hp,ha⟩ := hM S
  have hi : S ⊆ Ico 1 (1+n) := by
    intro x hx
    have := point_bounds (hs hx)
    exact mem_Ico.mpr ⟨this.1,by omega⟩
  have he (e) (h : e ∈ pool n a) :
      3*D*(S.filter fun x => e ∈ links n a x).card ≤ n / period e +
        M*(1 + (T.filter fun t => period e ∣ t).card) := by
    obtain ⟨y,_,hy⟩ := mem_biUnion.mp h
    refine le_trans (Nat.mul_le_mul_left _ (card_le_card ?_))
      (ha 1 n (period e) y (period_info hn h).1 hi)
    intro x hx
    obtain ⟨hx',hx⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨hx',link_class hn hy hx⟩
  have hw := sum_le_sum he
  rw [← mul_sum,flip_links a hs,sum_add_distrib,← mul_sum,sum_add_distrib,
    sum_const,smul_eq_mul,mul_one,mul_add,mul_assoc 3] at hw
  have hh := Nat.mul_le_mul_left M (subcharges a hn hs ht)
  rw [← mul_assoc] at hh
  have h1 := hc a
  have h2 := hl a
  have hd : n ≤ M*2*T.card := by omega
  refine (Nat.pow_le_pow_left hd 4).trans ?_
  rw [mul_pow,mul_assoc ((M*2)^4)]
  exact Nat.mul_le_mul_left _ hp

theorem six_starts (J K : ℕ) : ∃ B D : ℕ, 0 < B ∧
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ) (C : Finset (ℕ × ℕ → ℕ)),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      C.card ≤ J → (∀ R ∈ C, Scale n B a R) →
      n ≤ D*(AP.steps (starts n a E Z B C)).card ∧
      n^4 ≤ D*(starts n a E Z B C).card^7 := by
  obtain ⟨B,hb,hm⟩ := simultaneous J K
  obtain ⟨D,hd⟩ := project_mass 1000000
  obtain ⟨P,hp⟩ := mass_six 1000000
  refine ⟨B,max D P,hb,?_⟩
  filter_upwards [hm,hd,hp] with n hh hx hy a E Z C hu he hz hs hc hr
  have ht := hh a E Z C hu he hz hs hc hr
  have h := (show n ≤ 19*n by omega).trans
    (ht.trans (Nat.mul_le_mul_left _ (starts_links n a E Z B C)))
  have hi := starts_subset n a E Z B C
  exact ⟨(hx a _ hi h).1.trans (Nat.mul_le_mul_right _ (le_max_left _ _)),
    (hy a _ hi h).trans (Nat.mul_le_mul_right _ (le_max_right _ _))⟩

#print axioms subcharges
#print axioms mass_six
#print axioms six_starts
end Erdos688.Return
