import Overlap

/-!
# Erdős 688 · Plan formal de la parte II

Para los exponentes 1/k usamos n < p^k. Esta familia basta por monotonía.
La equivalencia con el supremo real de Formal Conjectures se demuestra en RealBridge.lean.
Las definiciones de los objetivos abiertos son proposiciones, sin asumir su validez.
-/

namespace Erdos688.Blueprint

/-- Primalidad elemental. El enlace con Nat.Prime se deja al módulo de Mathlib. -/
def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d : Nat, d ∣ p → d = 1 ∨ d = p

/-- P01. El corte inferior siempre es estricto. -/
def Allowed (n k p : Nat) : Prop :=
  IsPrime p ∧ n < p ^ k ∧ p ≤ n

def Covered (n k : Nat) (a : Nat → Nat) (m : Nat) : Prop :=
  ∃ p, Allowed n k p ∧ a p % p = m % p

def CanCover (n k : Nat) : Prop :=
  ∃ a : Nat → Nat, ∀ m : Nat, 1 ≤ m → m ≤ n → Covered n k a m

/-- P02. Objetivo abierto. El umbral N depende de k y es uniforme en a. -/
def TargetII : Prop :=
  ∀ k : Nat, 1 ≤ k → ∃ N : Nat, ∀ n : Nat, N ≤ n →
    ∀ a : Nat → Nat, ∃ m : Nat, 1 ≤ m ∧ m ≤ n ∧ ¬ Covered n k a m

/-- P03. La negación exige un único k para intervalos arbitrariamente grandes. -/
def CounterexampleII : Prop :=
  ∃ k : Nat, 1 ≤ k ∧ ∀ N : Nat, ∃ n : Nat, N ≤ n ∧ CanCover n k

theorem no_cover_iff (n k : Nat) :
    ¬ CanCover n k ↔
      ∀ a : Nat → Nat, ∃ m : Nat, 1 ≤ m ∧ m ≤ n ∧ ¬ Covered n k a m := by
  constructor
  · intro hn a
    apply Classical.byContradiction
    intro h
    apply hn
    refine ⟨a, ?_⟩
    intro m hm hm'
    exact Classical.byContradiction fun hmiss => h ⟨m, hm, hm', hmiss⟩
  · intro h hc
    obtain ⟨a, ha⟩ := hc
    obtain ⟨m, hm, hm', hmiss⟩ := h a
    exact hmiss (ha m hm hm')

/-- P04. Verificación lógica independiente del análisis asintótico. -/
theorem target_iff_no_counterexample : TargetII ↔ ¬ CounterexampleII := by
  constructor
  · intro ht h
    obtain ⟨k, hk, hseq⟩ := h
    obtain ⟨N, hN⟩ := ht k hk
    obtain ⟨n, hn, hc⟩ := hseq N
    exact (no_cover_iff n k).mpr (hN n hn) hc
  · intro h k hk
    apply Classical.byContradiction
    intro hn
    apply h
    refine ⟨k, hk, ?_⟩
    intro N
    apply Classical.byContradiction
    intro hnone
    apply hn
    refine ⟨N, ?_⟩
    intro n hN
    exact (no_cover_iff n k).mp fun hc => hnone ⟨n, hN, hc⟩

#print axioms target_iff_no_counterexample

end Erdos688.Blueprint
