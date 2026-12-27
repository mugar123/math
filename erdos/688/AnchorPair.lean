import AnchorSelect

/-!
# Dos filas de ofertas arbitrarias

Para cada elección de un residuo de cada menú se usa la cuenta ya
demostrada en Sync.off_row. Los desplazamientos empiezan en cero,
mientras que las posiciones en la cuenta por parejas empiezan en uno.
-/
namespace Erdos688.Anchor
open Finset

def origin (a p z : ℕ) := z + 1 + (p - a % p)

/-- Se evita una resta modular al cambiar de [0,H) a [1,H]. -/
theorem origin_iff {p z : ℕ} (a h : ℕ) (hz : z < p) :
    origin a p z % p = (h+1) % p ↔ (a+h) % p = z := by
  have hp := Nat.mod_lt a (Nat.zero_le z |>.trans_lt hz)
  have he : origin a p z + a % p = z+1+p := by
    unfold origin
    rw [add_assoc, Nat.sub_add_cancel hp.le]
  have hr : h+1+a = a+h+1 := by omega
  calc
    _ ↔ (origin a p z + a % p) % p = ((h+1) + a % p) % p :=
      ⟨fun t => Nat.ModEq.add_right _ t, fun t => Nat.ModEq.add_right_cancel' _ t⟩
    _ ↔ (z+1) % p = (a+h+1) % p := by rw [he, Nat.add_mod_right, Nat.add_mod_mod, hr]
    _ ↔ z % p = (a+h) % p :=
      ⟨fun t => Nat.ModEq.add_right_cancel' 1 t, fun t => Nat.ModEq.add_right 1 t⟩
    _ ↔ _ := by rw [Nat.mod_eq_of_lt hz, eq_comm]

noncomputable def individual (a : ℕ → ℕ) (p z h : ℕ) : ℝ :=
  if (a p+h) % p = z then 1 else 0

theorem flag_assemble (a : ℕ → ℕ) (M : ℕ → Finset ℕ) (p h : ℕ) :
    flag a M h p = ∑ z ∈ M p, individual a p z h := by
  simp only [flag,success,individual,sum_ite_eq,Nat.cast_ite,Nat.cast_one,Nat.cast_zero]

theorem two_classes {p q z w : ℕ} (H : ℕ) (a : ℕ → ℕ)
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) (hz : z < p) (hw : w < q) :
    |(∑ h ∈ range H, individual a p z h * individual a q w h) -
        H * ((p:ℝ)⁻¹*(q:ℝ)⁻¹)| ≤ 1 := by
  let b := fun t => if t=p then origin (a p) p z else origin (a q) q w
  have he : (∑ h ∈ range H, individual a p z h * individual a q w h) =
      ∑ m ∈ Window.interval H, Sync.off (Sync.hit b m) p q := by
    refine sum_bij (fun h _ => h+1) ?_ ?_ ?_ ?_
    · intro h hh
      simp only [Window.interval, List.mem_toFinset, List.mem_range'_1]
      have := mem_range.mp hh
      omega
    · intro i _ j _ he
      exact Nat.add_right_cancel he
    · intro x hx
      simp only [Window.interval, List.mem_toFinset, List.mem_range'_1] at hx
      exact ⟨x-1,mem_range.mpr (by omega),by omega⟩
    · intro h _
      simp only [individual,Sync.off,ite_eq_right hne,Sync.hit,b,ite_eq_left rfl,
        ite_eq_right hne.symm,origin_iff _ _ hz,origin_iff _ _ hw]
  rw [he]
  simpa only [Sync.off,ite_eq_right hne] using Sync.off_row H b p q hp hq

noncomputable def density (M : ℕ → Finset ℕ) (p : ℕ) : ℝ :=
  ((M p).card : ℝ) * (p:ℝ)⁻¹

/-- El error absoluto es a lo sumo una unidad por pareja de opciones. -/
theorem pair_round {p q : ℕ} (H : ℕ) (a : ℕ → ℕ) (M : ℕ → Finset ℕ)
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q)
    (hp' : ∀ z ∈ M p, z < p) (hq' : ∀ w ∈ M q, w < q) :
    |pairTotal H a M p q - H * (density M p * density M q)| ≤
        ((M p).card : ℝ) * ((M q).card : ℝ) := by
  let term : ℕ × ℕ → ℕ → ℝ := fun z h =>
    individual a p z.1 h * individual a q z.2 h
  let C := (H:ℝ) * ((p:ℝ)⁻¹*(q:ℝ)⁻¹)
  have he : pairTotal H a M p q = ∑ z ∈ M p ×ˢ M q, ∑ h ∈ range H, term z h := by
    rw [sum_comm]
    unfold pairTotal
    refine sum_congr rfl fun h _ => ?_
    simp only [paired, flag_assemble, sum_product, term, sum_mul, mul_sum]
    rw [sum_comm]
  have hc : (H:ℝ) * (density M p * density M q) = ∑ _z ∈ M p ×ˢ M q, C := by
    simp only [sum_const, nsmul_eq_mul, card_product, Nat.cast_mul, C, density]
    ring
  rw [he, hc, ← sum_sub_distrib]
  calc
    _ ≤ _ := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _z ∈ M p ×ˢ M q, (1:ℝ) := by
      refine sum_le_sum fun z hz => ?_
      obtain ⟨ht,hu⟩ := mem_product.mp hz
      exact two_classes H a hp hq hne (hp' z.1 ht) (hq' z.2 hu)
    _ = _ := by simp

/-- Una sola diagonal controla el error de segundo momento. -/
theorem diag_small {P : Finset ℕ} {u : ℝ} (hu : ∀ p ∈ P, (p:ℝ)⁻¹ ≤ u) :
    Sync.diag P ≤ u * Sync.weight P := by
  rw [Sync.diag,Sync.weight,mul_sum]
  exact sum_le_sum fun p hp => by
    rw [pow_two]
    exact mul_le_mul_of_nonneg_right (hu p hp) (by positivity)

#print axioms origin_iff
#print axioms flag_assemble
#print axioms two_classes
#print axioms pair_round
#print axioms diag_small

end Erdos688.Anchor
