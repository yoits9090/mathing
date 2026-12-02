import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.RingTheory.Trace.Basic
import Mathlib.Tactic.Ring

namespace Digit180
variable {L : Type*} [Field L]

def vand (x y z : L) := (y-x)*(z-x)*(z-y)

/-- The alternating sum over the row assignment of the fixed top exponents 2,1,0. -/
def altTop (x y z : L) := x^2*y + y^2*z + z^2*x - x^2*z - y^2*x - z^2*y

theorem altTop_eq (x y z : L) : altTop x y z = -vand x y z := by
  unfold altTop vand
  ring

theorem vand_frob (p : ℕ) [Fact p.Prime] [CharP L p] (x y z : L) (m : ℕ) :
    vand (x^(p^m)) (y^(p^m)) (z^(p^m)) = (vand x y z)^(p^m) := by
  unfold vand
  simp only [mul_pow, sub_pow_char_pow]

/-- After projecting to the two lower height-five sectors, alternation of the
remaining Frobenius monomial contributes the negative cubic norm exponent. -/
theorem leading_term (p : ℕ) [Fact p.Prime] [CharP L p] (x y z : L) :
    vand x y z * (vand x y z)^p * altTop (x^(p^2)) (y^(p^2)) (z^(p^2))
      = -(vand x y z)^(1+p+p^2) := by
  rw [altTop_eq, vand_frob, pow_add, pow_add, pow_one]
  ring
end Digit180
