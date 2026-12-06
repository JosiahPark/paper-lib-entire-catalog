# Brauer Block

Area `PaperLib.RepresentationTheory.BrauerBlock` of DeepMind's PaperLib: 29 modules, 895 public theorems, 194 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockDefectCover` | 24 | Normal-Subgroup Block Orbit Sums and Defect Groups Across Coprime Index |
| `BlockDimension` | 26 | Block Algebra Dimension Formula and Holm--Willems Inequality for $p$-Length at Most One |
| `BlockKernel` | 40 | Modular Block Kernels and Central-Norm Corner Algebras |
| `BlockTwist` | 77 | Linear Character Twisting of Modular Blocks and Principal-Block Twist Equivalence |
| `BrauerBiorthogonality` | 16 | Brauer Character Biorthogonality, Cartan Inner Products, and Brauer--Nesbitt Injectivity |
| `BrauerCharacter` | 52 | Cyclic-Lift Brauer Characters and Projective Characters |
| `BrauerFixedPoint` | 19 | Cyclic Brauer Fixed-Point Averages, Witt Modular Realization, and Finite-Field Descent |
| `BrauerHomomorphism` | 55 | The Brauer Homomorphism, $p$-Singular Class Ideals, and Sylow Centralizers |
| `BrauerPair` | 35 | Brauer Subpairs, Alperin--Broué Inclusion, and Maximal Defect Pairs |
| `BrauerThirdMain` | 5 | Brauer's Third Main Theorem and Principal Block Defect Groups |
| `BrauerTreeDerived/DerivedEquivalence` | 3 | Induction on Tree Distance and Proof of Rickard's Brauer Tree Theorem |
| `BrauerTreeDerived/LeafSlide` | 43 | Kauer Leaf-Slide Combinatorics and Tree-Distance Descent on Brauer Trees |
| `BrauerTreeDerived/SlideEnd` | 2 | Surjectivity, Endomorphism Algebra Isomorphism, and Derived Morita Equivalence for Leaf-Slide |
| `BrauerTreeDerived/SlideHom` | 46 | Path-Algebra Lift into the Leaf-Slide Tilting Endomorphism Ring |
| `BrauerTreeDerived/SlideInj` | 6 | Injectivity of the Leaf-Slide Endomorphism Algebra Homomorphism |
| `BrauerTreeDerived/SlideRel` | 18 | Special-Cycle and Monomial Relation Vanishing for the Leaf-Slide Homomorphism |
| `BrauerTreeDerived/SlideTilting` | 31 | Kauer Leaf-Slide Two-Term Tilting Complex |
| `BrauerTreeDerived/StarTree` | 10 | Configuration Equivalences and Canonical Star Brauer Trees |
| `CoprimeRadical` | 20 | Characteristic-Zero Character Kernels and Villamayor's Coprime-Index Radical Theorem |
| `DefectGroup` | 60 | Defect Groups of Central and Block Idempotents |
| `HenselianLift` | 56 | Central Reduction, Henselian Block Lifting, Block Membership, and the Principal Block |
| `LinearBrauerTwist` | 62 | Linear Brauer Characters, Henselian Character Lifting, and Projective Cover Twisting |
| `OrdinaryBlockKernel` | 47 | Split Block Expansions, Block Orthogonality, Cartan Indecomposability, and Ordinary Block Kernels |
| `PNilpotentBlock` | 10 | Blocks and Projective Cover Dimensions of Finite $p$-Nilpotent Groups |
| `PNilpotentClifford` | 29 | Clifford Extensions, Orbit Block Idempotents, and Simple Modules Over Normal $p'$-Subgroups |
| `PrincipalBlockNilpotent` | 14 | Principal-Block $p$-Nilpotency and Global Linear Brauer Degrees |
| `SchurGroupAlgebra` | 34 | Schur-Split Group Algebras, Character Orthonormality, and Split Block Idempotents |
| `SchurSplit` | 23 | Schur-Split Algebras, Abelian Character Duality, and Central Base Change |
| `SubpairFusion` | 32 | Block Fusion Systems, Brauer Third Main Identification, and the Block-Exoticity Conjecture |

### Normal-Subgroup Block Orbit Sums and Defect Groups Across Coprime Index

`PaperLib.RepresentationTheory.BrauerBlock.BlockDefectCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BlockDefectCover.lean) · 24 public theorems · 9 definitions · 1,201 lines

For a field $F$ and normal subgroup $N \trianglelefteq G$ of a finite group $G$, summing each $G$-conjugation orbit of $\mathrm{Bl}(N)$ gives complete orthogonal central idempotents `MonoidAlgebra.conjOrbitSum (MonoidAlgebra.mapDomain N.subtype e)` of $F[G]$, so each $b \in \mathrm{Bl}(G)$ covers a unique $G$-orbit of $\mathrm{Bl}(N)$ ($b e_{\mathcal{O}} = b$). Via $(G \times G)$-bimodule retraction into $\mathrm{Ind}_{\Delta(D_B)}^{G \times G}(F)$, local coset-twisted $F[N \times N]$-summands, Krull--Schmidt retraction, and Rosenberg's lemma, we prove $|D_e| \le |D_B|$ unconditionally, and $D_B =_G D_e$ ($|D_B| = |D_e|$) when `IsUnit (N.index : F)`.

**Main declarations**

- `MonoidAlgebra.conjOrbitSum`, `MonoidAlgebra.conjOrbitSum_mem_center`, `MonoidAlgebra.conjOrbitSum_eq_subgroupRelativeTraceMap`: $G$-orbit sums and stabilizer traces.
- `MonoidAlgebra.exists_completeOrthogonalIdempotents_conjOrbitSum`, `MonoidAlgebra.exists_isBlockIdempotent_mul_conjOrbitSum_eq`, `MonoidAlgebra.conjOrbitSum_eq_of_mul_conjOrbitSum_eq`: block orbit partition and covering.
- `MonoidAlgebra.natCard_defectGroup_le_of_mul_conjOrbitSum_eq`, `MonoidAlgebra.isDefectGroup_map_subtype_of_isUnit_index`, `MonoidAlgebra.isDefectGroup_map_subtype_of_not_dvd_index`, `MonoidAlgebra.natCard_defectGroup_eq_of_not_dvd_index`, `MonoidAlgebra.defectGroup_alternating_perm_fin_three_and_cyclic_two`: defect equality & witness.

**Literature-linked results**

- *theorem, exact match* — Defines the G-conjugacy orbit sum in the center of k[G] built from a central block idempotent of a normal subgroup. (1 declaration; Navarro 1998; Feit 1982; Alperin 1986)
- *theorem, exact match* — Proves Fong-Reynolds/normal-covering defect group bounds and equality when the index [G : N] is coprime to char(F). (6 declarations; Navarro 1998; Feit 1982; Green 1968)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Green 1968](https://doi.org/10.1007/bf01111026), *Some remarks on defect groups*


### Block Algebra Dimension Formula and Holm--Willems Inequality for $p$-Length at Most One

`PaperLib.RepresentationTheory.BrauerBlock.BlockDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BlockDimension.lean) · 26 public theorems · 5 definitions · 955 lines

For a finite group $G$ of $p$-length at most $1$ over a field $F$ of characteristic $p$ with `Algebra.IsSchurSplit F F[G]`: (1) $O_{p',p}(G)$ is $p$-nilpotent of $p'$-index; (2) projective covers $P \to S$ in $b \in \mathrm{Bl}(G)$ satisfy $\dim_F P = |D| \dim_F S$; (3) $\dim_F(b F[G]) = |D| \sum_{S \in \mathrm{IBr}(b)} (\dim_F S)^2$; and (4) Holm--Willems holds with equality iff $|\mathrm{IBr}(b)| = 1$, witnessed on $\mathrm{Sym}(3)$ across $p = 2$ and $p = 3$.

**Main declarations**

- `Group.isPNilpotent_upperPSeries_two`, `Subgroup.not_dvd_index_upperPSeries_two_of_isPLengthAtMostOne`: $O_{p',p}(G)$ properties.
- `MonoidAlgebra.finrank_projectiveCover_eq_of_isPLengthAtMostOne`, `MonoidAlgebra.finrank_span_singleton_eq_of_isPLengthAtMostOne`, `MonoidAlgebra.finrank_span_div_card_eq_sum_brauerCharacter_sq`: projective & block dimensions.
- `MonoidAlgebra.finrank_span_le_card_belongsToBlock_mul_of_isPLengthAtMostOne`, `MonoidAlgebra.finrank_span_eq_card_belongsToBlock_mul_iff`, `MonoidAlgebra.holm_willems_perm_fin_three_char_two_and_three`: Holm--Willems inequality.

**Literature-linked results**

- *theorem, exact match* — Defines the corner-subalgebra identification with projective-cover spans inside the block algebra F[G]b. (1 declaration; Navarro 1998; Feit 1982)
- *theorem, broader than source* — Proves the normalized block dimension identity via Brauer character degrees and the dim(B) &lt;= l(B) |D| (sum varphi(1)^2 &lt;= l(B)) upper bound and equality criterion for groups of p-length &lt;= 1. (5 declarations; Navarro 1998; Feit 1982; Linckelmann 2018)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*


### Modular Block Kernels and Central-Norm Corner Algebras

`PaperLib.RepresentationTheory.BrauerBlock.BlockKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BlockKernel.lean) · 40 public theorems · 3 definitions · 882 lines

For a finite group $G$ and prime $p$, this module defines the modular (Brauer) block kernel $\mathrm{Ker}(B^*) = \bigcap_{\varphi \in \mathrm{IBr}(B)} \ker(V_\varphi)$, identifies the global modular kernel $\bigcap_{\varphi \in \mathrm{IBr}(G)} \ker(V_\varphi)$ with $O_p(G)$, proves Brauer's block kernel quotient theorem $\mathrm{Ker}(B^*) / \mathrm{Ker}(B) = O_p(G / \mathrm{Ker}(B))$ over a characteristic-zero $p$-modular system, constructs the central-norm idempotent $e_N = |N|^{-1} \sum_{x \in N} x \in F[G]$ and corner algebra equivalence $e_N F[G] e_N \simeq_F F[G / N]$ for $N \trianglelefteq G$ with $p \nmid |N|$, and provides `[Nontrivial]` separation witnesses on $\mathrm{Multiplicative}(\mathbb{Z}/2\mathbb{Z})$ at $p = 2$ and $p = 3$.

**Main declarations**

- `Subgroup.piCore_singleton_eq_pCore`, `Representation.ofModule_apply_eq_one_iff`, `Representation.mem_ker_ofModule_iff`, `MonoidAlgebra.belongsToBlock_one`, `MonoidAlgebra.normal_isPGroup_le_ker_ofModule`, `MonoidAlgebra.quotientLift_isIrreducible`, `MonoidAlgebra.comap_pCore_le_ker_ofModule_of_le`.
- `MonoidAlgebra.brauerBlockKernel`, `MonoidAlgebra.brauerBlockKernel_one_eq_pCore`, `MonoidAlgebra.mem_brauerBlockKernel_iff_forall_isSimpleModule`, `MonoidAlgebra.brauerBlockKernel_eq_iInf_ker_of_isExhaustiveSimpleFamily`, `MonoidAlgebra.exists_pow_p_mem_leftMulStabilizer_of_mem_brauerBlockKernel`, `MonoidAlgebra.iInf_ker_of_isExhaustiveSimpleFamily_eq_pCore`.
- `MonoidAlgebra.ordinaryBlockKernel_le_brauerBlockKernel`, `TauCeti.brauerCharacter_apply_eq_apply_one_of_mem_ker`, `MonoidAlgebra.map_brauerBlockKernel_eq_piCore`, `MonoidAlgebra.brauerBlockKernel_eq_comap_piCore`.
- `MonoidAlgebra.normCentralIdempotent`, `MonoidAlgebra.single_mul_normCentralIdempotent`, `MonoidAlgebra.normCentralIdempotent_mem_centralIdempotents_and_augmentation`, `MonoidAlgebra.mapDomainAlgHom_normCentralIdempotent`, `MonoidAlgebra.eq_zero_of_mul_normCentralIdempotent_of_mapDomainAlgHom_eq_zero`, `MonoidAlgebra.normCentralIdempotentCornerAlgEquiv`, `MonoidAlgebra.brauerBlockKernel_and_normCentralIdempotent_cyclicTwo_witness`.

**Literature-linked results**

- *theorem, exact match* — Defines the kernel of a modular block and the central norm idempotent corner algebra for a finite normal p'-subgroup. (3 declarations; Navarro 1998; Brauer 1959)
- *theorem, exact match* — Proves Brauer's theorem identifying the kernel of the principal modular block with O_{p'}(G) and the corner algebra isomorphism with F[G/N]. (5 declarations; Navarro 1998; Feit 1982; Brauer 1959)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Brauer 1959](https://doi.org/10.1007/bf01162934), *Zur Darstellungstheorie der Gruppen endlicher Ordnung. II*


### Linear Character Twisting of Modular Blocks and Principal-Block Twist Equivalence

`PaperLib.RepresentationTheory.BrauerBlock.BlockTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BlockTwist.lean) · 77 public theorems · 15 definitions · 1,026 lines

For $\chi : G \to^* k^\times$, $\tau_\chi = \mathrm{charTwist}(\chi^{-1})$ intertwines module twisting with `MonoidAlgebra.BelongsToBlock`, preserves centers and block idempotents, and induces actions of $G \to^* k^\times$ and `TauCeti.LinearBrauerChar` on blocks. Over $(K, R, F)$, `MonoidAlgebra.centralLift` commutes with twisting, character permutations yield $\mathrm{IBr}$ and $\mathrm{Irr}$ block bijections preserving projective characters, pairings, and Cartan/decomposition matrices, and any block containing a degree-$1$ character equals $\lambda \cdot B_0 \simeq B_0$.

**Main declarations**

- `MonoidAlgebra.blockTwist`, `MonoidAlgebra.instMulActionBlockIdempotent`, `TauCeti.LinearBrauerChar.instMulActionBlockIdempotent`, `MonoidAlgebra.blockTwistCornerAlgEquiv`, `MonoidAlgebra.centralLift_blockTwist`, `TauCeti.smulBlockSimpleIndexEquiv`, `TauCeti.cartanMatrix_smulSimpleIndexEquiv`, `TauCeti.smulBlockOrdinaryIndexEquiv`, `TauCeti.decompositionMatrix_smulOrdinaryIndexEquiv_smulSimpleIndexEquiv`
- `TauCeti.exists_isBlockIdempotent_forall_brauerCharacter_one_eq_one_iff`, `TauCeti.exists_isBlockIdempotent_forall_ordinary_character_one_eq_one_iff`, `TauCeti.triadic_cyclicTwo_blockTwist_principalBlockIdempotent_witness`

**Literature-linked results**

- *theorem, exact match* — Defines linear character twisting on block idempotents, corner algebras, simple module indices, and ordinary character indices. (4 declarations; Navarro 1998; Linckelmann 2018)
- *theorem, exact match* — Proves decomposition-matrix invariance under linear Brauer character twists and characterizes blocks whose irreducible Brauer or ordinary characters all have degree 1 as linear twists of the principal block. (5 declarations; Navarro 1998; Feit 1982; Brauer 1959)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Brauer 1959](https://doi.org/10.1007/bf01162934), *Zur Darstellungstheorie der Gruppen endlicher Ordnung. II*


### Brauer Character Biorthogonality, Cartan Inner Products, and Brauer--Nesbitt Injectivity

`PaperLib.RepresentationTheory.BrauerBlock.BrauerBiorthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerBiorthogonality.lean) · 16 public theorems · 0 definitions · 824 lines

Over an $\mathfrak{m}_R$-adically complete discrete valuation ring $R$ with characteristic-zero fraction field $K$ and residue field $F \simeq R / \mathfrak{m}_R$ of prime characteristic $p$, this module establishes the inner-product, biorthogonality, linear-independence, and isomorphism detection theorems linking modular Brauer characters $\varphi_i : G^0 \to K$ and projective characters $\Phi_i : G \to K$:

1. **Ordinary and modular expansions of projective characters**: $\Phi_i = \sum_r E_{r, i}\,\chi_r$ over arbitrary fields, $\Phi_i = \sum_r d_{r, i}\,\chi_r$ when $K[G]$ and $F[G]$ are Schur-split, and $\Phi_j|_{G^0} = \sum_i C_{i, j}\,\varphi_i$.
2. **Cartan inner products and $G^0$-biorthogonality**: both general endomorphism-scaled identities $(\Phi_i, \Phi_j)_G = (\Phi_i, \Phi_j)_{G^0} = (\dim_F \mathrm{End}_{F[G]}(S_i))\,C_{i, j}$ and $(\varphi_i, \Phi_j)_{G^0} = \delta_{i, j}\,\dim_F \mathrm{End}_{F[G]}(S_i)$ without splitting assumptions, and their Schur-split specializations $(\Phi_i, \Phi_j)_G = (\Phi_i, \Phi_j)_{G^0} = C_{i, j}$ and $(\varphi_i, \Phi_j)_{G^0} = \delta_{i, j}$.
3. **Unconditional linear independence and Brauer--Nesbitt simple-module injectivity**: without any Schur-splitting assumption on $K[G]$ or $F[G]$, pairwise nonisomorphic simple $F[G]$-modules have $K$-linearly independent Brauer characters on $G^0$, `TauCeti.brauerCharacterK0` is injective on $G_0(F[G])$, and any two simple $F[G]$-modules are $F[G]$-linearly isomorphic if and only if their Brauer characters agree on $G^0$.

**Main declarations**

- `TauCeti.projectiveModuleCharacter_eq_sum_brauerLiftMatrix_mul_character`, `TauCeti.brauerLiftMatrix_eq_decompositionMatrix_of_isSchurSplit`, `TauCeti.projectiveModuleCharacter_eq_sum_decompositionMatrix_mul_character`, `TauCeti.projectiveModuleCharacter_apply_pRegular_eq_sum_cartanMatrix_mul_brauerCharacter`
- `TauCeti.sum_projectiveModuleCharacter_mul_inv_eq_finrank_end_mul_cartanMatrix`, `TauCeti.pRegularPairing_projectiveModuleCharacter_eq_finrank_end_mul_cartanMatrix`, `TauCeti.sum_projectiveModuleCharacter_mul_inv_eq_cartanMatrix`, `TauCeti.pRegularPairing_projectiveModuleCharacter_eq_cartanMatrix`
- `TauCeti.pRegularPairing_brauerCharacter_projectiveModuleCharacter_eq_ite_finrank_end`, `TauCeti.pRegularPairing_brauerCharacter_projectiveModuleCharacter`, `TauCeti.pRegularPairing_projectiveModuleCharacter_brauerCharacter`
- `TauCeti.linearIndependent_brauerCharacter`, `TauCeti.brauerCharacterK0_injective`, `TauCeti.brauerCharacter_congr`, `TauCeti.nonempty_linearEquiv_iff_brauerCharacter_eq`
- `TauCeti.dyadic_cyclicTwo_biorthogonality_witness`

**Literature-linked results**

- *theorem, exact match* — Proves Brauer reciprocity, Cartan inner product identities, Brauer-character/PIM biorthogonality, and Brauer-Nesbitt module classification. (7 declarations; Navarro 1998; Curtis & Reiner 1981; Brauer 1955)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Brauer 1955](https://doi.org/10.1007/bf01187950), *Zur Darstellungstheorie der Gruppen endlicher Ordnung*


### Cyclic-Lift Brauer Characters and Projective Characters

`PaperLib.RepresentationTheory.BrauerBlock.BrauerCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerCharacter.lean) · 52 public theorems · 12 definitions · 1,008 lines

Over a $p$-modular system $(K, R, F)$ consisting of an $\mathfrak{m}_R$-adically complete discrete valuation ring $R$ with fraction field $K$ and residue field $F \simeq R / \mathfrak{m}_R$ of prime characteristic $p$, this module develops $K$-valued Brauer characters on the $p$-regular locus $G^0$ and projective characters on $G$ via Brauer's cyclic projective lift without Schur splitting or auxiliary complex embeddings.

**Main declarations**

- `MonoidAlgebra.pRegularSet`, `MonoidAlgebra.pRegularFinset`, `MonoidAlgebra.pRegularPairing`
- `TauCeti.groupAlgebraCharacterK0`, `TauCeti.brauerCharacterK0`, `TauCeti.brauerCharacter`, `TauCeti.projectiveModuleCharacterK0`, `TauCeti.projectiveModuleCharacter`
- `TauCeti.character_eq_sum_decompositionMatrix_mul_brauerCharacter`, `TauCeti.character_fdRep_eq_sum_brauerCharacter`, `TauCeti.brauerCharacter_tensor_fdRep`, `TauCeti.brauerCharacter_dual_fdRep`, `TauCeti.projectiveModuleCharacterK0_apply_of_not_isPRegularElem`, `TauCeti.projectiveModuleCharacter_apply_of_not_isPRegularElem`, `TauCeti.sum_projectiveModuleCharacter_mul_inv_eq_pRegularPairing`, `TauCeti.dyadic_cyclicTwo_projectiveModuleCharacter_witness`

**Literature-linked results**

- *theorem, exact match* — Defines p-regular group elements, the p-regular class pairing, and Brauer and projective indecomposable characters over a p-modular system. (5 declarations; Navarro 1998; Curtis & Reiner 1981; Brauer 1955)
- *theorem, exact match* — Proves the decomposition-matrix expansion of ordinary characters on p-regular elements, tensor/dual compatibility, and vanishing of projective characters on p-singular elements. (5 declarations; Navarro 1998; Curtis & Reiner 1981; Serre 1977)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Brauer 1955](https://doi.org/10.1007/bf01187950), *Zur Darstellungstheorie der Gruppen endlicher Ordnung*


### Cyclic Brauer Fixed-Point Averages, Witt Modular Realization, and Finite-Field Descent

`PaperLib.RepresentationTheory.BrauerBlock.BrauerFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerFixedPoint.lean) · 19 public theorems · 2 definitions · 779 lines

This module connects cyclic Brauer character sums to modular fixed-point dimensions, builds complete discrete valuation ring $r$-modular systems from Witt vectors over perfect fields, descends representations over $\overline{\mathbb{F}}_r$ to finite fields preserving all fixed-point dimensions, and records characteristic-$r$ unipotence of $r$-groups and elementary abelian vector groups, all proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.RepresentationTheory.BrauerBlock.isPRegularElem_of_mem_zpowers`, `PaperLib.RepresentationTheory.BrauerBlock.invariants_comp_zpowers_eq_fixedSubspace`, `PaperLib.RepresentationTheory.BrauerBlock.finrank_invariants_baseChange_eq`: cyclic $p$-regularity closure, identification of cyclic subgroup invariants with single-element fixed subspaces, and non-flat base-change invariance of `Module.finrank` for coprime finite groups.
- `PaperLib.RepresentationTheory.BrauerBlock.finrankInvariantsK0_decompositionMapK0`, `PaperLib.RepresentationTheory.BrauerBlock.sum_brauerCharacter_zpowers_eq`, `PaperLib.RepresentationTheory.BrauerBlock.sum_brauerCharacter_zpowers_ne_zero_iff`, `PaperLib.RepresentationTheory.BrauerBlock.sum_brauerCharacter_asModuleFG_zpowers_eq`, `PaperLib.RepresentationTheory.BrauerBlock.sum_brauerCharacter_asModuleFG_zpowers_ne_zero_iff`: preservation of invariant dimensions under the decomposition map at coprime order and the cyclic Brauer fixed-point sum formula $\sum_{x \in \langle g \rangle} \varphi_M(x) = |\langle g \rangle| \cdot \dim_F(M^g)$ with its nonvanishing criterion.
- `PaperLib.RepresentationTheory.BrauerBlock.wittVector_charZero`, `PaperLib.RepresentationTheory.BrauerBlock.wittVector_charZero_fractionRing`, `PaperLib.RepresentationTheory.BrauerBlock.wittVector_charZero_algebraicClosure_fractionRing`, `PaperLib.RepresentationTheory.BrauerBlock.wittVector_isSchurSplit_algClosure_monoidAlgebra`, `PaperLib.RepresentationTheory.BrauerBlock.wittVector_maximalIdeal_eq_span_p`, `PaperLib.RepresentationTheory.BrauerBlock.wittVector_isAdicComplete_maximalIdeal_of_perfectRing`, `PaperLib.RepresentationTheory.BrauerBlock.wittVector_ker_constantCoeff_eq_maximalIdeal`: characteristic-zero, Schur-splitting, and $\mathfrak{m}$-adically complete DVR properties for $W(F)$ over a characteristic-$r$ (perfect) field $F$.
- `PaperLib.RepresentationTheory.BrauerBlock.exists_finiteField_representation_fixedPoint_iff`: descent of finite-dimensional $\overline{\mathbb{F}}_r$-representations to finite subfields preserving all fixed-point dimensions.
- `PaperLib.RepresentationTheory.BrauerBlock.isUnipotent_of_isPGroup_of_charP`, `PaperLib.RepresentationTheory.BrauerBlock.multiplicative_pow_eq_one_of_charP`, `PaperLib.RepresentationTheory.BrauerBlock.isPGroup_multiplicative_of_charP`: unipotence of characteristic-$r$ representations of $r$-groups and exponent-$r$ $r$-group structure on multiplicative additive modules over characteristic-$r$ semirings.

**Sources**: Serre 1968, *Corps locaux*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*; [Commelin & Lewis 2021](https://doi.org/10.1145/3437992.3439919), *Formalizing the Ring of Witt Vectors*


### The Brauer Homomorphism, $p$-Singular Class Ideals, and Sylow Centralizers

`PaperLib.RepresentationTheory.BrauerBlock.BrauerHomomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerHomomorphism.lean) · 55 public theorems · 12 definitions · 1,305 lines

This module develops the modular Brauer homomorphism for arbitrary prime `p` (`[Fact p.Prime]`):

**Main declarations**

- `IsPGroup.sum_eq_sum_fixed_of_charP`: orbit-sum reduction modulo `p` for finite `p`-group actions.
- `MulAut.fixedSubgroup`, `Subgroup.conjAction`, `MonoidAlgebra.brauerRestrictAut`: fixed-point subgroup of a group action by automorphisms and Brauer support restriction `F[H] → F[H^R]`.
- `MonoidAlgebra.brauerRestrict`, `MonoidAlgebra.brauerRestrictCenterAlgHom`, `MonoidAlgebra.brauerRestrict_trans`, `MonoidAlgebra.brauerRestrict_sup_of_le_centralizer`, `MonoidAlgebra.brauerRestrict_conj_smul`, `MonoidAlgebra.brauerRestrict_conj_of_mem_center`, `MonoidAlgebra.brauerRestrict_eq_zero_of_mem_centralRelTrace`: subgroup Brauer support restriction `F[G] → F[C_G(Q)]`, bundled central algebra homomorphism, transitivity, conjugation equivariance, and annihilation of relative traces not subconjugately covering `Q`.
- `MonoidAlgebra.pSingularClassIdeal`, `MonoidAlgebra.augmentation_eq_zero_of_mem_pSingularClassIdeal`, `MonoidAlgebra.isNilpotent_mul_principalBlockIdempotent_of_mem_pSingularClassIdeal`: ideal of `Z(F[G])` supported on conjugacy classes of size divisible by `p`.
- `Sylow.isPNilpotent_centralizer`: `C_G(P)` is `p`-nilpotent for any `P : Sylow p G`.
- `MonoidAlgebra.brauerRestrict_zmod_three_multiplicative_zmod_three_witness`, `MonoidAlgebra.brauerRestrict_not_mul_and_not_augmentation_perm_fin_three_witness`: positive and negative `[Nontrivial]` witnesses demonstrating sharpness of the `IsPGroup p Q` hypothesis.

**Literature-linked results**

- *theorem, exact match* — Defines the modular Brauer homomorphism Z(F[G]) -> Z(F[C_G(P)]) and the p-singular conjugacy-class ideal. (3 declarations; Brauer 1955; Navarro 1998; Alperin 1986)
- *theorem, exact match* — Proves multiplicativity, transitivity, relative-trace vanishing, and nilpotence of p-singular class sums against the principal block. (5 declarations; Brauer 1955; Alperin & Broué 1979; Navarro 1998)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Brauer 1955](https://doi.org/10.1007/bf01187950), *Zur Darstellungstheorie der Gruppen endlicher Ordnung*; [Alperin & Broué 1979](https://doi.org/10.2307/1971248), *Local Methods in Block Theory*


### Brauer Subpairs, Alperin--Broué Inclusion, and Maximal Defect Pairs

`PaperLib.RepresentationTheory.BrauerBlock.BrauerPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerPair.lean) · 35 public theorems · 3 definitions · 1,480 lines

Theory of modular $b$-Brauer pairs `(Q, e_Q)` in characteristic $p$, Alperin--Broué normal and general subpair inclusion (`MonoidAlgebra.IsNormalSubpair`, `MonoidAlgebra.IsSubpairLe`) with existence and uniqueness below any given `$b$-Brauer pair`, Brauer nonvanishing on defect groups, existence of maximal `$b$-Brauer pairs` on defect groups, and defect subconjugacy.

**Main declarations**

- `MonoidAlgebra.IsBrauerPair`, `MonoidAlgebra.IsBrauerPair.conj_smul`: $b$-Brauer pairs `(Q, e)` and conjugation equivariance.
- `MonoidAlgebra.IsNormalSubpair`, `MonoidAlgebra.existsUnique_isNormalSubpair`: normal subpair inclusion `(Q, e_Q) \trianglelefteq (R, e_R)` with existence and uniqueness.
- `MonoidAlgebra.IsSubpairLe`, `MonoidAlgebra.IsSubpairLe.isNormalSubpair_of_normal`, `MonoidAlgebra.existsUnique_isSubpairLe`: Alperin--Broué subpair inclusion `(Q, e_Q) ≤ (R, e_R)` with existence and uniqueness.
- `Ring.IsBlockIdempotent.brauerRestrict_ne_zero_of_isDefectGroup`, `Ring.IsBlockIdempotent.exists_isBrauerPair_of_isDefectGroup`, `MonoidAlgebra.IsBrauerPair.isSubconjugate_of_isDefectGroup`: nonvanishing of `brauerRestrict F D b` on defect groups, existence of `$b$-Brauer pairs` on defect groups, and subconjugacy of all `$b$-Brauer pair` subgroups to every defect group.
- `MonoidAlgebra.isBrauerPair_perm_fin_three_witness`: `[Nontrivial]` positive and negative witness.

**Literature-linked results**

- *theorem, exact match* — Defines modular b-Brauer pairs (Q, e_Q), normal subpair containment, and Alperin-Broué subpair inclusion. (3 declarations; Alperin & Broué 1979; Alperin 1986; Linckelmann 2018)
- *theorem, exact match* — Proves uniqueness of contained Brauer pairs for every subgroup of Q and subconjugacy of every b-Brauer pair to a defect group pair. (5 declarations; Alperin & Broué 1979; Alperin 1986)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Aschbacher, Kessar & Oliver 2011](https://doi.org/10.1017/cbo9781139003841), *Fusion Systems in Algebra and Topology*; [Alperin & Broué 1979](https://doi.org/10.2307/1971248), *Local Methods in Block Theory*


### Brauer's Third Main Theorem and Principal Block Defect Groups

`PaperLib.RepresentationTheory.BrauerBlock.BrauerThirdMain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerThirdMain.lean) · 5 public theorems · 4 definitions · 1,096 lines

This module proves Brauer's Third Main Theorem over any field `F` of prime characteristic `p` (`[Fact p.Prime]`, `[CharP F p]`): for any finite group `G` and any `p`-subgroup `Q ≤ G`, the Brauer homomorphism `MonoidAlgebra.brauerRestrict F Q : F[G] → F[C_G(Q)]` sends `MonoidAlgebra.principalBlockIdempotent F G` to `MonoidAlgebra.principalBlockIdempotent F (Subgroup.centralizer (Q : Set G))`. It also deduces nonvanishing of this image, characterizes the defect groups of the principal block as the Sylow `p`-subgroups of `G`, and records a `[Nontrivial]` witness on `Equiv.Perm (Fin 3)` at `p = 3`.

**Main declarations**

- `MonoidAlgebra.brauerRestrict_principalBlockIdempotent`: Brauer's Third Main Theorem for arbitrary prime `p`.
- `MonoidAlgebra.brauerRestrict_principalBlockIdempotent_ne_zero`: nonvanishing of the Brauer restriction of `principalBlockIdempotent F G` at any `p`-subgroup `Q ≤ G`.
- `MonoidAlgebra.isDefectGroup_principalBlockIdempotent_sylow`, `MonoidAlgebra.isDefectGroup_principalBlockIdempotent_iff`: every Sylow `p`-subgroup is a defect group of the principal block, and `IsDefectGroup (principalBlockIdempotent F G) D` holds iff `IsPGroup p D ∧ ¬ p ∣ D.index`.
- `MonoidAlgebra.brauerRestrict_principalBlockIdempotent_perm_fin_three_witness`: `[Nontrivial]` witness on `Equiv.Perm (Fin 3)` over `ZMod 3` at `Q = alternatingGroup (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Proves Brauer's Third Main Theorem showing Br_P(b_0(G)) = b_0(C_G(P)) for every p-subgroup P and identifying the Sylow p-subgroups as defect groups of the principal block. (4 declarations; Navarro 1998; Alperin 1986; Brauer 1959)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Brauer 1959](https://doi.org/10.1007/bf01162934), *Zur Darstellungstheorie der Gruppen endlicher Ordnung. II*


### Induction on Tree Distance and Proof of Rickard's Brauer Tree Theorem

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.DerivedEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/DerivedEquivalence.lean) · 3 public theorems · 0 definitions · 129 lines

This module completes the proof of Rickard's derived Morita classification of Brauer tree algebras over an arbitrary field `K` by combining the star-or-slide dichotomy (`LeafSlide`), the Kauer leaf-slide derived Morita equivalence (`SlideEnd`), and the star Brauer tree normal form (`StarTree`):

1. `isDerivedMoritaEquivalent_starBrauerTree_of_totalDist`: strong induction on `brauerTreeTotalDist Γ w₀` proving that any finite Brauer tree `Γ` with a vertex `w₀` outside which all vertices have multiplicity `1` has unpruned full Brauer algebra `K`-linearly derived Morita equivalent to the star algebra `(starBrauerTree (Nat.card Γ.Polygon) Γ.exceptionalMult).FullBrauerAlgebra K`.
2. `isDerivedMoritaEquivalent_starBrauerTree`: unconditional star reduction for any finite Brauer tree `Γ`.
3. `rickard_brauerTree_isDerivedMoritaEquivalent`: any two finite Brauer trees with the same polygon count and exceptional multiplicity have `K`-linearly derived Morita equivalent full Brauer algebras.

**Public declarations** (extracted from source; the module docstring lists none)

`isDerivedMoritaEquivalent_starBrauerTree_of_totalDist`, `isDerivedMoritaEquivalent_starBrauerTree`, `rickard_brauerTree_isDerivedMoritaEquivalent`

**Literature-linked results**

- *theorem, exact match* — Proves derived Morita equivalence of any Brauer tree algebra to the canonical star Brauer tree algebra by induction on total distance and deduces Rickard's classification theorem. (3 declarations; Kauer 1998; Rickard 1989; Rouquier 1998)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*; [Rouquier 1998](https://doi.org/10.1007/bfb0096376), *The derived category of blocks with cyclic defect groups*


### Kauer Leaf-Slide Combinatorics and Tree-Distance Descent on Brauer Trees

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.LeafSlide` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/LeafSlide.lean) · 43 public theorems · 10 definitions · 1,219 lines

Flags: 2 formalization caveats

This module formalizes the ribbon-angle Kauer leaf-slide move on a Brauer tree `Γ`:

1. `IsLeafSlideAngle`: datum at an angle `h₀ : H` whose vertex `v = Γ.s h₀` has valency `≥ 2` and multiplicity `1` and whose successor `h₁ = Γ.σ h₀` has partner at a truncated leaf `u = Γ.s (Γ.partner h₁)` (`valency u = 1`, `m u = 1`).
2. `leafSlidePerm`, `leafSlideToVertex`, `leafSlideConfig`, and `leafSlideVertexEquiv`: the modified Brauer configuration detaching `h₁` from `v` and inserting `h₁` immediately before `h_p = Γ.partner h₀` at `p = Γ.s h_p`, preserving `Polygon`, `partner`, and `exceptionalMult`, and satisfying `IsBrauerTree`.
3. `brauerTreeTotalDist` and `star_or_exists_leafSlideDatum_lt`: around a canonical root `w₀` outside which all multiplicities equal `1`, every Brauer tree is either star-shaped around `w₀` or admits a leaf-slide move strictly decreasing `brauerTreeTotalDist`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsLeafSlideAngle`, `σ_ne_self`, `not_isTruncated_s`, `isTruncated_partner_σ`, `eq_partner_σ_of_s_eq`, `s_partner_ne_s`, `s_partner_σ_ne_s`, `s_partner_ne_s_partner_σ`, `symm_partner_ne_h₀`, `symm_partner_ne_σ`, `partner_ne_σ`, `polygonOf_σ_ne_polygonOf`, `polygonOf_symm_partner_ne_polygonOf_σ`, `leafSlidePerm`, `leafSlideToVertex`, `leafSlideToVertex_σ`, `leafSlideToVertex_of_ne`, `leafSlidePerm_apply_σ`, `leafSlidePerm_apply_of_ne`, `leafSlidePerm_pow_of_ne_vp`, `leafSlidePerm_apply_h₀`, `leafSlidePerm_apply_symm_partner`, `leafSlidePerm_pow_h₀`, `leafSlidePerm_pow_σ`, `leafSlidePerm_sameCycle_iff`, `leafSlideConfig`, `leafSlideConfig_σ`, `leafSlideConfig_ψ`, `leafSlideConfig_m_s`, `s_leafSlideConfig_eq_iff`, `polygonOf_leafSlideConfig_eq_iff`, `isEdge_leafSlideConfig`, `partner_leafSlideConfig`, `leafSlidePolygonEquiv`, `leafSlidePolygonEquiv_polygonOf`, `card_polygon_leafSlideConfig`, `leafSlideVertexEquiv`, `leafSlideVertexEquiv_s`, `m_leafSlideConfig_eq`, `exceptionalMult_leafSlideConfig` …

**Literature-linked results**

- *theorem, exact match* — Proves that non-star Brauer trees admit a leaf-slide move preserving tree invariants and strictly decreasing total distance. (43 declarations; Kauer 1998; Schroll 2018)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Surjectivity, Endomorphism Algebra Isomorphism, and Derived Morita Equivalence for Leaf-Slide

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.SlideEnd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/SlideEnd.lean) · 2 public theorems · 1 definitions · 1,162 lines

For a Brauer tree `Γ` over a field `K` and a Kauer leaf-slide angle `hd : IsLeafSlideAngle Γ h₀` with modified Brauer tree `Γ' := leafSlideConfig Γ h₀ hd` and two-term tilting complex `T := leafSlideTiltingObj K Γ h₀ hd`, this module proves that `leafSlideToEndOpAlgHom : Γ'.FullBrauerAlgebra K →ₐ[K] (End T)ᵐᵒᵖ` is surjective, packages the `K`-algebra isomorphism `leafSlideEndOpAlgEquiv`, and deduces via Rickard–Keller tilting theory that `Γ.FullBrauerAlgebra K` and `Γ'.FullBrauerAlgebra K` are `K`-linearly derived Morita equivalent (`isDerivedMoritaEquivalent_leafSlideConfig`).

**Public declarations** (extracted from source; the module docstring lists none)

`leafSlideToEndOpAlgHom_surjective`, `leafSlideEndOpAlgEquiv`, `isDerivedMoritaEquivalent_leafSlideConfig`

**Literature-linked results**

- *theorem, exact match* — Proves surjectivity of the tilting endomorphism map and deduces derived Morita equivalence under Kauer's leaf slide. (2 declarations; Kauer 1998; Rickard 1989)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*


### Path-Algebra Lift into the Leaf-Slide Tilting Endomorphism Ring

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.SlideHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/SlideHom.lean) · 46 public theorems · 9 definitions · 859 lines

For a Brauer tree `Γ` over a field `K` and a Kauer leaf-slide datum `hd : IsLeafSlideAngle Γ h₀` with modified Brauer tree `Γ' := leafSlideConfig Γ h₀ hd` and two-term tilting complex `T := leafSlideTiltingObj K Γ h₀ hd`, this module constructs the path-algebra lift `leafSlidePathToEndOpAlgHom : pathAlgebra K Γ'.FullQuiverVertex →ₐ[K] (End T)ᵐᵒᵖ`:

1. `leafSlideEndOpOf`: explicit presentation of elements of `(End T)ᵐᵒᵖ` from two-term cochain maps `(f₁, f₀)` together with congruence, multiplication, linearity, and null-homotopy criteria.
2. `orbitCorner` and `specialCycleCorner`: proof-irrelevant corner wrappers in `Γ.BrauerAlgebra K`.
3. `leafSlideEndOpIdem` and `leafSlideEndOpAngle`: complete orthogonal polygon idempotents and 5-case ribbon-angle arrow images in `(End T)ᵐᵒᵖ`, lifted via `liftAlgHomOfArrows`.

**Public declarations** (extracted from source; the module docstring lists none)

`leafSlideEndOpOf`, `leafSlideEndOpOf_congr`, `leafSlideEndOpOf_zero`, `leafSlideEndOpOf_one`, `leafSlideEndOpOf_add`, `leafSlideEndOpOf_sub`, `leafSlideEndOpOf_smul`, `leafSlideEndOpOf_mul`, `leafSlideEndOpOf_eq_iff`, `leafSlideEndOpOf_eq_zero_iff`, `exists_leafSlideEndOpOf`, `IsLeafSlideAngle.σ_partner_σ`, `IsLeafSlideAngle.polygonOf_σ_σ_ne_polygonOf_σ`, `IsLeafSlideAngle.partner_σ_ne_h₀`, `IsLeafSlideAngle.partner_σ_ne_σ`, `IsLeafSlideAngle.partner_σ_ne_symm_partner`, `IsLeafSlideAngle.polygonOf_eq_polygonOf_σ_iff`, `IsLeafSlideAngle.polygonOf_ne_polygonOf_σ_of_ne`, `IsLeafSlideAngle.polygonOf_σ_ne_polygonOf_σ_of_ne`, `IsLeafSlideAngle.leafSlidePerm_partner_σ`, `IsLeafSlideAngle.polygonOf_leafSlidePerm_eq_polygonOf_σ_iff`, `fromFullPathAlgHom_fullOrbit_mem_projCorner`, `orbitCorner`, `specialCycleCorner`, `orbitCorner_coe`, `specialCycleCorner_coe`, `orbitCorner_one_val`, `orbitCorner_two_h₀_val`, `orbitCorner_eq_specialCycleCorner`, `projCornerHom_orbitCorner_comp`, `pivotHom_comp_orbitCorner_symm_partner`, `pivotHom_comp_specialCycleCorner`, `leafSlideEndOpIdemPolygon`, `leafSlideEndOpIdemPolygon_of_eq`, `leafSlideEndOpIdemPolygon_of_ne`, `leafSlideEndOpSpecialCycle`, `leafSlideEndOpSpecialCycle_of_eq`, `leafSlideEndOpSpecialCycle_of_ne`, `leafSlideEndOpIdem`, `leafSlideEndOpIdem_def` …

**Literature-linked results**

- *theorem, exact match* — Proves completeness/orthogonality of tilting endomorphism idempotents, orbital corner identities, and arrow compatibility of the path-algebra lift. (46 declarations; Kauer 1998; Rickard 1989)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*


### Injectivity of the Leaf-Slide Endomorphism Algebra Homomorphism

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.SlideInj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/SlideInj.lean) · 6 public theorems · 1 definitions · 696 lines

For a Brauer tree `Γ` over a field `K` and a Kauer leaf-slide angle `hd : IsLeafSlideAngle Γ h₀` with modified Brauer tree `Γ' := leafSlideConfig Γ h₀ hd` and two-term tilting complex `T := leafSlideTiltingObj K Γ h₀ hd`, this module proves that `leafSlideToEndOpAlgHom : Γ'.FullBrauerAlgebra K →ₐ[K] (End T)ᵐᵒᵖ` is injective via the symmetric Frobenius pairing on `Γ'.BrauerAlgebra K` and diagonal corner evaluation in `(End T)ᵐᵒᵖ`.

**Public declarations** (extracted from source; the module docstring lists none)

`eq_self_of_isBrauerTree_polygonOf_pow_eq`, `toAlgebra_mem_projCorner`, `sum_filter_corner`, `projCornerHom_sum`, `endOp_rest_sum`, `leafSlideToEndOpAlgHom_injective`

**Literature-linked results**

- *theorem, exact match* — Proves Frobenius-socle injectivity of the algebra homomorphism from the leaf-slide Brauer algebra to End^op(T). (6 declarations; Kauer 1998; Rickard 1989)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*


### Special-Cycle and Monomial Relation Vanishing for the Leaf-Slide Homomorphism

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.SlideRel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/SlideRel.lean) · 18 public theorems · 1 definitions · 1,450 lines

For a Brauer tree `Γ` over a field `K` and a Kauer leaf-slide angle `hd : IsLeafSlideAngle Γ h₀` with modified Brauer tree `Γ' := leafSlideConfig Γ h₀ hd` and two-term tilting complex `T := leafSlideTiltingObj K Γ h₀ hd`, this module proves that `leafSlidePathToEndOpAlgHom` maps every unpruned special cycle `fullSpecialCycleElem K x` to `leafSlideEndOpSpecialCycle` of `Γ.polygonOf x`, annihilates `fullBC1Set` and `fullBC2Set`, and descends to the `K`-algebra homomorphism `leafSlideToEndOpAlgHom : Γ'.FullBrauerAlgebra K →ₐ[K] (End T)ᵐᵒᵖ`.

**Public declarations** (extracted from source; the module docstring lists none)

`corner_pow_mem`, `pivot_comp_corner_pow_eq_zero`, `endOp_W_pow`, `endOp_rest_pow`, `pivotHom_comp_orbitCorner_to_hp0`, `leafSlidePathToEndOpAlgHom_fullOrbit_of_avoid`, `leafSlidePathToEndOpAlgHom_fullOrbit_h₀`, `leafSlidePathToEndOpAlgHom_fullOrbit_to_qp`, `pivotHom_comp_orbitCorner_hp0_turn`, `leafSlidePathToEndOpAlgHom_fullOrbit_σ_turn`, `leafSlidePathToEndOpAlgHom_fullOrbit_p_turn`, `leafSlidePathToEndOpAlgHom_fullSpecialCycleElem`, `leafSlidePathToEndOpAlgHom_eq_zero_of_mem_fullBC1Set`, `leafSlidePathToEndOpAlgHom_eq_zero_of_mem_fullBC2Set`, `fullBrauerIdeal_le_ker_leafSlidePathToEndOpAlgHom`, `leafSlideToEndOpAlgHom`, `leafSlideToEndOpAlgHom_mkQFullBrauerAlgebra`, `leafSlideToEndOpAlgHom_fullVertexIdem`, `leafSlideToEndOpAlgHom_fullArrowElem`

**Literature-linked results**

- *theorem, exact match* — Proves orbital-turn evaluations and vanishing of all special-cycle and monomial Brauer relations in the tilting endomorphism algebra. (18 declarations; Kauer 1998; Rickard 1989)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*


### Kauer Leaf-Slide Two-Term Tilting Complex

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.SlideTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/SlideTilting.lean) · 31 public theorems · 23 definitions · 1,021 lines

For a Brauer tree `Γ` over an arbitrary field `K` and a leaf-slide datum `hd : IsLeafSlideAngle Γ h₀` (`U = [σ h₀]`, `W = [h₀]`), this module constructs the two-term complex `leafSlideTiltingObj K Γ h₀ hd := twoTerm (leafSlideDiff K Γ h₀ hd)` in `K^b(proj - Γ.BrauerAlgebra K)` with degree-`(-1)` term `P(U)`, degree-`0` term `P(W) ⊞ ⨁_{X ≠ U} P(X)`, and differential `(μ, 0)` induced by right multiplication by `α_{h₀}`, and proves:

1. Factorization of all morphisms `P(U) ⟶ P(Y)` (`Y ≠ U`) through `μ : P(U) ⟶ P(W)` and vanishing of `+1`-shifted endomorphisms of `leafSlideTiltingObj`.
2. Right-regularity of `α_{h₀}` on `e_Y Λ_Γ(K) e_U` (`Y ≠ U`) and vanishing of `(-1)`-shifted endomorphisms of `leafSlideTiltingObj`.
3. Classical triangulated generation and `IsTilting (leafSlideTiltingObj K Γ h₀ hd)`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsLeafSlideAngle.two_le_card_polygon`, `IsLeafSlideAngle.isNondegenerate`, `IsLeafSlideAngle.isNondegenerate_leafSlideConfig`, `projSummandObj`, `projCornerHom`, `projCornerLinearEquiv`, `projCornerHom_zero`, `projCornerHom_vertexIdem`, `projCornerHom_comp`, `projCornerHom_add`, `projCornerHom_sub`, `projCornerHom_smul`, `projCornerHom_injective`, `exists_projCornerHom`, `arrowElem_h₀_mem_projCorner`, `eq_σ_h₀_of_polygonOf_eq_of_not_isTruncated`, `exists_arrow_h₀_mul_of_mem_projCorner`, `eq_zero_of_mul_arrow_h₀_eq_zero`, `leafSlideRestObj`, `leafSlideTermZeroObj`, `inlLeafSlideW`, `fstLeafSlideW`, `ιLeafSlideRest`, `πLeafSlideRest`, `inlLeafSlideW_fstLeafSlideW`, `ιLeafSlideRest_πLeafSlideRest_self`, `ιLeafSlideRest_πLeafSlideRest_of_ne`, `ιLeafSlideRest_fstLeafSlideW`, `inlLeafSlideW_πLeafSlideRest`, `leafSlideTermZeroObj_hom_ext`, `leafSlideTermZeroObj_hom_ext'`, `leafSlideTermZeroObj_total`, `leafSlidePivotHom`, `leafSlidePivotHom_def`, `leafSlideDiff`, `leafSlideDiff_def`, `leafSlideDiff_fstLeafSlideW`, `leafSlideDiff_πLeafSlideRest`, `leafSlideTiltingObj`, `exists_comp_leafSlidePivotHom` …

**Literature-linked results**

- *theorem, exact match* — Proves nondegeneracy, corner factorization, Hom-orthogonality (pretilting), and thick generation (tilting) for the Kauer leaf-slide two-term complex. (31 declarations; Kauer 1998; Rickard 1989)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*


### Configuration Equivalences and Canonical Star Brauer Trees

`PaperLib.RepresentationTheory.BrauerBlock.BrauerTreeDerived.StarTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/BrauerTreeDerived/StarTree.lean) · 10 public theorems · 16 definitions · 1,044 lines

This module constructs:

1. Bundled ribbon-angle equivalences `ConfigEquiv` between Brauer configurations across arbitrary half-edge universes `u₁` and `u₂`, together with composition, symmetry, and the induced unpruned algebra isomorphism `ConfigEquiv.fullBrauerAlgEquiv`.
2. The canonical `(e, m)`-star Brauer tree `starBrauerTree` on `Fin (2 * e)` (`e ≥ 1`, `m ≥ 1`), proving its `IsBrauerTree` instance, polygon count `e`, and exceptional multiplicity `m`.
3. Star recognition (`nonempty_configEquiv_starBrauerTree`) and single-edge reduction (`nonempty_configEquiv_starBrauerTree_of_card_polygon_eq_one`).

**Public declarations** (extracted from source; the module docstring lists none)

`ConfigEquiv`, `symm`, `trans`, `symm_toEquiv`, `symm_symm`, `polygonEquiv`, `polygonEquiv_polygonOf`, `toFullPrefunctor`, `toFullBrauerAlgHom`, `fullBrauerAlgEquiv`, `starVertexPerm`, `starVertexPerm_apply_val`, `starBrauerTree`, `starBrauerTree_σ`, `starBrauerTree_m_s`, `starBrauerTreePolygonEquiv`, `card_polygon_starBrauerTree`, `exceptionalMult_starBrauerTree`, `configEquivStarCongr`, `nonempty_configEquiv_starBrauerTree`, `nonempty_configEquiv_starBrauerTree_of_card_polygon_eq_one`

**Literature-linked results**

- *theorem, exact match* — Proves star Brauer tree invariants and that every Brauer tree whose non-exceptional multiplicities are 1 and whose edges all meet the root is isomorphic to the star Brauer tree. (10 declarations; Kauer 1998; Rickard 1989)

**Sources**: [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*; [Rouquier 1998](https://doi.org/10.1007/bfb0096376), *The derived category of blocks with cyclic defect groups*


### Characteristic-Zero Character Kernels and Villamayor's Coprime-Index Radical Theorem

`PaperLib.RepresentationTheory.BrauerBlock.CoprimeRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/CoprimeRadical.lean) · 20 public theorems · 0 definitions · 913 lines

This module establishes two bridge principles between ordinary and modular group representations:

1. **Characteristic-zero character detection of representation kernels on torsion elements**: over any characteristic-zero field `K`, a finite-order endomorphism (`f ^ n = 1`, `n ≠ 0`) on a finite-dimensional `K`-vector space `V` has trace `Module.finrank K V` iff `f = 1`, proved via scalar extension to `AlgebraicClosure K` and cyclotomic embedding over `ℚ` into `ℂ`. Hence for any finite-dimensional representation `ρ` over `K` and torsion element `g`, `g ∈ ρ.ker` iff `ρ.character g = ρ.character 1`.
2. **Villamayor's coprime-index radical theorem and projective-cover restriction**: for `H ≤ G` with `IsUnit (H.index : R)`, coset averaging upgrades `R[H]`-linear left/right inverses to `R[G]`-linear ones, gives relative `H`-projectivity (`Rep` counit section and module lifting), and reflects module semisimplicity, while restriction preserves projectivity for any subgroup. For `N ⊲ G`, the left ideal `R[G] · rad(R[N])` is two-sided and equals the right ideal `rad(R[N]) · R[G]`; when `G` is finite and `IsUnit (N.index : F)` over a field `F`, it equals `Ring.jacobson F[G]`, radical-top submodules agree on restriction, and `F[G]`-projective covers restrict to `F[N]`-projective covers.

**Main declarations**

- `Module.End.trace_eq_finrank_iff_of_charZero`, `Representation.char_eq_finrank_iff_of_charZero`, `Representation.char_eq_finrank_iff_of_pow_eq_one_of_charZero`, `Representation.mem_ker_iff_char_eq_of_charZero`, `FDRep.mem_ker_iff_char_eq_of_charZero`, `FDRep.coe_iInf_ker_of_charZero`.
- `MonoidAlgebra.exists_leftInverse_of_restrictScalars`, `MonoidAlgebra.exists_rightInverse_of_restrictScalars`, `MonoidAlgebra.exists_lift_of_restrictScalars_rightInverse`, `Rep.exists_section_indRes_counit_of_isUnit_index`, `MonoidAlgebra.projective_restrictScalars_of_subgroup`, `MonoidAlgebra.isSemisimpleModule_of_restrictScalars`.
- `MonoidAlgebra.isTwoSided_span_mapDomain_jacobson`, `MonoidAlgebra.span_mapDomain_jacobson_eq_span_mulOpposite`, `MonoidAlgebra.jacobson_eq_span_map_jacobson_of_normal`, `MonoidAlgebra.coe_jacobson_eq_span_mulOpposite_of_normal`, `MonoidAlgebra.jacobson_smul_top_restrictScalars_of_normal`, `TauCeti.IsProjectiveCover.restrictScalars_monoidAlgebra_of_normal`.
- `Representation.ratCyclicTwoSign_ker_and_char`, `MonoidAlgebra.villamayor_perm_fin_three_zmod_three`, `MonoidAlgebra.jacobson_ne_span_map_jacobson_bot_zmod_two`.

**Literature-linked results**

- *theorem, exact match* — Proves coprime-index restriction projectivity and Villamayor's theorem J(F[G]) = F[G] J(F[N]) when N &lt;| G has p'-index. (5 declarations; Villamayor 1959; Curtis & Reiner 1981; Lam 1999)

**Sources**: Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Villamayor 1959](https://doi.org/10.2140/pjm.1959.9.941), *On weak dimension of algebras*


### Defect Groups of Central and Block Idempotents

`PaperLib.RepresentationTheory.BrauerBlock.DefectGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/DefectGroup.lean) · 60 public theorems · 8 definitions · 1,038 lines

Rosenberg's relative-trace theory of defect groups for central and block idempotents of group algebras (`MonoidAlgebra.centralRelTrace`, `MonoidAlgebra.IsDefectGroup`), locality and maximal ideal of the block center corner, Mackey–Rosenberg subconjugacy, $G$-conjugacy uniqueness, Rosenberg's $p$-group theorem, scalar-extension and lying-over block invariance across arbitrary field extensions, relative projectivity of block modules, and modular separation witnesses.

**Main declarations**

- `MonoidAlgebra.centralRelTrace`, `MonoidAlgebra.IsDefectGroup`, `MonoidAlgebra.mul_mem_iSup_centralRelTrace`: central relative traces and Mackey product.
- `Ring.IsBlockIdempotent.centerCornerAlgEquiv`, `Ring.IsBlockIdempotent.isLocalRing_centerCorner`, `Ring.IsBlockIdempotent.maximalIdeal_centerCorner`, `Ring.IsBlockIdempotent.mem_centralRelTrace_iff_isSubconjugate`, `MonoidAlgebra.IsDefectGroup.exists_conj_eq`, `MonoidAlgebra.IsDefectGroup.isPGroup`: block center locality, Mackey–Rosenberg subconjugacy, $G$-conjugacy uniqueness, and $p$-groups.
- `MonoidAlgebra.isDefectGroup_mapRingHom_iff`, `Ring.IsBlockIdempotent.isDefectGroup_iff_of_mul_eq`, `Rep.isRelProjective_of_mem_centralRelTrace`, `Rep.IsGreenVertex.isSubconjugate_of_isDefectGroup`: field-extension and lying-over invariance of defect groups, and relative projectivity of block modules.
- `Ring.IsBlockIdempotent.isDefectGroup_iff_eq_bot_of_not_dvd_card`, `MonoidAlgebra.isDefectGroup_one_iff_eq_top_of_isPGroup`, `MonoidAlgebra.isDefectGroup_bot_sum_zmod_three`, `MonoidAlgebra.isDefectGroup_top_one_zmod_two`: defect-zero vs full-defect separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines the relative trace Tr_H^G on G-fixed subalgebras and Rosenberg's defect group predicate for modular block idempotents. (4 declarations; Green 1968; Alperin 1986; Navarro 1998)
- *theorem, exact match* — Proves defect-group properties for coprime group orders and proves that p-group algebras in characteristic p have a unique block idempotent 1 with defect group G. (4 declarations; Navarro 1998; Alperin 1986; Green 1962; Feit 1982)

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Green 1968](https://doi.org/10.1007/bf01111026), *Some remarks on defect groups*; [Green 1962](https://doi.org/10.1007/bf01193108), *Blocks of modular representations*


### Central Reduction, Henselian Block Lifting, Block Membership, and the Principal Block

`PaperLib.RepresentationTheory.BrauerBlock.HenselianLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/HenselianLift.lean) · 56 public theorems · 7 definitions · 907 lines

For a finite group `G`, this module establishes central reduction and Henselian block-idempotent lifting for `R[G]` and `F[G]`, module block membership, and the principal block idempotent:

1. **Central reduction and adic Henselianity**: `MonoidAlgebra.mapRingHom G π` restricts to `MonoidAlgebra.centerMapRingHom`, surjective for finite `G` and surjective `π : R →+* F` with kernel `{z ∈ Z(R[G]) | ∀ g, z.coeff g ∈ ker π} = Ideal.map (algebraMap R Z(R[G])) (ker π)`. Freeness of `Subalgebra.center R R[G]` on `ConjClasses G` transfers adic completeness and `HenselianRing` from `(R, I)` to `(Z(R[G]), Ideal.map _ I)`, yielding the canonical `OrderIso` `MonoidAlgebra.centralIdempotentsLiftOrderIso` preserving `Ring.IsBlockIdempotent`, `CompleteOrthogonalIdempotents`, and `∑ b̂ = 1`, and embedding into `K[G]`.
2. **Block membership and principal block**: defines `MonoidAlgebra.BelongsToBlock`, proves its ideal/set and representation characterizations, central dichotomy and unique block assignment on indecomposable/simple modules, existence of simple modules in every block, and defines `MonoidAlgebra.principalBlockIdempotent F G` via `TauCeti.MonoidAlgebra.augmentation`.
3. **Separation witnesses**: `principalBlockIdempotent (ZMod 3) (Multiplicative (ZMod 2)) ≠ 1` versus `principalBlockIdempotent (ZMod 2) (Multiplicative (ZMod 2)) = 1`.

**Main declarations**

- `MonoidAlgebra.centerMapRingHom`, `MonoidAlgebra.centerMapRingHom_surjective`, `MonoidAlgebra.ker_centerMapRingHom_eq_map`, `MonoidAlgebra.instModuleFreeCenterMonoidAlgebra`, `MonoidAlgebra.instIsAdicCompleteMapCenter`, `MonoidAlgebra.centralLift`, `MonoidAlgebra.centralIdempotentsLiftOrderIso`, `Ring.isBlockIdempotent_centralLift_iff`.
- `MonoidAlgebra.BelongsToBlock`, `MonoidAlgebra.exists_isSimpleModule_belongsToBlock`, `MonoidAlgebra.principalBlockIdempotent`, `MonoidAlgebra.eq_principalBlockIdempotent_iff`.

**Literature-linked results**

- *theorem, exact match* — Defines central reduction, Henselian lifting of central idempotents, block membership, and the unique principal block idempotent. (5 declarations; Navarro 1998; Linckelmann 2018; Curtis & Reiner 1981)
- *theorem, exact match* — Proves existence and uniqueness of the principal block via augmentation, order-isomorphic central idempotent lifting, and vanishing of augmentation on nonprincipal blocks. (5 declarations; Navarro 1998; Linckelmann 2018; Feit 1982)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*


### Linear Brauer Characters, Henselian Character Lifting, and Projective Cover Twisting

`PaperLib.RepresentationTheory.BrauerBlock.LinearBrauerTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/LinearBrauerTwist.lean) · 62 public theorems · 21 definitions · 1,016 lines

Over a $p$-modular system $(K, R, F)$ for finite $G$, $\mathrm{Hom}(G, F^\times) \simeq^* \mathrm{LBr}(G) \simeq^* \mathrm{Hom}(G / ([G, G] \sqcup O^{p'}(G)), R^\times)$ via Hensel's lemma; twisting preserves simple modules, projective covers, and inner products; and $\bigcap_{\lambda} \ker(\lambda) = [G, G] \sqcup O^{p'}(G)$ when $F[G]$ is Schur-split over $F$.

**Main declarations**

- `not_dvd_orderOf_units_of_charP`, `TauCeti.henselianCharLiftEquiv`, `TauCeti.henselianCharLift`, `TauCeti.LinearBrauerChar`, `TauCeti.linearBrauerCharEquiv`
- `Representation.charTwistOfModule'SemilinearEquiv`, `Representation.charTwistMap`, `TauCeti.charTwistFG`, `TauCeti.charTwistProj`, `TauCeti.brauerCharacter_charTwistFG`, `TauCeti.projectiveModuleCharacter_charTwistProj`, `TauCeti.ClassFunction.characterPairing_charTwist`, `TauCeti.exists_linearEquiv_and_projectiveModuleCharacter_of_brauerCharacter_eq_mul`, `TauCeti.LinearBrauerChar.iInf_ker_eq_commutator_sup_piResidual`

**Literature-linked results**

- *theorem, exact match* — Defines Henselian lifting of p'-order linear Brauer characters and twisting of simple and projective F[G]-modules by linear characters. (5 declarations; Navarro 1998; Linckelmann 2018)
- *theorem, exact match* — Proves preservation of simplicity, indecomposability, and projective covers under linear character twists along with Brauer and projective character formulas. (6 declarations; Navarro 1998; Feit 1982; Curtis & Reiner 1981)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*


### Split Block Expansions, Block Orthogonality, Cartan Indecomposability, and Ordinary Block Kernels

`PaperLib.RepresentationTheory.BrauerBlock.OrdinaryBlockKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/OrdinaryBlockKernel.lean) · 47 public theorems · 4 definitions · 1,423 lines

For a finite group $G$ and a Henselian modular triple $(K, R, F)$ of residue characteristic $p$, this module proves: (1) the split central expansion $e = \sum_{\rho_r \in \mathrm{Irr}(e)} e_{\rho_r}$ over Schur-split $K[G]$ and non-emptiness $\mathrm{Irr}(B) \ne \emptyset$ for lifted block idempotents; (2) block orthogonality of homomorphisms, Jordan--Hölder multiplicities, Cartan matrices, and Brauer decomposition matrices across distinct blocks $b \ne b'$, together with indecomposability of the block Cartan submatrix $C_B$ and the diagonal consequence $l(B) = 1$; (3) the Michler--Navarro characterization of `MonoidAlgebra.ordinaryBlockKernel` $\mathrm{Ker}(B) \trianglelefteq G$ as the $\hat{b}$-stabilizer, as $\bigcap_{\chi \in \mathrm{Irr}(B)} \ker(\chi)$, and as $O_{p'}(\ker(\rho_0))$ for every $\rho_0 \in \mathrm{Irr}(B)$, specializing to $\mathrm{Ker}(B_0) = O_{p'}(G)$; and (4) `Multiplicative (ZMod 2)` witnesses over $\mathbb{Z}_2$ and $\mathbb{Z}_3$.

**Main declarations**

- `MonoidAlgebra.eq_sum_splitCentralIdempotent_filter_belongsToBlock`, `MonoidAlgebra.mapRingHom_centralLift_eq_sum_splitCentralIdempotent`, `MonoidAlgebra.exists_belongsToBlock_mapRingHom_centralLift`.
- `MonoidAlgebra.subsingleton_linearMap_of_belongsToBlock`, `MonoidAlgebra.belongsToBlock_of_isProjectiveCover_iff`, `TauCeti.cartanMatrix_eq_zero_of_belongsToBlock`, `TauCeti.decompositionMatrix_eq_zero_of_belongsToBlock`, `TauCeti.not_exists_partition_cartanMatrix_eq_zero_of_isBlockIdempotent`, `TauCeti.uniqueBelongsToBlockOfCartanMatrixDiagonal`, `TauCeti.card_belongsToBlock_eq_one_of_cartanMatrix_diagonal`.
- `MonoidAlgebra.leftMulStabilizer`, `MonoidAlgebra.ordinaryBlockKernel`, `MonoidAlgebra.instNormalOrdinaryBlockKernel`, `MonoidAlgebra.ordinaryBlockKernel_eq_iInf_ker`, `MonoidAlgebra.single_mul_eq_of_mem_ordinaryBlockKernel`, `MonoidAlgebra.isPiGroup_ordinaryBlockKernel`, `MonoidAlgebra.coprime_card_ordinaryBlockKernel`, `MonoidAlgebra.ordinaryBlockKernel_le_piCore`, `MonoidAlgebra.ordinaryBlockKernel_eq_map_piCore_ker`, `MonoidAlgebra.ordinaryBlockKernel_principalBlockIdempotent`.
- `MonoidAlgebra.ordinaryBlockKernel_principal_padicInt_two_zmod_two_eq_bot`, `MonoidAlgebra.ordinaryBlockKernel_principal_padicInt_three_zmod_two_eq_top`, `MonoidAlgebra.ordinaryBlockKernel_nonprincipal_padicInt_three_zmod_two_eq_bot`.

**Literature-linked results**

- *theorem, exact match* — Defines the ordinary block kernel as the intersection of kernels of irreducible K[G]-modules in a lifted block. (2 declarations; Navarro 1998; Brauer 1959)
- *theorem, exact match* — Proves that the ordinary block kernel is a normal p'-subgroup and coincides with O_{p'}(G) on the principal block. (5 declarations; Navarro 1998; Feit 1982; Brauer 1959)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Brauer 1959](https://doi.org/10.1007/bf01162934), *Zur Darstellungstheorie der Gruppen endlicher Ordnung. II*


### Blocks and Projective Cover Dimensions of Finite $p$-Nilpotent Groups

`PaperLib.RepresentationTheory.BrauerBlock.PNilpotentBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/PNilpotentBlock.lean) · 10 public theorems · 0 definitions · 833 lines

Let $F$ be an algebraically closed field of prime characteristic $p$, and let $N$ be a finite group with a normal $p'$-subgroup $K_0 \trianglelefteq N$ such that $N / K_0$ is a $p$-group (in particular, any finite $p$-nilpotent group via $K_0 = O_{p'}(N)$). Building on the Clifford and orbit-idempotent classification in `PNilpotentClifford`, this module proves that the defect groups of `orbitBlockIdempotent U` are the Sylow $p$-subgroups of $I_N(U)$, establishes the block and projective cover decompositions and dimension formulas $\dim_F(b F[N]) = |D| \cdot (\dim_F W)^2$ and $\dim_F(P_W) = |D| \cdot \dim_F(W)$, specializes all results to `Group.IsPNilpotent`, and provides a separation witness on $\mathrm{Sym}(3)$ over $\overline{\mathbb{F}}_2$.

**Main declarations**

- `MonoidAlgebra.isDefectGroup_orbitBlockIdempotent_sylow`: Sylow $p$-subgroups of $I_N(U)$ are defect groups of `orbitBlockIdempotent U`.
- `MonoidAlgebra.nonempty_linearEquiv_span_singleton_pi_projectiveCover`, `MonoidAlgebra.finrank_span_singleton_eq_card_defectGroup_mul_sq`, `MonoidAlgebra.finrank_projectiveCover_eq_card_defectGroup_mul_finrank`: block decomposition into projective covers and $F$-dimension formulas for blocks and projective covers.
- `MonoidAlgebra.instNeZeroNatCardPiCoreCompl`, `MonoidAlgebra.exists_eq_orbitBlockIdempotent_of_isPNilpotent`, `MonoidAlgebra.nonempty_linearEquiv_of_isPNilpotent`, `MonoidAlgebra.finrank_span_singleton_eq_of_isPNilpotent`, `MonoidAlgebra.finrank_projectiveCover_eq_of_isPNilpotent`, `MonoidAlgebra.nonempty_linearEquiv_span_singleton_pi_of_isPNilpotent`: specializations to `Group.IsPNilpotent` via $K_0 = O_{p'}(N)$.
- `MonoidAlgebra.principal_and_defect_zero_blocks_perm_fin_three`: `[Nontrivial]` separation witness on $\mathrm{Sym}(3)$ over $\overline{\mathbb{F}}_2$.

**Literature-linked results**

- *theorem, exact match* — Proves the Broué-Puig / p-nilpotent block structure theorem: every block of a p-nilpotent group arises from an O_{p'}-orbit block idempotent with unique simple module S and dim(P_S) = |D| dim(S). (5 declarations; Broué & Puig 1980; Külshammer & Puig 1990; Navarro 1998; Feit 1982)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Linckelmann 2018](https://doi.org/10.1017/9781108349321), *The Block Theory of Finite Group Algebras*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Broué & Puig 1980](https://doi.org/10.1007/bf01392547), *A Frobenius theorem for blocks*; [Külshammer & Puig 1990](https://doi.org/10.1007/bf01233419), *Extensions of nilpotent blocks*


### Clifford Extensions, Orbit Block Idempotents, and Simple Modules Over Normal $p'$-Subgroups

`PaperLib.RepresentationTheory.BrauerBlock.PNilpotentClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/PNilpotentClifford.lean) · 29 public theorems · 7 definitions · 990 lines

For algebraically closed $F$ of characteristic $p$ and finite $N$ with $p'$-normal $K_0$ and $p$-group $N / K_0$, proves $\dim_F U \mid |K_0|$, inertia extensions, and $b_U$ ($l(b) = 1$).

**Main declarations**

- `MonoidAlgebra.finrank_dvd_card_of_isSimpleModule`, `FDRep.exists_inertia_extension_of_isPGroup`.
- `MonoidAlgebra.orbitBlockIdempotent`, `MonoidAlgebra.isBlockIdempotent_orbitBlockIdempotent`.

**Literature-linked results**

- *theorem, exact match* — Defines lifted central idempotents of O_{p'}(G) and G-orbit block idempotents in F[G]. (2 declarations; Külshammer 1985; Navarro 1998)
- *theorem, exact match* — Proves Clifford orbit-block decomposition over a normal p'-subgroup and uniqueness up to isomorphism of the simple module in each inertia-extended orbit block. (5 declarations; Külshammer 1985; Broué & Puig 1980; Navarro 1998)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Linckelmann 2018](https://doi.org/10.1017/9781108349321), *The Block Theory of Finite Group Algebras*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Külshammer 1985](https://doi.org/10.1080/00927878508823154), *Crossed products and blocks with normal defect groups*; [Broué & Puig 1980](https://doi.org/10.1007/bf01392547), *A Frobenius theorem for blocks*


### Principal-Block $p$-Nilpotency and Global Linear Brauer Degrees

`PaperLib.RepresentationTheory.BrauerBlock.PrincipalBlockNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/PrincipalBlockNilpotent.lean) · 14 public theorems · 0 definitions · 725 lines

For a finite group $G$ and prime $p$, this module proves the principal modular block kernel identity $\mathrm{Ker}(B_0^*) = O_{p', p}(G)$, establishes the central-norm identity $b_0 = e_{O_{p'}(G)}$ for $p$-nilpotent groups and the principal-block $p$-nilpotency criterion $|\mathrm{IBr}(B_0)| = 1 \iff G \text{ is } p\text{-nilpotent}$, characterizes global linear Brauer degrees $\mathrm{IBr}(G) = \mathrm{LBr}(G)$ via $[G, G] \sqcup O^{p'}(G) \le O_p(G)$ and normal Sylow $p$-subgroups (or normal $p$-subgroups) with commutative quotient, and provides `[Nontrivial]` separation witnesses on $\mathrm{Sym}(3)$ at $p = 3$ and $p = 2$.

**Main declarations**

- `MonoidAlgebra.piCore_compl_le_ker_ofModule_of_belongsToBlock_principalBlockIdempotent`, `MonoidAlgebra.brauerBlockKernel_principalBlockIdempotent`, `MonoidAlgebra.principalBlockIdempotent_eq_normCentralIdempotent_of_isPNilpotent`, `MonoidAlgebra.nonempty_linearEquiv_trivial_of_isPNilpotent`, `MonoidAlgebra.forall_belongsToBlock_principalBlockIdempotent_equiv_trivial_iff_isPNilpotent`, `MonoidAlgebra.card_belongsToBlock_principalBlockIdempotent_eq_one_iff_isPNilpotent`.
- `Sylow.exists_normal_isMulCommutative_quotient_iff_exists_isPGroup`, `MonoidAlgebra.finrank_isSimpleModule_eq_one_tfae`, `MonoidAlgebra.forall_finrank_eq_one_iff_commutator_sup_piResidual_le_pCore`, `MonoidAlgebra.forall_finrank_eq_one_iff_exists_sylow_normal_isMulCommutative`, `MonoidAlgebra.brauerCharacter_degree_eq_one_tfae`, `MonoidAlgebra.range_brauerCharacter_apply_one_eq_singleton_iff`.
- `MonoidAlgebra.perm_fin_three_zmod_three_witness`, `MonoidAlgebra.perm_fin_three_zmod_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves that G is p-nilpotent iff the principal p-block contains only the trivial simple module (l(B_0) = 1), and gives TFAE characterizations of all simple F[G]-modules having dimension 1. (5 declarations; Navarro 1998; Feit 1982; Brauer 1959)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Linckelmann 2018](https://doi.org/10.1017/9781108349307), *The Block Theory of Finite Group Algebras*; [Brauer 1959](https://doi.org/10.1007/bf01162934), *Zur Darstellungstheorie der Gruppen endlicher Ordnung. II*


### Schur-Split Group Algebras, Character Orthonormality, and Split Block Idempotents

`PaperLib.RepresentationTheory.BrauerBlock.SchurGroupAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/SchurGroupAlgebra.lean) · 34 public theorems · 8 definitions · 816 lines

Specializes central field-extension permanence from `SchurSplit` to group algebras via `MonoidAlgebra.leftTensorAlgEquiv : L ⊗[k] k[G] ≃ₐ[L] L[G]` and establishes split character orthonormality, degree-square sums, and explicit central block idempotents over splitting fields.

**Main declarations**

- `MonoidAlgebra.leftTensorAlgEquiv`, `MonoidAlgebra.baseChangeModule`, `MonoidAlgebra.isSchurSplit_of_extension`, `MonoidAlgebra.map_jacobson_eq`, `MonoidAlgebra.isProjectiveCover_baseChange`, `MonoidAlgebra.centralIdempotentsMapOrderIso`.
- `TauCeti.ClassFunction.characterPairing_ofCharacter_orthonormal_of_isSchurSplit`, `TauCeti.Representation.sum_finrank_sq_eq_card_of_isSchurSplit`, `TauCeti.Representation.splitCentralIdempotent`, `TauCeti.Representation.asAlgebraHom_splitCentralIdempotent`, `TauCeti.Representation.isBlockIdempotent_splitCentralIdempotent`, `TauCeti.Representation.completeOrthogonalIdempotents_splitCentralIdempotent`.

**Literature-linked results**

- *theorem, exact match* — Defines scalar extension for group algebras and the explicit character formula for primitive central idempotents of Schur-split group algebras. (4 declarations; Curtis & Reiner 1981; Serre 1977; Lam 1999)
- *theorem, exact match* — Proves Burnside's sum-of-squares formula |G| = sum dim(S)^2 under Schur-splitting and the character formula e_chi = (chi(1)/|G|) sum chi(g^{-1}) g. (4 declarations; Curtis & Reiner 1981; Serre 1977)

**Sources**: Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Feit 1982](https://doi.org/10.1016/s0924-6509(08)x7025-4), *The Representation Theory of Finite Groups*


### Schur-Split Algebras, Abelian Character Duality, and Central Base Change

`PaperLib.RepresentationTheory.BrauerBlock.SchurSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/SchurSplit.lean) · 23 public theorems · 3 definitions · 969 lines

An associative unital $k$-algebra $A$ over a commutative semiring or field $k$ is **Schur-split** (`Algebra.IsSchurSplit k A`) when every simple left quotient $A / \mathfrak{m}$ has scalar endomorphism algebra over $k$ (`Module.IsSchurSplit`). Because every simple left $A$-module in any universe is isomorphic to such a cyclic quotient, the class avoids universe-polymorphic fields while governing simple $A$-modules across all universes.

**Main declarations**

- `Algebra.IsSchurSplit`: cyclic-quotient Schur-splitting predicate, universe-polymorphic simple module transfer, algebraic-closure/quotient/commutative permanence, and split Artin–Wedderburn equivalence (`IsSemisimpleRing.isSchurSplit_iff_nonempty_splitWedderburnAlgebraPresentation`).
- `MonoidAlgebra.card_monoidHom_units_eq_card`, `MonoidAlgebra.iInf_ker_monoidHom_units`: coprime finite abelian character duality (`|Hom(G, kˣ)| = |G|`, joint kernel `⊥`).
- `Algebra.IsSchurSplit.tensorProduct_left`, `Algebra.IsSchurSplit.map_jacobson_includeRight`, `TauCeti.IsProjectiveCover.centralBaseChange`, `Ring.isBlockIdempotent_includeRight_iff`: central field-extension permanence of simple modules, Jacobson radical, projective covers, and block idempotents on `L ⊗[k] A`.
- `MonoidAlgebra.isSchurSplit_perm_fin_three_and_not_zmod_three_rat`: rational separation witness (`ℚ[S₃]` Schur-split vs `ℚ[C₃]` not Schur-split).

**Literature-linked results**

- *theorem, exact match* — Defines Schur-split associative algebras (simple quotients having central endomorphism division rings equal to k) and central base-change idempotent maps. (2 declarations; Lam 1999; Curtis & Reiner 1981)
- *theorem, exact match* — Proves Wedderburn split-matrix equivalence for semisimple algebras and stability of Schur-splitting, Jacobson radicals, and projective covers under field extension. (5 declarations; Lam 1999; Curtis & Reiner 1981; Lang 2002)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Block Fusion Systems, Brauer Third Main Identification, and the Block-Exoticity Conjecture

`PaperLib.RepresentationTheory.BrauerBlock.SubpairFusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerBlock/SubpairFusion.lean) · 32 public theorems · 10 definitions · 1,299 lines

Constructs the modular block fusion system `MonoidAlgebra.blockFusion` ($\mathcal{F}_{(P, e_P)}(G, b)$) on a defect group $P$ of a block $b$ of $F[G]$, proves Brauer's Third Main identification $\mathcal{F}_{(P, e_P)}(G, b_0(G)) = \mathcal{F}_P(G)$, establishes invariance under scalar extensions between algebraically closed fields and under group isomorphisms, and defines the canonical Layer 3 open conjecture `Prop` `SubgroupFusion.BlockExoticConjecture` (`Aschbacher--Kessar--Oliver` IV.7.1, `Craven` 9.4) together with (under standard Lean axioms) conditional lemmas and `[Nontrivial]` witnesses.

**Main declarations**

- `MonoidAlgebra.blockSubpair`, `MonoidAlgebra.blockFusion`, `MonoidAlgebra.blockFusion_hom_iff`: the unique `b`-Brauer pair `(Q, blockSubpair p hbp Q) ≤ (P, eP)` for `Q ≤ P` and the block fusion category $\mathcal{F}_{(P, e_P)}(G, b)$ (`SubgroupFusion P`).
- `MonoidAlgebra.blockFusion_principalBlockIdempotent_eq_ofSubgroup`: Brauer's Third Main identification $\mathcal{F}_{(P, b_0(C_G(P)))}(G, b_0(G)) = \mathcal{F}_P(G)$ for any $p$-subgroup $P \le G$.
- `MonoidAlgebra.blockFusion_mapRingHom_eq`, `MonoidAlgebra.blockFusionMapEquiv`: scalar-extension invariance and group-isomorphism transport of `blockFusion`.
- `SubgroupFusion.IsBlockRealizable`, `SubgroupFusion.isBlockRealizable_iff_exists_of_isAlgClosed`, `SubgroupFusion.isBlockRealizable_iff_exists_field_group`, `SubgroupFusion.IsBlockExotic`, `SubgroupFusion.IsRealizable.isBlockRealizable`, `SubgroupFusion.IsBlockExotic.isExotic`, `SubgroupFusion.BlockExoticConjectureAt`, `SubgroupFusion.BlockExoticConjecture`: block-realizability, block-exoticity, and the canonical open conjecture `Prop`.
- `MonoidAlgebra.blockFusion_principalBlockIdempotent_perm_fin_three_witness`, `SubgroupFusion.isBlockRealizable_ofSubgroup_top_zmod`, `SubgroupFusion.not_isBlockExotic_ofSubgroup_top_zmod`, `SubgroupFusion.blockExoticConjectureAt_ofSubgroup_top_zmod`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines the unique contained b-Brauer subpair, the block fusion system F_{(P, e_P)}(G, b), block-realizable saturated fusion systems, and block-exoticity. (4 declarations; Alperin & Broué 1979; Aschbacher, Kessar & Oliver 2011; Craven 2011)
- *theorem, exact match* — Proves Brauer's Third Main identification F_{(P, b_0)}(G, b_0) = F_P(G) and invariance of block fusion systems under scalar extension. (5 declarations; Aschbacher, Kessar & Oliver 2011; Craven 2011; Linckelmann 2018)
- *theorem, exact match* — States the open conjecture that every block-realizable saturated fusion system is realizable by a finite group (no saturated fusion system is exotic yet block-realizable). (2 declarations; Aschbacher, Kessar & Oliver 2011; Craven 2011)

**Sources**: [Aschbacher, Kessar & Oliver 2011](https://doi.org/10.1017/cbo9781139003841), *Fusion Systems in Algebra and Topology*; [Craven 2011](https://doi.org/10.1017/cbo9780511794506), *The Theory of Fusion Systems*; [Linckelmann 2018](https://doi.org/10.1017/9781108349321), *The Block Theory of Finite Group Algebras*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Alperin & Broué 1979](https://doi.org/10.2307/1971248), *Local Methods in Block Theory*


