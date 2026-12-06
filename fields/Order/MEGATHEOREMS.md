# Megatheorems in PaperLib/Order

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **4** in `PaperLib/Order`, with **6** tagged corollaries across 2 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Boolean Algebra

- **Bell's (1983) CCC Non-$\sigma$-$2$-Linked Subalgebra Theorem** — `bell_1983_exists_ccc_not_isSigmaLinked_two` in [`PaperLib.Order.BooleanAlgebra.BellSubalgebras`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/BooleanAlgebra/BellSubalgebras.lean). Sources: [Bell 1983](https://doi.org/10.4153/cjm-1983-047-7)

## Extension

- **Dörrer et al. (SEA 2025) lower bound for $V_7(16)$** — `doerrer_et_al_posetSelectionComplexity_sixteen_seven` in [`PaperLib.Order.Extension.ExactSelectionBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/ExactSelectionBounds.lean). Sources: [Dörrer, Gendle, Betz et al. 2025](https://doi.org/10.4230/lipics.sea.2025.16); Knuth 1998; [Fussenegger & Gabow 1976](https://doi.org/10.1109/sfcs.1976.34)
- **Dörrer et al. (SEA 2025) lower bound for $V_8(15)$** — `doerrer_et_al_posetSelectionComplexity_fifteen_eight` in [`PaperLib.Order.Extension.ExactSelectionBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/ExactSelectionBounds.lean). Sources: [Dörrer, Gendle, Betz et al. 2025](https://doi.org/10.4230/lipics.sea.2025.16); Knuth 1998; [Dor, Håstad, Ulfberg & Zwick 2001](https://doi.org/10.1137/s0895480196309481); [Fussenegger & Gabow 1976](https://doi.org/10.1109/sfcs.1976.34)
- **Dörrer et al. (SEA 2025) lower bound for $V_5(16)$** — `doerrer_et_al_posetSelectionComplexity_sixteen_five` in [`PaperLib.Order.Extension.ExactSelectionBounds`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/ExactSelectionBounds.lean). Sources: [Dörrer, Gendle, Betz et al. 2025](https://doi.org/10.4230/lipics.sea.2025.16); Knuth 1998; [Fussenegger & Gabow 1976](https://doi.org/10.1109/sfcs.1976.34)
