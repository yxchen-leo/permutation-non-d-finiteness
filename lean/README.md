# Lean development

Lean 4.35.0 is fixed by [lean-toolchain](lean-toolchain). [lakefile.toml](lakefile.toml) pins Mathlib to [56a0058](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). [lake-manifest.json](lake-manifest.json) records the dependency revisions.

## Entry points

- [Challenge.lean](Challenge.lean) imports Mathlib only and states 3 questions. Each deliberate `sorry` marks one proof obligation.
- [Solution.lean](Solution.lean) imports [PermutationAvoidance.lean](PermutationAvoidance.lean) and proves the same 3 statements using the development. It never imports the challenge.
- [comparator.json](comparator.json) names the 3 statements. It leaves no definition open for replacement. [audit.json](audit.json) adds 13 theorems and lists all 11 modules in build order.

The question and answer intentionally have matching names in separate environments. Import `PermutationAvoidance` to use the library or `Solution` to use the paper-facing declarations. Importing both question and answer in one environment would duplicate the declarations.

## Check locally

Run `lake exe cache get` and `lake build` here. The question module produces 3 expected placeholder warnings. From the repository root run `python scripts/check_lean.py` to reconstruct the modules in fresh storage, compare the theorem statements and replay the exported dependencies. See the [reproduction guide](../docs/reproducibility.md) for the trust assumptions and the optional Linux command.

## Module order

| Module | Direct imports |
| --- | --- |
| [PermutationAvoidance.Encoding](PermutationAvoidance/Encoding.lean) | `Mathlib` |
| [PermutationAvoidance.Walks](PermutationAvoidance/Walks.lean) | `PermutationAvoidance.Encoding` |
| [PermutationAvoidance.Transfer](PermutationAvoidance/Transfer.lean) | `PermutationAvoidance.Walks` |
| [PermutationAvoidance.Parity](PermutationAvoidance/Parity.lean) | `PermutationAvoidance.Transfer` |
| [PermutationAvoidance.Arithmetic](PermutationAvoidance/Arithmetic.lean) | `PermutationAvoidance.Parity` |
| [PermutationAvoidance.Layers](PermutationAvoidance/Layers.lean) | `PermutationAvoidance.Arithmetic` |
| [PermutationAvoidance.Obstruction](PermutationAvoidance/Obstruction.lean) | `PermutationAvoidance.Layers` |
| [PermutationAvoidance.Generating](PermutationAvoidance/Generating.lean) | `PermutationAvoidance.Obstruction` |
| [PermutationAvoidance](PermutationAvoidance.lean) | `PermutationAvoidance.Generating` |
| [Solution](Solution.lean) | `PermutationAvoidance` |
| [Challenge](Challenge.lean) | `Mathlib` |
