# Lean development

Lean 4.35.0 is fixed by [lean-toolchain](lean-toolchain). [lakefile.toml](lakefile.toml) pins Mathlib to [56a0058](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). [lake-manifest.json](lake-manifest.json) records the dependency revisions.

## Entry points

* [Challenge](Challenge.lean) imports Mathlib and states 12 obligations, each with a deliberate placeholder.
* [Solution](Solution.lean) proves the results in a separate environment. No proof module imports the challenge.
* [Audit](Audit.lean) queries the axiom dependencies of 12 comparison targets and 711 additional theorems. The [theorem map](../docs/theorem-map.md) identifies each part of the argument.

[Recurrence](PermutationAvoidance/Recurrence.lean) imports only Mathlib. It proves the two equivalences for arbitrary sequences of natural numbers. [Generating](PermutationAvoidance/Generating.lean) specializes them to the permutation counts. The [earlier proof](https://github.com/lefttosolve2/open-math-agents/blob/c7333ff83be358c62c08d9e9b4812246af57a8ac/proofs/oeis-a053617.lean) corresponds to the obstruction in [Obstruction](PermutationAvoidance/Obstruction.lean).

## Build

From this directory run

```sh
lake exe cache get
lake build
```

To check the statement comparison and the exported proofs as well, run `python scripts/check_lean.py` from the repository root. See the [instructions](../docs/reproducibility.md) and [release checks](../verification/README.md).

## Direct imports in build order

| Module | Direct imports |
| --- | --- |
| [Challenge](Challenge.lean) | `Mathlib` |
| [PermutationAvoidance.Encoding](PermutationAvoidance/Encoding.lean) | `Mathlib` |
| [PermutationAvoidance.Recurrence](PermutationAvoidance/Recurrence.lean) | `Mathlib` |
| [PermutationAvoidance.Walks](PermutationAvoidance/Walks.lean) | `PermutationAvoidance.Encoding` |
| [PermutationAvoidance.Transfer](PermutationAvoidance/Transfer.lean) | `PermutationAvoidance.Walks` |
| [PermutationAvoidance.Parity](PermutationAvoidance/Parity.lean) | `PermutationAvoidance.Transfer` |
| [PermutationAvoidance.Arithmetic](PermutationAvoidance/Arithmetic.lean) | `PermutationAvoidance.Parity` |
| [PermutationAvoidance.Layers](PermutationAvoidance/Layers.lean) | `PermutationAvoidance.Arithmetic` |
| [PermutationAvoidance.Obstruction](PermutationAvoidance/Obstruction.lean) | `PermutationAvoidance.Layers` |
| [PermutationAvoidance.Generating](PermutationAvoidance/Generating.lean) | `PermutationAvoidance.Obstruction`, `PermutationAvoidance.Recurrence` |
| [PermutationAvoidance](PermutationAvoidance.lean) | `PermutationAvoidance.Generating` |
| [Solution](Solution.lean) | `PermutationAvoidance` |
| [Audit](Audit.lean) | `Solution` |
