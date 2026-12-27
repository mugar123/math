import RampNumber
import OverlapSync

/-!
# Masa de una escalera bajo un corte de productos

La franja del primer primo distingue los rectángulos. La del segundo
puede estar vacía. Todavía se permiten coordenadas iguales.
-/
open Filter Topology
namespace Erdos688.Ramp
open Finset Bands Sync

noncomputable def zone (n : ℕ) := band n (9/25) (51/100)
noncomputable def rows (n k : ℕ) :=
  band n (lower k) (upper k) ×ˢ band n (9/25) (right k)
noncomputable def board (n : ℕ) := (range 50).biUnion (rows n)
noncomputable def mass (e : ℕ × ℕ) := (e.1:ℝ)⁻¹ * (e.2:ℝ)⁻¹

theorem limits {k : ℕ} (hk : k < 50) :
    9/25 ≤ lower k ∧ lower k < upper k ∧ upper k ≤ 51/100 ∧
    9/25 ≤ right k ∧ right k ≤ 51/100 ∧ upper k + right k = 87/100 := by
  have hx : (k:ℝ) ≤ 49 := by exact_mod_cast (show k ≤ 49 by omega)
  have hy : 0 ≤ (k:ℝ) := Nat.cast_nonneg _
  unfold lower upper right
  refine ⟨by linarith,by linarith,by linarith,by linarith,by linarith,by ring⟩

theorem band_tendsto {s t : ℝ} (hs : 0 < s) (ht : s ≤ t) :
    Tendsto (fun n : ℕ => weight (band n s t)) atTop (𝓝 (Real.log (t/s))) := by
  rcases ht.eq_or_lt with rfl | hl
  · simp [band,div_self hs.ne',weight]
  exact tendsto_band_mass hs hl

theorem rect_mass (U V : Finset ℕ) :
    (∑ e ∈ U ×ˢ V, mass e) = weight U * weight V := by
  rw [sum_product,weight,weight,sum_mul]
  simp only [mass,mul_sum]

theorem row_tendsto {k : ℕ} (hk : k < 50) :
    Tendsto (fun n : ℕ => ∑ e ∈ rows n k, mass e) atTop (𝓝 (cell k)) := by
  obtain ⟨ha,hb,_,hc,_⟩ := limits hk
  simp only [rows,rect_mass,cell]
  exact (band_tendsto (by linarith) hb.le).mul (band_tendsto (by norm_num) hc)

theorem rows_disjoint {n i j : ℕ} (hn : 1 < n) (hij : i < j) :
    Disjoint (rows n i) (rows n j) := by
  have hk : (i:ℝ)+1 ≤ j := by exact_mod_cast hij
  have hu : upper j ≤ lower i := by unfold upper lower; linarith
  have hm := Real.rpow_le_rpow_of_exponent_le
    (by exact_mod_cast hn.le : 1 ≤ (n:ℝ)) hu
  refine disjoint_left.mpr fun e hi hj => ?_
  have hl := ((mem_band ..).mp (mem_product.mp hi).1).1.1
  have hr := ((mem_band ..).mp (mem_product.mp hj).1).1.2
  exact hl.not_ge (hr.trans hm)

theorem board_tendsto :
    Tendsto (fun n : ℕ => ∑ e ∈ board n, mass e) atTop (𝓝 (∑ k ∈ range 50, cell k)) := by
  have h := tendsto_finsetSum (range 50) (fun k hk => row_tendsto (mem_range.mp hk))
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
  symm
  apply sum_biUnion
  intro i _ j _ hne
  rcases lt_or_gt_of_ne hne with hl | hr
  · exact rows_disjoint hn hl
  · exact (rows_disjoint hn hr).symm

theorem band_sub {n : ℕ} {a b : ℝ} (hn : 1 < n)
    (ha : 9/25 ≤ a) (hb : b ≤ 51/100) : band n a b ⊆ zone n := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  intro p hp
  obtain ⟨⟨hl,hu⟩,h⟩ := (mem_band ..).mp hp
  exact (mem_band ..).mpr ⟨⟨(Real.rpow_le_rpow_of_exponent_le hn' ha).trans_lt hl,
    hu.trans (Real.rpow_le_rpow_of_exponent_le hn' hb)⟩,h⟩

theorem board_info {n : ℕ} {e : ℕ × ℕ} (hn : 1 < n) (he : e ∈ board n) :
    e.1 ∈ zone n ∧ e.2 ∈ zone n ∧ (e.1:ℝ)*e.2 ≤ (n:ℝ)^((87:ℝ)/100) := by
  obtain ⟨k,hk,h⟩ := mem_biUnion.mp he
  obtain ⟨ha,_,hb,_,hc,heq⟩ := limits (mem_range.mp hk)
  obtain ⟨hl,hr⟩ := mem_product.mp h
  refine ⟨band_sub hn ha hb hl,band_sub hn le_rfl hc hr,?_⟩
  have h₁ := ((mem_band ..).mp hl).1.2
  have h₂ := ((mem_band ..).mp hr).1.2
  rw [← heq, Real.rpow_add (by exact_mod_cast (show 0 < n by omega) : 0 < (n:ℝ))]
  exact mul_le_mul h₁ h₂ (by positivity) (by positivity)

#print axioms limits
#print axioms band_tendsto
#print axioms rect_mass
#print axioms row_tendsto
#print axioms rows_disjoint
#print axioms board_tendsto
#print axioms band_sub
#print axioms board_info
end Erdos688.Ramp
