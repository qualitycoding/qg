import Lake
open Lake DSL

package qg_lean

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git"

@[default_target]
lean_lib Math where
  srcDir := "math"
