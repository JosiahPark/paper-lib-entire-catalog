# Sigma Boolean

Area `PaperLib.Order.SigmaBoolean` of DeepMind's PaperLib: 1 modules, 78 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 78 | $\sigma$-Boolean Algebras, $\sigma$-Ideals, Rasiowa–Sikorski, and $\sigma$-Stone Duality |

### $\sigma$-Boolean Algebras, $\sigma$-Ideals, Rasiowa–Sikorski, and $\sigma$-Stone Duality

`PaperLib.Order.SigmaBoolean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SigmaBoolean/Basic.lean) · 78 public theorems · 20 definitions · 1,018 lines

This module develops countably complete Boolean algebras ($\sigma$-Boolean algebras), countable-join preserving homomorphisms, $\sigma$-ideals and symmetric-difference quotients, the Rasiowa–Sikorski ultrafilter lemma for countable families of joins, $\sigma$-Stone spaces and their restricted Stone duality (`IsSigmaStoneSpace`), Baire null-sets and their meagreness in Stone spaces, and concrete positive and separation witnesses on $\mathcal{P}(\mathbb{N})$ and the Cantor space $\mathbf{2}^{\mathbb{N}}$.

**Main declarations**

- `SigmaBooleanAlgebra`, `SigmaBooleanAlgebra.cinf`, `SigmaBooleanAlgebra.instOfCompleteBooleanAlgebra`, `SigmaBooleanAlgebra.inf_csup`, `SigmaBooleanAlgebra.sup_cinf`, `SigmaBooleanAlgebra.compl_csup`, `SigmaBooleanAlgebra.compl_cinf`: $\sigma$-Boolean algebras with countable joins and De Morgan countable meets, canonical bridge from `CompleteBooleanAlgebra`, and countable distributivity.
- `SigmaBooleanHomClass`, `SigmaBooleanHom`, `SigmaBooleanEquiv`, `OrderIso.map_csup`, `OrderIso.map_cinf`: morphisms and isomorphisms preserving countable joins and meets.
- `SigmaIdeal`, `SigmaIdeal.instSigmaBooleanAlgebraBooleanQuotient`, `SigmaIdeal.mkSigmaBooleanQuotient`, `SigmaIdeal.liftSigmaBooleanQuotient`: $\sigma$-ideals and $\sigma$-Boolean quotient algebras modulo symmetric difference.
- `BooleanAlgebra.exists_isUltrafilter_mem_of_ne_bot_of_countable_joins`, `SigmaBooleanAlgebra.exists_isUltrafilter_mem_of_ne_bot_of_countable`: the Rasiowa–Sikorski theorem for countable families of countable joins.
- `IsSigmaStoneSpace`, `TopologicalSpace.Clopens.instSigmaBooleanAlgebra`, `StoneSpectrum.instIsSigmaStoneSpace`, `StoneSpectrum.clopensSigmaBooleanEquiv`, `IsSigmaStoneSpace.of_stoneSpectrum`, `IsSigmaContinuous`: $\sigma$-Stone spaces and restricted Stone duality.
- `IsBasicNullSet`, `IsBaireNullSet`, `IsBaireNullSet.isMeagre`, `not_isBaireNullSet_of_isOpen_nonempty`: basic and Baire null-sets and their meagreness.
- `exists_nontrivial_sigmaBooleanAlgebra`, `exists_nontrivial_isSigmaStoneSpace`, `not_isSigmaStoneSpace_cantor`: nontrivial positive and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Countable infinite distributivity and De Morgan laws, countable closure of sigma-ideals, meagreness of Baire null sets, and failure of sigma-Stone condition on Cantor space. (6 declarations; Sikorski 1969; Stone 1936)
- *theorem, exact match* — Rasiowa-Sikorski ultrafilter theorem preserving countably many prescribed joins in Boolean and sigma-Boolean algebras. (2 declarations; Rasiowa & Sikorski 1950)

**Sources**: [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [Rasiowa & Sikorski 1950](https://doi.org/10.4064/fm-37-1-193-200), *A proof of the completeness theorem of Grödel*


