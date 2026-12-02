import LeanChecker
unsafe def replayCoefficient179 : IO Unit := do
  Lean.initSearchPath (← Lean.findSysroot)
  for n in [`Rows, `Norm, `Trace, `NormTrace, `Coordinates, `Core, `Contract,
            `Collect, `Sum179, `MatrixSlice, `HeightFinal, `Factor, `Orientation, `Coefficient179] do
    replayFromImports n
    IO.println s!"kernel replay passed {n}"
#eval replayCoefficient179
