import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.FieldTheory.Finite.Trace
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.Tactic.Ring

namespace OAI.Problem355.Digit180

open Module

variable (p : ℕ) [Fact p.Prime]

abbrev CubicField := GaloisField p 3

/-- The zeroth coordinate in a cubic-field basis. -/
def c0 (b : Basis (Fin 3) (ZMod p) (CubicField p))
    (x : CubicField p) : ZMod p := b.repr x 0

/-- The relative norm in `GaloisField p 3` is the Frobenius product with
exponent `1 + p + p²`. -/
theorem algebraMap_norm_eq_pow_three (x : CubicField p) :
    algebraMap (ZMod p) (CubicField p) (Algebra.norm (ZMod p) x) =
      x ^ (1 + p + p^2) := by
  rw [FiniteField.algebraMap_norm_eq_prod_pow,
    GaloisField.finrank p (by norm_num), Nat.card_zmod]
  simp [Finset.prod_range_succ, pow_add, mul_assoc]

private theorem repr_algebraMap_apply_zero
    (b : Basis (Fin 3) (ZMod p) (CubicField p))
    (hb : b 0 = 1) (a : ZMod p) :
    b.repr (algebraMap (ZMod p) (CubicField p) a) 0 = a := by
  have hmap : algebraMap (ZMod p) (CubicField p) a = a • b 0 := by
    rw [Algebra.algebraMap_eq_smul_one, ← hb]
  rw [hmap, map_smul, b.repr_self]
  simp

private theorem c0_algebraMap_mul
    (b : Basis (Fin 3) (ZMod p) (CubicField p))
    (a : ZMod p) (y : CubicField p) :
    c0 p b (algebraMap (ZMod p) (CubicField p) a * y) =
      a * c0 p b y := by
  change b.repr (algebraMap (ZMod p) (CubicField p) a * y) 0 = _
  rw [← Algebra.smul_def, map_smul]
  rfl

/-- The first height-zero monomial is exactly the embedded square of the norm. -/
theorem first_height_zero_power_eq
    (x : CubicField p) :
    x ^ (2 + 2*p + 2*p^2) =
      algebraMap (ZMod p) (CubicField p) ((Algebra.norm (ZMod p) x)^2) := by
  calc
    x ^ (2 + 2*p + 2*p^2) = x ^ ((1 + p + p^2) * 2) := by
      congr 1; ring
    _ = (x ^ (1 + p + p^2))^2 := by rw [pow_mul]
    _ = (algebraMap (ZMod p) (CubicField p) (Algebra.norm (ZMod p) x))^2 := by
      rw [algebraMap_norm_eq_pow_three]
    _ = algebraMap (ZMod p) (CubicField p) ((Algebra.norm (ZMod p) x)^2) := by
      simp

/-- First row, height zero: its zeroth basis coordinate is `norm(x)^2`. -/
theorem first_height_zero
    (b : Basis (Fin 3) (ZMod p) (CubicField p)) (hb : b 0 = 1)
    (x : CubicField p) :
    c0 p b (x ^ (2 + 2*p + 2*p^2)) = (Algebra.norm (ZMod p) x)^2 := by
  rw [c0, first_height_zero_power_eq p, repr_algebraMap_apply_zero p b hb]

/-- The second height-zero monomial is the first one times the inverse
Frobenius-square factor. -/
theorem second_height_zero_power_factor (x : CubicField p) :
    x ^ (2 + 2*p + p^2) =
      x ^ (2 + 2*p + 2*p^2) * (x⁻¹)^(p^2) := by
  by_cases hx : x = 0
  · subst x
    simp
  · calc
      x ^ (2 + 2*p + p^2) =
          x ^ (2 + 2*p + p^2) * (x * x⁻¹)^(p^2) := by simp [hx]
      _ = x ^ (2 + 2*p + p^2) * (x^(p^2) * (x⁻¹)^(p^2)) := by
        rw [mul_pow]
      _ = x ^ ((2 + 2*p + p^2) + p^2) * (x⁻¹)^(p^2) := by
        rw [pow_add]
        ring
      _ = x ^ (2 + 2*p + 2*p^2) * (x⁻¹)^(p^2) := by
        congr 2; ring

/-- The second height-zero coordinate factors through the first coordinate. -/
theorem second_height_zero_factor
    (b : Basis (Fin 3) (ZMod p) (CubicField p))
    (x : CubicField p) :
    c0 p b (x ^ (2 + 2*p + p^2)) =
      (Algebra.norm (ZMod p) x)^2 * c0 p b ((x⁻¹)^(p^2)) := by
  rw [second_height_zero_power_factor p, first_height_zero_power_eq p]
  exact c0_algebraMap_mul p b ((Algebra.norm (ZMod p) x)^2)
    ((x⁻¹)^(p^2))

/-- At height zero the second row divided by the first is the zeroth coordinate
of the inverse Frobenius square. The statement includes `x = 0`. -/
theorem second_height_zero_ratio
    (b : Basis (Fin 3) (ZMod p) (CubicField p)) (hb : b 0 = 1)
    (x : CubicField p) :
    c0 p b (x ^ (2 + 2*p + p^2)) /
        c0 p b (x ^ (2 + 2*p + 2*p^2)) =
      c0 p b ((x⁻¹)^(p^2)) := by
  by_cases hx : x = 0
  · subst x
    have hp0 : p ≠ 0 := (Fact.out : Nat.Prime p).ne_zero
    simp [c0, hp0]
  · rw [second_height_zero_factor p b,
      first_height_zero p b hb]
    have hn : Algebra.norm (ZMod p) x ≠ 0 :=
      Algebra.norm_ne_zero_iff.mpr hx
    have hnsq : (Algebra.norm (ZMod p) x)^2 ≠ 0 := pow_ne_zero 2 hn
    exact mul_div_cancel_left₀ _ hnsq

end OAI.Problem355.Digit180
