import Coordinates
import NormTrace

namespace Digit180.Conv
open Module

def oa (i : Fin 4) : OptionTerm := first[i.val]'(by exact i.isLt)
def ob (i : Fin 3) : OptionTerm := second[i.val]'(by exact i.isLt)
def oc (i : Fin 4) : OptionTerm := third[i.val]'(by exact i.isLt)

abbrev D := Fin 4 × Fin 3 × Fin 4
def ht (u : D) := (oa u.1).height + (ob u.2.1).height + (oc u.2.2).height
def sg (u : D) : ℤ := (oa u.1).sign * (ob u.2.1).sign * (oc u.2.2).sign

def topHeight (a d : OptionTerm) (j : Fin 3) := 5*a.height + 30*d.height + j.val
def bottomHeight (a d : OptionTerm) (s : Fin 5) := 5*a.height + 30*d.height + (4-s.val)
noncomputable def mon (p : ℕ) [Fact p.Prime] (x : K p) (a d : OptionTerm) (top : ℕ) :=
  x^(a.exp+p*d.exp+top*p^2)
noncomputable def topAtom (p : ℕ) [Fact p.Prime] (b : Basis (Fin 3) (ZMod p) (K p))
    (x : K p) (a d : OptionTerm) (top : ℕ) (j : Fin 3) : ZMod p :=
  ((a.sign*d.sign : ℤ) : ZMod p) * b.repr (mon p x a d top) j
noncomputable def bottomAtom (p : ℕ) [Fact p.Prime] (θ x : K p)
    (a d : OptionTerm) (s : Fin 5) : ZMod p :=
  ((a.sign*d.sign : ℤ) : ZMod p) *
    Algebra.trace (ZMod p) (K p) (θ^s.val * mon p x a d 0)
end Digit180.Conv
