import Lean

namespace KahleChecks

-- Finite integer comparisons from the written proof.
-- For positive s = a/b and t = c/e we use the common denominator
-- b^m e^q, q = m(m-1)/2.
def q (m : Nat) : Nat := m * (m-1) / 2
def a0 (m : Nat) : Nat := ((m-1)*(m-2)/2)^2
def a1 (m : Nat) : Nat := m*(m-2)^2
def a2 (m : Nat) : Nat := q m
def L (m : Nat) : Nat := a0 m + a1 m + a2 m
def num (m a b c e : Nat) : Nat :=
  a0 m * a^m * c^(q m) +
  a1 m * a^(m-1) * b * c^(q m) +
  a2 m * a^m * c^(q m - 1) * e
def den (m b e : Nat) : Nat := b^m * e^(q m)

theorem l4 : L 4 = 31 := by decide
theorem l5 : L 5 = 91 := by decide
theorem l6 : L 6 = 211 := by decide
theorem l7 : L 7 = 421 := by decide

theorem witness3_exact : num 3 9 25 499 500 = 1117689792696 ∧ den 3 25 500 = 1953125000000 := by decide
theorem witness4_exact : num 4 9 25 499 500 = 6022439162720569970649 ∧ den 4 25 500 = 6103515625000000000000 := by decide
theorem witness5_exact : num 5 9 25 499 500 = 9666405449425723896338318283566889 ∧ den 5 25 500 = 9536743164062500000000000000000000 := by decide

theorem witness3 : num 3 9 25 499 500 < den 3 25 500 := by decide
theorem witness4 : num 4 9 25 499 500 < den 4 25 500 := by decide
theorem witness5 : den 5 25 500 < num 5 9 25 499 500 := by decide
theorem witness_parameters : 0 < (9 : Nat) ∧ 9 < 25 ∧ 0 < (499 : Nat) ∧ 499 < 500 := by decide

-- Rational lower bounds (12/5)^5 < L5 and (7/3)^4 < L4.
theorem bound5 : 12^5 < L 5 * 5^5 := by decide
theorem bound4 : 7^4 < L 4 * 3^4 := by decide

-- m=6 coefficient comparison, with positive common denominator 45.
-- Average lower coefficients 432/5, 18, 14/9; target 100, 16, 1.
theorem m6_surplus : 45 * 100 < 432*9 + 45*6*(18-16) + 5*15*(14-9) := by decide

-- t=6 direct check, t>=7 comparison using e<3,
-- (1+2/(t-2))<=7/5 and L_t>=L_7.
theorem empty6 : 3^12 < L 6 * 2^12 := by decide
theorem empty7 : 81*7^4 < L 7 * 5^4 := by decide
theorem pair_lower : 9 < L 4 := by decide

#print axioms l4
#print axioms l5
#print axioms l6
#print axioms l7
#print axioms witness3_exact
#print axioms witness4_exact
#print axioms witness5_exact
#print axioms witness3
#print axioms witness4
#print axioms witness5
#print axioms witness_parameters
#print axioms bound5
#print axioms bound4
#print axioms m6_surplus
#print axioms empty6
#print axioms empty7
#print axioms pair_lower

-- Literal printed polynomial with unnormalized intercept r=R/D.
-- All nonempty singleton and pair parameters use the same denominator D.
def unnum (m R S T : Nat) : Nat :=
  a0 m * S^m * T^(q m) +
  a1 m * R * S^(m-1) * T^(q m) +
  a2 m * R * S^m * T^(q m-1)
def unden (m D : Nat) : Nat := D^(m+q m)
theorem unnormalized_parameters : 0 < (1:Nat) ∧ 1 < 1000 ∧ 0 < (480:Nat) ∧ 480 < 1000 ∧ 0 < (990:Nat) ∧ 990 < 1000 := by decide
theorem unnormalized3 : unnum 3 1 480 990 < unden 3 1000 := by decide
theorem unnormalized4 : unnum 4 1 480 990 < unden 4 1000 := by decide
theorem unnormalized5 : unnum 5 1 480 990 < unden 5 1000 := by decide
theorem unnormalized6 : unden 6 1000 < unnum 6 1 480 990 := by decide

-- Source distinction for normalized m=3; printed F3 product excluding just B
-- is s^3 t^3 + 3 s^2 t^3 + 3 s^3 t^2, giving 640/729 at s=t=2/3.
theorem source_printed : num 3 2 3 2 3 = 640 ∧ den 3 3 3 = 729 := by decide
-- Correct intensity ratio excludes all subsets A of B, so the pair terms
-- are 3 s*t^2 (one singleton and two pair factors retained).
-- Same denominator 3^6.
theorem source_corrected : 2^6 + 3*2^5*3 + 3*2^3*3^3 = (1000:Nat) := by decide

#print axioms unnormalized_parameters
#print axioms unnormalized3
#print axioms unnormalized4
#print axioms unnormalized5
#print axioms unnormalized6
#print axioms source_printed
#print axioms source_corrected

end KahleChecks
