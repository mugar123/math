import SixPattern
import SmallWindow

/-!
# Seis índices positivos en una progresión con origen marcado

Los índices de la forma se trasladan una distancia i estrictamente
positiva. Así ninguno de los seis puntos utilizados por la proyección
coincide con el origen en que se registra la multiplicidad.
-/

namespace Erdos688.AP
open Finset

def FanAt (A : Finset ℕ) (m M d : ℕ) : Prop :=
  ∃ i h k l : ℕ, 0 < i ∧ 0 < h ∧ h < k ∧ h+l = 2*k ∧ i+2*k ≤ M ∧
    m+i*d ∈ A ∧ m+(i+h)*d ∈ A ∧ m+(i+2*h)*d ∈ A ∧
    m+(i+k)*d ∈ A ∧ m+(i+2*k)*d ∈ A ∧ m+(i+l)*d ∈ A

noncomputable def fanSteps (A : Finset ℕ) (m p M : ℕ) : Finset ℕ := by
  classical
  exact (Icc 1 (A.sup id)).filter fun d => p ∣ d ∧ FanAt A m M d

theorem mem_fanSteps {A : Finset ℕ} {m p M d : ℕ} :
    d ∈ fanSteps A m p M ↔ 0 < d ∧ p ∣ d ∧ FanAt A m M d := by
  classical
  unfold fanSteps
  simp only [mem_filter,mem_Icc]
  constructor
  · exact fun h => ⟨h.1.1,h.2⟩
  rintro ⟨hd,hp,h⟩
  refine ⟨⟨hd,?_⟩,hp,h⟩
  obtain ⟨i,u,v,l,hi,_,_,_,_,ha,_⟩ := h
  have he : m+i*d ≤ A.sup id := le_sup (f:=id) ha
  have := Nat.le_mul_of_pos_left d hi
  omega

def fiberSize (A : Finset ℕ) (r b : ℕ) :=
  (A.filter fun x => x % r = b % r).card

def fanSize (A : Finset ℕ) (M r u b : ℕ) :=
  ∑ i ∈ Icc 1 M, fiberSize A r (u+i*b)

end Erdos688.AP
