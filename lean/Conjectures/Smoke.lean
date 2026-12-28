module

import Mathlib.Data.Nat.Basic

/- A test of the verification pipeline, excluded from the results catalogue. -/
namespace Conjectures.Smoke

public theorem distribute (a b : ℕ) : 2 * (a + b) = 2 * a + 2 * b :=
  Nat.mul_add 2 a b

end Conjectures.Smoke
