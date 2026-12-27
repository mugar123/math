import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Data.Nat.ModEq

/-!
# Certificar coberturas finitas con clases ordenadas y máscaras de bits

El bit m representa al entero m. El bit cero se activa por separado para
poder comparar con una cadena completa de unos. El test no obliga a listar
todos los primos, solo los que bastan para cubrir.
-/

namespace Erdos688.CoverMask

/-- El corte inferior q es inclusivo. Se elige una función en todos
los naturales, de la que solo se usan las clases de los primos admitidos. -/
def Feasible (q n : ℕ) : Prop :=
  ∃ a : ℕ → ℕ, ∀ m : ℕ, 1 ≤ m → m ≤ n →
    ∃ p : ℕ, p.Prime ∧ q ≤ p ∧ p ≤ n ∧ a p ≡ m [MOD p]

/-- Ensayar los divisores de 2 a k+1, ambos incluidos. -/
def trial (p : ℕ) : ℕ → Bool
  | 0 => true
  | k + 1 => (p % (k + 2) != 0) && trial p k

theorem trial_ok {p d k : ℕ} (ht : trial p k = true)
    (hlo : 2 ≤ d) (hhi : d ≤ k + 1) : ¬d ∣ p := by
  induction k with
  | zero => omega
  | succ k ih =>
    rw [trial, Bool.and_eq_true] at ht
    by_cases h : d = k + 2
    · subst d
      intro hd
      have hbad := Nat.mod_eq_zero_of_dvd hd
      simp [hbad] at ht
    · exact ih ht.2 (by omega)

/-- No se confía en un valor externo de la raíz entera. -/
def primeBy (k p : ℕ) : Bool :=
  (decide (2 ≤ p) && decide (p < (k+2)*(k+2))) && trial p k

theorem prime_ok {k p : ℕ} (ht : primeBy k p = true) : p.Prime := by
  simp only [primeBy, Bool.and_eq_true, decide_eq_true_eq] at ht
  refine Nat.prime_def_le_sqrt.mpr ⟨ht.1.1, ?_⟩
  intro d hlo hhi
  have hs : Nat.sqrt p < k+2 := Nat.sqrt_lt.mpr ht.1.2
  exact trial_ok ht.2 hlo (by omega)

/-- Los k términos desde a, incluidos los que puedan exceder el límite. -/
def line (p a : ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => 2^(a+k*p) ||| line p a k

theorem line_ok {p a k m : ℕ} (h : (line p a k).testBit m = true) :
    a ≡ m [MOD p] := by
  induction k with
  | zero => simp [line] at h
  | succ k ih =>
    rw [line, Nat.testBit_or, Bool.or_eq_true, Nat.testBit_two_pow,
      decide_eq_true_eq] at h
    rcases h with rfl | h
    · show a % p = (a + k*p) % p
      simp [Nat.add_mod]
    · exact ih h

/-- Las cotas lo y hi son inclusivas. El mínimo se incrementa tras cada primo.
La lista de divisores de prueba se detiene antes del propio p. -/
def valid (k hi : ℕ) : ℕ → List (ℕ × ℕ) → Bool
  | _, [] => true
  | lo, (p, a) :: rest =>
    ((primeBy (min k (p-2)) p && decide (lo ≤ p)) && (decide (p ≤ hi) && decide (a < p))) &&
      valid k hi (p+1) rest

def bits (n : ℕ) : List (ℕ × ℕ) → ℕ
  | [] => 1
  | (p, a) :: rest => line p a (n/p+1) ||| bits n rest

def selected : List (ℕ × ℕ) → ℕ → ℕ
  | [], _ => 0
  | (p, a) :: rest, t => if t = p then a else selected rest t

theorem bits_ok {k hi n m : ℕ} (hm : 1 ≤ m)
    {ps : List (ℕ × ℕ)} {lo : ℕ} (h : valid k hi lo ps = true)
    (hb : (bits n ps).testBit m = true) :
    ∃ p : ℕ, p.Prime ∧ lo ≤ p ∧ p ≤ hi ∧ selected ps p ≡ m [MOD p] := by
  induction ps generalizing lo with
  | nil =>
    rw [bits, Nat.testBit_one_eq_true_iff_self_eq_zero] at hb
    omega
  | cons pair ps ih =>
    obtain ⟨p,a⟩ := pair
    simp only [valid, Bool.and_eq_true, decide_eq_true_eq] at h
    rw [bits, Nat.testBit_or, Bool.or_eq_true] at hb
    rcases hb with ha | hs
    · refine ⟨p,prime_ok h.1.1.1,h.1.1.2,h.1.2.1,?_⟩
      rw [selected, ite_eq_left rfl]
      exact line_ok ha
    · obtain ⟨t,ht,htp,hthi,hmod⟩ := ih h.2 hs
      refine ⟨t,ht,le_trans h.1.1.2 (by omega),hthi,?_⟩
      rw [selected, ite_eq_right (by omega : t ≠ p)]
      exact hmod

/-- Certifica el bloque [b,r] con una misma lista de clases. -/
def check (q b r k : ℕ) (ps : List (ℕ × ℕ)) : Bool :=
  (decide (b ≤ r) && valid k b q ps) &&
    (bits r ps % (2^(r+1)) == 2^(r+1) - 1)

theorem check_ok {q b r k : ℕ} {ps : List (ℕ × ℕ)}
    (h : check q b r k ps = true) {n : ℕ} (hlo : b ≤ n) (hhi : n ≤ r) :
    Feasible q n := by
  simp only [check, Bool.and_eq_true, beq_iff_eq] at h
  refine ⟨selected ps, fun m hm hmn => ?_⟩
  have hmr : m < r+1 := by omega
  have hb := congrArg (fun z : ℕ => z.testBit m) h.2
  simp only [Nat.testBit_mod_two_pow, Nat.testBit_two_pow_sub_one,
    decide_eq_true hmr, Bool.true_and] at hb
  obtain ⟨p,hp,hq,hb',ha⟩ := bits_ok hm h.1.2 hb
  exact ⟨p,hp,hq,le_trans hb' hlo,ha⟩

/-- Una cobertura de cinco enteros y cuatro controles que deben fallar.
El segundo intenta usar dos clases del mismo primo. El tercero introduce
un compuesto. Luego se cambia un residuo y se añade un sitio sin cubrir. -/
theorem boundary_tests :
    check 2 5 5 1 [(2,1),(3,2),(5,4)] = true ∧
    check 2 5 5 1 [(2,0),(2,1)] = false ∧
    check 2 5 5 1 [(2,1),(3,2),(4,0)] = false ∧
    check 2 5 5 1 [(2,1),(3,2),(5,3)] = false ∧
    check 2 5 6 1 [(2,1),(3,2),(5,4)] = false := by
  decide +kernel

end Erdos688.CoverMask
