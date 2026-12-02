import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.FieldTheory.PrimitiveElement

namespace Digit180
open Module

/-- Exponent, height and sign of one lower-position option in Giraudin's Table 1. -/
structure OptionTerm where
  exp : ℕ
  height : ℕ
  sign : ℤ
  deriving DecidableEq, Repr

def first : List OptionTerm := [⟨0,1,1⟩, ⟨0,3,1⟩, ⟨1,4,-1⟩, ⟨2,0,1⟩]
def second : List OptionTerm := [⟨0,1,1⟩, ⟨1,2,1⟩, ⟨2,0,-1⟩]
def third : List OptionTerm := [⟨0,3,-1⟩, ⟨0,1,1⟩, ⟨1,4,1⟩, ⟨2,0,1⟩]

def signedCoeff (i j k : ℕ) : ℤ :=
  ((first.flatMap fun a => second.flatMap fun b => third.map fun c =>
    if a.exp = i ∧ b.exp = j ∧ c.exp = k ∧ a.height + b.height + c.height = 5
    then a.sign * b.sign * c.sign else 0)).sum

/-- The 27 coefficients of the height-five sector (48 option triples). -/
theorem lower_digit : ∀ i j k : Fin 3,
    signedCoeff i j k =
      if (i,j,k) ∈ ([(0,1,2),(1,2,0),(2,0,1)] : List (Fin 3 × Fin 3 × Fin 3))
      then 1 else if (i,j,k) ∈ ([(0,2,1),(2,1,0),(1,0,2)] : List (Fin 3 × Fin 3 × Fin 3))
      then -1 else 0 := by decide

/-- No other height sums enter the coefficient at 179. -/
theorem target_sector (i j : Fin 3) (s : Fin 5) (u v : Fin 11) :
    i.val + j.val + (4 - s.val) + 5*u.val + 30*v.val = 179 ↔
      i.val + j.val = s.val ∧ u.val = 5 ∧ v.val = 5 := by
  omega

variable (p : ℕ) [Fact p.Prime]
abbrev K := GaloisField p 3

/-- An actual power basis of length three with first vector 1. -/
theorem exists_power_rows_basis :
    ∃ (b : Basis (Fin 3) (ZMod p) (K p)) (θ : K p), ∀ i : Fin 3, b i = θ ^ i.val := by
  let pb := Field.powerBasisOfFiniteOfSeparable (ZMod p) (K p)
  have hd : pb.dim = 3 := pb.finrank.symm.trans (GaloisField.finrank p (by decide))
  exact ⟨pb.basis.reindex (finCongr hd), pb.gen, fun i => by
    rw [Basis.reindex_apply, pb.basis_eq_pow]; rfl⟩

variable (b : Basis (Fin 3) (ZMod p) (K p))

/-- Each top row of the actual two-lower-position encoding, before aggregation by height.
The finitely many options may contribute to the same position. -/
noncomputable def topRow (opts : List OptionTerm) (top : ℕ) (t : Fin 180) (x : K p) :
    ZMod p :=
  (opts.flatMap fun a => opts.flatMap fun d => ([0,1,2] : List (Fin 3)).map fun j =>
    if 5*a.height + 30*d.height + j.val = t.val then
      (a.sign * d.sign : ℤ) * (b.repr (x^(a.exp + p*d.exp + top*p^2)) j : ZMod p)
    else 0).sum

theorem first_zero (x : K p) :
    topRow p b first 2 0 x = b.repr (x^(2 + p*2 + 2*p^2)) 0 := by
  simp [topRow, first, List.flatMap, List.map]

theorem second_zero (x : K p) :
    topRow p b second 1 0 x = b.repr (x^(2 + p*2 + p^2)) 0 := by
  simp [topRow, second, List.flatMap, List.map]

end Digit180
