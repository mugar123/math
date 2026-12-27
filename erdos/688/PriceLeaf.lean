import PricePrime

/-!
# Certificados de precios · Una hoja del árbol

Una lista de cotas en base B cobra una cota por módulo. Las clases se
evalúan sobre una ventana que puede estar trasladada o reflejada.
-/

namespace Erdos688.Price
open Finset

def Separates (m : ℕ) (f : ℕ → ℕ) : Prop :=
  ∀ p : ℕ, ∀ i < m, ∀ j < m, f i ≡ f j [MOD p] → i ≡ j [MOD p]

def charged (u f a : ℕ → ℕ) (p i : ℕ) : ℕ :=
  if a p ≡ f i [MOD p] then u i else 0

def pay (u f a : ℕ → ℕ) (i : ℕ) : List ℕ → ℕ
  | [] => 0
  | p :: ps => charged u f a p i + pay u f a i ps

theorem single_pay {u f a : ℕ → ℕ} {i p : ℕ} {ps : List ℕ} (h : p ∈ ps)
    (hi : a p ≡ f i [MOD p]) : u i ≤ pay u f a i ps := by
  induction ps with
  | nil => simp at h
  | cons r rs ih =>
    rw [pay]
    rcases List.mem_cons.mp h with e|ht
    · subst r
      simp [charged, hi]
    · exact le_trans (ih ht) (Nat.le_add_left _ _)

theorem one_charge {m p t : ℕ} {u f : ℕ → ℕ} (a : ℕ → ℕ)
    (hu : ∑ i ∈ range m, u i < guard) (hf : Separates m f)
    (hp : 0 < p) (ht : permits (pack m u) p t = true) :
    ∑ i ∈ range m, charged u f a p i ≤ t := by
  by_cases h : ∃ j < m, a p ≡ f j [MOD p]
  · obtain ⟨j,hj,hj'⟩ := h
    apply le_trans _ (permits_ok hu ht (Nat.mod_lt j hp))
    apply sum_le_sum
    intro i hi
    rw [charged]
    split
    next hh =>
      have he : i%p = j%p := hf p i (mem_range.mp hi) j hj (hh.symm.trans hj')
      simp [he]
    next => exact Nat.zero_le _
  · push Not at h
    have hz : ∀ i ∈ range m, charged u f a p i = 0 := by
      intro i hi
      simp [charged,h i (mem_range.mp hi)]
    rw [sum_eq_zero hz]
    exact Nat.zero_le _

/-- La cifra inicial de c es el precio del primer primo de la lista. -/
def fit (z : ℕ) : List ℕ → ℕ → Bool
  | [], _ => true
  | p :: ps, c => (decide (0 < p) && permits z p (c%B)) && fit z ps (c/B)

def spend : List ℕ → ℕ → ℕ
  | [], _ => 0
  | _ :: ps, c => c%B + spend ps (c/B)

theorem pay_le {m c : ℕ} {u f : ℕ → ℕ} (a : ℕ → ℕ)
    (hu : ∑ i ∈ range m, u i < guard) (hf : Separates m f)
    {ps : List ℕ} (h : fit (pack m u) ps c = true) :
    ∑ i ∈ range m, pay u f a i ps ≤ spend ps c := by
  induction ps generalizing c with
  | nil => simp [pay,spend]
  | cons p ps ih =>
    simp only [fit, Bool.and_eq_true, decide_eq_true_eq] at h
    simp only [spend, pay, sum_add_distrib]
    exact Nat.add_le_add (one_charge a hu hf h.1.1 h.1.2) (ih h.2)

/-- z codifica pesos. Los módulos del prefijo no deben cobrar ningún peso. -/
def prices (m z anchor caps : ℕ) (front rest : List ℕ) : Bool :=
  let w := masked m z
  ((decide (m < 2048) && decide (spend rest caps < cyc w 1)) &&
    front.all (fun p => decide (0 < p) && avoids w p anchor)) && fit w rest caps

theorem prices_ok {m z anchor caps : ℕ} {front rest : List ℕ}
    (h : prices m z anchor caps front rest = true)
    {f : ℕ → ℕ} (hf : Separates m f) (a : ℕ → ℕ)
    (hc : ∀ i < m, (∃ p ∈ front, i+1 ≡ anchor [MOD p]) ∨
      ∃ p ∈ rest, a p ≡ f i [MOD p]) : False := by
  simp only [prices, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  let u := dig (masked m z)
  have he : pack m u = masked m z := masked_eq m z
  have hu : ∑ i ∈ range m, u i < guard := total_small z h.1.1.1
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

end Erdos688.Price
