import PackResult
import CriticalMiddle
import ColorTight

/-!
# Dispersión hasta 0,388 con el corte 0,36

Se aplica el recuento en tres franjas. Una sola elección del paso máximo
para todos los primos perdería parte del ahorro de las franjas altas.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands

theorem degree_partition {u v w : ℝ} (hu : u ≤ v) (hv : v ≤ w) {n : ℕ}
    (hn : 1 ≤ n) (a : ℕ → ℕ) (m : ℕ) :
    degree (band n u w) a m = degree (band n u v) a m + degree (band n v w) a m := by
  let f (p : ℕ) := a p % p = m % p
  let g (p : ℕ) := (p:ℝ) ≤ (n:ℝ)^v
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  have h₁ : (band n u w).filter g = band n u v := by
    ext p
    rw [mem_filter,mem_band,mem_band]
    exact ⟨fun ⟨⟨⟨h,_⟩,hp⟩,h'⟩ => ⟨⟨h,h'⟩,hp⟩,
      fun ⟨⟨h,h'⟩,hp⟩ =>
        ⟨⟨⟨h,h'.trans (Real.rpow_le_rpow_of_exponent_le hn' hv)⟩,hp⟩,h'⟩⟩
  have h₂ : (band n u w).filter (fun p => ¬g p) = band n v w := by
    ext p
    rw [mem_filter,mem_band,mem_band]
    unfold g
    rw [not_le]
    exact ⟨fun ⟨⟨⟨_,h⟩,hp⟩,h'⟩ => ⟨⟨h',h⟩,hp⟩,
      fun ⟨⟨h,h'⟩,hp⟩ =>
        ⟨⟨⟨(Real.rpow_le_rpow_of_exponent_le hn' hu).trans_lt h,h'⟩,hp⟩,h⟩⟩
  rw [← h₁,← h₂]
  symm
  simpa only [degree,filter_filter,and_comm] using
    card_filter_add_card_filter_not (s:=(band n u w).filter f) g

def Dispersed (u v γ : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ∀ (H : Finset ℕ) (a : ℕ → ℕ),
    H ⊆ interval n → (H.card:ℝ) ≤ (n:ℝ)^γ →
    ∑ m ∈ H, (degree (band n u v) a m:ℝ)^2 ≤ ε*n

theorem dispersed_of_range {u v η τ γ : ℝ} (ho : RangeOK u v η τ) (hg : γ+2*τ < 1) :
    Dispersed u v γ := by
  intro ε he
  filter_upwards [sparse_energy ho hg he] with n hh H a hH hc
  exact hh _ H a (by rfl) hH hc

theorem dispersed_join {u v w γ : ℝ} (hu : u ≤ v) (hv : v ≤ w)
    (h1 : Dispersed u v γ) (h2 : Dispersed v w γ) : Dispersed u w γ := by
  intro ε he
  have he' : 0 < ε/4 := by positivity
  filter_upwards [eventually_ge_atTop (1:ℕ),h1 _ he',h2 _ he'] with n hn hl hr H a hH hc
  have hm := sum_le_sum (s:=H) (fun m _ =>
    show (degree (band n u w) a m:ℝ)^2 ≤
        2*(degree (band n u v) a m:ℝ)^2+2*(degree (band n v w) a m:ℝ)^2 by
      rw [degree_partition hu hv hn,Nat.cast_add]
      nlinarith only [sq_nonneg ((degree (band n u v) a m:ℝ) - degree (band n v w) a m)])
  rw [sum_add_distrib,← mul_sum,← mul_sum] at hm
  linarith only [hm,hl H a hH hc,hr H a hH hc]

theorem dispersed_0388 : Dispersed (9/25) 0.388 0.752 := by
  have h1 : RangeOK (9/25) 0.38 0 0.1238 := by constructor <;> norm_num
  have h2 : RangeOK 0.38 0.3865 0 0.1238 := by constructor <;> norm_num
  have h3 : RangeOK 0.3865 0.388 0 0.1238 := by constructor <;> norm_num
  have h : (0.752:ℝ)+2*0.1238<1 := by norm_num
  exact dispersed_join (by norm_num) (by norm_num) (dispersed_of_range h1 h)
    (dispersed_join (by norm_num) (by norm_num) (dispersed_of_range h2 h) (dispersed_of_range h3 h))

#print axioms degree_partition
#print axioms dispersed_join
#print axioms dispersed_0388
end Erdos688.Pack
