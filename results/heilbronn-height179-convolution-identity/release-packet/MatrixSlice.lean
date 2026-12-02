import Sum179
import Mathlib.LinearAlgebra.Matrix.Determinant.Misc

namespace Digit180.Conv

theorem slice_det {R X : Type*} [CommRing R] (f g h : Fin 180 → X → R) (x y z : X) :
    slice (fun a d c => (!![f a x, f a y, f a z; g d x, g d y, g d z;
      h c x, h c y, h c z]).det) =
    let w := fun x y z => slice (fun a d c => f a x * g d y * h c z)
    w x y z + w y z x + w z x y - w x z y - w y x z - w z y x := by
  let term := fun x y z => fun a d c => f a x * g d y * h c z
  have e : (fun a d c => (!![f a x, f a y, f a z; g d x, g d y, g d z;
        h c x, h c y, h c z]).det) =
      term x y z + term y z x + term z x y - term x z y - term y x z - term z y x := by
    funext a d c
    simp [Matrix.det_fin_three, term]
    ring
  rw [e]
  simp only [map_add, map_sub, term]

end Digit180.Conv
