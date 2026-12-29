import Conjectures.JointEntropy.GaussSeed

/-!
# Exact Cartesian moments of the seed

A table stores all integrals of one function multiplied by xⁱ pʲ Rᵏ.
Multiplying the function by the polynomial seedZ takes a fixed linear
combination of shifted entries. This retains integrability while computing
the first three moments, without a separate angular distribution assumption.
-/

open MeasureTheory Real

namespace JointEntropy
noncomputable section

namespace HasMoment

variable {f g : ℝ × ℝ → ℝ} {a b : ℝ}

theorem congr (h : HasMoment f a) (e : ∀ z, f z = g z) : HasMoment g a :=
  funext e ▸ h

theorem add (h : HasMoment f a) (k : HasMoment g b) :
    HasMoment (fun z => f z + g z) (a + b) :=
  ⟨h.1.add k.1, by rw [integral_add h.1 k.1, h.2, k.2]⟩

theorem sub (h : HasMoment f a) (k : HasMoment g b) :
    HasMoment (fun z => f z - g z) (a - b) :=
  ⟨h.1.sub k.1, by rw [integral_sub h.1 k.1, h.2, k.2]⟩

theorem const_mul (h : HasMoment f a) (c : ℝ) :
    HasMoment (fun z => c * f z) (c * a) :=
  ⟨h.1.const_mul c, by rw [integral_const_mul, h.2]⟩

end HasMoment

private abbrev Table := ℕ → ℕ → ℕ → ℝ

private def mono (i j k : ℕ) (z : ℝ × ℝ) :=
  z.1^i * z.2^j * (z.1^2 + z.2^2)^k

private def HasTable (f : ℝ × ℝ → ℝ) (q : Table) :=
  ∀ i j k, HasMoment (fun z => f z * mono i j k z) (q i j k)

private def rising : ℕ → ℝ → ℝ
  | 0, _ => 1
  | k+1, a => a * rising k (a+1)

private def base : Table :=
  fun i j k => gm i * gm j * rising k (((i : ℝ) + j)/2 + 1)

private theorem base_succ (i j k : ℕ) :
    base i j (k+1) = base (i+2) j k + base i (j+2) k := by
  simp only [base, rising, gm, Nat.cast_add, Nat.cast_ofNat]
  ring_nf

private theorem gauss_table : HasTable gauss base := by
  intro i j k
  induction k generalizing i j with
  | zero =>
    simpa only [mono, base, rising, pow_zero, mul_one] using
      (show HasMoment (fun z => gauss z * (z.1^i * z.2^j)) (gm i * gm j) from
        ⟨gauss_monomial_integrable i j, gauss_monomial_integral i j⟩)
  | succ k ih =>
    rw [base_succ]
    refine ((ih (i+2) j).add (ih i (j+2))).congr ?_
    intro z
    unfold mono
    ring

private def shifted (t : ℝ) (q : Table) : Table := fun i j k =>
  t * (-2*q i j k + 6*q i j (k+1) - 6*q i j (k+2) + 4/3*q i j (k+3)) +
  Real.sqrt (14/3*t) * (q (i+3) j k - 3*q (i+1) (j+2) k)

private theorem HasTable.shift {f : ℝ × ℝ → ℝ} {q : Table} (h : HasTable f q) (t : ℝ) :
    HasTable (fun z => f z * seedZ t z) (shifted t q) := by
  intro i j k
  have ha := ((((h i j k).const_mul (-2)).add ((h i j (k+1)).const_mul 6)).sub
    ((h i j (k+2)).const_mul 6)).add ((h i j (k+3)).const_mul (4/3))
  have hc := (h (i+3) j k).sub ((h (i+1) (j+2) k).const_mul 3)
  refine ((ha.const_mul t).add (hc.const_mul (Real.sqrt (14/3*t)))).congr ?_
  intro z
  unfold mono seedZ A
  ring

private theorem rising_succ_right (n : ℕ) (u : ℝ) :
    rising (n+1) u = rising n u * (u+n) := by
  induction n generalizing u with
  | zero => simp [rising]
  | succ n ih =>
    rw [show rising (n+1+1) u = u * rising (n+1) (u+1) from rfl, ih,
      show rising (n+1) u = u * rising n (u+1) from rfl, Nat.cast_add, Nat.cast_one]
    ring

/-- All the radial moments used in the original factorial calculation. -/
theorem gauss_radius_pow (n : ℕ) :
    HasMoment (fun z => gauss z * (z.1^2 + z.2^2)^n) (n.factorial : ℝ) := by
  have he : rising n 1 = (n.factorial : ℝ) := by
    induction n with
    | zero => simp [rising]
    | succ n ih =>
      rw [rising_succ_right, ih, Nat.factorial_succ]
      push_cast
      ring
  simpa [mono, base, gm, he] using gauss_table 0 0 n

theorem gauss_radius : HasMoment (fun z => gauss z * (z.1^2 + z.2^2)) 1 := by
  simpa using gauss_radius_pow 1

theorem seedZ_first (t : ℝ) : HasMoment (fun z => gauss z * seedZ t z) 0 := by
  have h := gauss_table.shift t 0 0 0
  norm_num [mono, shifted, base, rising, gm] at h
  exact h

theorem seedZ_radius (t : ℝ) :
    HasMoment (fun z => gauss z * seedZ t z * (z.1^2 + z.2^2)) (6*t) := by
  have h := gauss_table.shift t 0 0 1
  norm_num [mono, shifted, base, rising, gm] at h
  simpa [mul_comm] using h

theorem seedZ_second {t : ℝ} (ht : 0 ≤ t) :
    HasMoment (fun z => gauss z * (seedZ t z)^2) (14*t + 244*t^2) := by
  have h := (gauss_table.shift t).shift t 0 0 0
  have he : shifted t (shifted t base) 0 0 0 = 14*t + 244*t^2 := by
    calc
      _ = 3*(Real.sqrt (14/3*t))^2 + 244*t^2 := by
        norm_num [shifted, base, rising, gm]
        ring
      _ = _ := by rw [Real.sq_sqrt (by positivity)]; ring
  rw [he] at h
  simpa [mono, sq, mul_assoc] using h

set_option maxHeartbeats 2000000 in
theorem seedZ_third {t : ℝ} (ht : 0 ≤ t) :
    HasMoment (fun z => gauss z * (seedZ t z)^3) (2604*t^2 + 173392*t^3) := by
  have h := ((gauss_table.shift t).shift t).shift t 0 0 0
  have he : shifted t (shifted t (shifted t base)) 0 0 0 = 2604*t^2 + 173392*t^3 := by
    calc
      _ = 558*t*(Real.sqrt (14/3*t))^2 + 173392*t^3 := by
        norm_num [shifted, base, rising, gm]
        ring
      _ = _ := by rw [Real.sq_sqrt (by positivity)]; ring
  rw [he] at h
  simpa [mono, pow_succ, mul_assoc] using h

private theorem seedW_table (t : ℝ) :
    HasTable (seedW t) (fun i j k => base i j k + shifted t base i j k) := by
  intro i j k
  refine ((gauss_table i j k).add (gauss_table.shift t i j k)).congr ?_
  intro z
  unfold seedW
  ring

theorem seedW_mass (t : ℝ) : HasMoment (seedW t) 1 := by
  have h := seedW_table t 0 0 0
  norm_num [mono, shifted, base, rising, gm] at h
  exact h

theorem seedW_x (t : ℝ) : HasMoment (fun z => seedW t z * z.1) 0 := by
  have h := seedW_table t 1 0 0
  norm_num [mono, shifted, base, rising, gm] at h
  exact h

theorem seedW_p (t : ℝ) : HasMoment (fun z => seedW t z * z.2) 0 := by
  have h := seedW_table t 0 1 0
  norm_num [mono, shifted, base, rising, gm] at h
  exact h

theorem seedW_xx (t : ℝ) : HasMoment (fun z => seedW t z * z.1^2) (1/2+3*t) := by
  have h := seedW_table t 2 0 0
  norm_num [mono, shifted, base, rising, gm] at h
  simpa [mul_comm] using h

theorem seedW_pp (t : ℝ) : HasMoment (fun z => seedW t z * z.2^2) (1/2+3*t) := by
  have h := seedW_table t 0 2 0
  norm_num [mono, shifted, base, rising, gm] at h
  simpa [mul_comm] using h

theorem seedW_xp (t : ℝ) : HasMoment (fun z => seedW t z * (z.1*z.2)) 0 := by
  have h := seedW_table t 1 1 0
  norm_num [mono, shifted, base, rising, gm] at h
  exact h

end
end JointEntropy
