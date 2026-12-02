import LeanChecker

/-- Replay exactly the five modules introduced or changed by the proof patch.
    The pinned toolchain's leanchecker loads each module's compiled imports and
    asks the kernel to replay its own declarations. -/
unsafe def replayR5Modules : IO Unit := do
  Lean.initSearchPath (← Lean.findSysroot)
  for mod in [`Submission.Bridge.R5Law, `Submission.Bridge.R5Scale,
      `Submission.Bridge.R5Interpolation, `Submission.Bridge.R5Assembly, `Submission] do
    replayFromImports mod
    IO.println s!"kernel replay passed {mod}"

#eval replayR5Modules
