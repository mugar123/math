import PriceFactor
import MenuLoss

/-!
# Condición finita para pasar de una familia de palabras a todas las clases

La cota inferior se exige a las medias de la mezcla de cada palabra. Se
puede usar una cota sobre cualquier redondeo que no aumente esas medias.
Se permiten conjuntos de primos y familias de palabras distintos en cada n.
-/

namespace Erdos688.Price
open Finset Bands Redundancy Recover Sync

/-- El índice de salida de cada palabra se puede elegir antes de saber
qué perfil verdadero se quiere comparar. -/
theorem select_all {ι : Type} {n : ℕ} {P : Finset ℕ} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (T : ι → Batch) (B : ι → Blend)
    (hb : ∀ i, Stopped n P (T i) (B i) e) :
    ∃ k : ι → ℕ, ∀ i, k i ∈ (B i).ids ∧
      (lost n P ((B i).pick (k i)) : ℝ) ≤ cost n P (B i) ∧
      ∀ a : ℕ → ℕ, Sample n P a (T i) e →
        (lost n P ((B i).pick (k i)) : ℝ) ≤
          39/25*lost n P a + 4*e + (P.card : ℝ)*(P.card-1) := by
  choose k hk using fun i => recover_price hp hs he (hb i)
  exact ⟨k,fun i => ⟨(hk i).1,(hk i).2.2⟩⟩

/-- El margen w está en unidades de pérdida por entero una vez descontados
los dos errores. La familia puede depender de n y de w. -/
def Tested (n : ℕ) (u w : ℝ) : Prop :=
  ∃ (P : Finset ℕ) (e : ℝ) (ι : Type) (T : ι → Batch) (B : ι → Blend),
    P ⊆ band n u 1 ∧ weight P ≤ 1 ∧ 0 ≤ e ∧
    (∀ a : ℕ → ℕ, ∃ i, Sample n P a (T i) e) ∧
    (∀ i, Stopped n P (T i) (B i) e) ∧
    ∀ i, n*w + 4*e + (P.card : ℝ)*(P.card-1) ≤ cost n P (B i)

theorem from_outputs {ι : Type} {n : ℕ} {P : Finset ℕ} {e u w : ℝ}
    (hp : P ⊆ band n u 1) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (T : ι → Batch) (B : ι → Blend) (out : ι → ℕ → ℕ)
    (hall : ∀ a : ℕ → ℕ, ∃ i, Sample n P a (T i) e)
    (hb : ∀ i, Stopped n P (T i) (B i) e)
    (hl : ∀ i, (lost n P (out i) : ℝ) ≤ cost n P (B i))
    (hw : ∀ i, n*w + 4*e + (P.card : ℝ)*(P.card-1) ≤ (lost n P (out i) : ℝ)) :
    Tested n u w :=
  ⟨P,e,ι,T,B,hp,hs,he,hall,hb,fun i => (hw i).trans (hl i)⟩

theorem tested_loss {n : ℕ} {u w c : ℝ} (hn : 1 ≤ n) (hu : c ≤ u)
    (h : Tested n u w) (a : ℕ → ℕ) :
    (n:ℝ)*(25*w/39) ≤ (lost n (band n c 1) a : ℝ) := by
  obtain ⟨P,e,ι,T,B,hp,hs,he,hall,hb,hw⟩ := h
  have hp' : ∀ p ∈ P, p.Prime := fun p h => ((mem_band _ _ _ _).mp (hp h)).2
  obtain ⟨i,hi⟩ := hall a
  have hlo := (hw i).trans (stopped_mean hp' hs he hi (hb i))
  have hsub : P ⊆ band n c 1 := by
    intro p h
    obtain ⟨⟨h₁,h₂⟩,h₃⟩ := (mem_band _ _ _ _).mp (hp h)
    have hn' : (1:ℝ) ≤ n := by exact_mod_cast hn
    exact (mem_band _ _ _ _).mpr ⟨⟨(Real.rpow_le_rpow_of_exponent_le hn' hu).trans_lt h₁,h₂⟩,h₃⟩
  have hm : lost n P a ≤ lost n (band n c 1) a :=
    sum_le_sum fun x _ => Nat.sub_le_sub_right (degree_mono hsub a x) 1
  apply le_trans _ (Nat.cast_le.mpr hm)
  linarith only [hlo]

#print axioms select_all
#print axioms from_outputs
#print axioms tested_loss
end Erdos688.Price
