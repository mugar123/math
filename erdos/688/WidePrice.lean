import PriceCover

/-!
# Certificados de pesos para ventanas de hasta 4095 sitios

Especialización de los lemas de B-311 a cifras de 19 bits, conservando
las columnas de 32 bits y el umbral 2^31. El resto de la aritmética se
importa sin cambios. El programa de B-326 reproduce el fichero.
-/

namespace Erdos688.Wide
open Finset CoverMask Price

def limit19 : ℕ := 2^19

def masked19 (m x : ℕ) : ℕ := x &&& ((limit19-1) * ones m)

theorem masked19_eq (m x : ℕ) : pack m (dig (masked19 m x)) = masked19 m x := by
  rw [unpack]
  have h : (limit19-1) * ones m < B^m := by
    rw [const_pack]
    exact pack_lt (fun _ _ => by decide)
  exact Nat.mod_eq_of_lt (lt_of_le_of_lt Nat.and_le_right h)

theorem dig_masked19 {m i : ℕ} (x : ℕ) (hi : i < m) :
    dig (masked19 m x) i < limit19 := by
  rw [masked19, dig_and, dig_const (by decide : limit19-1 < B) hi]
  exact lt_of_le_of_lt Nat.and_le_right (by decide)

theorem total_small19 {m : ℕ} (x : ℕ) (hm : m < 4096) :
    ∑ i ∈ range m, dig (masked19 m x) i < guard := by
  have he : ∑ i ∈ range m, dig (masked19 m x) i ≤ ∑ _i ∈ range m, limit19 :=
    sum_le_sum fun i hi => (dig_masked19 x (mem_range.mp hi)).le
  simp only [sum_const, card_range, smul_eq_mul] at he
  have h := Nat.mul_le_mul_right limit19 (show m ≤ 4095 by omega)
  exact lt_of_le_of_lt (he.trans h) (by decide)

def prices19 (m z anchor caps : ℕ) (front rest : List ℕ) : Bool :=
  let w := masked19 m z
  ((decide (m < 4096) && decide (spend rest caps < cyc w 1)) &&
    front.all (fun p => decide (0 < p) && avoids w p anchor)) && fit w rest caps

theorem prices19_ok {m z anchor caps : ℕ} {front rest : List ℕ}
    (h : prices19 m z anchor caps front rest = true)
    {f : ℕ → ℕ} (hf : Separates m f) (a : ℕ → ℕ)
    (hc : ∀ i < m, (∃ p ∈ front, i+1 ≡ anchor [MOD p]) ∨
      ∃ p ∈ rest, a p ≡ f i [MOD p]) : False := by
  simp only [prices19, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  let u := dig (masked19 m z)
  have he : pack m u = masked19 m z := masked19_eq m z
  have hu : ∑ i ∈ range m, u i < guard := total_small19 z h.1.1.1
  rw [← he] at h
  have hl : ∑ i ∈ range m, u i ≤ ∑ i ∈ range m, pay u f a i rest := by
    apply sum_le_sum
    intro i hi
    rcases hc i (mem_range.mp hi) with ⟨p,hp,ha⟩|⟨p,hp,ha⟩
    · have hq := h.1.2 p hp
      rw [avoids_ok hu hq.1 hq.2 (mem_range.mp hi) ha]
      exact Nat.zero_le _
    · exact single_pay hp ha
  have hlt := h.1.1.2
  rw [cyc_total hu] at hlt
  exact hlt.not_ge (hl.trans (pay_le a hu hf h.2))

theorem translate19 {m n h z c anchor S j : ℕ} {front rest : List ℕ}
    (ht : h+m ≤ n) (hp : prices19 m z anchor c front rest = true)
    (hS : respects S front) (hj : j ≡ anchor+h [MOD S])
    {a : ℕ → ℕ} (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  have hf : Separates m (fun i => (i+1)+h) := by
    intro p i _ k _ he
    exact Nat.ModEq.add_right_cancel' 1 (Nat.ModEq.add_right_cancel' h he)
  apply prices19_ok hp hf a
  intro i hi
  obtain ⟨p,hp',he⟩ := hcov (i+1+h) (by omega) (by omega)
  rcases List.mem_append.mp hp' with hF|hR
  · have hh := (he.symm.trans (ha p hF)).trans (hj.of_dvd (hS p hF))
    exact Or.inl ⟨p,hF,Nat.ModEq.add_right_cancel' h hh⟩
  · exact Or.inr ⟨p,hR,he⟩

theorem reflect19 {m n h z c anchor S j : ℕ} {front rest : List ℕ}
    (ht : h+m ≤ n) (hp : prices19 m z anchor c front rest = true)
    (hS : respects S front) (hlt : anchor < S)
    (hj : j ≡ (m+1+S-anchor)+h [MOD S])
    {a : ℕ → ℕ} (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  apply prices19_ok hp (reflect_sep m h) a
  intro i hi
  obtain ⟨p,hp',he⟩ := hcov (m-i+h) (by omega) (by omega)
  rcases List.mem_append.mp hp' with hF|hR
  · have hh := (he.symm.trans (ha p hF)).trans (hj.of_dvd (hS p hF))
    have hg := (Nat.ModEq.add_right_cancel' h hh).add_right anchor
    have hw : m+1+S-anchor+anchor = m+1+S := by omega
    rw [hw] at hg
    have hx : m+1+S ≡ m+1 [MOD p] := Nat.add_modEq_left_iff.mpr (hS p hF)
    have ht' := hg.trans hx
    rw [show m+1 = m-i+(i+1) by omega] at ht'
    exact Or.inl ⟨p,hF,Nat.ModEq.add_left_cancel' (m-i) ht'.symm⟩
  · exact Or.inr ⟨p,hR,he⟩

def struck19 (S b : ℕ) (front rest : List ℕ) (v : Ticket) : ℕ :=
  if v.len ≤ b ∧ v.anchor < S ∧ prices19 v.len v.code v.anchor v.caps front rest = true
  then strip S v.anchor (b-v.len+1) |||
       strip S (v.len+1+S-v.anchor) (b-v.len+1)
  else 0

def strikes19 (S b : ℕ) (front rest : List ℕ) : List Ticket → ℕ
  | [] => 0
  | v :: vs => struck19 S b front rest v ||| strikes19 S b front rest vs

theorem struck19_ok {S b j n : ℕ} {front rest : List ℕ} {v : Ticket}
    (h : (struck19 S b front rest v).testBit j = true)
    (hS : respects S front) (hn : b ≤ n) {a : ℕ → ℕ}
    (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  unfold struck19 at h
  split at h
  next hP =>
    rw [Nat.testBit_or, Bool.or_eq_true] at h
    rcases h with direct|rev
    · obtain ⟨t,ht,ht'⟩ := strip_ok direct
      exact translate19 (by omega) hP.2.2 hS ht' hcov ha
    · obtain ⟨t,ht,ht'⟩ := strip_ok rev
      exact reflect19 (by omega) hP.2.2 hS hP.2.1 ht' hcov ha
  next => simp at h

theorem strikes19_ok {S b j n : ℕ} {front rest : List ℕ} {vs : List Ticket}
    (h : (strikes19 S b front rest vs).testBit j = true)
    (hS : respects S front) (hn : b ≤ n) {a : ℕ → ℕ}
    (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  induction vs with
  | nil => simp [strikes19] at h
  | cons v vs ih =>
    rw [strikes19, Nat.testBit_or, Bool.or_eq_true] at h
    rcases h with h|h
    · exact struck19_ok h hS hn hcov ha
    · exact ih h

/-- Leemos los S bits inferiores. -/
def full19 (S b : ℕ) (front rest : List ℕ) (vs : List Ticket) : Bool :=
  strikes19 S b front rest vs % (2^S) == 2^S-1

theorem exclude19 {S q b n r : ℕ} {front rest : List ℕ} {vs : List Ticket}
    (hs : Prefix S front) (hp : Complete q r (front++rest))
    (h : full19 S b front rest vs = true) (hb : b ≤ n) (hr : n ≤ r) :
    ¬Feasible q n := by
  intro hf
  obtain ⟨a,ha⟩ := local_of_feasible hr hp hf
  obtain ⟨j,hj,hj'⟩ := hs.phase a
  rw [full19, beq_iff_eq] at h
  have he := congrArg (fun z : ℕ => z.testBit j) h
  simp only [Nat.testBit_mod_two_pow, Nat.testBit_two_pow_sub_one,
    decide_eq_true hj, Bool.true_and] at he
  exact strikes19_ok he (fun p hmem => (hs.2 p hmem).2) hb ha hj'

end Erdos688.Wide
