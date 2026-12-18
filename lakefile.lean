import Lake
open Lake DSL

package qg_lean

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "v4.15.0"

@[default_target]
lean_lib Math where
  -- build every module under Math/, so a file that is not imported from Math.lean is still compiled
  globs := #[.andSubmodules `Math]
