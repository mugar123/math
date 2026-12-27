import HarmonySite

/-!
# Desigualdad puntual con dos correcciones de pares

Primero se acota el coste de los grados desequilibrados. El caso de
uno o dos grados pequeños utiliza que los recuentos son enteros.
-/

namespace Erdos688.Harmony

theorem tilted {b d u : ℝ} (hu : 0 ≤ u) (hud : u ≤ d) :
    2*b*u ≤ 3*d*u + (b-d)^2 := by
  rcases le_total (2*b) (3*d) with h|h
  · exact (mul_le_mul_of_nonneg_right h hu).trans (le_add_of_nonneg_right (sq_nonneg _))
  · have h' : 0 ≤ 2*b-3*d := by linarith only [h]
    linarith only [mul_le_mul_of_nonneg_left hud h', sq_nonneg (b-2*d)]

theorem large (x y b : ℕ) (hd : 2 ≤ x+y) :
    2*b*gap x y ≤
      (↑(x+y:ℕ):ℝ) + 4*b - 5 + 3*((x:ℝ)-y)^2 + ((b:ℝ)-↑(x+y:ℕ))^2 := by
  let d := (↑(x+y:ℕ):ℝ)
  let t := ((x:ℝ)-y)^2
  have hd' : 2 ≤ d := by unfold d; exact_mod_cast hd
  have hp : 0 < d := by linarith only [hd']
  have ht : 0 ≤ t := sq_nonneg _
  have hu : 0 ≤ t/d := div_nonneg ht hp.le
  have hud : t/d ≤ d := (div_le_iff₀ hp).mpr (by
    rw [← sq]
    exact square_bound x y)
  have he : d*(t/d) = t := mul_div_cancel₀ _ hp.ne'
  have hg : 2*(b:ℝ)*gap x y ≤ 2*b*(1+t/d) :=
    mul_le_mul_of_nonneg_left (min_le_right _ _) (by positivity)
  change 2*(b:ℝ)*gap x y ≤ d + 4*b - 5 + 3*t + ((b:ℝ)-d)^2
  refine hg.trans ?_
  rcases b with _|b
  · simp only [Nat.cast_zero]
    nlinarith only [ht, hd', sq_nonneg (d-2)]
  rcases b with _|b
  · norm_num only [Nat.cast_succ, Nat.cast_zero, zero_add]
    have hle : t/d ≤ t := (div_le_iff₀ hp).mpr (by
      nlinarith only [mul_le_mul_of_nonneg_left hd' ht, ht])
    nlinarith only [hd', ht, hle, sq_nonneg (d-2)]
  have hb : (2:ℝ) ≤ ↑(b.succ.succ) := by exact_mod_cast (show 2 ≤ b.succ.succ by omega)
  linarith only [tilted (b := ↑(b.succ.succ)) hu hud, he, hd', hb]

theorem local_bound (x y b : ℕ) :
    2*b*gap x y ≤ 5*(↑(x+y+b-1):ℝ) + 3*pair x y + pair (x+y) b := by
  by_cases h : 2 ≤ x+y
  · have he : (↑(x+y+b-1):ℝ) = (↑(x+y:ℕ):ℝ) + b - 1 := by
      rw [Nat.cast_sub (by omega : 1 ≤ x+y+b), Nat.cast_one, Nat.cast_add]
    rw [he]
    unfold pair
    simp only [Nat.cast_add]
    have hi := large x y b h
    simp only [Nat.cast_add] at hi
    linarith only [hi]
  have low : (x = 0 ∧ y = 0) ∨ (x = 0 ∧ y = 1) ∨ (x = 1 ∧ y = 0) := by omega
  rcases low with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · cases b with
    | zero => norm_num [gap, pair]
    | succ b =>
      simp only [Nat.zero_add, Nat.succ_sub_one, Nat.cast_zero, Nat.cast_succ, gap_zero, pair]
      nlinarith only [Nat.cast_nonneg (α := ℝ) b, sq_nonneg (b:ℝ)]
  · norm_num [gap, pair, show 1+b-1=b by omega]
    nlinarith only [sq_nonneg (b:ℝ)]
  · norm_num [gap, pair, show 1+b-1=b by omega]
    nlinarith only [sq_nonneg (b:ℝ)]

#print axioms tilted
#print axioms large
#print axioms local_bound
end Erdos688.Harmony
