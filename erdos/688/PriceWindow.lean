import PriceLeaf

/-!
# Certificados de precios · Traslación, reflexión y fases del prefijo

El bit r del certificado de una hoja indica que su exclusión puede
transportarse a la fase r. El sitio m se refleja en 1 y viceversa.
-/

namespace Erdos688.Price
open CoverMask

/-- El intervalo de fases que se obtiene por traslación. -/
def strip (S a d : ℕ) : ℕ :=
  let v := (2^d-1) <<< (a%S)
  v ||| (v >>> S)

theorem strip_ok {S a d j : ℕ} (h : (strip S a d).testBit j = true) :
    ∃ t < d, j ≡ a+t [MOD S] := by
  let v := (2^d-1) <<< (a%S)
  have he : a%S ≡ a [MOD S] := by simp [Nat.ModEq]
  have step : ∀ i : ℕ, v.testBit i = true → ∃ t < d, i ≡ a+t [MOD S] := by
    intro i hi
    simp only [v, Nat.testBit_shiftLeft, Nat.testBit_two_pow_sub_one,
      Bool.and_eq_true, decide_eq_true_eq] at hi
    refine ⟨i-a%S, hi.2, ?_⟩
    have hh := he.add_right (i-a%S)
    rwa [Nat.add_sub_of_le hi.1] at hh
  change (v ||| (v >>> S)).testBit j = true at h
  rw [Nat.testBit_or, Nat.testBit_shiftRight, Bool.or_eq_true] at h
  rcases h with h|h
  · exact step j h
  · obtain ⟨t,ht,ht'⟩ := step (S+j) h
    exact ⟨t,ht,(show j ≡ S+j [MOD S] by simp [Nat.ModEq]).trans ht'⟩

/-- Información que una supuesta cobertura impone sobre las listas. -/
def Local (n : ℕ) (a : ℕ → ℕ) (front rest : List ℕ) : Prop :=
  ∀ x : ℕ, 1 ≤ x → x ≤ n → ∃ p ∈ front ++ rest, a p ≡ x [MOD p]

def Phase (a : ℕ → ℕ) (front : List ℕ) (u : ℕ) : Prop :=
  ∀ p ∈ front, a p ≡ u [MOD p]

def respects (S : ℕ) (front : List ℕ) : Prop := ∀ p ∈ front, p ∣ S

theorem translate {m n h z c anchor S j : ℕ} {front rest : List ℕ}
    (ht : h+m ≤ n) (hp : prices m z anchor c front rest = true)
    (hS : respects S front) (hj : j ≡ anchor+h [MOD S])
    {a : ℕ → ℕ} (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  have hf : Separates m (fun i => (i+1)+h) := by
    intro p i _ k _ he
    exact Nat.ModEq.add_right_cancel' 1 (Nat.ModEq.add_right_cancel' h he)
  apply prices_ok hp hf a
  intro i hi
  obtain ⟨p,hp',he⟩ := hcov (i+1+h) (by omega) (by omega)
  rcases List.mem_append.mp hp' with hF|hR
  · have hh := (he.symm.trans (ha p hF)).trans (hj.of_dvd (hS p hF))
    exact Or.inl ⟨p,hF,Nat.ModEq.add_right_cancel' h hh⟩
  · exact Or.inr ⟨p,hR,he⟩

theorem reflect_sep (m h : ℕ) : Separates m (fun i => m-i+h) := by
  intro p i hi j hj he
  have h0 := Nat.ModEq.add_right_cancel' h he
  have h1 := (h0.add_right i).add_right j
  have ha : m-i+i+j = m+j := by omega
  have hb : m-j+i+j = m+i := by omega
  rw [ha,hb] at h1
  exact Nat.ModEq.add_left_cancel' m h1.symm

theorem reflect {m n h z c anchor S j : ℕ} {front rest : List ℕ}
    (ht : h+m ≤ n) (hp : prices m z anchor c front rest = true)
    (hS : respects S front) (hlt : anchor < S)
    (hj : j ≡ (m+1+S-anchor)+h [MOD S])
    {a : ℕ → ℕ} (hcov : Local n a front rest) (ha : Phase a front j) : False := by
  apply prices_ok hp (reflect_sep m h) a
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

end Erdos688.Price
