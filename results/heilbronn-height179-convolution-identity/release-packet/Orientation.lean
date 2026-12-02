import Rows
import NormTrace

namespace Digit180.Conv

variable {p : ℕ} [Fact p.Prime]

/-- The signed sum over all six assignments of three labels to fixed columns. -/
def altern (f : K p → K p → K p → ZMod p) (x y z : K p) : ZMod p :=
  f x y z + f y z x + f z x y - f x z y - f y x z - f z y x

/-- One fixed-column term of the height-five three-row convolution. -/
noncomputable def orderedValue (p : ℕ) [Fact p.Prime] (x y z : K p) : ZMod p :=
  Algebra.trace (ZMod p) (K p)
    (vand x y z * (vand x y z)^p * ((x^(p^2))^2 * (y^(p^2))))

theorem altern_ordered (p : ℕ) [Fact p.Prime] (x y z : K p) :
    altern (orderedValue p) x y z =
      -3 * Algebra.norm (ZMod p) (vand x y z) := by
  let X : K p := x^(p^2)
  let Y : K p := y^(p^2)
  let Z : K p := z^(p^2)
  let A : K p := vand x y z
  have hfrob (u v w : K p) :
      (vand u v w)^p = vand (u^p) (v^p) (w^p) := by
    simpa using (vand_frob p u v w 1).symm
  have h₁ : vand y z x * (vand y z x)^p = A * A^p := by
    rw [hfrob y z x, hfrob x y z]
    dsimp [A, vand]
    ring
  have h₂ : vand z x y * (vand z x y)^p = A * A^p := by
    rw [hfrob z x y, hfrob x y z]
    dsimp [A, vand]
    ring
  have h₃ : vand x z y * (vand x z y)^p = A * A^p := by
    rw [hfrob x z y, hfrob x y z]
    dsimp [A, vand]
    ring
  have h₄ : vand y x z * (vand y x z)^p = A * A^p := by
    rw [hfrob y x z, hfrob x y z]
    dsimp [A, vand]
    ring
  have h₅ : vand z y x * (vand z y x)^p = A * A^p := by
    rw [hfrob z y x, hfrob x y z]
    dsimp [A, vand]
    ring
  have hsum :
      vand x y z * (vand x y z)^p * (X^2 * Y) +
        vand y z x * (vand y z x)^p * (Y^2 * Z) +
        vand z x y * (vand z x y)^p * (Z^2 * X) -
        vand x z y * (vand x z y)^p * (X^2 * Z) -
        vand y x z * (vand y x z)^p * (Y^2 * X) -
        vand z y x * (vand z y x)^p * (Z^2 * Y) =
      A * A^p * (X^2 * Y + Y^2 * Z + Z^2 * X - X^2 * Z - Y^2 * X - Z^2 * Y) := by
    rw [h₁, h₂, h₃, h₄, h₅]
    dsimp [A]
    ring
  have htrace := congrArg (Algebra.trace (ZMod p) (K p)) hsum
  have hfinish :
      Algebra.trace (ZMod p) (K p)
          (A * A^p * (X^2 * Y + Y^2 * Z + Z^2 * X - X^2 * Z - Y^2 * X - Z^2 * Y)) =
        -3 * Algebra.norm (ZMod p) (vand x y z) := by
    simpa [A, X, Y, Z, altTop] using
      (Digit180.alternating_trace p x y z)
  calc
    altern (orderedValue p) x y z =
        Algebra.trace (ZMod p) (K p)
          (vand x y z * (vand x y z)^p * (X^2 * Y) +
            vand y z x * (vand y z x)^p * (Y^2 * Z) +
            vand z x y * (vand z x y)^p * (Z^2 * X) -
            vand x z y * (vand x z y)^p * (X^2 * Z) -
            vand y x z * (vand y x z)^p * (Y^2 * X) -
            vand z y x * (vand z y x)^p * (Z^2 * Y)) := by
      simp only [altern, orderedValue, map_add, map_sub, X, Y, Z]
    _ = Algebra.trace (ZMod p) (K p)
          (A * A^p * (X^2 * Y + Y^2 * Z + Z^2 * X - X^2 * Z - Y^2 * X - Z^2 * Y)) := htrace
    _ = -3 * Algebra.norm (ZMod p) (vand x y z) := hfinish

end Digit180.Conv
