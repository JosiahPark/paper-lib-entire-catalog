# Locally Analytic

Area `PaperLib.RepresentationTheory.LocallyAnalytic` of DeepMind's PaperLib: 7 modules, 289 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicWeight/Action` | 35 | $\mathrm{GL}_2(K)$-Actions, Directional $\mathfrak{gl}_2(E)$-Actions, and Structure Equivalences |
| `AlgebraicWeight/Submodule` | 14 | Multi-Homogeneous Algebraic Weight Polynomial Submodules |
| `AlgebraicWeight/Weight` | 38 | Integral Torus Weights, Hodge--Tate Translation, Companion Reflections, and Determinant Characters |
| `AmalgamatedSum` | 61 | Binary and Indexed Amalgamated Sums of Representations |
| `Defs/Admissible` | 29 | Fréchet--Stein Algebras, Coadmissible Modules, and Admissible Locally Analytic Representations |
| `Defs/OppositeBorel` | 31 | Opposite Borel Subgroups, Levi Decomposition, and Weyl Conjugation on `GL₂` |
| `PrincipalSeries` | 81 | Additive Character Extensions, Parabolic Coinduction, and Unipotent Torus Representations |

### $\mathrm{GL}_2(K)$-Actions, Directional $\mathfrak{gl}_2(E)$-Actions, and Structure Equivalences

`PaperLib.RepresentationTheory.LocallyAnalytic.AlgebraicWeight.Action` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LocallyAnalytic/AlgebraicWeight/Action.lean) · 35 public theorems · 16 definitions · 648 lines

Flags: 1 formalization caveat

For commutative rings `K` and `E` and ring homomorphisms `emb : ι → (K →+* E)`, this module equips the multi-homogeneous polynomial submodules `Representation.algWeightSubmodule E (↑S) h` with:

- the transposed $\mathrm{GL}_2(K)$-action `Representation.algWeightRep` and its directional $\mathfrak{gl}_2(E)$-Lie algebra actions `Representation.algWeightLieHom`,
- twisted locally algebraic representations `Representation.locallyAlgWeightRep` and algebraic torus characters `Representation.lowerAlgTorusChar`, `Representation.upperAlgTorusChar`, `Representation.twistedLowerAlgTorusChar`, and `Representation.twistedUpperAlgTorusChar`,
- the zero-weight trivialization `Representation.algWeightZeroEquiv`, the disjoint tensor product equivalence `Representation.algWeightDisjointTensorEquiv`, and the determinant weight-shift equivalences `Representation.algWeightShiftEquiv` and `Representation.algWeightOfHTShiftEquiv`.

**Main declarations**

- `Representation.gl2MvPolyAlgHom`, `Representation.algWeightRep`
- `Representation.gl2MvPolyDeriv`, `Representation.algWeightLieHom`, `Representation.algWeightLieHom_of_notMem`, `Representation.algWeightLieHom_comm`
- `Representation.locallyAlgWeightRep`, `Representation.locallyAlgWeightCharTwistEquiv`
- `Representation.lowerAlgTorusChar`, `Representation.upperAlgTorusChar`, `Representation.twistedLowerAlgTorusChar`, `Representation.twistedUpperAlgTorusChar`, `Representation.lowerAlgTorusChar_comp_swap`, `Representation.twistedLowerAlgTorusChar_comp_swap`
- `Representation.algWeightZeroEquiv`, `Representation.algWeightDisjointTensorEquiv`, `Representation.algWeightShiftEquiv`, `Representation.algWeightOfHTShiftEquiv`

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL_2*; [Orlik & Strauch 2014](https://doi.org/10.1090/s0894-0347-2014-00803-1), *On Jordan-Hölder series of some locally analytic representations*


### Multi-Homogeneous Algebraic Weight Polynomial Submodules

`PaperLib.RepresentationTheory.LocallyAnalytic.AlgebraicWeight.Submodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LocallyAnalytic/AlgebraicWeight/Submodule.lean) · 14 public theorems · 8 definitions · 469 lines

For a commutative ring `E`, an integral torus weight `h : (ι → ℤ) × (ι → ℤ)`, and a subset `S : Set ι`, this module constructs the multi-homogeneous polynomial submodule `Representation.algWeightSubmodule E S h` inside `MvPolynomial (ι × Fin 2) E`, establishes its membership, diagonal-shift, and linear-substitution stability APIs, and constructs the canonical `E`-linear disjoint tensor product equivalence `Representation.algWeightSubmoduleDisjointEquiv`.

**Main declarations**

- `Representation.algWeightSubmodule`, `Representation.algWeightSubmodule_def`, `Representation.mem_algWeightSubmodule_iff`
- `Representation.degree_eq_of_mem_algWeightSubmodule_of_mem`, `Representation.degree_eq_zero_of_mem_algWeightSubmodule_of_notMem`, `Representation.apply_eq_zero_of_mem_algWeightSubmodule_of_notMem`
- `Representation.monomial_mem_algWeightSubmodule`, `Representation.mul_mem_algWeightSubmodule_union`, `Representation.prod_X_pow_mem_algWeightSubmodule`, `Representation.aeval_linear_mem_algWeightSubmodule`
- `Representation.algWeightSubmodule_diagWeightShift`, `Representation.algWeightSubmodule_algWeightOfHT_diagWeightShift`
- `Representation.algWeightSubmoduleDisjointEquiv`, `Representation.algWeightSubmoduleDisjointEquiv_tmul_coe`

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL_2*


### Integral Torus Weights, Hodge--Tate Translation, Companion Reflections, and Determinant Characters

`PaperLib.RepresentationTheory.LocallyAnalytic.AlgebraicWeight.Weight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LocallyAnalytic/AlgebraicWeight/Weight.lean) · 38 public theorems · 7 definitions · 271 lines

Flags: 1 formalization caveat

For commutative rings `K` and `E` and ring homomorphisms `emb : ι → (K →+* E)`, this module develops the combinatorial weight layer for multi-embedding algebraic weight representations of $\mathrm{GL}_2(K)$:

- dominant integral torus weights (`Representation.IsDominantWeightOn`) and regular Hodge--Tate weight profiles (`Representation.IsRegularHTWeightOn`) supported on `S ⊆ ι`,
- the Hodge--Tate to algebraic weight translation (`Representation.algWeightOfHT`) and diagonal weight shifts (`Representation.diagWeightShift`),
- companion reflections (`Representation.companionWeightRefl`) and companion algebraic weight shifts (`Representation.companionAlgWeightShift`), and
- multi-embedding determinant characters $\det^{m_S} : \mathrm{GL}_2(K) \to E^\times$ (`Representation.algDetChar`).

**Main declarations**

- `Representation.IsDominantWeightOn`, `Representation.IsRegularHTWeightOn`, `Representation.algWeightOfHT`, `Representation.isDominantWeightOn_algWeightOfHT_iff`
- `Representation.diagWeightShift`, `Representation.companionWeightRefl`, `Representation.companionAlgWeightShift`, `Representation.algWeightOfHT_companionWeightRefl`
- `Representation.algDetChar`, `Representation.algDetChar_union`

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Emerton 2006](https://doi.org/10.4310/pamq.2006.v2.n2.a1), *A Local-Global Compatibility Conjecture in the p-adic Langlands Programme for GL2/Q*; [Orlik & Strauch 2014](https://doi.org/10.1090/s0894-0347-2014-00803-1), *On Jordan-Hölder series of some locally analytic representations*


### Binary and Indexed Amalgamated Sums of Representations

`PaperLib.RepresentationTheory.LocallyAnalytic.AmalgamatedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LocallyAnalytic/AmalgamatedSum.lean) · 61 public theorems · 19 definitions · 919 lines

This module develops binary amalgamated sums (pushouts) $W_1 \oplus_V W_2$, indexed amalgamated sums (wide pushouts) $\bigoplus_{j \in \iota, V} W_j$, short exact sequences of $G$-intertwining maps, and the five-lemma wide pushout extension equivalence for $E$-linear monoid representations.

**Main declarations**

- `Representation.amalgRelSubmodule`, `Representation.AmalgamatedSum`, `Representation.amalgamatedSum`, `Representation.amalgamatedInl`, `Representation.amalgamatedInr`, `Representation.amalgamatedDesc`, `Representation.amalgamatedCokernelEquiv`: binary pushout $W_1 \oplus_V W_2$, cocone descent, and $(W_1 \oplus_V W_2) / \mathrm{im}(\mathrm{inl}) \simeq_{E[G]} W_2 / \mathrm{im}(i_2)$.
- `Representation.directSumSumLinearMap`, `Representation.indexedAmalgRelSubmodule`, `Representation.IndexedAmalgamatedSum`, `Representation.indexedAmalgamatedSum`, `Representation.indexedAmalgamatedInl`, `Representation.indexedAmalgamatedDesc`, `Representation.indexedAmalgamatedCokernelEquiv`: summation map $\Sigma_V$, wide pushout $\bigoplus_{j \in \iota, V} W_j$, cocone descent, and cokernel direct-sum isomorphism.
- `Representation.IntertwiningMap.IsShortExact`, `Representation.indexedAmalgamatedExtensionEquiv`, `Representation.IntertwiningMap.exists_nontrivial_isShortExact`, `Representation.IntertwiningMap.exists_nontrivial_not_isShortExact`: short exact intertwining sequences, five-lemma extension isomorphism, and unipotent shear witnesses on $E \times E$.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Fréchet--Stein Algebras, Coadmissible Modules, and Admissible Locally Analytic Representations

`PaperLib.RepresentationTheory.LocallyAnalytic.Defs.Admissible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LocallyAnalytic/Defs/Admissible.lean) · 29 public theorems · 19 definitions · 772 lines

This module develops the algebraic and functional-analytic foundations of Schneider--Teitelbaum admissibility for locally analytic representations over non-archimedean normed fields:

1. **Noncommutative extension of scalars and right flatness**: `PaperLib.LocallyAnalytic.ExtScalars`, `PaperLib.LocallyAnalytic.IsScalarExtension`, and `PaperLib.LocallyAnalytic.RightFlat` define the base-change functor $S \otimes_R -$ for arbitrary (possibly noncommutative) ring homomorphisms $\varphi : R \to+* S$, its universal property, finite-generation preservation, and right flatness of $\varphi$.
2. **Fréchet--Stein algebras**: `PaperLib.LocallyAnalytic.FrechetSteinAlgebra` packages a topological $K$-algebra $A$ as a projective limit of left Noetherian Banach $K$-algebras $(A_n)_{n \in \mathbb{N}}$ along continuous, right-flat transition homomorphisms $A_{n+1} \to A_n$, together with the constant construction `PaperLib.LocallyAnalytic.FrechetSteinAlgebra.ofNoetherian` for any left Noetherian Banach $K$-algebra.
3. **Coherent sheaves and coadmissible modules**: `PaperLib.LocallyAnalytic.CoherentSheaf` and `PaperLib.LocallyAnalytic.IsCoadmissible` define coherent sheaves of finitely generated stage modules $(M_n)_{n \in \mathbb{N}}$ with scalar-extension transitions $A_n \otimes_{A_{n+1}} M_{n+1} \xrightarrow{\sim} M_n$ and coadmissible $A$-modules $M \simeq_A \varprojlim_n M_n$, proving isomorphism invariance and coadmissibility of finitely generated modules over Noetherian Banach algebras.
4. **Admissible locally analytic representations**: `PaperLib.LocallyAnalytic.DualActionCompatible` and `PaperLib.LocallyAnalytic.IsAdmissibleRep` formalize Schneider--Teitelbaum admissibility of a $K$-linear $G$-representation $\rho$ via coadmissibility of its strong topological dual $V'_b$ over a Fréchet--Stein distribution algebra $D$, with transfer along equivariant continuous linear equivalences and finite-dimensional admissibility over Noetherian Banach algebras.

**Main declarations**

- `PaperLib.LocallyAnalytic.ExtScalars`, `PaperLib.LocallyAnalytic.IsScalarExtension`, `PaperLib.LocallyAnalytic.RightFlat`
- `PaperLib.LocallyAnalytic.FrechetSteinAlgebra`, `PaperLib.LocallyAnalytic.FrechetSteinAlgebra.ofNoetherian`
- `PaperLib.LocallyAnalytic.CoherentSheaf`, `PaperLib.LocallyAnalytic.IsCoadmissible`, `PaperLib.LocallyAnalytic.IsCoadmissible.of_equiv`, `PaperLib.LocallyAnalytic.isCoadmissible_of_finite_ofNoetherian`
- `PaperLib.LocallyAnalytic.DualActionCompatible`, `PaperLib.LocallyAnalytic.IsAdmissibleRep`, `PaperLib.LocallyAnalytic.IsAdmissibleRep.of_continuousLinearEquiv`, `PaperLib.LocallyAnalytic.isAdmissibleRep_of_finite_ofNoetherian`

**Sources**: [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL_2*; [Emerton 2017](https://doi.org/10.1090/memo/1175), *Locally analytic vectors in representations of locally p-adic analytic groups*


### Opposite Borel Subgroups, Levi Decomposition, and Weyl Conjugation on `GL₂`

`PaperLib.RepresentationTheory.LocallyAnalytic.Defs.OppositeBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LocallyAnalytic/Defs/OppositeBorel.lean) · 31 public theorems · 10 definitions · 324 lines

This module constructs opposite (lower-triangular) Borel subgroups, unipotent radical subgroups, Levi projections, Weyl conjugation isomorphisms on `GL (Fin 2) K`, and the upper Borel Lie subalgebra inside `M₂(E)`:

1. **Opposite Borel subgroup and Levi decomposition**: building on Layer 2's `TauCeti.GL2Borel K` and `TauCeti.GL2WeylElement K`, we construct `Matrix.GeneralLinearGroup.oppBorel K`, `Matrix.GeneralLinearGroup.oppBorelMk`, `Matrix.GeneralLinearGroup.oppBorelDiag`, `Matrix.GeneralLinearGroup.oppBorelTorusHom`, `Matrix.GeneralLinearGroup.oppUnipotentHom`, `Matrix.GeneralLinearGroup.oppUnipotentSubgroup K`, `Matrix.GeneralLinearGroup.upperUnipotentSubgroup K`, and the Levi decomposition `Matrix.GeneralLinearGroup.eq_oppBorelTorusHom_mul_oppUnipotentHom`.
2. **Weyl conjugation and upper Borel Lie subalgebra**: constructs the Weyl conjugation group isomorphism `Matrix.GeneralLinearGroup.oppBorelWeylEquiv : oppBorel K ≃* TauCeti.GL2Borel K`, proves it intertwines the diagonal projections via `Prod.swap`, and defines the upper Borel Lie subalgebra `Matrix.upperBorelLieSubalgebra E`.

**Main declarations**

- `Matrix.GeneralLinearGroup.oppBorel`, `Matrix.GeneralLinearGroup.oppBorelMk`, `Matrix.GeneralLinearGroup.oppBorelDiag`, `Matrix.GeneralLinearGroup.oppBorelTorusHom`, `Matrix.GeneralLinearGroup.oppUnipotentHom`, `Matrix.GeneralLinearGroup.oppUnipotentSubgroup`, `Matrix.GeneralLinearGroup.upperUnipotentSubgroup`, `Matrix.GeneralLinearGroup.oppBorelWeylEquiv`, `Matrix.upperBorelLieSubalgebra`.

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Additive Character Extensions, Parabolic Coinduction, and Unipotent Torus Representations

`PaperLib.RepresentationTheory.LocallyAnalytic.PrincipalSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/LocallyAnalytic/PrincipalSeries.lean) · 81 public theorems · 27 definitions · 1,073 lines

This module develops branched and combined $\mathcal{L}$-invariant additive characters, rank-two and multi-directional additive character extensions of linear characters, algebraic parabolic coinduction of these extensions from a subgroup $P \le G$, and unipotent and $\chi$-twisted $\mathcal{L}$-invariant representations of the split rank-two torus $R^\times \times R^\times$.

**Main declarations**

- `Representation.branchedLogAddChar`, `Representation.combinedLogAddChar`: branched and combined $\mathcal{L}$-invariant additive characters `Additive K →+ E`.
- `Representation.addCharExtRep`, `Representation.addCharExtInl`, `Representation.addCharExtPrj`, `Representation.isShortExact_addCharExt`, `Representation.exists_retraction_addCharExtInl_iff`: rank-two additive character extension $E_{\chi, \psi}$, its short exact sequence, and the splitting criterion $E_{\chi, \psi}$ splits iff $\psi = 0$.
- `Representation.multiAddCharExtRep`, `Representation.multiAddCharExtInl`, `Representation.multiAddCharExtPrj`, `Representation.multiAddCharExtDirInl`, `Representation.isShortExact_multiAddCharExt`, `Representation.multiAddCharExtTwistEquiv`, `Representation.multiAddCharExtSingletonEquiv`: multi-directional additive character extension $E_{\chi, (\psi_\tau)_{\tau \in S}}$ on $E \times \bigoplus_{\tau \in S} E$, short exactness, character-twist tensor equivalence, and singleton specialization.
- `Representation.coindAddCharExtInl`, `Representation.coindAddCharExtPrj`, `Representation.coindMultiAddCharExtInl`, `Representation.coindMultiAddCharExtPrj`, `Representation.coindAddCharExtInl_injective`, `Representation.ker_coindAddCharExtPrj_eq_range`, `Representation.coindMultiAddCharExtInl_injective`, `Representation.ker_coindMultiAddCharExtPrj_eq_range`: parabolically coinduced maps and their left exactness.
- `Representation.torusRootRatioHom`, `Representation.torusBranchedLogAddChar`, `Representation.unipotentLInvTorusRep`, `Representation.twistedLInvTorusRep`, `Representation.singleLInvTorusRep`, `Representation.twistedLInvTorusRepEquiv`, `Representation.unipotentLInvTorusSingletonEquiv`: $\mathcal{L}$-invariant torus representations $\psi(\underline{\mathcal{L}}_S)$, $\chi \otimes_E \psi(\underline{\mathcal{L}}_S)$, and $\psi(\mathcal{L}_\sigma)$ on $R^\times \times R^\times$.
- `Representation.multiAddCharExtAmalgamatedEquiv`, `Representation.twistedLInvTorusAmalgamatedEquiv`, `Representation.exists_two_card_nonsplit_amalgamatedPushout`: amalgamated pushout isomorphisms $\bigoplus_{\tau \in S, \chi} E_{\chi, \psi_\tau} \simeq_{E[M]} E_{\chi, (\psi_\tau)}$ and two-directional non-split pushout witnesses over any nontrivial commutative ring $E$.

**Sources**: [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Emerton 2006](https://doi.org/10.4310/pamq.2006.v2.n2.a1), *A Local-Global Compatibility Conjecture in the p-adic Langlands Programme for GL2/Q*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL_2*; [Jones 2011](https://doi.org/10.1016/j.jnt.2011.02.010), *An analogue of the BGG resolution for locally analytic principal series*


