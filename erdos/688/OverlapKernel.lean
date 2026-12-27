import BandLoss
import WindowBound

/-!
# Producto de dos grados, con la diagonal eliminada

Las familias S y T pueden compartir primos. La identidad de la diagonal
se aplica tanto a las funciones de incidencia como a las masas recíprocas.
-/
namespace Erdos688.Sync
open Finset PrimeBridge Window Energy

noncomputable def hit (a : ℕ → ℕ) (m p : ℕ) : ℝ :=
  if a p % p = m % p then 1 else 0

noncomputable def charge (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) : ℝ :=
  (↑(degree S a m - 1) : ℝ)

noncomputable def weight (S : Finset ℕ) : ℝ := ∑ p ∈ S, (p:ℝ)⁻¹

noncomputable def diag (S : Finset ℕ) : ℝ := ∑ p ∈ S, ((p:ℝ)⁻¹)^2

noncomputable def off (f : ℕ → ℝ) (p q : ℕ) : ℝ := if p=q then 0 else f p*f q

theorem off_sum (S T : Finset ℕ) (f : ℕ → ℝ) :
    (∑ p ∈ S, ∑ q ∈ T, off f p q) =
      (∑ p ∈ S, f p)*(∑ q ∈ T, f q) - ∑ p ∈ S ∩ T, (f p)^2 := by
  have he (p q : ℕ) : off f p q = f p*f q - (if p=q then (f p)^2 else 0) := by
    by_cases h : p=q
    · subst q; simp [off,sq]
    · simp [off,h]
  simp only [he,sum_sub_distrib,← mul_sum,← sum_mul,sum_ite_eq]
  rw [← sum_filter]
  congr 2

theorem hit_sum (S : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :
    ∑ p ∈ S, hit a m p = (degree S a m:ℝ) := by
  simp only [hit,← sum_filter,sum_const,nsmul_eq_mul,mul_one,degree]

theorem off_hit (S T : Finset ℕ) (a : ℕ → ℕ) (m : ℕ) :
    (∑ p ∈ S, ∑ q ∈ T, off (hit a m) p q) =
    (degree S a m:ℝ) * (degree T a m:ℝ) - degree (S ∩ T) a m := by
  have hs (p : ℕ) : (hit a m p)^2 = hit a m p := by
    unfold hit
    split <;> norm_num
  rw [off_sum]
  simp only [hs,hit_sum]

theorem off_weight (S T : Finset ℕ) :
    (∑ p ∈ S, ∑ q ∈ T, off (fun k => (k:ℝ)⁻¹) p q) =
      weight S * weight T - diag (S ∩ T) := off_sum S T _

theorem off_row (n : ℕ) (a : ℕ → ℕ) (p q : ℕ) (hp : p.Prime) (hq : q.Prime) :
    |(∑ m ∈ interval n, off (hit a m) p q) -
      (n:ℝ)*off (fun k => (k:ℝ)⁻¹) p q| ≤ 1 := by
  by_cases hn : p=q
  · subst q; simp [off]
  have he (m : ℕ) : off (hit a m) p q =
      if pairHit a m (p,q) then (1:ℝ) else 0 := by
    by_cases h : a p % p = m % p <;> by_cases k : a q % q = m % q <;>
      simp [off,hn,hit,h,k,pairHit]
  have hs : (∑ m ∈ interval n, off (hit a m) p q) =
      ((pairMembers n a (p,q)).length:ℝ) := by
    simp only [he, ← sum_filter, sum_const, nsmul_eq_mul, mul_one]
    unfold pairMembers interval
    rw [← List.toFinset_card_of_nodup ((List.nodup_range' 1).filter (pairHit a · (p,q))),
      List.toFinset_filter]
  have ht := pair_bounds n a (p,q)
    ⟨(prime_iff_isPrime p).mp hp,(prime_iff_isPrime q).mp hq,hn⟩
  let r := p*q
  have hr : 0 < r := Nat.mul_pos hp.pos hq.pos
  have hr' : (0:ℝ) < r := Nat.cast_pos.mpr hr
  have hh : (n:ℝ)*off (fun k => (k:ℝ)⁻¹) p q = (n:ℝ)/r := by
    simp only [r,off,hn,ite_false,Nat.cast_mul,div_eq_mul_inv,mul_inv]
  have hlo : (n:ℝ)/r ≤ (↑(n / r) : ℝ) + 1 := by
    rw [div_le_iff₀ hr', mul_comm _ (r:ℝ)]
    exact_mod_cast (Nat.lt_mul_div_succ n hr).le
  have hhi : (↑((n + r - 1) / r) : ℝ) ≤ (n:ℝ) / r + 1 := by
    refine Nat.cast_div_le.trans ?_
    have hle : (↑(n + r - 1) : ℝ) ≤ (n : ℝ) + r := by exact_mod_cast Nat.sub_le (n+r) 1
    exact (div_le_div_of_nonneg_right hle hr'.le).trans (by rw [add_div, div_self hr'.ne'])
  have ht₁ := Nat.cast_le (α:=ℝ) |>.mpr ht.1
  have ht₂ := Nat.cast_le (α:=ℝ) |>.mpr ht.2
  rw [hs,hh,abs_le]
  dsimp only [r] at *
  constructor <;> linarith

noncomputable def together (n : ℕ) (S T : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  ∑ m ∈ interval n, ((degree S a m:ℝ) * (degree T a m:ℝ) - degree (S ∩ T) a m)

theorem together_round (n : ℕ) (S T : Finset ℕ) (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, p.Prime) (ht : ∀ q ∈ T, q.Prime) :
    |together n S T a - (n:ℝ)*(weight S*weight T - diag (S ∩ T))| ≤
      (S.card:ℝ) * T.card := by
  let E := fun p q => (∑ m ∈ interval n, off (hit a m) p q) -
    (n:ℝ)*off (fun k => (k:ℝ)⁻¹) p q
  have he : (∑ p ∈ S, ∑ q ∈ T, E p q) =
      together n S T a - (n:ℝ)*(weight S*weight T - diag (S ∩ T)) := by
    simp only [E,sum_sub_distrib,← mul_sum,off_weight]
    congr 1
    calc
      _ = ∑ p ∈ S, ∑ m ∈ interval n, ∑ q ∈ T, off (hit a m) p q := by
        exact sum_congr rfl fun _ _ => sum_comm
      _ = _ := by rw [sum_comm]; simp only [off_hit,together]
  rw [← he]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _p ∈ S, ∑ _q ∈ T, (1:ℝ) := by
      exact sum_le_sum fun p hp => (abs_sum_le_sum_abs _ _).trans (sum_le_sum
        fun q hq => off_row n a p q (hs p hp) (ht q hq))
    _ = _ := by simp

#print axioms together_round
#print axioms off_sum
#print axioms off_row
end Erdos688.Sync
