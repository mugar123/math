import RowFractionRows
import OverlapLimit

/-!
# Erdős 688 · Una fracción de la masa de una franja de filas

El corte c puede cambiar con n y con la elección de las clases, siempre
que c ≤ u. La pérdida se mide en (n^c,n]. El coste del último índice
se paga una sola vez por primo de (n^u,n^v].
-/

namespace Erdos688.RowFraction
open Bands Finset Filter Redundancy Topology

/-- Masa de las filas multiplicada por d, con un sitio de error por fila. -/
noncomputable def lower (u v d : ℝ) (n : ℕ) : ℝ :=
  d * (∑ p ∈ band n u v, (p:ℝ)⁻¹) - ((band n u v).card : ℝ) / n

theorem finite_charged {n : ℕ} {a b u v d c : ℝ} (hn : 1 ≤ n)
    (ha : 0 < a) (hb : b ≤ 1) (hv : v ≤ a/(1+a)) (hd : 0 ≤ d)
    (h : ∀ M : ℕ, (n:ℝ)^(1-v) ≤ M → ∀ y : ℕ → ℕ, d*M ≤ ((sites a b M y).card : ℝ))
    (hc : c ≤ u) (z : ℕ → ℕ) :
    (n:ℝ) * lower u v d n ≤ ∑ p ∈ band n u v, (charged n (band n c 1) z p : ℝ) := by
  let P := band n c 1
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  have hv1 := hv.trans ((div_le_one (by positivity : 0 < 1+a)).mpr (by linarith))
  have hs : band n u v ⊆ P := Sync.band_inside hn hc hv1
  have hstep : ∀ p ∈ band n u v,
      (n:ℝ) * (d * (p:ℝ)⁻¹) ≤ (charged n P z p : ℝ) + 1 := by
    intro p hp
    obtain ⟨⟨_,hpv⟩,hp'⟩ := (mem_band ..).mp hp
    obtain ⟨hl,hu,hq⟩ := scale hn hp' hpv ha hb hv
    have hQ : ∀ q ∈ band (n/p+1) a b, p < q ∧ q ∈ P := by
      intro q hq'
      obtain ⟨hpq,hqn⟩ := hq q hq'
      refine ⟨hpq,?_⟩
      rw [show P = band n c 1 from rfl,mem_band,Real.rpow_one]
      exact ⟨⟨((mem_band ..).mp (hs hp)).1.1.trans (Nat.cast_lt.mpr hpq),
        Nat.cast_le.mpr hqn⟩,((mem_band ..).mp hq').2⟩
    obtain ⟨y,hy⟩ := transfer (Q := band (n/p+1) a b) z hp'.pos
      (fun q hq' => ⟨((mem_band ..).mp hq').2,hQ q hq'⟩)
    calc
      _ = d * ((n:ℝ)/p) := by rw [div_eq_mul_inv]; ring
      _ ≤ d * ((n/p+1:ℕ) : ℝ) := mul_le_mul_of_nonneg_left hu.le hd
      _ ≤ ((sites a b (n/p+1) y).card : ℝ) := h _ (hl.trans hu.le) y
      _ ≤ _ := by exact_mod_cast hy
  have hh := sum_le_sum hstep
  rw [← mul_sum, ← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul, mul_one] at hh
  rw [lower, mul_sub, mul_div_cancel₀ _ hn'.ne']
  exact sub_le_iff_le_add.mpr hh

theorem tendsto_lower {u v : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1) (d : ℝ) :
    Tendsto (lower u v d) atTop (𝓝 (d * Real.log (v/u))) := by
  have hl := tendsto_band_length (P := fun n => (band n u v).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) (hu.trans huv) hv
  unfold lower
  simpa only [length_toList, sub_zero] using
    ((tendsto_band_mass hu huv).const_mul d).sub hl

/-- Se conserva cualquier margen estrictamente inferior al producto.
    La longitud mínima que se usa en la hipótesis tiende a infinito. -/
theorem charged_lower {a b u v δ w : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hu : 0 < u) (huv : u < v) (hv : v ≤ a/(1+a))
    (hδ : 0 < δ) (h : δ ≤ density a b) (hw : w < δ * Real.log (v/u)) :
    ∀ᶠ n : ℕ in atTop, ∀ c : ℝ, c ≤ u → ∀ z : ℕ → ℕ,
      (n:ℝ) * w < ∑ p ∈ band n u v, (charged n (band n c 1) z p : ℝ) := by
  have hlog := Real.log_pos ((one_lt_div hu).mpr huv)
  obtain ⟨d,hlo,hd⟩ := exists_between (max_lt hδ ((div_lt_iff₀ hlog).mpr hw))
  obtain ⟨hd0,hw'⟩ := max_lt_iff.mp hlo
  obtain ⟨M,hM⟩ := eventually_atTop.1 (le_density_iff.mp h d hd)
  have hv1 := hv.trans_lt ((div_lt_one (by positivity : 0 < 1+a)).mpr (by linarith))
  have hm := (tendsto_rpow_atTop (sub_pos.mpr hv1)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  have hl := tendsto_lower hu huv hv1.le d
  filter_upwards [eventually_ge_atTop (1:ℕ), hm.eventually (eventually_ge_atTop (M:ℝ)),
    hl.eventually_const_lt ((div_lt_iff₀ hlog).mp hw')] with n hn hm' hl' c hc z
  refine (mul_lt_mul_of_pos_left hl' (Nat.cast_pos.mpr hn)).trans_le
    (finite_charged hn ha hb hv hd0.le ?_ hc z)
  intro L hL
  exact hM L (Nat.cast_le.mp (le_trans hm' hL))

/-- El corte de la pérdida es c, incluso si supera 9/25. -/
theorem loss {a b u v δ w : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hu : 0 < u) (huv : u < v) (hv : v ≤ a/(1+a))
    (hδ : 0 < δ) (h : δ ≤ density a b) (hw : w < δ * Real.log (v/u)) :
    ∀ᶠ n : ℕ in atTop, ∀ c : ℝ, c ≤ u → ∀ z : ℕ → ℕ,
      (n:ℝ) * w < (lost n (band n c 1) z : ℝ) := by
  have hv1 := hv.trans ((div_le_one (by positivity : 0 < 1+a)).mpr (by linarith))
  filter_upwards [eventually_ge_atTop (1:ℕ), charged_lower ha hb hu huv hv hδ h hw]
    with n hn hl c hc z
  rw [← sum_charged, Nat.cast_sum]
  exact (hl c hc z).trans_le (sum_le_sum_of_subset_of_nonneg
    (Sync.band_inside hn hc hv1) fun _ _ _ => Nat.cast_nonneg _)

#print axioms finite_charged
#print axioms tendsto_lower
#print axioms charged_lower
#print axioms loss
end Erdos688.RowFraction
