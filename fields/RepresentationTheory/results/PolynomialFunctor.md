# Polynomial Functor

Area `PaperLib.RepresentationTheory.PolynomialFunctor` of DeepMind's PaperLib: 7 modules, 401 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CauchyKronecker` | 40 | Cauchy Equivariant Hom Factorizations and General Kronecker Multiplicities |
| `CoinvariantSymmetric` | 74 | Divided-Power Invariants, Coinvariant Symmetric Powers, and Diagonal Plethysm Actions |
| `ModularPlethysm` | 52 | Modular Exterior-Power Splittings, Coroot Bounds, and Littlewood's Hook Partition |
| `PlethysmConfig` | 76 | Combinatorial Plethysm Configurations, Raising Operators, and Manivel's Stability |
| `SchurFunctor` | 57 | Module-Level Schur Functors, Homogeneous Polynomial Scaling, and Schur–Weyl Evaluation |
| `StrictPolynomialSchurWeyl/SchurWeylDuality` | 51 | Schur–Weyl Double Centralizer, Young Symmetrizers, and Weyl-Module Endomorphism Actions |
| `VeronesePlethysm` | 51 | Monomial Basis Isomorphisms, Veronese Splitting, and Plethysm Embeddings |

### Cauchy Equivariant Hom Factorizations and General Kronecker Multiplicities

`PaperLib.RepresentationTheory.PolynomialFunctor.CauchyKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PolynomialFunctor/CauchyKronecker.lean) · 40 public theorems · 11 definitions · 680 lines

For a commutative semiring `R` and a monoid `G`, this module develops right-trivial tensor extraction and Cauchy equivariant Hom factorizations together with general representation Kronecker multiplicities over fields, proved under standard Lean axioms:

- Constructs the basis-free `R`-linear right-trivial tensor intertwiner map `Hom_G(ρ₁, ρ₂) ⊗[R] U → Hom_G(ρ₁, ρ₂ ⊗ 1_U)`, establishes its naturality in `U`, and proves that it is an `R`-linear isomorphism whenever `U` is a finite free `R`-module, with explicit coordinate decomposition in any finite basis of `U`.
- Constructs the `G`-equivariant middle-four tensor interchange `(ρμ ⊗ ρν) ⊗ 1_(Uμ ⊗ Uν) ≃_G (ρμ ⊗ 1_Uμ) ⊗ (ρν ⊗ 1_Uν)` and deduces both the two-factor and `I × J`-indexed direct-sum Cauchy equivariant Hom factorizations.
- Uses Mathlib's `Representation.TensorProduct.comm` to construct the braiding isomorphism on Kronecker intertwining spaces, defines the general representation Kronecker multiplicity `k_G(ρπ, ρμ, ρν) = dim_K Hom_G(ρπ, ρμ ⊗ ρν)` over a field `K`, and proves tensor-factor symmetry, equivariant invariance, the Cauchy dimension formula, trivial and linear-character vanishing evaluations, and the bridge to rational Specht Kronecker coefficients.

**Main definitions**

- `PaperLib.Representation.trivialLinearMapIntertwiningMap`, `PaperLib.Representation.trivialCoordIntertwiningMap`: equivariance of `R`-linear maps between trivial representations and right-factor contraction along functionals `U →ₗ[R] R`.
- `PaperLib.Representation.intertwiningMapTensorTrivialMap`, `PaperLib.Representation.intertwiningMapTensorTrivialEquiv`: basis-free right-trivial tensor intertwiner map and finite-free `R`-linear extraction isomorphism.
- `PaperLib.Representation.tprodTrivialTensorTensorCommEquiv`, `PaperLib.Representation.intertwiningMapCauchyEquiv`, `PaperLib.Representation.intertwiningMapCauchyDirectSumEquiv`: middle-four equivariant interchange and two-factor and `I × J`-indexed direct-sum Cauchy Hom factorizations.
- `PaperLib.Representation.intertwiningMapTprodCommLinearEquiv`: `R`-linear braiding isomorphism on intertwining spaces induced by `Representation.TensorProduct.comm`.
- `PaperLib.Representation.kroneckerMult`: general representation Kronecker multiplicity `k_G(ρπ, ρμ, ρν) := Module.finrank K (ρπ.IntertwiningMap (ρμ.tprod ρν))`.
- `PaperLib.Representation.signRepRatFinTwo`: rational sign representation of `Equiv.Perm (Fin 2)`.

**Main results**

- `PaperLib.Representation.intertwiningMapTensorTrivialMap_naturality`: naturality of the right-trivial tensor intertwiner map in the trivial factor `U`.
- `PaperLib.Representation.intertwiningMapTensorTrivialEquiv_symm_apply_basis`, `PaperLib.Representation.apply_eq_sum_trivialCoordIntertwiningMap_tmul`: finite-basis coordinate decomposition of the extraction inverse and of equivariant maps into `ρ₂ ⊗ 1_U`.
- `PaperLib.Representation.kroneckerMult_eq_intertwiningMult`, `PaperLib.Representation.kroneckerMult_comm`, `PaperLib.Representation.kroneckerMult_congr`: bridge to `Representation.intertwiningMult`, tensor-factor symmetry, and equivariant invariance.
- `PaperLib.Representation.finrank_intertwiningMap_cauchy`: Cauchy dimension formula `dim_K Hom_G(ρπ, (ρμ ⊗ 1_Uμ) ⊗ (ρν ⊗ 1_Uν)) = k_G(ρπ, ρμ, ρν) * dim_K Uμ * dim_K Uν`.
- `PaperLib.Representation.kroneckerMult_trivial_self`, `PaperLib.Representation.kroneckerMult_trivial_ofLinearCharacter_eq_zero`, `PaperLib.Representation.kroneckerMult_trivial_sign_perm_fin_two`, `PaperLib.Representation.kroneckerMult_spechtModule`: trivial evaluation, vanishing against nontrivial linear characters, `S_2` sign vanishing, and Specht Kronecker bridge.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; James & Kerber 1981, *The Representation Theory of the Symmetric Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Divided-Power Invariants, Coinvariant Symmetric Powers, and Diagonal Plethysm Actions

`PaperLib.RepresentationTheory.PolynomialFunctor.CoinvariantSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PolynomialFunctor/CoinvariantSymmetric.lean) · 74 public theorems · 20 definitions · 623 lines

Every $R$-linear map $f : V \to W$ acts diagonally on $V^{\otimes \iota}$ via $\mathrm{map}(\lambda i, f)$, commuting with $\mathfrak{S}_\iota = \mathrm{Perm}(\iota)$ (`PiTensorProduct.reindexRepresentation`). Over a commutative ring $k$, invariants define $\Gamma^\iota_k(V) = (V^{\otimes \iota})^{\mathfrak{S}_\iota}$ and coinvariants define $S^\iota_k(V) = (V^{\otimes \iota})_{\mathfrak{S}_\iota}$, equipped with functoriality, degree-$\lvert\iota\rvert$ homogeneity, $\mathrm{End}_k(V)$ and $\mathrm{GL}_k(V)$ plethysm actions, $S^\iota_k(V) \simeq_k \mathrm{Sym}^\iota_k(V)$, and Reynolds splitting $\Gamma^\iota_k(V) \simeq_k S^\iota_k(V)$ when $\lvert\iota\rvert! \in k^\times$.

**Main declarations**

- `PiTensorProduct.diagEndMonoidHom`, `PiTensorProduct.diagIntertwiningMap`: diagonal endomorphism monoid homomorphism and bundled $\mathfrak{S}_\iota$-intertwining map.
- `Representation.DividedPowerSubmodule`, `Representation.dividedPowerSubmoduleEquivHomogeneous`: $\mathfrak{S}_\iota$-invariant submodule $\Gamma^\iota_k(V)$ and bridge to `DividedPowerAlgebra`.
- `Representation.CoinvariantSymPower`, `Representation.CoinvariantSymPower.glRepresentation`: coinvariant symmetric power $S^\iota_k(V)$, universal API, and plethysm actions.
- `Representation.CoinvariantSymPower.equivSymmetricPower`, `Representation.dividedPowerEquivCoinvariantSymPower`, `Representation.dividedPowerEquivSymmetricPower`: symmetric-power and Reynolds equivalences.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Green 2007](https://doi.org/10.1007/3-540-46944-3), *Polynomial Representations of GLn*; [Akin, Buchsbaum & Weyman 1982](https://doi.org/10.1016/0001-8708(82)90039-1), *Schur functors and Schur complexes*; [Friedlander & Suslin 1997](https://doi.org/10.1007/s002220050119), *Cohomology of finite group schemes over a field*


### Modular Exterior-Power Splittings, Coroot Bounds, and Littlewood's Hook Partition

`PaperLib.RepresentationTheory.PolynomialFunctor.ModularPlethysm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PolynomialFunctor/ModularPlethysm.lean) · 52 public theorems · 10 definitions · 1,031 lines

This module develops three reusable components for modular polynomial functors and plethysm, proved unconditionally under standard Lean axioms:

1. **Modular exterior-power direct-summand splitting**: when $k! \in R^\times$ (in particular in prime characteristic $p > k$), `PaperLib.exteriorPower.sectionOfIsUnit` ($\frac{1}{k!} \mathrm{toTensorPower}$) naturally splits `exteriorPower.fromTensorPower` ($V^{\otimes k} \to \bigwedge^k V$), identifying $\mathbb{S}_{\mathrm{sgn}_k}(V) \simeq_R \bigwedge^k V$ via `PaperLib.Representation.schurFunctorSignEquivExteriorPower`, whereas over $\mathbb{F}_2$ `exteriorPower.fromTensorPower` annihilates $e_0 \otimes e_1 - e_1 \otimes e_0$.
2. **Type-$A$ highest-weight coroot pairing bound**: on $\mathrm{Fin}\,n \to \mathbb{Z}$, any dominant partition $\lambda$ of weight $d$ satisfies $1 \le (\lambda_i - \lambda_j) + (j - i) \le d + n - 1$ for $i < j$, attaining $d + n - 1$ at $(d, 0, \dots, 0)$ ($2d - 1$ at $n = d$).
3. **Littlewood's doubled Frobenius-hook partition $2[\lambda]$**: `PaperLib.YoungDiagram.doubledHookDiagram` realizes Frobenius coordinates $(l_i \mid l_i - 1)$ with $|2[\lambda]| = 2 \sum l_i$, diagonal hook lengths $2l_i$, row weights `PaperLib.YoungDiagram.doubledHookWeights`, sharp distinct-part threshold $k \ge g(g - 1)/2 + 1$, and explicit evaluations for $[5, 3, 1]$ and $g = 2, 3, 4$.

**Main definitions**

- `PaperLib.exteriorPower.sectionOfIsUnit`: normalized $R$-linear antisymmetrizer section $\bigwedge^k V \to V^{\otimes k}$ when $k! \in R^\times$.
- `PaperLib.Representation.signPermRep`: one-dimensional sign representation of $\mathfrak{S}_k$.
- `PaperLib.Representation.schurFunctorSignEquivExteriorPower`: natural $R$-linear isomorphism $\mathbb{S}_{\mathrm{sgn}_k}(V) \simeq_R \bigwedge^k V$ when $k! \in R^\times$.
- `PaperLib.Representation.glCorootShiftPairing`, `PaperLib.Representation.IsTypeADominantPartition`, `PaperLib.Representation.IsTypeAPSmall`, `PaperLib.Representation.typeATopPartitionWeight`: shifted Type-$A$ coroot pairing, dominant partitions of weight $d$, $p$-smallness, and the top dominant partition $(d, 0, \dots, 0)$.
- `PaperLib.YoungDiagram.doubledHookDiagram`, `PaperLib.YoungDiagram.doubledHookWeights`: Littlewood's doubled Frobenius-hook Young diagram $2[\lambda]$ and its $g$-tuple of row weights.

**Main results**

- `PaperLib.exteriorPower.isUnit_factorial_of_lt_charP`, `PaperLib.exteriorPower.fromTensorPower_comp_sectionOfIsUnit`, `PaperLib.exteriorPower.isCompl_range_sectionOfIsUnit_ker_fromTensorPower`, `PaperLib.exteriorPower.sectionOfIsUnit_comp_map`, `PaperLib.Representation.schurFunctorSignEquivExteriorPower_map`, `PaperLib.exteriorPower.fromTensorPower_sectionOfIsUnit_zmod_three`, `PaperLib.exteriorPower.fromTensorPower_antisymm_zmod_two`: modular exterior-power splitting, sign Schur-functor natural isomorphism, characteristic-$3$ splitting, and characteristic-$2$ obstruction.
- `PaperLib.Representation.glCorootShiftPairing_typeATopPartitionWeight_max`, `PaperLib.Representation.one_le_glCorootShiftPairing_of_isTypeADominantPartition`, `PaperLib.Representation.glCorootShiftPairing_le_of_isTypeADominantPartition`, `PaperLib.Representation.isTypeAPSmall_of_isTypeADominantPartition`, `PaperLib.Representation.isTypeAPSmall_of_isTypeADominantPartition_of_le`, `PaperLib.Representation.not_isTypeAPSmall_two_two`, `PaperLib.Representation.isTypeADominantPartition_rowLen`: sharp Type-$A$ coroot pairing bounds and $p$-smallness threshold.
- `PaperLib.YoungDiagram.card_doubledHookDiagram`, `PaperLib.YoungDiagram.rowLen_doubledHookDiagram_of_lt`, `PaperLib.YoungDiagram.colLen_doubledHookDiagram_of_lt`, `PaperLib.YoungDiagram.hookLength_doubledHookDiagram_diag`, `PaperLib.YoungDiagram.sum_doubledHookWeights`, `PaperLib.YoungDiagram.last_doubledHookWeights_pos_iff`, `PaperLib.YoungDiagram.exists_strict_partition_of_le_triangle`, `PaperLib.YoungDiagram.forall_last_doubledHookWeights_pos_iff`, `PaperLib.YoungDiagram.doubledHookWeights_five_three_one`, `PaperLib.YoungDiagram.doubledHookWeights_g2`, `PaperLib.YoungDiagram.doubledHookWeights_g3`, `PaperLib.YoungDiagram.doubledHookWeights_g4`: cardinality, row/column lengths, diagonal hook lengths, sharp distinct-part threshold, and explicit tables for Littlewood's doubled Frobenius-hook partitions.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*


### Combinatorial Plethysm Configurations, Raising Operators, and Manivel's Stability

`PaperLib.RepresentationTheory.PolynomialFunctor.PlethysmConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PolynomialFunctor/PlethysmConfig.lean) · 76 public theorems · 24 definitions · 808 lines

Flags: 1 formalization caveat

For $d, n \in \mathbb{N}$ and a Young diagram $\mu$ with $\ell(\mu) = \mu.\mathrm{colLen}(0)$, this module formalizes the combinatorial weight space $W_k(\mu, d, n)$ of $S^d_k(S^n_k(k \oplus T))$ at weight $(dn - |\mu|, \mu)$, its Leibniz raising-operator kernel $\mathrm{HW}_k(\mu, d, n)$, and Manivel's monotonicity and stability theorems ($p(\mu, d, n) = p(\mu, |\mu|, |\mu|)$ for $d, n \ge |\mu|$).

**Main declarations**

- `YoungDiagram.TMonomial`, `YoungDiagram.targetWeight`, `YoungDiagram.tDegree`, `YoungDiagram.IsPlethysmConfig`, `YoungDiagram.PlethysmConfig`, `YoungDiagram.singleRowDiagram`.
- `YoungDiagram.PlethysmWeightSpace`, `YoungDiagram.decCoord`, `YoungDiagram.shiftCoord`, `YoungDiagram.multisetDeriv`, `YoungDiagram.padZeroFinsupp`, `YoungDiagram.raisingOp1`, `YoungDiagram.raisingOpT`, `YoungDiagram.PlethysmHW`, `YoungDiagram.plethysmMult`.
- `YoungDiagram.shiftConfig`, `YoungDiagram.shiftWeightLinearMap`, `YoungDiagram.shiftHWLinearMap`, `YoungDiagram.finrank_plethysmHW_mono`, `YoungDiagram.plethysmMult_mono`, `YoungDiagram.stableConfigEquiv`, `YoungDiagram.stableWeightSpaceLinearEquiv`, `YoungDiagram.stableHWLinearEquiv`, `YoungDiagram.plethysmMult_stable`.

**Sources**: [Manivel 2001](https://openalex.org/W620758547), *Symmetric Functions, Schubert Polynomials and Degeneracy Loci*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Manivel 1997](https://doi.org/10.5802/aif.1579), *Applications de Gauss et pléthysme*; [Brion 1993](https://doi.org/10.1007/bf03026558), *Stable properties of plethysm: on two conjectures of Foulkes*; [Montagard 1996](https://doi.org/10.1007/bf02566432), *Une nouvelle propriété de stabilité du pléthysme*


### Module-Level Schur Functors, Homogeneous Polynomial Scaling, and Schur–Weyl Evaluation

`PaperLib.RepresentationTheory.PolynomialFunctor.SchurFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PolynomialFunctor/SchurFunctor.lean) · 57 public theorems · 16 definitions · 601 lines

This module develops the equivariant homomorphism model of module-level Schur functors $\mathbb{S}_\pi(V) = \mathrm{Hom}_{\mathfrak{S}_\iota}(M_\pi, V^{\otimes \iota})$ over arbitrary commutative semirings, their covariant functoriality and general linear actions, degree-$|\iota|$ homogeneous polynomial rescaling with nontrivial rational witnesses, and the canonical single-summand and direct-sum Schur–Weyl evaluation pairings.

**Main declarations**

- `Representation.SchurFunctor`, `Representation.SchurFunctor.map`, `Representation.SchurFunctor.congr`, `Representation.SchurFunctor.precomp`, `Representation.SchurFunctor.congrRep`: Hom Schur functor module and bivariant functoriality.
- `Representation.SchurFunctor.endMonoidHom`, `Representation.SchurFunctor.glRepresentation`, `Representation.SchurFunctor.glRepresentation_toLin_eq_tensorPowerIntertwiningRep`: $\mathrm{End}_R(V)$-action, $\mathrm{GL}_R(V)$-representation, and `TauCeti` bridge.
- `Representation.IsHomogeneousPolyMap`, `Representation.SchurFunctor.isHomogeneousPolyMap_map`, `Representation.SchurFunctor.not_isHomogeneousPolyMap_map_trivial_rat_of_ne`: degree-$d$ homogeneity and nontrivial degree separation over $\mathbb{Q}$.
- `Representation.SchurFunctor.evalBilin`, `Representation.SchurFunctor.evalLinearMap`, `Representation.SchurFunctor.evalIntertwiningMap`, `Representation.SchurFunctor.evalLinearMap_comp_map`, `Representation.SchurFunctor.directSumEvalLinearMap`, `Representation.SchurFunctor.directSumEvalIntertwiningMap`, `Representation.SchurFunctor.directSumEvalLinearMap_comp_lmap`: single-summand and direct-sum Schur–Weyl evaluation pairings, $\mathfrak{S}_\iota$-equivariance, and naturality.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Green 2007](https://doi.org/10.1007/3-540-46944-3), *Polynomial Representations of GLn*; [Akin, Buchsbaum & Weyman 1982](https://doi.org/10.1016/0001-8708(82)90039-1), *Schur functors and Schur complexes*; [Green 1980](https://doi.org/10.1007/bfb0092296), *Polynomial Representations of GL_n*


### Schur–Weyl Double Centralizer, Young Symmetrizers, and Weyl-Module Endomorphism Actions

`PaperLib.RepresentationTheory.PolynomialFunctor.StrictPolynomialSchurWeyl.SchurWeylDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PolynomialFunctor/StrictPolynomialSchurWeyl/SchurWeylDuality.lean) · 51 public theorems · 8 definitions · 1,254 lines

This module develops the characteristic-zero Schur–Weyl double centralizer theorem on tensor powers $V^{\otimes d}$ with $V = k^n$, the quasi-idempotence of Young symmetrizers with exact hook-length product normalization, the degree-homogeneous scalar scaling of tensor-power, Hom Schur-functor, and Weyl-module endomorphism actions, and the symmetric and exterior Weyl dimension formulas.

**Main definitions**

- All public declarations live in `PaperLib.RepresentationTheory.PolynomialFunctor.SchurWeyl`:
- `IsDegreeHomogeneousMap`: degree-$d$ scalar homogeneity predicate $P(c f) = c^d P(f)$ on maps between modules of linear maps.
- `homSchurFunctor` and `homSchurFunctorMap`: module-level Hom Schur functor $\mathrm{Hom}_{\mathfrak{S}_\iota}(M_\pi, V^{\otimes \iota})$ and its covariant action.
- `endTensorPower`: diagonal action $f^{\otimes d}$ of $\mathrm{End}_k(k^n)$ on $(k^n)^{\otimes d}$.
- `glTensorPower`: diagonal action $g^{\otimes d}$ of $\mathrm{GL}_n(k)$ on $(k^n)^{\otimes d}$.
- `youngIdempotent`: the normalized Young idempotent $e_t = (\prod_{c \in \mu} h_\mu(c))^{-1} c_t \in k[\mathfrak{S}_{|\mu|}]$.
- `weylModuleEndMap`: restriction of the diagonal endomorphism action $f^{\otimes |\mu|}$ to the Weyl module $\mathbb{S}^\mu(k^n)$.

**Main results**

- `exists_gl_lagrange_tensorPower`: explicit Zariski-density decomposition expressing $A^{\otimes d}$ as a $k$-linear combination of $d + 1$ invertible tensor powers $(A + t_i I)^{\otimes d}$ via characteristic polynomials and Lagrange interpolation.
- `symmetricGroup_tensorCommutant_schurWeyl`: the full Schur–Weyl double centralizer theorem over a characteristic-zero field, including commuting actions, $\mathrm{GL}_n(k)$ Zariski density, mutual centralizer identities, and the exact faithfulness criterion $\mathrm{Injective}(\rho_{\mathfrak{S}_d}) \iff d \le n$.
- `youngSymmetrizer_quasiIdempotent_hook`: quasi-idempotence $c_t^2 = (\prod_{c \in \mu} h_\mu(c)) c_t$, nonvanishing, positivity of the hook-length product, and nontrivial idempotence of $e_t$.
- `isDegreeHomogeneousMap_weylModuleEndMap`: degree-$|\mu|$ scalar homogeneity of the $\mathrm{End}_k(k^n)$-action on $\mathbb{S}^\mu(k^n)$, with sharp degree separation whenever $\ell(\mu) \le n$.
- `finrank_weylModuleOfShape_indiscrete` and `finrank_weylModuleOfShape_ones`: symmetric power dimension $\binom{n + d - 1}{d}$ and exterior power dimension $\binom{n}{d}$, together with the Schur–Weyl dimension sum $\sum_{\mu \vdash d} f^\mu \dim \mathbb{S}^\mu(k^n) = n^d$ and concrete witnesses.

**Sources**: [Weyl 1947](https://doi.org/10.1515/9781400883905), *The Classical Groups: Their Invariants and Representations*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Green 2007](https://doi.org/10.1007/3-540-46944-3), *Polynomial Representations of GLn*; [Green 1980](https://doi.org/10.1007/bfb0092296), *Polynomial Representations of GL_n*


### Monomial Basis Isomorphisms, Veronese Splitting, and Plethysm Embeddings

`PaperLib.RepresentationTheory.PolynomialFunctor.VeronesePlethysm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PolynomialFunctor/VeronesePlethysm.lean) · 51 public theorems · 20 definitions · 599 lines

For an index set $\iota$, a commutative ring $k$, and a free $k$-module $T$ with basis $(b_i)_{i \in \iota}$, this module constructs the universe-polymorphic $k$-linear monomial basis isomorphism $S^j_k(T) \simeq_k k^{(\mathcal{M}_j(\iota))}$ on coinvariant symmetric powers, deduces the coordinate and module-level Veronese direct-sum decompositions $S^n_k(k \oplus T) \simeq_k \bigoplus_{j = 0}^n S^j_k(T)$ with the hockey-stick binomial identity, and embeds the plethysm weight space $W_k(\mu, d, n)$ and highest-weight submodule $\mathrm{HW}_k(\mu, d, n)$ injectively into $S^d_k(S^n_k(k \oplus T))$.

**Main declarations**

- `Representation.MonomialDeg`, `Representation.PaddedMonomialDeg`, `Representation.tupleToMonomialDeg`, `Representation.tupleToMonomialDeg_eq_iff_exists_perm`: degree-$j$ and padded degree-$n$ monomial exponent sets and permutation-fiber characterization.
- `Representation.CoinvariantSymPower.monomialBasisElem`, `Representation.CoinvariantSymPower.monomialEquiv`, `Representation.CoinvariantSymPower.monomialBasis`: $k$-linear monomial basis isomorphism and induced basis on $S^j_k(T)$.
- `Representation.sumUnitFinsuppEquiv`, `Representation.sumUnitMonomialDegEquiv`, `Representation.paddedMonomialDegEquiv`, `Representation.veroneseFinsuppEquiv`, `Representation.CoinvariantSymPower.veroneseEquiv`: coordinate and module-level Veronese direct-sum decompositions $S^n_k(k \oplus T) \simeq_k \bigoplus_{j = 0}^n S^j_k(T)$.
- `Representation.sum_range_choose_add_self`, `Representation.sum_choose_veronese_dim`: hockey-stick binomial identities for Veronese ranks.
- `YoungDiagram.tMonomialToPaddedMonomial`, `YoungDiagram.plethysmConfigToMonomialDeg`, `YoungDiagram.coinvariantSymPowerProdBasis`, `YoungDiagram.weightSpaceToPlethysm`, `YoungDiagram.hwToPlethysm`, `YoungDiagram.plethysmHWEquivRange`: injective $k$-linear plethysm embeddings of $W_k(\mu, d, n)$ and $\mathrm{HW}_k(\mu, d, n)$ into $S^d_k(S^n_k(k \oplus T))$.

**Sources**: [Manivel 2001](https://openalex.org/W620758547), *Symmetric Functions, Schubert Polynomials and Degeneracy Loci*; Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Manivel 1997](https://doi.org/10.5802/aif.1579), *Applications de Gauss et pléthysme*


