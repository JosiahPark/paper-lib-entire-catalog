# Megatheorems in PaperLib/Logic

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **1** in `PaperLib/Logic`, with **2** tagged corollaries across 1 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Proof Theory

- **Grabmayer's Completeness Theorem for Milner's Proof System** — `milnerSystem_isCompleteFor_procSemEq` in [`PaperLib.Logic.ProofTheory.MilnerCompleteness`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofTheory/MilnerCompleteness.lean). Sources: [Grabmayer 2022](https://doi.org/10.1145/3531130.3532430)
