import UpperConflict

/-!
# Catorce posiciones en un intervalo de longitud 81

Tres etiquetas bastan para imponer un máximo de trece aciertos.
Una elección explícita cubre todas las posiciones de la lista salvo 80.
-/
namespace Erdos688.Center
open Finset

def holes81 : Finset ℕ := {20,2,81,63,7,1,80,74,23,24,25,26,29,30}
def tag81 (p : ℕ) := if p = 79 then 2 else if p = 67 ∨ p = 73 then 1 else 0
def choice81 (p : ℕ) : ℕ := match p with
  | 41 => 1
  | 43 => 20
  | 47 => 23
  | 53 => 24
  | 59 => 25
  | 61 => 26
  | 67 => 7
  | 71 => 29
  | 73 => 30
  | _ => 2

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem conflict81 : Conflicts 81 holes81 tag81 3 := by
  unfold Conflicts
  decide +kernel

theorem bound81 {S : Finset ℕ} (hS : S ⊆ holes81) (h : Assignable 81 S) :
    S.card ≤ 13 := by
  have hH : holes81 ⊆ Icc 1 81 := by decide +kernel
  have hc : (freePrimes 81).card = 10 := by decide +kernel
  have hw := conflict_bound hH hS h conflict81
  rw [hc] at hw
  exact hw

theorem impossible81 : ¬ Assignable 81 holes81 := by
  intro h
  have h₁ := bound81 (Subset.refl _) h
  have h₂ : holes81.card = 14 := by decide +kernel
  omega

set_option maxRecDepth 8192 in
theorem optimal81 : ∃ S ⊆ holes81, S.card = 13 ∧ Assignable 81 S := by
  refine ⟨holes81.erase 80,erase_subset _ _,?_,choice81,?_⟩
  · decide +kernel
  · decide +kernel

end Erdos688.Center

