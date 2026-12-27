import RecycleScore

/-!
# Convertir la comparación de costes en una elección simultánea

El conjunto T etiqueta las listas de puntos que se quieren liberar. No
se necesita independencia entre las incidencias de esas listas.
-/

namespace Erdos688.Repair
open Finset

noncomputable def released (T P : Finset ℕ) (g : ℕ → ℕ) (A : ℕ → Finset ℕ) :=
  T.filter fun q => missed (A q) P g = ∅

theorem missed_update {p r : ℕ} {P : Finset ℕ} (h : p ∉ P) (hr : r < p)
    (X : Finset ℕ) (g : ℕ → ℕ) :
    missed X (insert p P) (fun q => if q = p then r else g q) = missed (rest X p r) P g := by
  ext i
  rw [mem_missed,mem_missed,rest,mem_filter]
  constructor
  · rintro ⟨hx,hn⟩
    refine ⟨⟨hx,fun he => hn ⟨p,mem_insert_self p P,?_⟩⟩,?_⟩
    · simp [Nat.mod_eq_of_lt hr,he]
    · rintro ⟨q,hq,hg⟩
      have hne : q ≠ p := fun e => h (e ▸ hq)
      exact hn ⟨q,mem_insert_of_mem hq,by simpa only [ite_eq_right hne] using hg⟩
  · rintro ⟨⟨hx,hne⟩,hn⟩
    refine ⟨hx,?_⟩
    rintro ⟨q,hq,he⟩
    rcases mem_insert.mp hq with e|hq
    · subst q
      simp only [ite_true,Nat.mod_eq_of_lt hr] at he
      exact hne he.symm
    · have hne' : q ≠ p := fun e => h (e ▸ hq)
      exact hn ⟨q,hq,by simpa only [ite_eq_right hne'] using he⟩

theorem gain_empty (X : Finset ℕ) :
    gain ∅ X = if X = ∅ then 1 else 0 := by
  by_cases h : X = ∅
  · simp [gain,rate,fee,h]
  · have hc : X.card ≠ 0 := fun he => h (card_eq_zero.mp he)
    simp [gain,rate,fee,h,zero_pow hc]

theorem play (T P X : Finset ℕ) (A : ℕ → Finset ℕ) (hp : ∀ p ∈ P, 0 < p) :
    ∃ g : ℕ → ℕ, ((missed X P g).card:ℝ) - (released T P g A).card ≤ score T P X A := by
  classical
  induction P using Finset.induction_on generalizing X A with
  | empty =>
    refine ⟨fun _ => 0,?_⟩
    have hm (Y : Finset ℕ) : missed Y ∅ (fun _ => 0) = Y := by simp [missed,Hit]
    have hr : rate ∅ = 1 := by simp [rate]
    rw [score,hr,one_mul,hm,released]
    simp_rw [gain_empty,hm]
    rw [← sum_filter,sum_const,nsmul_eq_mul,mul_one]
  | @insert p P hnot ih =>
    obtain ⟨r,hr,hstep⟩ := choose_score (hp p (mem_insert_self _ _)) hnot T X A
    obtain ⟨g,hg⟩ := ih (rest X p r) (fun q => rest (A q) p r)
      (fun q hq => hp q (mem_insert_of_mem hq))
    refine ⟨fun q => if q = p then r else g q,?_⟩
    simp_rw [released,missed_update hnot (mem_range.mp hr)]
    exact hg.trans hstep

theorem play_of_nonpos {T P X : Finset ℕ} {A : ℕ → Finset ℕ}
    (hp : ∀ p ∈ P, 0 < p) (h : score T P X A ≤ 0) :
    ∃ g : ℕ → ℕ, (missed X P g).card ≤ (released T P g A).card := by
  obtain ⟨g,hg⟩ := play T P X A hp
  exact ⟨g,by exact_mod_cast sub_nonpos.mp (hg.trans h)⟩

end Erdos688.Repair

