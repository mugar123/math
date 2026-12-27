import CyclePaths

/-!
# Los productos matriciales con dos posiciones marcadas

Se abren las dos posiciones a lo largo del orden lineal de Fin m.
La ciclicidad de la traza reúne el prefijo y el sufijo restantes.
-/
namespace Erdos688.Cycle
open Matrix
variable {V : Type} [Fintype V] [DecidableEq V]

noncomputable def word (n : ℕ) (f : ℕ → Mat V) :=
  (List.ofFn fun i : Fin n => f i.val).prod

theorem word_split (i j : ℕ) (f : ℕ → Mat V) :
    word (i+j) f = word i f * word j (fun k => f (i+k)) := by
  unfold word
  rw [List.ofFn_add,List.prod_append]
  rfl

theorem word_cut {n i : ℕ} (h : i < n) (f : ℕ → Mat V) :
    word n f = word i f * (f i * word (n-i-1) (fun k => f (i+1+k))) := by
  nth_rw 1 [show n=i+(n-i-1+1) by omega]
  rw [word_split]
  congr 1
  unfold word
  rw [List.ofFn_succ,List.prod_cons]
  simp only [Fin.val_zero,Nat.add_zero, Fin.val_succ]
  congr 1
  have he : (fun t : Fin (n-i-1) => f (i+(t.val+1))) =
      fun t => f (i+1+t.val) := by
    funext t
    congr 1
    omega
  rw [he]

theorem word_const {n : ℕ} {f : ℕ → Mat V} {B : Mat V} (h : ∀ i < n, f i = B) :
    word n f = B^n := by
  have hh : (fun i : Fin n => f i.val) = fun _ => B := funext fun i => h i.val i.isLt
  rw [word,hh,List.ofFn_const,List.prod_replicate]

noncomputable def mark (B M : Mat V) (i j k : ℕ) :=
  if k=i ∨ k=j then M else B

theorem word_mark (B M : Mat V) {m i j : ℕ} (hij : i < j) (hjm : j < m) :
    word m (mark B M i j) =
      B^i * (M * (B^(j-i-1) * (M * B^(m-j-1)))) := by
  let f := mark B M i j
  have h₀ : word i f = B^i := by
    apply word_const
    intro k hk
    simp [f,mark,show k ≠ i by omega,show k ≠ j by omega]
  let g := fun k => f (i+1+k)
  have h₁ : word (j-i-1) g = B^(j-i-1) := by
    apply word_const
    intro k hk
    simp [g,f,mark,show i+1+k ≠ i by omega,show i+1+k ≠ j by omega]
  have h₂ : word (m-i-1-(j-i-1)-1) (fun k => g (j-i-1+1+k)) =
      B^(m-i-1-(j-i-1)-1) := by
    apply word_const
    intro k hk
    simp [g,f,mark,show i+1+(j-i-1+1+k) ≠ i by omega,
      show i+1+(j-i-1+1+k) ≠ j by omega]
  have hi : f i = M := by simp [f,mark]
  have hj : g (j-i-1) = M := by simp [g,f,show i+1+(j-i-1)=j by omega,mark]
  change word m f = _
  rw [word_cut (lt_trans hij hjm),h₀,hi,
    word_cut (show j-i-1 < m-i-1 by omega) g,h₁,hj,h₂,show m-i-1-(j-i-1)-1=m-j-1 by omega]

noncomputable def marks {m : ℕ} (B M : Mat V) (i j k : Fin m) :=
  mark B M i.val j.val k.val

theorem lap_marks {m : ℕ} [NeZero m] (B M : Mat V) {i j : Fin m} (hij : i < j) :
    ∑ z, lap (marks B M i j) z = ins B M (j.val-i.val-1) (m-j.val-1+i.val) := by
  rw [lap_total]
  change (word m (mark B M i.val j.val)).trace = _
  rw [word_mark B M hij j.isLt,trace_mul_comm,ins,pow_add]
  simp only [Matrix.mul_assoc]

theorem lap_marks_symbol {m : ℕ} [NeZero m] (B P : Mat V) {i j : Fin m} (hij : i < j) :
    ∑ z, lap (marks B (P*B) i j) z = ins B P (j.val-i.val-1+1) (m-j.val-1+i.val+1) := by
  rw [lap_marks B (P*B) hij,ins,ins,pow_succ',pow_succ']
  simp only [Matrix.mul_assoc]

#print axioms word_split
#print axioms word_cut
#print axioms word_const
#print axioms word_mark
#print axioms lap_marks
#print axioms lap_marks_symbol
end Erdos688.Cycle
