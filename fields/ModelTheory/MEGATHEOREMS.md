# Megatheorems in PaperLib/ModelTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **2** in `PaperLib/ModelTheory`, with **11** tagged corollaries across 3 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Algebra

- **Existential Ax–Kochen–Ershov Transfer for Equicharacteristic Henselian Valued Fields** — `realize_existential_of_henselian_equalChar` in [`PaperLib.ModelTheory.Algebra.EquicharHenselianExistential`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Algebra/EquicharHenselianExistential.lean). Sources: [Anscombe & Fehm 2016](https://doi.org/10.2140/ant.2016.10.665)
- **Relative Embedding Lemma for Tame Valued Fields** — `exists_valEmbedding_of_isTame_saturated` in [`PaperLib.ModelTheory.Algebra.TameValuedField`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Algebra/TameValuedField.lean). Sources: [Kuhlmann 2016](https://doi.org/10.1515/crelle-2014-0029)
