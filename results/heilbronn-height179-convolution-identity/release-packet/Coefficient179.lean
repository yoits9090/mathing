import HeightFinal
import Factor
import Orientation
import Collect
import MatrixSlice

namespace Digit180.Conv
open Module
variable (p : ℕ) [Fact p.Prime] (b : Basis (Fin 3) (ZMod p) (K p)) (θ : K p)

/-- Each pair of row-three options contributes all five reversed trace coordinates. -/
noncomputable def traceRow (t : Fin 180) (x : K p) : ZMod p :=
  grouped ch (fun c : CIndex => bottomAtom p θ x (oc c.1) (oc c.2.1) c.2.2) t

/-- Literal mixed coefficient with row order 1,2,3 and column order x,y,z. -/
noncomputable def coefficient179 (x y z : K p) : ZMod p :=
  slice (fun a d c =>
    let f := topRow p b first 2 a
    let g := topRow p b second 1 d
    let h := traceRow p θ c
    (!![f x, f y, f z; g x, g y, g z; h x, h y, h z]).det)

private noncomputable def ordered (x y z : K p) : ZMod p :=
  slice (fun a d c => topRow p b first 2 a x * topRow p b second 1 d y * traceRow p θ c z)

private theorem ordered_value (hb : ∀ i, b i = θ ^ i.val) (x y z : K p) :
    ordered p b θ x y z = orderedValue p x y z := by
  have atoms : ordered p b θ x y z = orderedAtoms p b θ x y z := by
    unfold ordered slice orderedAtoms traceRow
    simp only [AddMonoidHom.coe_mk, ZeroHom.coe_mk]
    simp_rw [topRow_first_grouped, topRow_second_grouped]
    apply grouped_convolution
  rw [atoms, collect p b θ hb, sector_factor]
  rfl

theorem coefficient179_eq_neg_three_norm (hb : ∀ i, b i = θ ^ i.val) (x y z : K p) :
    coefficient179 p b θ x y z = -3 * Algebra.norm (ZMod p) (vand x y z) := by
  unfold coefficient179
  rw [slice_det]
  change altern (ordered p b θ) x y z = _
  have order : ordered p b θ = orderedValue p := funext fun u => funext fun v =>
    funext fun w => ordered_value p b θ hb u v w
  rw [order, altern_ordered]

theorem coefficient179_ne_zero_iff (hb : ∀ i, b i = θ ^ i.val) (x y z : K p) :
    coefficient179 p b θ x y z ≠ 0 ↔ p ≠ 3 ∧ x ≠ y ∧ x ≠ z ∧ y ≠ z := by
  rw [coefficient179_eq_neg_three_norm p b θ hb, norm_coefficient_ne_zero]

theorem exists_rows_certificate :
    ∃ (basis : Basis (Fin 3) (ZMod p) (K p)) (gen : K p),
      (∀ i, basis i = gen ^ i.val) ∧ ∀ x y z,
      coefficient179 p basis gen x y z = -3 * Algebra.norm (ZMod p) (vand x y z) := by
  obtain ⟨basis, gen, hb⟩ := exists_power_rows_basis p
  exact ⟨basis, gen, hb, coefficient179_eq_neg_three_norm p basis gen hb⟩
end Digit180.Conv
