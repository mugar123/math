import PrimeBridge

/-! Ejemplos con residuo común 1. Los certificados enumeran suficientes primos
    para superar el umbral en un solo punto del intervalo. -/
namespace Erdos688.Aligned

def qualifies (n p : Nat) : Bool :=
  testPrime p && p*p ≤ n && n^9 < p^25

theorem qualifies_sound {n p : Nat} (h : qualifies n p = true) :
    Blueprint.IsPrime p ∧ p*p ≤ n ∧ n^9 < p^25 := by
  simpa only [qualifies, Bool.and_eq_true, PrimeBridge.testPrime_iff, decide_eq_true_eq,
    and_assoc] using h

open PrimeBridge

theorem mass_lower {n : Nat} (hn : 0 < n) (w : List Nat) (hw : w.Nodup)
    (ht : w.all (qualifies n) = true) :
    excess 4 w.length ≤ excessCount n 4 (fun _ => 1) := by
  have hsub : w ⊆ smallHits n (fun _ => 1) 1 := by
    intro p hp
    obtain ⟨hp',hle,hlt⟩ := qualifies_sound (List.all_eq_true.mp ht p hp)
    have hpos := hp'.1
    have hpp := Nat.mul_le_mul_left p (show 1 ≤ p by omega)
    rw [Nat.mul_one] at hpp
    exact (mem_smallHits n (fun _ => 1) 1 p).mpr ⟨⟨⟨hp',hlt,Nat.le_trans hpp hle⟩,rfl⟩,hle⟩
  have hb := hw.length_le_of_subset hsub
  have hh : excess 4 w.length ≤ excess 4 (smallHits n (fun _ => 1) 1).length :=
    Nat.mul_le_mul (Nat.sub_le_sub_right hb 4) (Nat.sub_le_sub_right hb 1)
  unfold excessCount
  cases n with
  | zero => omega
  | succ k =>
    rw [List.range'_succ,List.map_cons,List.sum_cons]
    exact Nat.le_trans hh (Nat.le_add_right _ _)

def w1 : List Nat :=
  [31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]
def w2 : List Nat :=
  [67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139,
   149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227,
   229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317]

set_option maxRecDepth 8192 in
theorem aligned12769 : 304 ≤ excessCount 12769 4 (fun _ => 1) := by
  exact mass_lower (by decide : 0 < 12769) w1 (by decide +kernel) (by decide +kernel)

set_option maxRecDepth 8192 in
theorem aligned103399 : 103399 < 50 * excessCount 103399 4 (fun _ => 1) := by
  have h : 2068 ≤ excessCount 103399 4 (fun _ => 1) :=
    mass_lower (by decide : 0 < 103399) w2 (by decide +kernel) (by decide +kernel)
  exact Nat.lt_of_lt_of_le (by decide : 103399 < 50 * 2068) (Nat.mul_le_mul_left 50 h)

#print axioms aligned12769
#print axioms aligned103399
end Erdos688.Aligned
