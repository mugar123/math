import PriceWindow

/-!
# Certificados de precios · Reunir hojas y excluir un intervalo entero

El parámetro b es el extremo inferior del bloque de tamaños. Para cada
tamaño n se conserva el vector de clases entero de la supuesta cobertura.
-/

namespace Erdos688.Price
open CoverMask

structure Ticket where
  len : ℕ
  code : ℕ
  anchor : ℕ
  caps : ℕ

/-- Una hoja con un precio no verificado no puede eliminar ninguna fase. -/
def struck (S b : ℕ) (front rest : List ℕ) (v : Ticket) : ℕ :=
  if v.len ≤ b ∧ v.anchor < S ∧ prices v.len v.code v.anchor v.caps front rest = true
  then strip S v.anchor (b-v.len+1) |||
       strip S (v.len+1+S-v.anchor) (b-v.len+1)
  else 0

def strikes (S b : ℕ) (front rest : List ℕ) : List Ticket → ℕ
  | [] => 0
  | v :: vs => struck S b front rest v ||| strikes S b front rest vs

theorem struck_ok {S b j n : ℕ} {front rest : List ℕ} {v : Ticket}
    (h : (struck S b front rest v).testBit j = true)
    (hS : respects S front) (hn : b ≤ n) {a : ℕ → ℕ}
    (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  unfold struck at h
  split at h
  next hP =>
    rw [Nat.testBit_or, Bool.or_eq_true] at h
    rcases h with direct|rev
    · obtain ⟨t,ht,ht'⟩ := strip_ok direct
      exact translate (by omega) hP.2.2 hS ht' hcov ha
    · obtain ⟨t,ht,ht'⟩ := strip_ok rev
      exact reflect (by omega) hP.2.2 hS hP.2.1 ht' hcov ha
  next => simp at h

theorem strikes_ok {S b j n : ℕ} {front rest : List ℕ} {vs : List Ticket}
    (h : (strikes S b front rest vs).testBit j = true)
    (hS : respects S front) (hn : b ≤ n) {a : ℕ → ℕ}
    (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  induction vs with
  | nil => simp [strikes] at h
  | cons v vs ih =>
    rw [strikes, Nat.testBit_or, Bool.or_eq_true] at h
    rcases h with h|h
    · exact struck_ok h hS hn hcov ha
    · exact ih h

/-- Leemos los S bits inferiores. -/
def full (S b : ℕ) (front rest : List ℕ) (vs : List Ticket) : Bool :=
  strikes S b front rest vs % (2^S) == 2^S-1

theorem local_of_feasible {q n r : ℕ} (hr : n ≤ r)
    {front rest : List ℕ} (hp : Complete q r (front++rest))
    (hf : Feasible q n) : ∃ a : ℕ → ℕ, Local n a front rest := by
  obtain ⟨a,ha⟩ := hf
  refine ⟨a,fun x hx hxn => ?_⟩
  obtain ⟨p,hp',hqp,hpn,hm⟩ := ha x hx hxn
  exact ⟨p,hp p hp' hqp (hpn.trans hr),hm⟩

theorem exclude {S q b n r : ℕ} {front rest : List ℕ} {vs : List Ticket}
    (hs : Prefix S front) (hp : Complete q r (front++rest))
    (h : full S b front rest vs = true) (hb : b ≤ n) (hr : n ≤ r) :
    ¬Feasible q n := by
  intro hf
  obtain ⟨a,ha⟩ := local_of_feasible hr hp hf
  obtain ⟨j,hj,hj'⟩ := hs.phase a
  rw [full, beq_iff_eq] at h
  have he := congrArg (fun z : ℕ => z.testBit j) h
  simp only [Nat.testBit_mod_two_pow, Nat.testBit_two_pow_sub_one,
    decide_eq_true hj, Bool.true_and] at he
  exact strikes_ok he (fun p hmem => (hs.2 p hmem).2) hb ha hj'

end Erdos688.Price
