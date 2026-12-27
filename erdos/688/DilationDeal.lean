import DilationPart

/-!
# Promedios sobre elecciones simultáneas de todas las clases nuevas

Cada muestra puede elegirse con un peso real distinto. No se suponen
independientes los residuos dentro de una muestra ni los sucesos de liberar
dos clases antiguas.
-/

namespace Erdos688.Dilation
open Finset Repair

structure Deal where
  count : ℕ
  positive : 0 < count
  weight : ℕ → ℝ
  nonneg : ∀ i ∈ range count, 0 ≤ weight i
  total : ∑ i ∈ range count, weight i = 1
  useClass : ℕ → ℕ → ℕ

noncomputable def avg (D : Deal) (v : ℕ → ℝ) :=
  ∑ i ∈ range D.count, D.weight i * v i

theorem avg_sub (D : Deal) (u v : ℕ → ℝ) :
    avg D (fun i => u i - v i) = avg D u - avg D v := by
  simp only [avg,mul_sub,sum_sub_distrib]

theorem avg_sum (D : Deal) (T : Finset ℕ) (u : ℕ → ℕ → ℝ) :
    avg D (fun i => ∑ x ∈ T, u i x) = ∑ x ∈ T, avg D (fun i => u i x) := by
  simp only [avg,mul_sum]
  exact sum_comm

theorem avg_choice (D : Deal) (u : ℕ → ℝ) :
    ∃ i ∈ range D.count, u i ≤ avg D u := by
  obtain ⟨i,hi,hle⟩ :=
    (range D.count).exists_min_image u (nonempty_range_iff.mpr D.positive.ne')
  refine ⟨i,hi,?_⟩
  calc
    u i = (∑ j ∈ range D.count, D.weight j) * u i := by rw [D.total,one_mul]
    _ ≤ avg D u := by
      rw [sum_mul]
      exact sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (hle j hj) (D.nonneg j hj)

noncomputable def survive (P : Finset ℕ) (g : ℕ → ℕ) (x : ℕ) : ℝ := by
  classical
  exact if Hit P g x then 0 else 1

noncomputable def live (D : Deal) (X P : Finset ℕ) :=
  avg D fun i => ((missed X P (D.useClass i)).card:ℝ)

noncomputable def free (D : Deal) (T P : Finset ℕ) (A : ℕ → Finset ℕ) :=
  avg D fun i => ((released T P (D.useClass i) A).card:ℝ)

theorem miss_sum (X P : Finset ℕ) (g : ℕ → ℕ) :
    ((missed X P g).card:ℝ) = ∑ x ∈ X, survive P g x := by
  classical
  calc
    _ = ∑ _x ∈ missed X P g, (1:ℝ) := by simp
    _ = _ := by
      rw [missed,sum_filter]
      simp only [survive,ite_not]

theorem live_le (D : Deal) (X P : Finset ℕ) {s : ℝ}
    (h : ∀ x ∈ X, avg D (fun i => survive P (D.useClass i) x) ≤ s) :
    live D X P ≤ s * X.card := by
  unfold live
  simp_rw [miss_sum]
  rw [avg_sum]
  have h' := sum_le_sum h
  rw [sum_const,nsmul_eq_mul,mul_comm] at h'
  exact h'

theorem averaged_reassign {X B P T : Finset ℕ} (hT : T ⊆ B) (hd : Disjoint P B)
    (D : Deal) (f : ℕ → ℕ) :
    ∃ g : ℕ → ℕ, ((missed X (B ∪ P) g).card:ℝ) ≤
      max 0 (live D (missed X B f) P - free D T P (cells X f)) := by
  let L := fun i => ((missed (missed X B f) P (D.useClass i)).card:ℝ)
  let R := fun i => ((released T P (D.useClass i) (cells X f)).card:ℝ)
  obtain ⟨i,_,hi⟩ := avg_choice D (fun j => L j - R j)
  rw [avg_sub] at hi
  obtain ⟨g,hg⟩ := partial_reassign (X := X) hT hd f (D.useClass i)
  refine ⟨g,(Nat.cast_le.mpr hg).trans ?_⟩
  rw [cast_deficit]
  exact max_le_max le_rfl hi

end Erdos688.Dilation
