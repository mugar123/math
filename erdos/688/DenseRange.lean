import DenseDivisor

/-!
# Soporte de los cuadrados de Selberg

B es el tope antiguo, C el factor de ampliación y Y' el parámetro
exigido en los nuevos generadores. Incluimos sus divisores.
-/
namespace Erdos688.Dense

def Envelope (B C Y' : ℝ) (d : ℕ) : Prop :=
  0 < d ∧ ((d:ℝ) ≤ B ∨ ∃ m : ℕ, d ∣ m ∧ (m:ℝ) ≤ B*C ∧ Spread Y' m)

def Controlled (Q C Y : ℝ) (m : ℕ) : Prop :=
  (m:ℝ) ≤ Q ∨ ((m:ℝ) ≤ Q*C^2 ∧ Spread Y m)

variable {B C Y' Y Q : ℝ} {d e q : ℕ}

theorem downward (hd : Envelope B C Y' d) (he : e ∣ d) :
    Envelope B C Y' e := by
  refine ⟨Nat.pos_of_dvd_of_pos he hd.1,?_⟩
  rcases hd.2 with hl|⟨m,hm,hu,hs⟩
  · exact Or.inl ((Nat.cast_le.mpr (Nat.le_of_dvd hd.1 he)).trans hl)
  exact Or.inr ⟨m,he.trans hm,hu,hs⟩

theorem upper (hd : Envelope B C Y' d) (hC : 1 ≤ C) : (d:ℝ) ≤ B*C := by
  rcases hd.2 with hl|⟨m,hm,hu,hs⟩
  · exact hl.trans (le_mul_of_one_le_right ((Nat.cast_nonneg _).trans hl) hC)
  exact (Nat.cast_le.mpr (Nat.le_of_dvd hs.2.1 hm)).trans hu

theorem above (hd : Envelope B C Y' d) (hb : B < d) (hc : 1 ≤ C)
    (hy : Y'*C = Y) : Spread Y d := by
  obtain ⟨m,hm,hu,hs⟩ := hd.2.resolve_left hb.not_ge
  exact spread_divisor hs hm hc (hu.trans (mul_le_mul_of_nonneg_right hb.le
    (zero_le_one.trans hc))) hy

theorem level (hm : (d:ℝ) ≤ B) (hl : (e:ℝ) ≤ B)
    (hq : (q:ℝ)*B^2 ≤ Q) :
    ((q * Nat.lcm e d : ℕ) : ℝ) ≤ Q := by
  by_cases hz : 0 < e*d
  · rw [Nat.cast_mul]
    have h : (Nat.lcm e d:ℝ) ≤ ((e*d:ℕ):ℝ) :=
      Nat.cast_le.mpr (Nat.le_of_dvd hz (Nat.lcm_dvd_mul e d))
    rw [Nat.cast_mul] at h
    have hu := h.trans (mul_le_mul hl hm (Nat.cast_nonneg _) ((Nat.cast_nonneg _).trans hl))
    rw [sq] at hq
    exact (mul_le_mul_of_nonneg_left hu (Nat.cast_nonneg _)).trans hq
  have he : 0 ≤ B := (Nat.cast_nonneg _).trans hm
  have hQ : 0 ≤ Q := le_trans (by positivity) hq
  rcases Nat.mul_eq_zero.mp (Nat.eq_zero_of_not_pos hz) with h|h
  · simpa only [h,Nat.lcm_zero_left,mul_zero,Nat.cast_zero] using hQ
  simpa only [h,Nat.lcm_zero_right,mul_zero,Nat.cast_zero] using hQ

theorem ordered_support (hd : Envelope B C Y' d) (he : Envelope B C Y' e)
    (hde : d ≤ e) (hC : 1 ≤ C) (hY : Y'*C = Y)
    (hq : 0 < q) (hl : (q:ℝ)*B^2 ≤ Q) (hu : (q:ℝ)^2 ≤ Y*Q) :
    Controlled Q C Y (q*Nat.lcm e d) := by
  by_cases small : ((q * Nat.lcm e d : ℕ) : ℝ) ≤ Q
  · exact Or.inl small
  have hb : B < e := by
    by_contra! h
    exact small (level ((Nat.cast_le.mpr hde).trans h) h hl)
  have hc : (q:ℝ)*(B*C)^2 ≤ Q*C^2 := by
    rw [mul_pow,←mul_assoc]
    exact mul_le_mul_of_nonneg_right hl (sq_nonneg _)
  have hs := spread_lcm (above he hb hC hY) hd.1 hde
  refine Or.inr ⟨level (upper hd hC) (upper he hC) hc,?_⟩
  rw [Nat.mul_comm]
  apply spread_mul hs hq
  have hq0 : (0:ℝ) < q := Nat.cast_pos.mpr hq
  rw [Nat.cast_mul] at small
  have hy : 0 ≤ Y := zero_le_one.trans hs.1
  apply le_of_mul_le_mul_left _ hq0
  calc
    (q:ℝ)*q = (q:ℝ)^2 := (sq _).symm
    _ ≤ Y*Q := hu
    _ ≤ Y*(q*(Nat.lcm e d:ℝ)) := mul_le_mul_of_nonneg_left (le_of_not_ge small) hy
    _ = (q:ℝ)*(Y*(Nat.lcm e d:ℝ)) := mul_left_comm _ _ _

theorem square_support (hd : Envelope B C Y' d) (he : Envelope B C Y' e)
    (hC : 1 ≤ C) (hY : Y'*C = Y)
    (hq : 0 < q) (hl : (q:ℝ)*B^2 ≤ Q) (hu : (q:ℝ)^2 ≤ Y*Q) :
    Controlled Q C Y (q*Nat.lcm e d) := by
  rcases le_total d e with h|h
  · exact ordered_support hd he h hC hY hq hl hu
  rw [Nat.lcm_comm]
  exact ordered_support he hd h hC hY hq hl hu

#print axioms downward
#print axioms above
#print axioms square_support
end Erdos688.Dense
