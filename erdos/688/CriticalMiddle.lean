import CriticalLoad

/-!
# Un tramo de grados más corto para la cota 9/25

Con θ > 38/275 y b < 199/275, una cobertura exigiría más de n^b puntos
críticos con 5 ≤ d < n^θ. Esos puntos tendrían que aportar en conjunto
al menos 0,000866 n de exceso. La estimación que impediría esa masa se
formula al final como hipótesis explícita.
-/

open Filter
namespace Erdos688.AP
open Window Bands PrimeBridge Finset

theorem critical_subset {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (θ : ℝ) :
    criticalMiddle n a θ ⊆ middle n a θ := by
  intro m hm
  obtain ⟨hm,hθ⟩ := mem_filter.mp hm
  obtain ⟨hm,hp⟩ := mem_filter.mp hm
  exact mem_filter.mpr ⟨hm,((load_facts hn a m).2.2 hp).1,hθ⟩

theorem eventual_critical_load {θ : ℝ} (hθ : 38/275 < θ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      1299*n ≤ 1000000 * ∑ m ∈ criticalMiddle n a θ, load n a m := by
  obtain ⟨b,hb,hb'⟩ := exists_between (show 1-2*θ < (199:ℝ)/275 by linarith)
  have he := (tendsto_rpow_atTop (show 0 < b+2*θ-1 by linarith)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_d_sq,
    he.eventually (eventually_ge_atTop 2), eventual_low_load 1000000 hb', eventual_load]
    with n hn hd he' hu hl a ha
  have hc := upper_card a θ b hn (hd a) he'
  have hs : high n a θ ⊆ interval n := filter_subset _ _
  have hx : criticalSet n a ⊆ criticalMiddle n a θ ∪ high n a θ := by
    intro m hm
    rcases lt_or_ge (d n a m:ℝ) ((n:ℝ)^θ) with h|h
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨hm,h⟩))
    · exact mem_union.mpr (.inr (mem_filter.mpr ⟨(mem_filter.mp hm).1,h⟩))
  have h₀ := hu a _ hs hc
  have h₁ := hl a ha
  have h₂ := sum_le_sum_of_subset (f := load n a) hx
  have h₃ := sum_union_inter (s₁ := criticalMiddle n a θ) (s₂ := high n a θ) (f := load n a)
  omega

theorem eventual_critical_support {b θ : ℝ} (hb : b < 199/275) (hθ : 38/275 < θ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      (n:ℝ)^b < ((criticalMiddle n a θ).card:ℝ) := by
  filter_upwards [eventually_gt_atTop (0:ℕ), eventual_low_load 1000 hb,
    eventual_critical_load hθ] with n hn hu hl a ha
  by_contra! h
  have hs : criticalMiddle n a θ ⊆ interval n := by
    intro m hm
    exact (mem_filter.mp (mem_filter.mp hm).1).1
  have := hu a _ hs h
  have := hl a ha
  omega

theorem eventual_critical_mass {θ : ℝ} (hθ : 38/275 < θ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      866*n ≤ 1000000 * mass n a (criticalMiddle n a θ) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),eventual_critical_load hθ] with n hn hl a ha
  have h := sum_le_sum (s := criticalMiddle n a θ) (fun m _ => (load_facts hn a m).2.1)
  rw [← mul_sum, ← mul_sum] at h
  have := hl a ha
  unfold mass
  omega

theorem critical_141 :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      (n:ℝ)^((719:ℝ)/1000) < ((criticalMiddle n a (141/1000)).card:ℝ) ∧
      866*n ≤ 1000000 * mass n a (criticalMiddle n a (141/1000)) := by
  filter_upwards [eventual_critical_support (by norm_num : (719:ℝ)/1000 < 199/275)
    (by norm_num : (38:ℝ)/275 < 141/1000),
    eventual_critical_mass (by norm_num : (38:ℝ)/275 < 141/1000)] with n hs he a ha
  exact ⟨hs a ha,he a ha⟩

theorem critical_139 :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      (n:ℝ)^((723:ℝ)/1000) < ((criticalMiddle n a (139/1000)).card:ℝ) ∧
      866*n ≤ 1000000 * mass n a (criticalMiddle n a (139/1000)) := by
  filter_upwards [eventual_critical_support (by norm_num : (723:ℝ)/1000 < 199/275)
    (by norm_num : (38:ℝ)/275 < 139/1000),
    eventual_critical_mass (by norm_num : (38:ℝ)/275 < 139/1000)] with n hs he a ha
  exact ⟨hs a ha,he a ha⟩

/-- Esta premisa aún está abierta, incluso con el corte θ = 0,139. -/
theorem limsup_le_of_critical_bound {θ : ℝ} (hθ : 38/275 < θ)
    (h : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a →
      1000000 * mass n a (criticalMiddle n a θ) ≤ 865*n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  apply limsup_le_of_excess
  filter_upwards [eventual_critical_mass hθ,h,eventually_gt_atTop (0:ℕ)] with n he hu hn a ha
  have h₁ := he a ha
  have h₂ := hu a ha
  omega

#print axioms critical_subset
#print axioms eventual_critical_load
#print axioms eventual_critical_support
#print axioms eventual_critical_mass
#print axioms critical_141
#print axioms critical_139
#print axioms limsup_le_of_critical_bound
end Erdos688.AP
