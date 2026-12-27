import PriceCover

/-!
# Certificados de precios · Levantar una máscara al primo siguiente

Un bit certificado a nivel S elimina las p extensiones de esa fase módulo S*p.
Las ramas no excluidas se pueden tratar con listas de pesos nuevas.
-/

namespace Erdos688.Price
open CoverMask

def spread (S z : ℕ) : ℕ → ℕ
  | 0 => 0
  | k+1 => z % (2^S) ||| (spread S z k <<< S)

theorem spread_ok {S z k j : ℕ} (h : (spread S z k).testBit j = true) :
    z.testBit (j%S) = true := by
  induction k generalizing j with
  | zero => simp [spread] at h
  | succ k ih =>
    rw [spread, Nat.testBit_or, Bool.or_eq_true] at h
    rcases h with h | h
    · rw [Nat.testBit_mod_two_pow, Bool.and_eq_true, decide_eq_true_eq] at h
      rw [Nat.mod_eq_of_lt h.1]
      exact h.2
    · rw [Nat.testBit_shiftLeft, Bool.and_eq_true, decide_eq_true_eq] at h
      rw [Nat.mod_eq_sub_mod h.1]
      exact ih h.2

/-- El vector de clases y la familia total se conservan de un nivel a otro. -/
def Ban (n S : ℕ) (allP front : List ℕ) (z : ℕ) : Prop :=
  ∀ a : ℕ → ℕ, Local n a [] allP →
  ∀ j < S, Phase a front j → z.testBit j = true → False

theorem ban_rows {n b S : ℕ} {front rest : List ℕ} (vs : List Ticket)
    (hb : b ≤ n) (hs : Prefix S front) :
    Ban n S (front ++ rest) front (strikes S b front rest vs) := by
  intro a ha j _ hj he
  apply strikes_ok he (fun p h => (hs.2 p h).2) hb _ hj
  simpa only [Local, List.nil_append] using ha

theorem ban_parent {n S p z : ℕ} {allP front : List ℕ}
    (hs : Prefix S front) (h : Ban n S allP front z) :
    Ban n (S*p) allP (front ++ [p]) (spread S z p) := by
  intro a ha j _ hj he
  refine h a ha (j%S) (Nat.mod_lt _ hs.1) ?_ (spread_ok he)
  intro k hk
  have ht := hj k (List.mem_append.mpr (Or.inl hk))
  have e : j ≡ j%S [MOD S] := by simp [Nat.ModEq]
  exact ht.trans (e.of_dvd (hs.2 k hk).2)

theorem ban_union {n S z y : ℕ} {allP front : List ℕ}
    (h : Ban n S allP front z) (g : Ban n S allP front y) :
    Ban n S allP front (z ||| y) := by
  intro a ha j hj hf he
  rw [Nat.testBit_or, Bool.or_eq_true] at he
  exact he.elim (h a ha j hj hf) (g a ha j hj hf)

theorem ban_close {q r n S z : ℕ} {allP front : List ℕ}
    (hr : n ≤ r) (hs : Prefix S front) (hp : Complete q r allP)
    (h : Ban n S allP front z) (hv : z % (2^S) = 2^S-1) :
    ¬Feasible q n := by
  intro hf
  obtain ⟨a,ha⟩ := local_of_feasible (front := []) (rest := allP) hr hp hf
  obtain ⟨j,hj,hj'⟩ := hs.phase a
  have he := congrArg (fun x : ℕ => x.testBit j) hv
  simp only [Nat.testBit_mod_two_pow, Nat.testBit_two_pow_sub_one,
    decide_eq_true hj, Bool.true_and] at he
  exact h a ha j hj hj' he

end Erdos688.Price
