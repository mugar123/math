import ParityLimit

/-!
# Dos intervalos de clases libres y un centro intermedio

Una asignación a presenta todas las clases. El plan la reemplaza por
el centro dentro de la franja. Un cambio se cuenta solo si realmente
se abandona su clase, con independencia del representante elegido.
-/
namespace Erdos688.Center.Shift
open Finset Side

def plan (n b z : ℕ) (a : ℕ → ℕ) (p : ℕ) :=
  if z < p ∧ p ≤ n/4 then b else a p

def hit (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) (x : ℕ) : Prop :=
  ∃ p ∈ eligible n ⌊y⌋₊, plan n b z a p % p = x % p

noncomputable def uncovered (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) := by
  classical
  exact (Icc 1 n).filter fun x => ¬hit n b z y a x

def Possible (n b z : ℕ) (y : ℝ) : Prop :=
  ∃ a : ℕ → ℕ, (∀ p ∈ eligible n ⌊y⌋₊, z < p → p ≤ n/4 → a p % p = b % p) ∧
    ∀ x ∈ Icc 1 n, ∃ p ∈ eligible n ⌊y⌋₊, a p % p = x % p

noncomputable def moved (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) :=
  (eligible n ⌊y⌋₊).filter fun p => p ≤ z ∧ p ≤ n/4 ∧ a p % p ≠ b % p

def rescued (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) (x : ℕ) : Prop :=
  ∃ p ∈ moved n b z y a, a p % p = x % p

noncomputable def rescues (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) := by
  classical
  exact (exposed n b y).filter (rescued n b z y a)

variable {n b z x p : ℕ} {y : ℝ} {a : ℕ → ℕ}

theorem mem_moved :
    p ∈ moved n b z y a ↔
      (⌊y⌋₊ < p ∧ p ≤ n) ∧ p.Prime ∧ p ≤ z ∧ p ≤ n/4 ∧ a p % p ≠ b % p := by
  simp only [moved,eligible,mem_filter,mem_Ioc,and_assoc]

theorem plan_changed (hp : p ∈ eligible n ⌊y⌋₊) (hs : p ≤ n/4)
    (hc : plan n b z a p % p = x % p) :
    (p ∈ moved n b z y a ∧ a p % p = x % p) ∨ b % p = x % p := by
  by_cases hv : z < p
  · exact Or.inr (by simpa only [plan,ite_eq_left (And.intro hv hs)] using hc)
  have he : a p % p = x % p := by simpa [plan,hv] using hc
  by_cases hb : a p % p = b % p
  · exact Or.inr (hb.symm.trans he)
  exact Or.inl ⟨mem_filter.mpr ⟨hp,le_of_not_gt hv,hs,hb⟩,he⟩

theorem hit_dvd (hx : b % p = x % p) : p ∣ distance b x := by
  unfold distance
  rcases le_total b x with ht|ht
  · rw [Nat.sub_eq_zero_of_le ht,zero_add]
    exact (Nat.modEq_iff_dvd' ht).mp hx
  rw [Nat.sub_eq_zero_of_le ht,add_zero]
  exact (Nat.modEq_iff_dvd' ht).mp hx.symm

theorem cover_iff :
    Possible n b z y ↔ ∃ a : ℕ → ℕ, (uncovered n b z y a).card = 0 := by
  classical
  constructor
  · rintro ⟨a,hs,hc⟩
    refine ⟨a,card_eq_zero.mpr (not_nonempty_iff_eq_empty.mp ?_)⟩
    rintro ⟨x,hx⟩
    obtain ⟨hx,hh⟩ := mem_filter.mp hx
    obtain ⟨p,hp,he⟩ := hc x hx
    refine hh ⟨p,hp,?_⟩
    unfold plan
    split_ifs with h
    · exact (hs p hp h.1 h.2).symm.trans he
    exact he
  rintro ⟨a,ha⟩
  refine ⟨plan n b z a,?_,?_⟩
  · intro p _ hl hu
    simp [plan,hl,hu]
  intro x hx
  change hit n b z y a x
  by_contra ht
  exact not_nonempty_iff_eq_empty.mpr (card_eq_zero.mp ha)
    ⟨x,mem_filter.mpr ⟨hx,ht⟩⟩

theorem no_release (n b : ℕ) (y : ℝ) (a : ℕ → ℕ) :
    uncovered n b 0 y a = holes n b y a := by
  classical
  ext x
  simp only [uncovered,holes,mem_filter]
  apply and_congr_right
  intro _
  apply not_congr
  unfold hit covered
  refine exists_congr fun p => and_congr_right fun hp => ?_
  have h := (mem_filter.mp hp).2.pos
  simp [plan,h]

#print axioms plan_changed
#print axioms cover_iff
#print axioms no_release
end Erdos688.Center.Shift
