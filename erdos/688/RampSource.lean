import RampSize
import RampSwap
import GridContact

/-!
# Filas completas de la escalera

Una fila contiene todos los enteros que aciertan sus dos etiquetas.
Su longitud difiere en menos de una unidad del término principal del CRT.
Las columnas usan todas las incidencias, incluso en los puntos de grado bajo.
-/
open Filter
namespace Erdos688.Ramp
open Finset Grid PrimeBridge Window Bands Sync

def family (n : ℕ) (a : ℕ → ℕ) : Family := fun e =>
  (interval n).filter fun x => a e.1 % e.1 = x % e.1 ∧ a e.2 % e.2 = x % e.2

variable {n x y : ℕ} {a : ℕ → ℕ} {E : Finset ℕ} {e : Pair}

theorem in_primes {p : ℕ} (hn : 1 < n) (hp : p ∈ zone n) : Admissible n p := by
  rw [← mem_primes,← List.mem_toFinset,primes_eq_band n hn]
  obtain ⟨⟨hl,hu⟩,h⟩ := (mem_band ..).mp hp
  exact (mem_band ..).mpr ⟨⟨hl,hu.trans (Real.rpow_le_rpow_of_exponent_le
    (by exact_mod_cast hn.le : 1 ≤ (n:ℝ)) (by norm_num))⟩,h⟩

theorem col_hit (hn : 1 < n) (E : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) :
    col (eligible n E) (family n a) x ⊆ (hits (primes n) a x).toFinset.offDiag := by
  intro e he
  obtain ⟨hp,hx⟩ := mem_col.mp he
  obtain ⟨hb,hne,_⟩ := mem_filter.mp hp
  obtain ⟨hl,hr,_⟩ := board_info hn hb
  obtain ⟨_,ha,hb'⟩ := mem_filter.mp hx
  exact mem_offDiag.mpr ⟨List.mem_toFinset.mpr ((mem_hits ..).mpr ⟨in_primes hn hl,ha⟩),
    List.mem_toFinset.mpr ((mem_hits ..).mpr ⟨in_primes hn hr,hb'⟩),hne⟩

theorem length_lower (hn : 1 < n) (he : e ∈ eligible n E) (a : ℕ → ℕ) :
    (n:ℝ)*mass e ≤ ((family n a e).card:ℝ) + 1 := by
  obtain ⟨hb,hne,_⟩ := mem_filter.mp he
  obtain ⟨hl,hr,_⟩ := board_info hn hb
  have hh := (abs_le.mp (off_row n a e.1 e.2 ((mem_band ..).mp hl).2
    ((mem_band ..).mp hr).2)).1
  have hm (x : ℕ) : off (hit a x) e.1 e.2 =
      if a e.1 % e.1 = x % e.1 ∧ a e.2 % e.2 = x % e.2 then (1:ℝ) else 0 := by
    by_cases h : a e.1 % e.1 = x % e.1 <;> by_cases k : a e.2 % e.2 = x % e.2 <;>
      simp [off,hne,hit,h,k]
  simp only [hm,sum_boole] at hh
  simp only [off,hne,ite_false] at hh
  unfold family mass
  linarith only [hh]

theorem column_total (hn : 1 < n) (E : Finset ℕ) (a : ℕ → ℕ) :
    (n:ℝ)*(∑ e ∈ eligible n E, mass e) ≤
      ((∑ x ∈ interval n, (col (eligible n E) (family n a) x).card:ℕ):ℝ) +
      (eligible n E).card := by
  rw [← col_count (fun e _ => show family n a e ⊆ interval n from filter_subset _ _),
    mul_sum,Nat.cast_sum]
  have h := sum_le_sum (s:=eligible n E) (fun _ he => length_lower hn he a)
  simpa only [sum_add_distrib,sum_const,nsmul_eq_mul,mul_one] using h

theorem enough_columns :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E : Finset ℕ), weight E ≤ 1/5000 →
    655*n ≤ 10000*(∑ x ∈ interval n, (col (eligible n E) (family n a) x).card) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),eligible_lower,rounding] with n hn hm hr a E he
  have h := mul_le_mul_of_nonneg_left (hm E he) (Nat.cast_nonneg (α:=ℝ) n)
  have hc : 655*(n:ℝ) ≤
      10000*((∑ x ∈ interval n, (col (eligible n E) (family n a) x).card : ℕ):ℝ) := by
    linarith only [column_total hn E a,h,hr E]
  exact_mod_cast hc

#print axioms in_primes
#print axioms col_hit
#print axioms length_lower
#print axioms column_total
#print axioms enough_columns
end Erdos688.Ramp
