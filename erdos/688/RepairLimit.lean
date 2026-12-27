import RepairScale

/-!
# Formulación robusta de la parte II de Erdős 688

Para cada exponente fijo, toda asignación debe dejar más de cualquier
múltiplo fijo de n / log n para todo n suficientemente grande. Es equivalente
a la cuestión de si el exponente supremo tiende a cero.
-/

namespace Erdos688.Repair
open Filter Topology Bands Center Finset

def Robust : Prop := ∀ a : ℝ, 0 < a → a < 1 → ∀ C : ℝ, 0 ≤ C →
  ∀ᶠ n : ℕ in atTop, ¬ Few n a C

theorem few_of_cover {n : ℕ} {a : ℝ} (h : Erdos688Prop n a) : Few n a 0 := by
  obtain ⟨f,hf⟩ := h
  have he : missed (Icc 1 n) (band n a 1) f = ∅ := by
    refine eq_empty_iff_forall_notMem.mpr fun i hi => ?_
    obtain ⟨hx,hh⟩ := mem_missed.mp hi
    obtain ⟨hl,hu⟩ := mem_Icc.mp hx
    obtain ⟨p,hp,hcut,hpn,hmod⟩ := hf i hl hu
    apply hh
    refine ⟨p,(mem_band ..).mpr ⟨⟨hcut,?_⟩,hp⟩,hmod⟩
    rw [Real.rpow_one]
    exact_mod_cast hpn
  exact ⟨f,by simp [he]⟩

theorem robust_of_target (h : Blueprint.TargetII) : Robust := by
  intro a ha ha' C hC
  let b := a / (4 * (C+1))
  have hb : 0 < b := by unfold b; positivity
  have hba : b < a := by
    unfold b
    rw [div_lt_iff₀ (by positivity : 0 < 4*((C:ℝ)+1))]
    nlinarith [mul_nonneg ha.le hC]
  have hc : b/a * (C+1) < 1/2 := by
    have hc' : 0 < C+1 := by linarith
    have he : b/a * (C+1) = 1/4 := by
      unfold b
      field_simp
    linarith
  have ho := targetII_iff_littleO.mp h
  rw [Asymptotics.isLittleO_iff] at ho
  have he := ho (half_pos hb)
  simp only [Real.norm_eq_abs,abs_one,mul_one] at he
  filter_upwards [eventually_ge_atTop (1:ℕ),eventual_patch hb hba ha' hc,he]
    with n hn hpatch hsmall
  intro hf
  have hlo := exponent_le_sup hn (hpatch hf)
  exact (half_lt_self hb).not_ge (hlo.trans ((le_abs_self _).trans hsmall))

theorem target_of_robust (h : Robust) : Blueprint.TargetII := by
  intro k hk
  let a := (1:ℝ) / (k+1)
  have hk' : (0:ℝ) < k := Nat.cast_pos.mpr hk
  have ha : 0 < a := by unfold a; positivity
  have ha' : a < 1 := (div_lt_one (by positivity : (0:ℝ)<k+1)).mpr (by linarith)
  have hle : a ≤ 1 / (k:ℝ) := one_div_le_one_div_of_le hk' (by linarith)
  obtain ⟨N,hN⟩ := eventually_atTop.1 (h a ha ha' 0 le_rfl)
  refine ⟨max N 1, fun n hn => (Blueprint.no_cover_iff n k).mp ?_⟩
  intro hc
  have hreal := (reciprocal_cover_iff n hk).mpr hc
  exact hN n ((le_max_left N 1).trans hn)
    (few_of_cover (cover_of_exponent_le ((le_max_right N 1).trans hn) hle hreal))

/-- Esta equivalencia no afirma que las dos proposiciones sean verdaderas. -/
theorem targetII_iff_robust : Blueprint.TargetII ↔ Robust :=
  ⟨robust_of_target,target_of_robust⟩

theorem robust_iff_littleO :
    Robust ↔ epsilonFunction =o[atTop] (fun (_ : ℕ) ↦ (1 : ℝ)) :=
  targetII_iff_robust.symm.trans targetII_iff_littleO

end Erdos688.Repair

