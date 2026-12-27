import Capacity

/-!
# Un certificado de imposibilidad para la fase de los primos grandes

Con un módulo estrictamente mayor que n/2 una clase alcanza a lo sumo dos
puntos. Si hay dos aciertos su distancia es al menos el módulo. Un peso
mayor en el centro que en los extremos permite usar ambas restricciones.
-/

open Filter
namespace Erdos688.Center
open Finset PrimeBridge

noncomputable def demand (r t : ℝ) : ℝ := 1 - max 0 (|2*t-1| - r)

noncomputable def budget (r t : ℝ) : ℝ := 1 + max 0 (1 + 2*r - 2*t)

noncomputable def location (n m : ℕ) : ℝ := (m:ℝ) / n

def freePrimes (n : ℕ) := (Ioc (n/2) n).filter Nat.Prime

def Assignable (n : ℕ) (H : Finset ℕ) : Prop :=
  ∃ a : ℕ → ℕ, ∀ m ∈ H, ∃ p ∈ freePrimes n, a p % p = m % p

theorem demand_nonneg {n m : ℕ} {r : ℝ} (hr : 0 ≤ r) (hm : m ∈ Icc 1 n) :
    0 ≤ demand r (location n m) := by
  obtain ⟨hl,hu⟩ := mem_Icc.mp hm
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr (hl.trans hu)
  have hlo : 0 ≤ location n m := by unfold location; positivity
  have hhi : location n m ≤ 1 := (div_le_one hn).mpr (by exact_mod_cast hu)
  unfold demand
  apply sub_nonneg.mpr
  rw [max_le_iff]
  exact ⟨zero_le_one, by
    have := abs_le.mpr (show -1 ≤ 2*location n m - 1 ∧ 2*location n m - 1 ≤ 1 by
      constructor <;> linarith)
    linarith⟩

private theorem pair_cost {n x y p : ℕ} (r : ℝ)
    (hn : 0 < n) (h : x < y) (he : x % p = y % p) :
    demand r (location n x) + demand r (location n y) ≤ budget r (location n p) := by
  have hd : p ∣ y-x := (Nat.modEq_iff_dvd' h.le).mp he
  have hxy : p+x ≤ y := by have := Nat.le_of_dvd (by omega) hd; omega
  have hl : location n p + location n x ≤ location n y := by
    unfold location
    rw [← add_div]
    exact div_le_div_of_nonneg_right (by exact_mod_cast hxy) (by positivity)
  have ha (m : ℕ) : |2*location n m-1|-r ≤ max 0 (|2*location n m-1|-r) := le_max_right _ _
  unfold demand budget
  linarith only [hl, ha x, ha y, neg_le_abs (2*location n x-1),
    le_abs_self (2*location n y-1), le_max_right (0:ℝ) (1+2*r-2*location n p)]

theorem class_budget {n p : ℕ} (r : ℝ) (a : ℕ) (H : Finset ℕ)
    (hH : H ⊆ Icc 1 n) (hp : n < 2*p) :
    (∑ m ∈ H with a % p = m % p, demand r (location n m)) ≤ budget r (location n p) := by
  let S := H.filter fun m => a % p = m % p
  have hsub : S ⊆ (classMembers n p a).toFinset := by
    intro m hm
    obtain ⟨hm,he⟩ := mem_filter.mp hm
    exact List.mem_toFinset.mpr ((mem_classMembers ..).mpr ⟨mem_Icc.mp (hH hm),he⟩)
  have hcard : S.card ≤ 2 := by
    have hp' : 0 < p := by omega
    refine (card_le_card hsub).trans ((List.toFinset_card_le _).trans ((class_upper n p a hp').trans ?_))
    exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hp').mpr (by omega))
  change (∑ m ∈ S, demand r (location n m)) ≤ _
  by_cases he : S.card = 2
  · obtain ⟨x,y,hne,hS⟩ := card_eq_two.mp he
    have hx : x ∈ S := by simp [hS]
    have hy : y ∈ S := by simp [hS]
    have hn : 0 < n := (mem_Icc.mp (hH (mem_filter.mp hx).1)).1.trans
      (mem_Icc.mp (hH (mem_filter.mp hx).1)).2
    have heq : x % p = y % p := (mem_filter.mp hx).2.symm.trans (mem_filter.mp hy).2
    rw [hS, sum_insert (by simpa using hne), sum_singleton]
    rcases lt_or_gt_of_ne hne with h|h
    · exact pair_cost r hn h heq
    · rw [add_comm]
      exact pair_cost r hn h heq.symm
  have h : S.card ≤ 1 := by omega
  calc
    _ ≤ ∑ _m ∈ S, (1:ℝ) := sum_le_sum fun _ _ => sub_le_self _ (le_max_left _ _)
    _ = (S.card:ℝ) := by simp
    _ ≤ 1 := by exact_mod_cast h
    _ ≤ _ := le_add_of_nonneg_right (le_max_left _ _)

/-- La desigualdad sirve para *cualquier* conjunto de huecos iniciales. -/
theorem weighted_necessary {n : ℕ} {r : ℝ} {H : Finset ℕ}
    (hr : 0 ≤ r) (hH : H ⊆ Icc 1 n) (h : Assignable n H) :
    (∑ m ∈ H, demand r (location n m)) ≤ ∑ p ∈ freePrimes n, budget r (location n p) := by
  obtain ⟨a,ha⟩ := h
  have hb (p : ℕ) (hp : p ∈ freePrimes n) :
      (∑ m ∈ H with a p % p = m % p, demand r (location n m)) ≤ budget r (location n p) :=
    class_budget r (a p) H hH (by have := (mem_Ioc.mp (mem_filter.mp hp).1).1; omega)
  apply le_trans _ (sum_le_sum hb)
  simp only [sum_filter]
  rw [sum_comm]
  apply sum_le_sum
  intro m hm
  obtain ⟨p,hp,he⟩ := ha m hm
  have hpos := demand_nonneg hr (hH hm)
  simpa only [ite_eq_left he] using (single_le_sum
    (f := fun q => if a q % q = m % q then demand r (location n m) else 0)
    (fun _ _ => by split <;> simp [hpos]) hp)

/-- Huecos tras fijar todas las clases disponibles hasta n/2 en el centro b. -/
noncomputable def gaps (n b : ℕ) (y : ℝ) : Finset ℕ := by
  classical
  exact (Icc 1 n).filter fun m =>
    ¬∃ p : ℕ, p.Prime ∧ y < p ∧ p ≤ n/2 ∧ b % p = m % p

def Centered (n b : ℕ) (y : ℝ) : Prop :=
  ∃ a : ℕ → ℕ, ∀ m ∈ Icc 1 n,
    ∃ p : ℕ, p.Prime ∧ y < p ∧ p ≤ n ∧
      (if p ≤ n/2 then b else a p) % p = m % p

theorem centered_assignable {n b : ℕ} {y : ℝ} (h : Centered n b y) :
    Assignable n (gaps n b y) := by
  obtain ⟨a,ha⟩ := h
  refine ⟨a,?_⟩
  intro m hm
  unfold gaps at hm
  simp only [mem_filter] at hm
  obtain ⟨p,hp,hy,hu,he⟩ := ha m hm.1
  by_cases hlo : p ≤ n/2
  · rw [ite_eq_left hlo] at he
    exact (hm.2 ⟨p,hp,hy,hlo,he⟩).elim
  rw [ite_eq_right hlo] at he
  exact ⟨p,mem_filter.mpr ⟨mem_Ioc.mpr ⟨lt_of_not_ge hlo,hu⟩,hp⟩,he⟩

theorem centered_necessary {n b : ℕ} {r y : ℝ} (hr : 0 ≤ r) (h : Centered n b y) :
    (∑ m ∈ gaps n b y, demand r (location n m)) ≤
      ∑ p ∈ freePrimes n, budget r (location n p) :=
  weighted_necessary hr (by
    classical
    unfold gaps
    exact filter_subset _ _) (centered_assignable h)

theorem centered_cover {n b : ℕ} {c : ℝ} (h : Centered n b ((n:ℝ)^c)) :
    Erdos688Prop n c := by
  obtain ⟨a,ha⟩ := h
  refine ⟨fun p => if p ≤ n/2 then b else a p, fun m hl hu => ?_⟩
  exact ha m (mem_Icc.mpr ⟨hl,hu⟩)

#print axioms weighted_necessary
#print axioms centered_necessary
#print axioms centered_cover
end Erdos688.Center
