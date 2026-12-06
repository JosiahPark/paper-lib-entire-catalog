# Wreath Product

Area `PaperLib.RepresentationTheory.WreathProduct` of DeepMind's PaperLib: 11 modules, 397 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Conjugacy` | 23 | Colored Cycle Types and Specht's Conjugacy Classification for Finite Wreath Products |
| `CycleDecomposition` | 38 | Ordered Cycle Decompositions and Orbit Cycle Classes of Wreath Products |
| `Hyperoctahedral/Basic` | 124 | Hyperoctahedral Groups, Parabolic Block Subgroups, and Sign Characters |
| `Hyperoctahedral/Frobenius` | 22 | Wreath Frobenius Characteristic and Induced Log-Concavity for Hyperoctahedral Groups |
| `Hyperoctahedral/Irreducible` | 46 | Irreducible Representations of Hyperoctahedral Groups and Symmetric-Group Frobenius Map |
| `Irreducible/CharacterFormula` | 14 | Base-Group Orthogonality and Parabolic Character Formula for Wreath Products |
| `Irreducible/Classification` | 15 | Specht–Kerber Irreducible Complex Representations of Finite Wreath Products |
| `Irreducible/Parabolic` | 30 | Young Wreath Parabolic Subgroups and Specht–Kerber Representations |
| `MurnaghanNakayama/AbelianCyclic` | 16 | Recursive and Abelian–Cyclic Murnaghan–Nakayama Rules for Wreath Products |
| `MurnaghanNakayama/Basic` | 7 | Closed Murnaghan–Nakayama Rule for Finite Wreath Products |
| `RibbonTableau` | 62 | Ribbon Tableaux, Fiber Decomposition, and the Murnaghan–Nakayama Sum Formula |

### Colored Cycle Types and Specht's Conjugacy Classification for Finite Wreath Products

`PaperLib.RepresentationTheory.WreathProduct.Conjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/Conjugacy.lean) · 23 public theorems · 13 definitions · 1,055 lines

For a finite group `G` and `n : ℕ`, each element `π = (f, σ)` of the finite permutation wreath product `TauCeti.WreathProduct G (Fin n) = (Fin n → G) ⋊ Equiv.Perm (Fin n)` carries an orbit-level cycle conjugacy class map `RepresentationTheory.WreathProduct.cycleClass` (constructed in `PaperLib.RepresentationTheory.WreathProduct.CycleDecomposition`). Grouping `⟨σ⟩`-orbits by their `cycleClass` value yields the colored cycle-type map `RepresentationTheory.WreathProduct.cycleType : ConjClasses G → YoungDiagram`.

**Main declarations**

- `RepresentationTheory.WreathProduct.cyclePartsMultiset`, `RepresentationTheory.WreathProduct.cycleClassPartition`, `RepresentationTheory.WreathProduct.cycleType`, `RepresentationTheory.WreathProduct.coe_rowLens_cycleType`, `RepresentationTheory.WreathProduct.card_cycleType`, `RepresentationTheory.WreathProduct.finsum_card_cycleType`, `RepresentationTheory.WreathProduct.sum_card_cycleType`, `RepresentationTheory.WreathProduct.cycleType_one`, `RepresentationTheory.WreathProduct.cycleType_inr`: colored cycle types.
- `RepresentationTheory.WreathProduct.isConj_iff_cycleType_eq`, `RepresentationTheory.WreathProduct.exists_cycleType_eq_of_finsum`, `RepresentationTheory.WreathProduct.exists_cycleType_eq`, `RepresentationTheory.WreathProduct.conjClassCycleType`, `RepresentationTheory.WreathProduct.conjClassesEquivCycleType`: Specht's conjugacy classification.
- `RepresentationTheory.WreathProduct.isConj_swap_base_witness`, `RepresentationTheory.WreathProduct.not_isConj_same_right_witness`, `RepresentationTheory.WreathProduct.not_isConj_same_color_diff_shape_witness`: positive and negative conjugacy separation witnesses in `TauCeti.WreathProduct (Equiv.Perm Bool) (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Total size sum_c |cycleType_c(pi)| = n, conjugacy invariance of colored cycle types, and Specht's bijection between ConjClasses(G wr S_n) and C(G)-multipartitions of size n. (23 declarations; Specht 1932; Kerber 1971; James 1984; Ceccherini-Silberstein, Scarabotti & Tolli 2014)

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Kerber 1971](https://doi.org/10.1007/bfb0067943), *Representations of Permutation Groups I*; [Ceccherini-Silberstein, Scarabotti & Tolli 2014](https://doi.org/10.1017/cbo9781107279087), *Representation Theory and Harmonic Analysis of Wreath Products of Finite Groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Specht 1932](https://doi.org/10.18452/162), *Eine Verallgemeinerung der symmetrischen Gruppe*


### Ordered Cycle Decompositions and Orbit Cycle Classes of Wreath Products

`PaperLib.RepresentationTheory.WreathProduct.CycleDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/CycleDecomposition.lean) · 38 public theorems · 14 definitions · 805 lines

For a group `G` and a finite index type `ι`, each element `π = (f, σ)` of the permutation wreath product `TauCeti.WreathProduct G ι = (ι → G) ⋊ Equiv.Perm ι` decomposes `ι` into `⟨σ⟩`-orbits, carrying at each basepoint `i : ι` the ordered cycle word `π.cycleWord i = f(σ^{m_i - 1}(i)) ⋯ f(σ(i)) f(i) ∈ G` of length `m_i = |⟨σ⟩ • i|`.

**Main declarations**

- `RepresentationTheory.WreathProduct.conj_right`, `RepresentationTheory.WreathProduct.conjOrbitEquiv`, `RepresentationTheory.WreathProduct.cycleWord_eq_pow_left`, `RepresentationTheory.WreathProduct.mk_cycleWord_eq_of_mem_orbit`, `RepresentationTheory.WreathProduct.cycleClass`, `RepresentationTheory.WreathProduct.cycleWord_conj_apply`, `RepresentationTheory.WreathProduct.cycleClass_conjOrbitEquiv`: orbit cycle classes and conjugation covariance.
- `RepresentationTheory.WreathProduct.IsCycleOrdering`, `RepresentationTheory.WreathProduct.cycleOrderingEquiv`, `RepresentationTheory.WreathProduct.exists_isCycleOrdering`, `RepresentationTheory.WreathProduct.orderedCycleClass`, `RepresentationTheory.WreathProduct.orderedCycleClass_eq_mk_cycleWord`: ordered cycle decompositions.
- `RepresentationTheory.WreathProduct.compositionPerm`, `RepresentationTheory.WreathProduct.compositionCycles`, `RepresentationTheory.WreathProduct.parts_partition_compositionPerm`, `RepresentationTheory.WreathProduct.isCycleOrdering_compositionCycles`, `RepresentationTheory.WreathProduct.exists_trivialColor_of_composition`: realization of `Composition n` by unsigned block-cycle permutations with trivial cycle colors.

**Literature-linked results**

- *theorem, exact match* — Basepoint-shift and wreath-conjugation conjugacy of orbit cycle words, well-definedness of cycleClass in ConjClasses G, and exact cycle-word realization by contiguous composition cycles. (38 declarations; Specht 1932; Kerber 1971; James 1984; Ceccherini-Silberstein, Scarabotti & Tolli 2014)

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Kerber 1971](https://doi.org/10.1007/bfb0067943), *Representations of Permutation Groups I*; [Ceccherini-Silberstein, Scarabotti & Tolli 2014](https://doi.org/10.1017/cbo9781107279087), *Representation Theory and Harmonic Analysis of Wreath Products of Finite Groups*; [Specht 1932](https://doi.org/10.18452/162), *Eine Verallgemeinerung der symmetrischen Gruppe*; [Neumann 1964](https://doi.org/10.1007/bf01109904), *On the structure of standard wreath products of groups*


### Hyperoctahedral Groups, Parabolic Block Subgroups, and Sign Characters

`PaperLib.RepresentationTheory.WreathProduct.Hyperoctahedral.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/Hyperoctahedral/Basic.lean) · 124 public theorems · 23 definitions · 934 lines

Group-theoretic and one-dimensional representation-theoretic foundations of the hyperoctahedral group $\mathcal{B}_n = \mathfrak{S}_2 \wr \mathfrak{S}_n$, modeled on its canonical permutation wreath-product carrier `PaperLib.Hyperoctahedral n := TauCeti.WreathProduct (Equiv.Perm Bool) (Fin n)`.

**Main declarations**

- `PaperLib.Hyperoctahedral`, `PaperLib.Hyperoctahedral.natCard_eq`, `PaperLib.Hyperoctahedral.card_eq`, `PaperLib.Hyperoctahedral.equivSignedPerm`, `PaperLib.Hyperoctahedral.castEquiv`: hyperoctahedral group $\mathcal{B}_n$ of order $2^n n!$, isomorphism with `SignedPerm n`, and relabeling along `m = n`.
- `PaperLib.Hyperoctahedral.projPerm`, `PaperLib.Hyperoctahedral.inclPerm`, `PaperLib.Hyperoctahedral.permSubgroup`, `PaperLib.Hyperoctahedral.inclBase`, `PaperLib.Hyperoctahedral.baseSubgroup`, `PaperLib.Hyperoctahedral.signFlip`: projections, inclusions, normal base subgroup, symmetric subgroup, and coordinate sign flips.
- `PaperLib.Hyperoctahedral.imprimitiveHom`, `PaperLib.Hyperoctahedral.imprimitiveHom_injective`, `PaperLib.Hyperoctahedral.mem_range_imprimitiveHom_iff`: faithful imprimitive action on `Fin n × Bool` and fiber-preserving image characterization.
- `PaperLib.Hyperoctahedral.blockHom`, `PaperLib.Hyperoctahedral.blockSubgroup`, `PaperLib.Hyperoctahedral.index_blockSubgroup`, `PaperLib.Hyperoctahedral.blockSubgroup_mul_permSubgroup`, `PaperLib.Hyperoctahedral.blockSubgroup_inf_permSubgroup`, `PaperLib.Hyperoctahedral.symBlockHom`, `PaperLib.Hyperoctahedral.symBlockSubgroup`: parabolic subgroups $\mathcal{B}_a \times \mathcal{B}_b \le \mathcal{B}_{a+b}$ of index $\binom{a+b}{a}$, mixed subgroups $\mathfrak{S}_a \times \mathcal{B}_b$, and single double-coset factorization.
- `PaperLib.Hyperoctahedral.signChar`, `PaperLib.Hyperoctahedral.signRep`, `PaperLib.Hyperoctahedral.baseSplitCharOn`, `PaperLib.Hyperoctahedral.baseSplitChar`, `PaperLib.Hyperoctahedral.sum_baseSplitCharOn_mul_star`: sign-flip character $\varepsilon_n$, its 1-dimensional complex representation, and split-character orthogonality.

**Sources**: [Geissinger & Kinch 1978](https://doi.org/10.1016/0021-8693(78)90200-4), *Representations of the hyperoctahedral groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Reiner 1995](https://doi.org/10.1016/0012-365x(93)e0179-8), *Descents and one-dimensional characters for classical Weyl groups*


### Wreath Frobenius Characteristic and Induced Log-Concavity for Hyperoctahedral Groups

`PaperLib.RepresentationTheory.WreathProduct.Hyperoctahedral.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/Hyperoctahedral/Frobenius.lean) · 22 public theorems · 8 definitions · 1,082 lines

Defines the wreath-product Frobenius characteristic $\mathrm{ch}_B : R_{\mathbb{C}}(\mathcal{B}_n) \hookrightarrow \Lambda_{\mathbb{Z}}[X, Y]$ (`PaperLib.Hyperoctahedral.frobeniusCharB`), proves its compatibilities with block induction, $\mathfrak{S}_n$-restriction/induction, and mixed $\mathfrak{S}_a \times \mathcal{B}_b$-induction, characterizes honesty and multiplicity-freeness via bi-Schur coefficients, and defines general induced log-concavity (`PaperLib.RepresentationRing.IsInducedLogConcave`, `PaperLib.RepresentationRing.IsStronglyInducedLogConcave`) with its bi-Schur characterization on $\mathcal{B}_n$.

**Main declarations**

- `PaperLib.Hyperoctahedral.frobeniusCharB`: injective homomorphism sending $[V_{\lambda,\mu}]$ to $s_\lambda[X] s_\mu[Y]$.
- `PaperLib.Hyperoctahedral.frobeniusCharB_blockInd`, `PaperLib.Hyperoctahedral.repRingFrobenius_res_inclPerm`, `PaperLib.Hyperoctahedral.frobeniusCharB_ind_permSubgroup`, `PaperLib.Hyperoctahedral.frobeniusCharB_symBlockInd`.
- `PaperLib.Hyperoctahedral.isHonestRep_iff_isBiSchurPositive`, `PaperLib.Hyperoctahedral.isMultiplicityFree_iff_biSchurCoeff`.
- `PaperLib.RepresentationRing.IsInducedLogConcave`, `PaperLib.RepresentationRing.IsStronglyInducedLogConcave`, `PaperLib.Hyperoctahedral.isInducedLogConcave_iff_isBiSchurPositive`, `PaperLib.Hyperoctahedral.isStronglyInducedLogConcave_iff_isBiSchurPositive`.

**Sources**: [Geissinger & Kinch 1978](https://doi.org/10.1016/0021-8693(78)90200-4), *Representations of the hyperoctahedral groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*


### Irreducible Representations of Hyperoctahedral Groups and Symmetric-Group Frobenius Map

`PaperLib.RepresentationTheory.WreathProduct.Hyperoctahedral.Irreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/Hyperoctahedral/Irreducible.lean) · 46 public theorems · 16 definitions · 938 lines

Constructs honest and multiplicity-free representation predicates on `TauCeti.repRing`, the integral symmetric-group Frobenius characteristic $\mathrm{ch} : R_{\mathbb{C}}(\mathfrak{S}_n) \hookrightarrow \Lambda_{\mathbb{Z}}$, and the classification of irreducible complex representations $V_{\lambda,\mu}$ of $\mathcal{B}_n = \mathfrak{S}_2 \wr \mathfrak{S}_n$.

**Main declarations**

- `PaperLib.RepresentationRing.IsHonestRep`, `PaperLib.RepresentationRing.IsMultiplicityFree`: honest and multiplicity-free virtual representations with closure laws.
- `PaperLib.RepresentationRing.repRingExternalProd`, `PaperLib.RepresentationRing.signFDRep`, `PaperLib.RepresentationRing.spechtRepRingBasis`, `PaperLib.RepresentationRing.repRingFrobenius`: external product, sign representation, Specht $\mathbb{Z}$-basis, and injective integral Frobenius characteristic.
- `PaperLib.Hyperoctahedral.BipartitionOf`, `PaperLib.Hyperoctahedral.irrepBipartition`, `PaperLib.Hyperoctahedral.irrepBipartitionBasis`: irreducibles $V_{\lambda,\mu}$, orthonormality, simplicity, completeness, $\mathbb{Z}$-basis, and special shapes.

**Sources**: [Geissinger & Kinch 1978](https://doi.org/10.1016/0021-8693(78)90200-4), *Representations of the hyperoctahedral groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*


### Base-Group Orthogonality and Parabolic Character Formula for Wreath Products

`PaperLib.RepresentationTheory.WreathProduct.Irreducible.CharacterFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/Irreducible/CharacterFormula.lean) · 14 public theorems · 22 definitions · 1,181 lines

This module proves base-group isotypic orthogonality (`RepresentationTheory.WreathProduct.sum_prod_character_eq_ite`), cycle-word orbit averaging (`RepresentationTheory.WreathProduct.avg_prod_orbit_char_cycleWord`), and the character factorization formula `RepresentationTheory.WreathProduct.character_sizedParabolicFDRep` for fixed-size Young wreath parabolic representations.

**Main declarations**

- `RepresentationTheory.WreathProduct.sum_prod_character_eq_ite`: normalized Hermitian orthogonality of base-group product characters on `ι → G`.
- `RepresentationTheory.WreathProduct.avg_prod_orbit_char_cycleWord`: cycle-word orbit averaging for wreath-product conjugacy actions.
- `RepresentationTheory.WreathProduct.sizedYoungPermSubgroup`, `RepresentationTheory.WreathProduct.sizedYoungPermMulEquiv`, `RepresentationTheory.WreathProduct.sizedYoungParabolic`, `RepresentationTheory.WreathProduct.sizedParabolicFDRep`: fixed-size Young parabolic subgroups and representations on `TauCeti.WreathProduct G (Fin n)`.
- `RepresentationTheory.WreathProduct.character_sizedParabolicFDRep`, `RepresentationTheory.WreathProduct.character_spechtKerberFDRepOfSize_eq_ind`: factorization of the fixed-size parabolic character into Specht and cycle-word products and identification of `spechtKerberFDRepOfSize` with induction from `sizedYoungParabolic`.

**Literature-linked results**

- *theorem, exact match* — Base-group character product orthogonality, reduction of G^n orbit character averages to single cycle-word evaluations |G|^{|O|-1} chi(cycleWord), and induced parabolic character factorization. (14 declarations; Specht 1932; Kerber 1971; James 1984; Ceccherini-Silberstein, Scarabotti & Tolli 2014)

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Kerber 1971](https://doi.org/10.1007/bfb0067943), *Representations of Permutation Groups I*; [Ceccherini-Silberstein, Scarabotti & Tolli 2014](https://doi.org/10.1017/cbo9781107279087), *Representation Theory and Harmonic Analysis of Wreath Products of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Stembridge 1989](https://doi.org/10.2140/pjm.1989.140.353), *On the eigenvalues of representations of reflection groups and wreath products*; [Specht 1932](https://doi.org/10.18452/162), *Eine Verallgemeinerung der symmetrischen Gruppe*


### Specht–Kerber Irreducible Complex Representations of Finite Wreath Products

`PaperLib.RepresentationTheory.WreathProduct.Irreducible.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/Irreducible/Classification.lean) · 15 public theorems · 18 definitions · 1,246 lines

For a finite group `G` and a complete irredundant family `E : Fin r → FDRep ℂ G` of simple finite-dimensional complex representations of `G`, the irreducible complex representations of the wreath product `TauCeti.WreathProduct G (Fin n) = (Fin n → G) ⋊ Equiv.Perm (Fin n)` are indexed by `r`-multipartitions `lam : MultiPartition r` of total size `MultiPartition.size lam = n`.

**Main declarations**

- `RepresentationTheory.WreathProduct.characterPairing_spechtKerberFDRepOfSize`: Kronecker orthonormality of Specht–Kerber characters.
- `RepresentationTheory.WreathProduct.simple_spechtKerberFDRep`, `RepresentationTheory.WreathProduct.simple_spechtKerberFDRepOfSize`, `RepresentationTheory.WreathProduct.spechtKerberFDRepOfSize_iso_iff`: simplicity and pairwise distinctness of Specht–Kerber representations.
- `RepresentationTheory.WreathProduct.conjClassesEquivMultiPartition`, `RepresentationTheory.WreathProduct.spechtKerberFDRepClass_bijective`, `RepresentationTheory.WreathProduct.multiPartitionEquivSimpleFDRepClassesℂ`, `RepresentationTheory.WreathProduct.existsUnique_nonempty_iso_spechtKerberFDRepOfSize`: exhaustive classification of irreducible complex representations of `TauCeti.WreathProduct G (Fin n)`.
- `RepresentationTheory.WreathProduct.hyperoctahedralTwoPartWitness`: non-isomorphic simple modules of dimensions `1` and `2` in `TauCeti.WreathProduct (Equiv.Perm Bool) (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Character orthonormality &lt;chi_lam, chi_mu> = delta_{lam,mu}, irreducibility, pairwise non-isomorphism, and completeness of the Specht--Kerber representations over all r-multipartitions of n. (16 declarations; Specht 1932; Kerber 1971; James 1984; Ceccherini-Silberstein, Scarabotti & Tolli 2014)

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Kerber 1971](https://doi.org/10.1007/bfb0067943), *Representations of Permutation Groups I*; [Ceccherini-Silberstein, Scarabotti & Tolli 2014](https://doi.org/10.1017/cbo9781107279087), *Representation Theory and Harmonic Analysis of Wreath Products of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Specht 1932](https://doi.org/10.18452/162), *Eine Verallgemeinerung der symmetrischen Gruppe*; [Müller 2000](https://doi.org/10.1006/aima.1998.1885), *Enumerating Representations in Finite Wreath Products*


### Young Wreath Parabolic Subgroups and Specht–Kerber Representations

`PaperLib.RepresentationTheory.WreathProduct.Irreducible.Parabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/Irreducible/Parabolic.lean) · 30 public theorems · 31 definitions · 776 lines

For a finite group `G` and a family `E : Fin r → FDRep ℂ G` of complex representations, this module constructs the Young block decomposition of `Fin (MultiPartition.size lam)`, the Young wreath parabolic subgroup `RepresentationTheory.WreathProduct.youngParabolic G lam`, the homogeneous wreath Specht modules `RepresentationTheory.WreathProduct.homogeneousSpechtFDRep E mu`, and the induced Specht–Kerber representations `RepresentationTheory.WreathProduct.spechtKerberFDRep E lam` and `RepresentationTheory.WreathProduct.spechtKerberFDRepOfSize E n lam`, together with their index and dimension formulas.

**Main declarations**

- `RepresentationTheory.WreathProduct.blockSigmaEquiv`, `RepresentationTheory.WreathProduct.blockLabel`, `RepresentationTheory.WreathProduct.youngBlock`, `RepresentationTheory.WreathProduct.blockEquiv`: consecutive interval block partition of `Fin (MultiPartition.size lam)`.
- `RepresentationTheory.WreathProduct.youngPermSubgroup`, `RepresentationTheory.WreathProduct.youngPermSubgroupMulEquiv`, `RepresentationTheory.WreathProduct.youngParabolic`, `RepresentationTheory.WreathProduct.index_youngParabolic`, `RepresentationTheory.WreathProduct.youngParabolicMulEquiv`: Young permutation subgroup, Young wreath parabolic subgroup, index formula, and product decomposition.
- `RepresentationTheory.WreathProduct.homogeneousSpechtFDRep`, `RepresentationTheory.WreathProduct.piExternalTensorFDRep`, `RepresentationTheory.WreathProduct.spechtKerberParabolicFDRep`, `RepresentationTheory.WreathProduct.spechtKerberFDRep`, `RepresentationTheory.WreathProduct.spechtKerberFDRepOfSize`, `RepresentationTheory.WreathProduct.finrank_spechtKerberFDRep`: homogeneous wreath Specht modules, Specht–Kerber representations, and dimension formula.

**Literature-linked results**

- *theorem, exact match* — Isomorphism youngPermSubgroup ~= prod_a S_{|lam_a|}, exact index n! / prod_a |lam_a|! of the Young wreath parabolic subgroup, and well-definedness of homogeneous tensor-inflated wreath Specht modules. (31 declarations; Specht 1932; Kerber 1971; James 1984; Ceccherini-Silberstein, Scarabotti & Tolli 2014)

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Kerber 1971](https://doi.org/10.1007/bfb0067943), *Representations of Permutation Groups I*; [Ceccherini-Silberstein, Scarabotti & Tolli 2014](https://doi.org/10.1017/cbo9781107279087), *Representation Theory and Harmonic Analysis of Wreath Products of Finite Groups*; [Specht 1932](https://doi.org/10.18452/162), *Eine Verallgemeinerung der symmetrischen Gruppe*


### Recursive and Abelian–Cyclic Murnaghan–Nakayama Rules for Wreath Products

`PaperLib.RepresentationTheory.WreathProduct.MurnaghanNakayama.AbelianCyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/MurnaghanNakayama/AbelianCyclic.lean) · 16 public theorems · 13 definitions · 1,037 lines

Flags: 1 formalization caveat

Under standard Lean axioms, this module deduces from Stembridge's closed ribbon-tableau rule (`RepresentationTheory.WreathProduct.character_spechtKerberFDRepOfSize`) the single-cycle rim-hook recursion, the evaluation on unsigned permutations, and the explicit specializations to finite abelian base groups and cyclic wreath reflection groups `G(r, 1, n) = C_r ≀ S_n`.

**Main definitions**

- `TauCeti.WreathProduct.linearCharFDRep`: one-dimensional complex representation in `FDRep ℂ G` induced by a multiplicative character `ψ : G →* ℂˣ`.
- `TauCeti.WreathProduct.primitiveRootOfUnity`: standard primitive `r`-th root of unity `exp (2 * π * I / r) : ℂ`.
- `TauCeti.WreathProduct.cyclicLinearChar`: irreducible linear characters `Multiplicative (ZMod r) →* ℂˣ`.
- `TauCeti.WreathProduct.cyclicSimpleFamily`: complete irredundant family of simple representations of `Multiplicative (ZMod r)`.

**Main results**

- `TauCeti.WreathProduct.character_spechtKerberFDRepOfSize_rec`, `TauCeti.WreathProduct.character_spechtKerberFDRepOfSize_inr`: single-cycle rim-hook recursion and unsigned-permutation evaluation for Specht–Kerber characters.
- `TauCeti.WreathProduct.cycleWord_eq_prod_of_mem_isCycleOrdering`, `TauCeti.WreathProduct.character_spechtKerberFDRepOfSize_commGroup`, `TauCeti.WreathProduct.character_spechtKerberFDRepOfSize_commGroup_inr`: abelian Murnaghan–Nakayama formulas over finite commutative base groups.
- `TauCeti.WreathProduct.cyclicSimpleFamily_pairwise_isEmpty`, `TauCeti.WreathProduct.card_conjClasses_multiplicative_zmod`, `TauCeti.WreathProduct.character_spechtKerberFDRepOfSize_cyclic`: irreducibility, pairwise distinctness, and Murnaghan–Nakayama character rule for `Multiplicative (ZMod r) ≀ S_n`.

**Literature-linked results**

- *theorem, exact match* — Recursive border-strip removal Murnaghan--Nakayama step for Specht--Kerber characters, pure-permutation evaluation at inr(sigma), and abelian/cyclic root-of-unity ribbon-tableau character formulas. (17 declarations; Stembridge 1989; James 1984; Sagan 2001; Macdonald 1995)

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Ceccherini-Silberstein, Scarabotti & Tolli 2014](https://doi.org/10.1017/cbo9781107279087), *Representation Theory and Harmonic Analysis of Wreath Products of Finite Groups*; [Stembridge 1989](https://doi.org/10.2140/pjm.1989.140.353), *On the eigenvalues of representations of reflection groups and wreath products*


### Closed Murnaghan–Nakayama Rule for Finite Wreath Products

`PaperLib.RepresentationTheory.WreathProduct.MurnaghanNakayama.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/MurnaghanNakayama/Basic.lean) · 7 public theorems · 6 definitions · 824 lines

This module establishes the conjugacy-class character evaluation `RepresentationTheory.WreathProduct.classCharacter`, the homogeneous wreath Specht character formula, and Stembridge's closed signed ribbon-tableau character formula for `RepresentationTheory.WreathProduct.spechtKerberFDRepOfSize` and `RepresentationTheory.WreathProduct.spechtKerberFDRep`.

**Main declarations**

- `RepresentationTheory.WreathProduct.classCharacter`, `RepresentationTheory.WreathProduct.classCharacter_def`, `RepresentationTheory.WreathProduct.classCharacter_mk`, `RepresentationTheory.WreathProduct.classCharacter_mk_one`: conjugacy-class character evaluation on `ConjClasses G`.
- `RepresentationTheory.WreathProduct.character_homogeneousSpechtFDRep_of_isCycleOrdering`: homogeneous wreath Specht character formula.
- `RepresentationTheory.WreathProduct.character_spechtKerberFDRepOfSize`, `RepresentationTheory.WreathProduct.character_spechtKerberFDRep`, `RepresentationTheory.WreathProduct.size_update_of_card_add`: Stembridge's closed ribbon-tableau character rule and single-step multipartition size update.

**Literature-linked results**

- *theorem, exact match* — Closed signed Murnaghan--Nakayama formula expressing Specht--Kerber characters on any ordered cycle decomposition as a sum over r-partite ribbon tableaux weighted by (-1)^{ht(T)} and base-group character values. (7 declarations; Stembridge 1989; James 1984; Sagan 2001; Macdonald 1995)

**Sources**: [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Ceccherini-Silberstein, Scarabotti & Tolli 2014](https://doi.org/10.1017/cbo9781107279087), *Representation Theory and Harmonic Analysis of Wreath Products of Finite Groups*; [Stembridge 1989](https://doi.org/10.2140/pjm.1989.140.353), *On the eigenvalues of representations of reflection groups and wreath products*


### Ribbon Tableaux, Fiber Decomposition, and the Murnaghan–Nakayama Sum Formula

`PaperLib.RepresentationTheory.WreathProduct.RibbonTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/WreathProduct/RibbonTableau.lean) · 62 public theorems · 20 definitions · 1,248 lines

This module develops single-diagram and $r$-partite ribbon tableaux together with their canonical step-index fiber decomposition and the weighted Murnaghan–Nakayama character sum factorization for wreath products:

1. **Single-diagram ribbon tableaux (`YoungDiagram.RibbonTableau`)**: chains `⊥ = D₀ ⊂ D₁ ⊂ ⋯ ⊂ Dₜ = lam` of Young diagrams whose consecutive skew shapes are rim hooks (`YoungDiagram.IsRimHook`), equipped with step lengths `stepLen`, step heights `stepHeight`, step-peeling equivalences `ribbonTableauZeroEquiv` and `ribbonTableauSuccEquiv`, and constructive `DecidableEq` and `Fintype` instances.
2. **Murnaghan–Nakayama ribbon-tableau sum (`YoungDiagram.spechtCharValue_eq_sum_ribbonTableau`)**: expresses `TauCeti.spechtCharValue lam ν` for any ordered part tuple `μ : Fin t → ℕ` of `ν` (and in particular `c.blocksFun` for `c : Composition n`) as the signed sum `∑ T, ∏ i, (-1) ^ T.1.stepHeight i` over ribbon tableaux of shape `lam` with `T.stepLen = μ`.
3. **$r$-partite ribbon tableaux (`MultiPartition.RibbonTableau`)**: chains from `MultiPartition.empty r` to `lam : MultiPartition r` modifying a unique active component `stepIndex` by a rim hook at each step, with constructive `DecidableEq` and `Fintype` instances, fiber size identities, and the `r = 1` equivalence `MultiPartition.ribbonTableauFinOneEquiv`.
4. **Canonical fiber decomposition & weighted sum factorization (`MultiPartition.ribbonTableauStepLenEquiv`, `MultiPartition.sum_ribbonTableau_prod_eq`, `MultiPartition.sum_ribbonTableau_eq_sum_spechtCharValue`)**: decomposes $r$-partite ribbon tableaux of prescribed step lengths `μ` by their step-index map `f : Fin t → Fin r` and componentwise single-diagram ribbon tableaux along `MultiPartition.fiberOrderEmb`, factoring any step-weighted signed sum into products of symmetric-group Specht character values.
5. **Domain-authentic witness (`MultiPartition.exists_ribbonTableau_r3_t4`)**: explicit $3$-partite ribbon tableau of shape `((4, 3), (2), (1, 1))` and length `t = 4` with step indices `(0, 2, 0, 1)`, step lengths `(3, 2, 4, 2)`, and step heights `(1, 1, 1, 0)`.

**Main declarations**

- `YoungDiagram.RibbonTableau`, `YoungDiagram.RibbonTableau.stepLen`, `YoungDiagram.RibbonTableau.stepHeight`, `YoungDiagram.ribbonTableauZeroEquiv`, `YoungDiagram.ribbonTableauSuccEquiv`.
- `YoungDiagram.spechtCharValue_eq_sum_ribbonTableau`, `YoungDiagram.spechtCharValue_ofComposition_eq_sum_ribbonTableau`, `YoungDiagram.spechtCharValue_eq_sum_ribbonTableau_blocksFun`, `YoungDiagram.spechtCharValue_shapePartition_eq_sum_ribbonTableau`.
- `MultiPartition.RibbonTableau`, `MultiPartition.RibbonTableau.stepIndex`, `MultiPartition.RibbonTableau.stepLen`, `MultiPartition.RibbonTableau.stepHeight`, `MultiPartition.ribbonTableauFinOneEquiv`.
- `MultiPartition.fiberOrderEmb`, `MultiPartition.stepIndexFiberEquiv`, `MultiPartition.ribbonTableauEquivSigma`, `MultiPartition.ribbonTableauStepLenEquiv`, `MultiPartition.fiberPartition`, `MultiPartition.sum_ribbonTableau_prod_eq`, `MultiPartition.sum_ribbonTableau_eq_sum_spechtCharValue`.
- `MultiPartition.exists_ribbonTableau_r3_t4`.

**Literature-linked results**

- *theorem, exact match* — Fintype equivalences peeling the final border strip of single and r-partite ribbon tableaux and algebraic factorization of weighted multipartite ribbon-tableau sums across Young parabolic block assignments. (66 declarations; Stembridge 1989; Sagan 2001; Macdonald 1995; Fulton 1997)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Stembridge 1989](https://doi.org/10.2140/pjm.1989.140.353), *On the eigenvalues of representations of reflection groups and wreath products*


