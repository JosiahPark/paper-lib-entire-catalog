# General Linear Group

Area `PaperLib.LinearAlgebra.GeneralLinearGroup` of DeepMind's PaperLib: 23 modules, 913 public theorems, 149 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DeterminantExact` | 48 | Coordinate-Free Determinant, Special Linear Splittings, and Orientation Subgroups |
| `DieudonneDeterminant` | 42 | The Dieudonné Determinant over Division Rings |
| `EuclideanRowReduction` | 30 | Head-Tail Block Stabilization and Euclidean Unimodular Row Reduction |
| `GeneralElementary` | 78 | The General Elementary Subgroup `GE_n(R)`, Torus Normalization, and Row-Column Reduction |
| `GrassmannAction` | 22 | General Linear Group Action and Primitivity on Grassmannians |
| `IntegralRankTwo` | 13 | Torsion Orders and Unipotent Powers in $\mathrm{GL}_2(\mathbb{Z})$ |
| `IwasawaExteriorNorm` | 12 | Exterior-Power Multivector Norms and the Real Iwasawa Decomposition |
| `Malcev` | 17 | Mal'cev's Residual Finiteness Theorem for Linear and Unitary Groups |
| `Minkowski` | 40 | Minkowski's Congruence Kernel Theorem for Integral General Linear Groups |
| `NilpotentCount` | 32 | Fitting Decompositions, Fine–Herstein Nilpotent Enumeration, and Fixed-Rank Matrix Orbits |
| `NoncommElementary` | 62 | Noncommutative Elementary Matrices, Diagonal Updates, and Characteristic-Two Swaps |
| `NonzeroVectors` | 38 | Nonzero Vector Actions, Special Linear Transitivity, and Intermediate Subgroup Orders |
| `ParabolicSubgroup` | 87 | Parabolic Submodule Stabilizers, Levi Exact Sequences, Unipotent Shears, and Flag Nilpotency |
| `ProjectiveSpecialLinear` | 55 | Projective Special Linear Groups: Transposition, Positive-Determinant Descent, and Scaling |
| `QuotientFixing` | 28 | Quotient-Fixing Parabolic Subgroups, Rank-Two Pair Bases, and Coset Intersections |
| `RankTwoCentralizer` | 5 | Centralizers of Finite- and Infinite-Order Elements in $\mathrm{GL}_2(\mathbb{Z})$ |
| `RealMobius` | 48 | Real Projective Line Action and Intrinsic Möbius Interval Calculus for `PSL(2, ℝ)` |
| `RelativeElementary` | 42 | Relative Normal Closure and Relative Elementary Linear Subgroups |
| `ScalarCenter` | 59 | Scalar Homotheties, Transvections, Center Classification, and the Projective General Linear Group |
| `SpecialLinearElementary` | 32 | Elementary Subgroups of `SL_n`, `GE_2`-Rings, and Transvection Generation |
| `SuslinElementary` | 26 | Suslin's Elementary Transvection Lemma |
| `ZModCard` | 18 | Cardinality of Finite General Linear Groups over $\mathbb{Z}/d\mathbb{Z}$ |
| `ZariskiClosure` | 79 | Zariski Closure, Solvability Persistence, Metabelian Borels, and Semisimple Triviality in GL |

### Coordinate-Free Determinant, Special Linear Splittings, and Orientation Subgroups

`PaperLib.LinearAlgebra.GeneralLinearGroup.DeterminantExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/DeterminantExact.lean) · 48 public theorems · 12 definitions · 686 lines

This module develops the coordinate-free unit-valued determinant on the general linear group $\mathrm{GL}_R(M) = \mathrm{End}_R(M)^\times$ of an $R$-module $M$ over a commutative ring $R$, together with its special linear kernel, basis-attached semidirect product decompositions, and positive-determinant orientation subgroups over strictly linearly ordered commutative rings:

- the group homomorphism `LinearMap.GeneralLinearGroup.det : GeneralLinearGroup R M →* Rˣ` induced by `LinearMap.det`, its invariance under inner conjugation and module isomorphisms, its compatibility with `Matrix.GeneralLinearGroup.det` along any finite basis, and direct-product multiplicativity `det (prodMap g h) = det g * det h` on finitely generated free modules;
- unipotent determinant rigidity `det_eq_one_of_isUnipotent` over reduced commutative rings, contrasted with the explicit non-reduced counterexample `zmodFourUnipotentUnit` ($x \mapsto 3x$) on $\mathbb{Z}/4\mathbb{Z}$;
- exactness of $1 \to \mathrm{SL}_R(M) \to \mathrm{GL}_R(M) \xrightarrow{\det} R^\times$ (`range_toGeneralLinearGroup`, `exact_toGeneralLinearGroup_det`, `specialLinearEquivKerDet`), the single-coordinate diagonal section `detSection b i₀ : Rˣ →* GeneralLinearGroup R M` attached to a finite basis $b$ and distinguished index $i_0$, surjectivity of `det` on modules of positive finite rank, and the explicit semidirect product isomorphism `semidirectProductEquiv b i₀ : SpecialLinearGroup R M ⋊[detSectionMulAut b i₀] Rˣ ≃* GeneralLinearGroup R M`;
- over strictly linearly ordered commutative rings, the normal orientation-preserving subgroup `posSubgroup R M`, the determinant-sign homomorphism `signDet` into `SignTypeˣ` with kernel `posSubgroup R M`, the exclusive coset dichotomy and quotient isomorphism `quotientPosSubgroupEquivSign` (and `quotientPosSubgroupEquivSignOfFinrankPos`), and explicit nontrivial positive and negative witnesses on $\mathbb{Z} \times \mathbb{Z}$.

**Main declarations**

- `LinearMap.GeneralLinearGroup.det`: unit-valued determinant homomorphism `GeneralLinearGroup R M →* Rˣ`.
- `LinearMap.GeneralLinearGroup.det_congrLinearEquiv`, `LinearMap.GeneralLinearGroup.det_conj`, `LinearMap.GeneralLinearGroup.det_toLin'`, `LinearMap.GeneralLinearGroup.det_prodMap`: isomorphism invariance, conjugation invariance, matrix compatibility, and direct-sum multiplicativity.
- `LinearMap.GeneralLinearGroup.det_eq_one_of_isUnipotent`, `LinearMap.GeneralLinearGroup.zmodFourUnipotentUnit`: unipotent determinant rigidity over reduced rings and sharpness over `ZMod 4`.
- `LinearMap.GeneralLinearGroup.range_toGeneralLinearGroup`, `LinearMap.GeneralLinearGroup.exact_toGeneralLinearGroup_det`, `LinearMap.GeneralLinearGroup.specialLinearEquivKerDet`: identification of `SpecialLinearGroup R M` with `(det (R := R) (M := M)).ker`.
- `LinearMap.GeneralLinearGroup.detSection`, `LinearMap.GeneralLinearGroup.detSectionMulAut`, `LinearMap.GeneralLinearGroup.semidirectProductEquiv`: coordinate-free determinant section and semidirect product decomposition $\mathrm{SL}_R(M) \rtimes R^\times \simeq \mathrm{GL}_R(M)$.
- `LinearMap.GeneralLinearGroup.posSubgroup`, `LinearMap.GeneralLinearGroup.signDet`, `LinearMap.GeneralLinearGroup.quotientPosSubgroupEquivSign`, `LinearMap.GeneralLinearGroup.quotientPosSubgroupEquivSignOfFinrankPos`: orientation-preserving subgroup and sign quotient isomorphism over strictly linearly ordered commutative rings.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### The Dieudonné Determinant over Division Rings

`PaperLib.LinearAlgebra.GeneralLinearGroup.DieudonneDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/DieudonneDeterminant.lean) · 42 public theorems · 7 definitions · 1,386 lines

Flags: 1 formalization caveat

This module constructs the Dieudonné determinant over an arbitrary division ring $D$ following Artin's inductive presentation:

1. **Matrix-level Dieudonné determinant (`Matrix.dieudonneDet`)**: for $M \in M_n(D)$, `Matrix.dieudonneDet M : WithZero (Abelianization Dˣ)` is defined inductively on $n$ via the column-$0$ Schur minor `Matrix.minorColZero M p`. It is independent of the chosen nonzero pivot in column $0$, satisfies $\det_{\mathrm{D}}(I) = 1$, is invariant under left multiplication by elementary transvections `TauCeti.transvectionUnit`, scales by `Abelianization.of u` under left multiplication by `Matrix.GeneralLinearGroup.diagUpdate`, vanishes when a row or column vanishes, detects invertibility (`dieudonneDet_ne_zero_iff_isUnit`), and is multiplicative (`dieudonneDet_mul`).
2. **Group-level Dieudonné determinant (`Matrix.GeneralLinearGroup.dieudonneDet`)**: for any finite decidable index type $\iota$, `Matrix.GeneralLinearGroup.dieudonneDet` is a group homomorphism `GL ι D →* Abelianization Dˣ` invariant under coordinate reindexing (`dieudonneDet_reindexGL`).
3. **Kernel, normality, commutator theorem, and field compatibility**: for $2 \le |\iota|$, $\ker(\det_{\mathrm{D}}) = \mathrm{E}_\iota(D)$ (`ker_dieudonneDet`); $\mathrm{E}_\iota(D)$ is normal in $\mathrm{GL}_\iota(D)$ for all finite $\iota$ (`normal_elementarySubgroup`); $[\mathrm{GL}_\iota(D), \mathrm{GL}_\iota(D)] = \mathrm{E}_\iota(D)$ when $2 \le |\iota|$ and either $3 \le |\iota|$ or $|D| > 2$ (`commutator_eq_elementarySubgroup`); and over a field $K$, `dieudonneDet` agrees with `Abelianization.of ∘ det` (`dieudonneDet_field_eq`).
4. **Non-vacuity and sharpness witnesses**: explicit witnesses over $\mathrm{GL}_2(\mathbb{H})$, $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$, and $\mathrm{GL}_1(\mathbb{H})$.

**Public declarations** (extracted from source; the module docstring lists none)

`minorColZero`, `minorColZero_def`, `minorColZero_apply`, `dieudonneDet`, `dieudonneDet_zero`, `dieudonneDet_eq_zero_of_col_zero`, `dieudonneDet_eq_of_col_zero_ne_zero`, `dieudonneDet_one`, `dieudonneDet_transvectionUnit_mul`, `dieudonneDet_diagUpdate_mul`, `dieudonneDet_eq_zero_of_row_zero`, `dieudonneDet_ne_zero_iff_isUnit`, `dieudonneDet_eq_zero_iff_not_isUnit`, `dieudonneDet_mul`, `dieudonneDet`, `coe_dieudonneDet_fin`, `dieudonneDet_reindexGL`, `dieudonneDet_transvectionUnit`, `dieudonneDet_diagUpdate`, `dieudonneDet_diagGL`, `dieudonneDet_diagGL_fin`, `dieudonneDet_conj`, `diagUpdate_mul_inv_mem_elementarySubgroup`, `diagUpdate_commutator_mem_elementarySubgroup`, `diagUpdate_mem_elementarySubgroup_of_mem_commutator`, `diagGL_mem_elementarySubgroup_iff`, `diagGL_fin_mem_elementarySubgroup_iff`, `ker_dieudonneDet`, `mem_elementarySubgroup_iff_dieudonneDet_eq_one`, `elementarySubgroup_eq_bot_of_subsingleton`, `ker_dieudonneDet_of_isEmpty`, `commutator_le_elementarySubgroup`, `commutator_eq_elementarySubgroup`, `normal_elementarySubgroup`, `dieudonneDet_field_eq`, `ker_dieudonneDet_field_eq_ker_det`, `elementarySubgroup_eq_ker_det_of_field`, `diagGL_finTwo_quatReal_mem_elementarySubgroup`, `diagGL_finTwo_quatReal_notMem_elementarySubgroup`, `dieudonneDet_finTwo_quatReal_two_ne_one` …

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Dieudonné 1943](https://doi.org/10.24033/bsmf.1345), *Les déterminants sur un corps non commutatif*; [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*


### Head-Tail Block Stabilization and Euclidean Unimodular Row Reduction

`PaperLib.LinearAlgebra.GeneralLinearGroup.EuclideanRowReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/EuclideanRowReduction.lean) · 30 public theorems · 3 definitions · 402 lines

This module develops two foundational constructions for elementary linear groups under standard Lean axioms:

1. **Head-tail block stabilization `1 ⊥ M` (`Matrix.blockOneLeft`, `Matrix.GeneralLinearGroup.blockOneLeftGL`)**: embedding an `m × m` matrix `M` into `(m + 1) × (m + 1)` matrices with `1` at `(0, 0)` and `M` on `(Fin.succ, Fin.succ)`, preserving `1`, multiplication, transposition, entrywise maps, and determinants, and inducing the injective group homomorphism `blockOneLeftGL m` preserving `TauCeti.elementarySubgroup`, `elementaryIdealSubgroup`, and `relElementarySubgroup`.
2. **Euclidean unimodular row reduction**: over any Euclidean domain `R` and `2 ≤ n`, every unimodular row `a : Fin n → R` reduces elementarily to `Pi.single 0 1` (`Matrix.elementaryRowEquiv_single_of_euclideanDomain`, `Matrix.exists_elementary_vecMul_eq_single_of_euclideanDomain`), with positive witnesses over `ℤ` in ranks `2` and `3` and a rank-`1` sharpness counterexample.

**Main declarations**

- `Matrix.blockOneLeft`, `Matrix.blockOneLeft_def`, `Matrix.blockOneLeft_one`, `Matrix.blockOneLeft_mul`, `Matrix.blockOneLeft_transpose`, `Matrix.blockOneLeft_map`, `Matrix.det_blockOneLeft`, `Matrix.GeneralLinearGroup.blockOneLeftGL`, `Matrix.GeneralLinearGroup.blockOneLeftGL_injective`, `Matrix.GeneralLinearGroup.blockOneLeftGL_transvectionUnit`, `Matrix.GeneralLinearGroup.blockOneLeftGL_mem_elementarySubgroup`, `Matrix.GeneralLinearGroup.blockOneLeftGL_mem_relElementarySubgroup`, `Matrix.GeneralLinearGroup.map_blockOneLeftGL`.
- `Matrix.elementaryRowEquiv_single_of_euclideanDomain`, `Matrix.exists_elementary_vecMul_eq_single_of_euclideanDomain`, `Matrix.elementaryRowEquiv_int_two_three_single`, `Matrix.elementaryRowEquiv_int_two_three_five_single`, `Matrix.not_elementaryRowEquiv_int_fin_one_neg_one`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Milnor 1971](https://openalex.org/W1600092771), *Introduction to Algebraic K-Theory*; [Cohn 1966](https://doi.org/10.1007/bf02684355), *On the structure of the G L 2 of a ring*


### The General Elementary Subgroup `GE_n(R)`, Torus Normalization, and Row-Column Reduction

`PaperLib.LinearAlgebra.GeneralLinearGroup.GeneralElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/GeneralElementary.lean) · 78 public theorems · 3 definitions · 1,326 lines

For an arbitrary (not necessarily commutative) associative ring $R$ and a finite index type $n$, the **general elementary subgroup** $\mathrm{GE}_n(R) \le \mathrm{GL}_n(R)$ is the subgroup generated by the elementary transvection subgroup $\mathrm{E}_n(R)$ (`TauCeti.elementarySubgroup n R`) and the diagonal subgroup $\mathrm{D}_n(R)$ (`TauCeti.diagonalSubgroup n R`). This module develops the full noncommutative structural theory of $\mathrm{D}_n(R)$ and $\mathrm{GE}_n(R)$:

1. **Diagonal subgroup and `diagUpdate` generation**: `TauCeti.diagonalSubgroup n R` is the image of `TauCeti.diagGL : (n → Rˣ) →* GL n R`, agreeing with `TauCeti.diagonalTorus R m` on `Fin m`, coinciding with the invertible diagonal matrices `(g : Matrix n n R).IsDiag`, and generated over rings by the single-entry diagonal updates `Matrix.GeneralLinearGroup.diagUpdate i u` from `NoncommElementary`.
2. **General elementary subgroup, permutations, and torus normalization**: `TauCeti.generalElementarySubgroup n R := TauCeti.elementarySubgroup n R ⊔ diagonalSubgroup n R` contains all transvections, diagonal matrices, block unipotent matrices `upperBlockGL` / `lowerBlockGL`, Weyl elements `transvectionWeylElement`, off-diagonal swaps `offDiagSwap`, and all permutation matrices `TauCeti.permutationGL σ`. Because diagonal matrices conjugate transvections into transvections over arbitrary rings (`TauCeti.diagGL_mul_transvectionUnit_mul_diagGL_inv`), $\mathrm{D}_n(R)$ normalizes $\mathrm{E}_n(R)$, so $\mathrm{E}_n(R) \trianglelefteq \mathrm{GE}_n(R)$ and every element of $\mathrm{GE}_n(R)$ factors as $D E$ and as $E' D'$.
3. **Ring-homomorphism functoriality and surjective lifting of `E_n`**: entrywise application of any ring homomorphism $f : R \to+* S$ preserves $\mathrm{D}_n$, $\mathrm{E}_n$, and $\mathrm{GE}_n$. Moreover, when $f$ is surjective, the induced map $\mathrm{E}_n(R) \to \mathrm{E}_n(S)$ is surjective (`TauCeti.map_elementarySubgroup_eq_of_surjective`), allowing elementary factors to lift across quotients even when units (and hence $\mathrm{GE}_n$) do not lift.
4. **Vector operations, reduction criteria for `GL_n(R) = GE_n(R)`, and division rings**: explicit `mulVec` / `vecMul` formulas for transvections, diagonal updates, and permutation matrices; unconditional equality $\mathrm{GE}_n(R) = \mathrm{GL}_n(R)$ in subsingleton ranks (`n = 0, 1`); inductive block-reduction criteria reducing $\mathrm{GL}_m(R) = \mathrm{GE}_m(R)$ to first-column or first-row reduction; and Gaussian elimination proving $\mathrm{GE}_n(K) = \mathrm{GL}_n(K)$ over every division ring $K$.
5. **Non-vacuity and sharpness witnesses**: $\mathrm{GE}_2(\mathbb{Q}) = \mathrm{GL}_2(\mathbb{Q})$, surjectivity of $\mathrm{E}_2(\mathbb{Z}) \to \mathrm{E}_2(\mathbb{Z}/5\mathbb{Z})$ contrasted with non-surjectivity of $\mathrm{GL}_1(\mathbb{Z}) \to \mathrm{GL}_1(\mathbb{Z}/5\mathbb{Z})$, noncommutative/integral conjugation, and properness $\mathrm{E}_n(\mathbb{Z}) \subsetneq \mathrm{GE}_n(\mathbb{Z})$ for $n = 1, 2$.

**Main declarations**

- `Matrix.GeneralLinearGroup.noncommTransvection_eq_transvectionUnit`, `Matrix.GeneralLinearGroup.diagUpdate_eq_diagGL`, `Matrix.GeneralLinearGroup.offDiagSwap_one_eq_permutationGL`, `Matrix.GeneralLinearGroup.offDiagSwap_eq_diagUpdate_mul_weyl`: bridges between `NoncommElementary` constructors and `TauCeti` transvections, `diagGL`, and `permutationGL`.
- `Matrix.GeneralLinearGroup.mulVec_transvectionUnit`, `Matrix.GeneralLinearGroup.mulVec_diagUpdate`, `Matrix.GeneralLinearGroup.vecMul_diagUpdate`, `Matrix.GeneralLinearGroup.mulVec_diagGL_apply`, `Matrix.GeneralLinearGroup.vecMul_diagGL_apply`, `Matrix.GeneralLinearGroup.mulVec_permutationGL_apply`, `Matrix.GeneralLinearGroup.vecMul_permutationGL_apply`: left and right action of generators on column and row vectors.
- `TauCeti.diagonalSubgroup`, `TauCeti.mem_diagonalSubgroup_iff`, `TauCeti.diagonalSubgroup_fin_eq_diagonalTorus`, `TauCeti.diagonalSubgroup_eq_closure_diagUpdate`: the invertible diagonal subgroup and its characterizations.
- `TauCeti.generalElementarySubgroup`, `TauCeti.generalElementarySubgroup_le_iff`, `TauCeti.offDiagSwap_mem_generalElementarySubgroup`, `TauCeti.permutationGL_mem_generalElementarySubgroup`, `TauCeti.fromBlocksGL_mem_generalElementarySubgroup`: the general elementary subgroup $\mathrm{GE}_n(R)$ and closure under swaps, permutations, and block direct sums.
- `TauCeti.diagGL_mul_transvectionUnit_mul_diagGL_inv`, `TauCeti.diagonalSubgroup_le_normalizer_elementarySubgroup`, `TauCeti.instNormalElementarySubgroupOfGeneralElementary`, `TauCeti.mem_generalElementarySubgroup_iff_exists_diagGL_mul_elementary`, `TauCeti.mem_generalElementarySubgroup_iff_exists_elementary_mul_diagGL`: normality of $\mathrm{E}_n(R)$ in $\mathrm{GE}_n(R)$ and $DE$ / $ED$ factorizations.
- `TauCeti.units_map_mapMatrix_diagGL`, `TauCeti.map_diagonalSubgroup_le`, `TauCeti.map_generalElementarySubgroup_le`, `TauCeti.map_elementarySubgroup_eq_of_surjective`, `TauCeti.exists_mem_elementarySubgroup_map_eq`, `Equiv.map_reindexGL_diagonalSubgroup`, `Equiv.map_reindexGL_generalElementarySubgroup`: functoriality along arbitrary ring homomorphisms and surjective lifting of $\mathrm{E}_n$.
- `TauCeti.generalElementarySubgroup_eq_top_of_subsingleton`, `TauCeti.generalElementarySubgroup_eq_top_of_forall_exists_col_zero_eq_single`, `TauCeti.generalElementarySubgroup_eq_top_of_forall_exists_row_zero_mul_eq_single`, `TauCeti.generalElementarySubgroup_eq_top_of_divisionRing`: subsingleton triviality, inductive row/column criteria for $\mathrm{GL}_n(R) = \mathrm{GE}_n(R)$, and Gaussian elimination over division rings.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Cohn 1966](https://doi.org/10.1007/bf02684355), *On the structure of the G L 2 of a ring*; [Milnor 1971](https://openalex.org/W1600092771), *Introduction to Algebraic K-Theory*


### General Linear Group Action and Primitivity on Grassmannians

`PaperLib.LinearAlgebra.GeneralLinearGroup.GrassmannAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/GrassmannAction.lean) · 22 public theorems · 2 definitions · 687 lines

Over a semiring $F$, the general linear group $\mathrm{GL}_F(V)$ acts on the lattice of $F$-submodules of $V$ by pushforward $g \cdot W = g(W)$, preserving $k$-dimensional slices $\mathcal{G}_k(V) = \{W \le_F V \mid \dim_F W = k\}$ and identifying point stabilizers with the parabolic subgroups `submoduleStabilizer W`. Over a division ring $F$ and finite-dimensional left vector space $V$:

1. $\mathrm{GL}_F(V)$ acts by graph automorphisms on the Grassmann graph $J_F(V, k)$ and acts transitively on every $k$-Grassmannian $\mathcal{G}_k(V)$, making $J_F(V, k)$ vertex-transitive.
2. When $1 \le k < \dim_F V$, any nontrivial block of imprimitivity containing $W$ is closed under a transvection fixing a second block member $W'$, hence contains a neighbor of $W$ in $J_F(V, k)$; local stabilizer transitivity on $J_F(V, k)$-neighbors and connectedness of $J_F(V, k)$ then force the block to be all of $\mathcal{G}_k(V)$. Thus $\mathrm{GL}_F(V)$ acts preprimitively on $\mathcal{G}_k(V)$ for every $k \in \mathbb{N}$ (including degenerate $k = 0$ and $k \ge \dim_F V$).
3. By Wielandt's criterion (`MulAction.isCoatom_stabilizer_iff_preprimitive`), every proper nonzero parabolic subgroup `submoduleStabilizer W` ($1 \le \dim_F W < \dim_F V$) is a maximal subgroup (`IsCoatom`) of $\mathrm{GL}_F(V)$.

**Main declarations**

- `LinearMap.GeneralLinearGroup.GrassmannAction.instMulActionSubmodule`, `LinearMap.GeneralLinearGroup.smul_submodule_def`, `LinearMap.GeneralLinearGroup.coe_smul_submodule`, `LinearMap.GeneralLinearGroup.mem_smul_submodule_iff`, `LinearMap.GeneralLinearGroup.stabilizer_submodule_eq_submoduleStabilizer`: scoped $\mathrm{GL}_F(V)$-action on `Submodule F V` and stabilizer identification with `submoduleStabilizer`.
- `LinearMap.GeneralLinearGroup.GrassmannAction.instMulActionFinrankSlice`, `LinearMap.GeneralLinearGroup.coe_smul_finrankSlice`, `LinearMap.GeneralLinearGroup.finrankSlice_smul_ext_iff`, `LinearMap.GeneralLinearGroup.stabilizer_finrankSlice_eq_submoduleStabilizer`: scoped $\mathrm{GL}_F(V)$-action on `{W : Submodule F V // Module.finrank F W = k}` and stabilizer identification.
- `LinearMap.GeneralLinearGroup.grassmannGraphIsoOfGL`, `LinearMap.GeneralLinearGroup.grassmannGraphIsoOfGL_def`, `LinearMap.GeneralLinearGroup.grassmannGraphIsoOfGL_apply_val`, `LinearMap.GeneralLinearGroup.grassmannGraphIsoOfGL_symm_apply_val`, `LinearMap.GeneralLinearGroup.grassmannGraphIsoOfGL_apply_eq_smul`, `LinearMap.GeneralLinearGroup.grassmannGraph_isVertexTransitive`, `LinearMap.GeneralLinearGroup.grassmannGraph_isPseudoCograph_iff_isCograph`: Grassmann graph automorphisms, vertex-transitivity, and pseudo-cograph rigidity of `SimpleGraph.grassmannGraph F V k`.
- `LinearMap.GeneralLinearGroup.isPretransitive_finrankSlice`, `LinearMap.GeneralLinearGroup.isPreprimitive_finrankSlice`: pretransitivity and transvection-based preprimitivity of $\mathrm{GL}_F(V)$ on $k$-dimensional Grassmannians.
- `LinearMap.GeneralLinearGroup.nontrivial_finrankSlice_of_lt`, `LinearMap.GeneralLinearGroup.isCoatom_submoduleStabilizer`: nontriviality of proper nonzero Grassmannians and maximality of proper nonzero parabolic subgroups `submoduleStabilizer W`.
- Concrete examples on `Fin 3 → ZMod 2` illustrating maximality, sharpness of the dimension bounds, and Grassmann graph vertex-transitivity.

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*


### Torsion Orders and Unipotent Powers in $\mathrm{GL}_2(\mathbb{Z})$

`PaperLib.LinearAlgebra.GeneralLinearGroup.IntegralRankTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/IntegralRankTwo.lean) · 13 public theorems · 3 definitions · 731 lines

This module characterizes the possible finite multiplicative orders of elements in the rank-two integral general linear group $\mathrm{GL}_2(\mathbb{Z}) = \mathrm{GL}(\mathrm{Fin}\;2, \mathbb{Z})$, following Baake and Roberts (1997), and establishes explicit power formulas for unipotent elements.

**Main declarations**

- `Matrix.GeneralLinearGroup.det_val_eq_one_or_neg_one`: every $g \in \mathrm{GL}_2(\mathbb{Z})$ has $\det(g) \in \{1, -1\}$.
- `Matrix.GeneralLinearGroup.mkOfDetEqOne`, `Matrix.GeneralLinearGroup.mkOfDetEqNegOne`, `Matrix.GeneralLinearGroup.val_inv_of_det_eq_one`, `Matrix.GeneralLinearGroup.val_inv_of_det_eq_neg_one`: constructors and explicit inverse formulas in $\mathrm{GL}_2(\mathbb{Z})$.
- `Matrix.GeneralLinearGroup.pow_eq_one_add_nsmul_of_sub_one_sq_eq_zero`, `Matrix.GeneralLinearGroup.zpow_eq_one_add_zsmul_of_sub_one_sq_eq_zero`: natural and integer power formulas for matrices satisfying $(g - 1)^2 = 0$.
- `Matrix.GeneralLinearGroup.orderOf_eq_one_iff`, `Matrix.GeneralLinearGroup.orderOf_eq_two_iff`, `Matrix.GeneralLinearGroup.orderOf_eq_three_iff`, `Matrix.GeneralLinearGroup.orderOf_eq_four_iff`, `Matrix.GeneralLinearGroup.orderOf_eq_six_iff`, `Matrix.GeneralLinearGroup.orderOf_mem_of_int`: exact trace-determinant characterization of elements of orders $1, 2, 3, 4, 6$ and proof that no other finite orders occur in $\mathrm{GL}_2(\mathbb{Z})$.

**Sources**: [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*; [Baake & Roberts 1997](https://doi.org/10.1088/0305-4470/30/5/020), *Reversing symmetry group of GL(2, Z) and PGL(2, Z) matrices with connections to cat maps and trace maps*


### Exterior-Power Multivector Norms and the Real Iwasawa Decomposition

`PaperLib.LinearAlgebra.GeneralLinearGroup.IwasawaExteriorNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/IwasawaExteriorNorm.lean) · 12 public theorems · 2 definitions · 477 lines

Given a real $d \times d$ matrix $g$ and $k \le d$, the $k$-th *basis multivector norm* $$E_k(g) := \| (g e_0) \wedge \cdots \wedge (g e_{k-1}) \|$$ measures the Euclidean $k$-volume of the parallelepiped spanned by the first $k$ columns of $g$ inside `⋀[ℝ]^k (EuclideanSpace ℝ (Fin d))`. Its square equals the $k$-th leading principal minor $\det((g^{\mathsf{T}} g)_{[k],[k]})$ of the column Gram matrix $g^{\mathsf{T}} g$.

**Main declarations**

- `Matrix.basisMultivectorNorm`: Euclidean norm of the wedge product of the first `k` columns of a real `d × d` matrix, with `Matrix.basisMultivectorNorm_def`, `basisMultivectorNorm_nonneg`, `basisMultivectorNorm_sq`, `basisMultivectorNorm_zero`, `basisMultivectorNorm_one`, `basisMultivectorNorm_one_eq_sqrt`, `basisMultivectorNorm_one_matrix`, and `basisMultivectorNorm_self`.
- `Matrix.basisMultivectorNorm_mul_left_orthogonal`: left-invariance of `basisMultivectorNorm` under `Matrix.orthogonalGroup (Fin d) ℝ`.
- `Matrix.basisMultivectorNorm_upperTriangular`: evaluation of `basisMultivectorNorm` on upper triangular matrices.
- `Matrix.GeneralLinearGroup.basisMultivectorNorm_iwasawa`, `basisMultivectorNorm_pos`, `basisMultivectorNorm_succ_eq`, `iwasawaDiag_eq_basisMultivectorNorm_div`: Iwasawa diagonal product and ratio formulas.
- `Matrix.GeneralLinearGroup.prod_iwasawaDiag_rpow_eq_prod_basisMultivectorNorm_rpow_succ`, `Matrix.GeneralLinearGroup.prod_iwasawaDiag_rpow_eq_prod_basisMultivectorNorm_rpow`: telescoping exponent bridge for generalized Lyapunov exponents.

**Sources**: [Benoist & Quint 2016](https://doi.org/10.1007/978-3-319-47721-3), *Random Walks on Reductive Groups*


### Mal'cev's Residual Finiteness Theorem for Linear and Unitary Groups

`PaperLib.LinearAlgebra.GeneralLinearGroup.Malcev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/Malcev.lean) · 17 public theorems · 1 definitions · 554 lines

This module proves Mal'cev's residual finiteness theorem and its finite-order preservation corollaries for finitely generated linear and unitary groups, entirely under standard Lean axioms:

1. **Finite-residue maximal ideal separation in finitely generated $\mathbb{Z}$-domains** (`Ideal.exists_isMaximal_finite_quotient_notMem`): for any commutative integral domain $R$ of finite type over $\mathbb{Z}$ and any nonzero $a \in R$, localizing away from $a$ and contracting a maximal ideal of $R[a^{-1}]$ via Zariski's lemma over the Jacobson ring $\mathbb{Z}$ (`TauCeti.RingTheory.Jacobson.FiniteType`) yields a maximal ideal $\mathfrak{m} \subseteq R$ with finite residue field $R / \mathfrak{m}$ and $a \notin \mathfrak{m}$.
2. **Order preservation in finite quotients of residually finite groups** (`Group.ResiduallyFinite.exists_finite_quotient_orderOf_eq`): for any residually finite group $G$ and any finite-order element $g \in G$ (`0 < orderOf g`), taking a finite product of separating quotients over $1 \le k < \mathrm{ord}(g)$ produces a finite group $K$ and a homomorphism $\varphi : G \to K$ preserving the exact order $\mathrm{ord}(\varphi(g)) = \mathrm{ord}(g)$.
3. **Mal'cev's theorem for finitely generated linear groups**:
- `Matrix.GeneralLinearGroup.residuallyFinite_of_fg_subgroup`: every finitely generated subgroup $G \le \mathrm{GL}_\iota(A)$ over a commutative integral domain $A$ (for finite $\iota$) is residually finite (`Group.ResiduallyFinite G`).
- `Matrix.GeneralLinearGroup.exists_finite_quotient_orderOf_eq`: finite-quotient exact-order preservation for finite-order elements of finitely generated subgroups of $\mathrm{GL}_\iota(A)$.
- `Matrix.SpecialLinearGroup.residuallyFinite_of_fg_subgroup` and `LinearMap.GeneralLinearGroup.residuallyFinite_of_fg_subgroup`: specializations to $\mathrm{SL}_\iota(A)$ and coordinate-free $\mathrm{GL}_A(M)$ on finitely generated free modules over a commutative integral domain $A$.
4. **Finite-dimensional complex unitary groups**:
- `Unitary.toMatrixGL`, `Unitary.residuallyFinite_of_fg`, and `Unitary.exists_finite_quotient_orderOf_eq`: for any finite-dimensional complex inner product space $H$, embedding $\mathcal{U}(\mathrm{End}_{\mathbb{C}}(H)) \hookrightarrow \mathrm{GL}_{\dim H}(\mathbb{C})$ along `stdOrthonormalBasis ℂ H` shows that every finitely generated subgroup $G \le \mathcal{U}(\mathrm{End}_{\mathbb{C}}(H))$ is residually finite and admits exact finite-order-preserving finite quotients; analogous results hold for matrix unitary groups `unitary (Matrix ι ι A)` (`Unitary.matrix_residuallyFinite_of_fg`).
5. **Nontrivial separation witnesses**:
- Positive witness: the nontrivial cyclic subgroup generated by the shear transvection $T_{01}(1) \in \mathrm{GL}_2(\mathbb{C})$ is finitely generated and residually finite (`Matrix.GeneralLinearGroup.residuallyFinite_zpowers_shear_finTwo_complex`).
- Negative (sharpness) witnesses: the hypothesis of finite generation cannot be dropped — `Multiplicative ℂ`, `ℂˣ`, `GL (Fin 1) ℂ`, and `GL (Fin 2) ℂ` are NOT residually finite (`Group.not_residuallyFinite_multiplicative_complex`, `Group.not_residuallyFinite_units_complex`, `Matrix.GeneralLinearGroup.not_residuallyFinite_finOne_complex`, `Matrix.GeneralLinearGroup.not_residuallyFinite_finTwo_complex`).

**Main declarations**

- `Ideal.exists_isMaximal_finite_quotient_notMem`: nonzero elements of a finite-type $\mathbb{Z}$-domain avoid a maximal ideal with finite residue field.
- `Group.ResiduallyFinite.exists_finite_quotient_orderOf_eq`: exact order preservation in a finite quotient for finite-order elements of any residually finite group.
- `Matrix.GeneralLinearGroup.residuallyFinite_of_fg_subgroup`, `Matrix.GeneralLinearGroup.exists_finite_quotient_orderOf_eq`, `Matrix.SpecialLinearGroup.residuallyFinite_of_fg_subgroup`, `LinearMap.GeneralLinearGroup.residuallyFinite_of_fg_subgroup`: Mal'cev's theorem and order preservation for finitely generated matrix and coordinate-free linear groups.
- `Unitary.toMatrixGL`, `Unitary.residuallyFinite_of_fg`, `Unitary.exists_finite_quotient_orderOf_eq`, `Unitary.matrix_residuallyFinite_of_fg`: orthonormal-basis matrix embedding, Mal'cev residual finiteness, and order preservation for finitely generated unitary groups.
- `Matrix.GeneralLinearGroup.residuallyFinite_zpowers_shear_finTwo_complex`, `Group.not_residuallyFinite_multiplicative_complex`, `Group.not_residuallyFinite_units_complex`, `Matrix.GeneralLinearGroup.not_residuallyFinite_finOne_complex`, `Matrix.GeneralLinearGroup.not_residuallyFinite_finTwo_complex`: nontrivial positive and sharpness witnesses separating finitely generated linear groups from full complex linear groups.

**Sources**: [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*


### Minkowski's Congruence Kernel Theorem for Integral General Linear Groups

`PaperLib.LinearAlgebra.GeneralLinearGroup.Minkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/Minkowski.lean) · 40 public theorems · 6 definitions · 753 lines

This module develops the reduction-modulo-$m$ homomorphism on integral matrix general linear groups $\mathrm{GL}_n(\mathbb{Z})$, its principal congruence subgroup kernels, and Minkowski's classical theorem (1887) that principal congruence subgroups of level $m \ge 3$ are torsion-free, together with the resulting faithful-reduction embeddings for finite subgroups of $\mathrm{GL}_n(\mathbb{Z})$ and sharpness witnesses at level $m = 2$:

1. **Reduction modulo $m$ and principal congruence subgroups**:
- `Matrix.GeneralLinearGroup.modHom`: the group homomorphism $\mathrm{GL}_n(\mathbb{Z}) \to \mathrm{GL}_n(\mathbb{Z}/m\mathbb{Z})$ obtained by entrywise reduction along the canonical ring homomorphism $\mathbb{Z} \to \mathbb{Z}/m\mathbb{Z}$.
- `Matrix.GeneralLinearGroup.principalCongruenceSubgroup`: the normal subgroup $\Gamma_n(m) = \ker(\mathrm{modHom}\; n\; m) \trianglelefteq \mathrm{GL}_n(\mathbb{Z})$, with finite index for $m \ne 0$, entrywise congruence and divisibility characterizations (`mem_principalCongruenceSubgroup_iff_modEq`, `mem_principalCongruenceSubgroup_iff_dvd_sub`), boundary values at $m = 0$ and $m = 1$, and antitonicity under divisibility (`principalCongruenceSubgroup_le_of_dvd`).
2. **Minkowski's congruence kernel theorem**:
- `Matrix.GeneralLinearGroup.eq_one_of_mem_principalCongruenceSubgroup_of_pow_eq_one`, `Matrix.GeneralLinearGroup.not_isOfFinOrder_of_mem_principalCongruenceSubgroup`, and `Matrix.GeneralLinearGroup.isMulTorsionFree_principalCongruenceSubgroup`: for every finite index type $n$ and every $m \ge 3$, $\Gamma_n(m)$ contains no nontrivial element of finite order, hence is torsion-free (`IsMulTorsionFree`).
3. **Faithful reduction of finite subgroups of $\mathrm{GL}_n(\mathbb{Z})$**:
- `Matrix.GeneralLinearGroup.inf_principalCongruenceSubgroup_eq_bot_of_finite`, `Matrix.GeneralLinearGroup.injective_modHom_restrict_of_finite`, `Matrix.GeneralLinearGroup.mulEquivMapModHomOfFinite`, and `Matrix.GeneralLinearGroup.natCard_dvd_natCard_zmod_of_finite`: for every finite subgroup $H \le \mathrm{GL}_n(\mathbb{Z})$ and every $m \ge 3$, reduction modulo $m$ restricts to an injective group homomorphism $H \hookrightarrow \mathrm{GL}_n(\mathbb{Z}/m\mathbb{Z})$, inducing $H \simeq^* \mathrm{modHom}(H)$ and $|H| \mid |\mathrm{GL}_n(\mathbb{Z}/m\mathbb{Z})|$.
- Specializations to odd primes $p$ (`injective_modHom_restrict_of_odd_prime`, `mulEquivMapModHomOfOddPrime`) and to level $m = 4$ (`injective_modHom_four_restrict_of_finite`, `mulEquivMapModHomFourOfFinite`).
4. **Sharpness at $m = 2$ and nontrivial witnesses**:
- At $m = 2$, $-I_n \in \Gamma_n(2)$ has order $2$ whenever $n$ is nonempty, proving `¬ IsMulTorsionFree ↥(principalCongruenceSubgroup n 2)` and in particular `¬ IsMulTorsionFree ↥(principalCongruenceSubgroup (Fin 1) 2)`.
- The finite sign subgroup `Matrix.GeneralLinearGroup.signSubgroup n` ($\{\pm I_n\}$) on `Fin 2` embeds injectively modulo $3$ and modulo $4$ while failing injectivity modulo $2$.

**Main declarations**

- `Matrix.GeneralLinearGroup.modHom`: reduction-modulo-$m$ homomorphism `GeneralLinearGroup n ℤ →* GeneralLinearGroup n (ZMod m)`.
- `Matrix.GeneralLinearGroup.principalCongruenceSubgroup`: the level-$m$ principal congruence subgroup $\Gamma_n(m) \trianglelefteq \mathrm{GL}_n(\mathbb{Z})$.
- `Matrix.GeneralLinearGroup.eq_one_of_mem_principalCongruenceSubgroup_of_pow_eq_one`, `Matrix.GeneralLinearGroup.not_isOfFinOrder_of_mem_principalCongruenceSubgroup`, `Matrix.GeneralLinearGroup.isMulTorsionFree_principalCongruenceSubgroup`: Minkowski's congruence kernel theorem for $m \ge 3$.
- `Matrix.GeneralLinearGroup.inf_principalCongruenceSubgroup_eq_bot_of_finite`, `Matrix.GeneralLinearGroup.injective_modHom_restrict_of_finite`, `Matrix.GeneralLinearGroup.mulEquivMapModHomOfFinite`, `Matrix.GeneralLinearGroup.natCard_dvd_natCard_zmod_of_finite`, `Matrix.GeneralLinearGroup.injective_modHom_restrict_of_odd_prime`, `Matrix.GeneralLinearGroup.mulEquivMapModHomOfOddPrime`, `Matrix.GeneralLinearGroup.injective_modHom_four_restrict_of_finite`, `Matrix.GeneralLinearGroup.mulEquivMapModHomFourOfFinite`: faithful reduction of finite subgroups of $\mathrm{GL}_n(\mathbb{Z})$ modulo $m \ge 3$, odd primes $p$, and $4$.
- `Matrix.GeneralLinearGroup.not_isMulTorsionFree_principalCongruenceSubgroup_two`, `Matrix.GeneralLinearGroup.not_isMulTorsionFree_principalCongruenceSubgroup_finOne_two`, `Matrix.GeneralLinearGroup.signSubgroup`, `Matrix.GeneralLinearGroup.injective_modHom_three_signSubgroup_finTwo`, `Matrix.GeneralLinearGroup.injective_modHom_four_signSubgroup_finTwo`, `Matrix.GeneralLinearGroup.not_injective_modHom_two_signSubgroup_finTwo`: sharpness at $m = 2$ and nontrivial positive and negative finite-subgroup witnesses.

**Sources**: [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*; [Minkowski 1887](https://doi.org/10.1515/crll.1887.101.196), *Zur Theorie der positiven quadratischen Formen*; [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*


### Fitting Decompositions, Fine–Herstein Nilpotent Enumeration, and Fixed-Rank Matrix Orbits

`PaperLib.LinearAlgebra.GeneralLinearGroup.NilpotentCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/NilpotentCount.lean) · 32 public theorems · 7 definitions · 1,179 lines

Over any field $F$ and finite-dimensional $F$-vector space $V$ of dimension $n = \dim_F V$, every endomorphism $f \in \mathrm{End}_F(V)$ splits $V$ canonically as $V = \ker(f^n) \oplus \mathrm{im}(f^n)$ into an $f$-invariant nilpotent endomorphism on $\ker(f^n)$ and an $f$-invariant linear automorphism on $\mathrm{im}(f^n)$. Over a finite field $F$ of cardinality $q$, combining this Fitting bijection with complementary subspace pair enumeration and telescoping via $|\mathrm{GL}_{m + 1}(F)| = (q^{m + 1} - 1) q^m |\mathrm{GL}_m(F)|$ proves the Fine–Herstein theorem (1958): there are $q^{n^2 - n}$ nilpotent endomorphisms of $V$ and $q^{n^2 - n}$ nilpotent $n \times n$ matrices over $F$. Using `Matrix.rankNormalForm` and `QAnalogue.polyQBinom`, we then establish the block centralizer stabilizer of `Matrix.rankNormalForm F m n r`, the orbit-stabilizer count and universal integer polynomial `Matrix.rankOrbitPoly` for rank-$r$ rectangular matrices, and the count $q^{m n - r}$ of rectangular matrices $N$ with `Matrix.rankNormalForm F m n r * N` nilpotent.

**Main declarations**

- Fitting decomposition (`Module.End`): `Module.End.isCompl_ker_pow_finrank_range_pow_finrank`, `Module.End.fittingKerRestrict`, `Module.End.fittingKerRestrict_pow_finrank_eq_zero`, `Module.End.isNilpotent_fittingKerRestrict`, `Module.End.fittingRangeEquiv`, `Module.End.fittingEquiv`, `Module.End.fittingEquiv_apply`, `Module.End.fittingEquiv_symm_apply`.
- General linear order and Fine–Herstein theorem: `Matrix.glOrder`, `Matrix.glOrder_def`, `Matrix.glOrder_zero`, `Matrix.glOrder_succ`, `Matrix.glOrder_pos`, `Matrix.natCard_GL_eq_glOrder`, `Submodule.natCard_isCompl_and_finrank_eq`, `Module.End.natCard_isNilpotent`, `Matrix.natCard_isNilpotent`.
- Fixed-rank stabilizers, orbits, nilpotent products, and polynomiality: `Matrix.rankNormalForm_stabilizer_iff_blocks`, `Matrix.rankNormalFormStabilizerEquiv`, `Matrix.rankNormalFormStabilizerEquiv_apply`, `Matrix.coe_fst_rankNormalFormStabilizerEquiv_symm_apply`, `Matrix.coe_snd_rankNormalFormStabilizerEquiv_symm_apply`, `Matrix.natCard_rankNormalFormStabilizer`, `Matrix.rankNormalFormStabilizer_card_pos`, `Matrix.natCard_rank_eq_mul_stabilizer`, `Matrix.cast_natCard_rank_eq_div`, `Matrix.natCard_isNilpotent_rankNormalForm_mul`, `Matrix.rankOrbitPoly`, `Matrix.rankOrbitPoly_def`, `Matrix.cast_eval_rankOrbitPoly_eq_natCard_rank`, `Matrix.eval_rankOrbitPoly_eq_natCard_rank`.
- Finite-field benchmarks: `Matrix.natCard_isNilpotent_fin_two_zmod_two`, `Matrix.natCard_isNilpotent_fin_three_zmod_two`, `Matrix.eval_rankOrbitPoly_two_two_one`, `Matrix.natCard_rank_eq_one_fin_two_zmod_two`, `Matrix.natCard_isNilpotent_rankNormalForm_mul_two_three_one_zmod_two`.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Fine & Herstein 1958](https://doi.org/10.1215/ijm/1255454112), *The probability that a matrix be nilpotent*


### Noncommutative Elementary Matrices, Diagonal Updates, and Characteristic-Two Swaps

`PaperLib.LinearAlgebra.GeneralLinearGroup.NoncommElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/NoncommElementary.lean) · 62 public theorems · 7 definitions · 791 lines

This module develops explicit noncommutative elementary matrix identities and invertible matrices in $\mathrm{GL}_m(R) = (\mathrm{Mat}_{m \times m}(R))^\times$ over arbitrary (not necessarily commutative) semirings and rings, complementing Mathlib's commutative `Matrix.transvection` API:

- over any semiring $R$, scalar-matrix multiplication formulas (`Matrix.scalar_mul_eq_smul`, `Matrix.scalar_mul_apply`, `Matrix.scalar_mul_single`, `Matrix.single_mul_scalar`), noncommutative power laws for elementary unipotent and scalar-plus-nilpotent matrices (`Matrix.one_add_single_pow_of_ne`, `Matrix.scalar_add_single_self_pow_of_ne`), and the noncommutativity witness `Matrix.not_isMulCommutative_fin_two` for nontrivial $R$;
- over any ring $R$, diagonal-update power laws (`Matrix.one_add_single_sub_one_pow`, `Matrix.scalar_add_single_one_sub_pow`) and explicit $\mathrm{GL}_m(R)$ constructors for noncommutative elementary transvections (`Matrix.GeneralLinearGroup.noncommTransvection`), scalar-shifted transvections (`Matrix.GeneralLinearGroup.scalarTransvection`), single-entry diagonal updates (`Matrix.GeneralLinearGroup.diagUpdate`, `Matrix.GeneralLinearGroup.scalarDiagUpdate`), involutive off-diagonal swaps (`Matrix.GeneralLinearGroup.offDiagSwap`), and three-index nilpotent transvections (`Matrix.GeneralLinearGroup.tripleTransvection`);
- over any ring $R$ of characteristic $2$, explicit order-$3$ block swaps (`Matrix.GeneralLinearGroup.charTwoBlockSwap`) and characteristic-$2$ inverse, square, and fourth-power identities for `tripleTransvection`;
- concrete non-vacuity and exact-order witnesses on `GL (Fin 2) ℤ`, `GL (Fin 2) (ZMod 2)`, and `GL (Fin 3) (ZMod 2)`.

**Main declarations**

- `Matrix.scalar_mul_eq_smul`, `Matrix.scalar_mul_apply`, `Matrix.scalar_mul_single`, `Matrix.single_mul_scalar`: left and right multiplication between scalar matrices and matrix units over an arbitrary semiring.
- `Matrix.one_add_single_pow_of_ne`, `Matrix.scalar_add_single_self_pow_of_ne`, `Matrix.not_isMulCommutative_fin_two`: noncommutative semiring power identities for off-diagonal elementary matrices and noncommutativity of $2 \times 2$ matrix semirings.
- `Matrix.one_add_single_sub_one_pow`, `Matrix.scalar_add_single_one_sub_pow`: noncommutative ring power identities for single-entry diagonal perturbations.
- `Matrix.GeneralLinearGroup.noncommTransvection`: elementary transvection $I + a E_{ij} \in \mathrm{GL}_m(R)$ over an arbitrary ring $R$ ($i \ne j$).
- `Matrix.GeneralLinearGroup.scalarTransvection`: scalar-shifted transvection $u I + a E_{ij} \in \mathrm{GL}_m(R)$ with noncommutative inverse $u^{-1} I - u^{-1} a u^{-1} E_{ij}$.
- `Matrix.GeneralLinearGroup.diagUpdate`, `Matrix.GeneralLinearGroup.scalarDiagUpdate`: diagonal unit updates $I + (u - 1) E_{ii}$ and $u I + (1 - u) E_{ii}$ in $\mathrm{GL}_m(R)$.
- `Matrix.GeneralLinearGroup.offDiagSwap`: involutive off-diagonal swap $I - E_{ii} - E_{jj} + u E_{ij} + u^{-1} E_{ji} \in \mathrm{GL}_m(R)$.
- `Matrix.GeneralLinearGroup.tripleTransvection`: three-index elementary unit $I + a E_{ir} + b E_{rj} \in \mathrm{GL}_m(R)$ for pairwise distinct $i, j, r$.
- `Matrix.GeneralLinearGroup.charTwoBlockSwap`, `Matrix.GeneralLinearGroup.charTwoBlockSwap_pow_three`, `Matrix.GeneralLinearGroup.tripleTransvection_inv_val_of_charP_two`, `Matrix.GeneralLinearGroup.tripleTransvection_val_sq_of_charP_two`, `Matrix.GeneralLinearGroup.tripleTransvection_pow_four_of_charP_two`: characteristic-$2$ order-$3$ block swaps and order-$4$ triple transvection laws.
- `Matrix.GeneralLinearGroup.orderOf_noncommTransvection_finTwo_int`, `Matrix.GeneralLinearGroup.orderOf_noncommTransvection_finTwo_zmodTwo`, `Matrix.GeneralLinearGroup.orderOf_offDiagSwap_finTwo_int`, `Matrix.GeneralLinearGroup.orderOf_charTwoBlockSwap_finTwo_zmodTwo`, `Matrix.GeneralLinearGroup.orderOf_tripleTransvection_finThree_zmodTwo`: non-vacuity and exact-order witnesses over $\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z}$.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Milnor 1971](https://openalex.org/W1600092771), *Introduction to Algebraic K-Theory*; [Cohn 1966](https://doi.org/10.1007/bf02684355), *On the structure of the G L 2 of a ring*


### Nonzero Vector Actions, Special Linear Transitivity, and Intermediate Subgroup Orders

`PaperLib.LinearAlgebra.GeneralLinearGroup.NonzeroVectors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/NonzeroVectors.lean) · 38 public theorems · 5 definitions · 578 lines

This module develops the coordinate-free action of $\mathrm{GL}_R(V)$ on the set $V \setminus \{0\}$ of nonzero vectors of a left $R$-module $V$, the normal special linear subgroup $\ker(\det_{R, V}) \trianglelefteq \mathrm{GL}_R(V)$, and exact order and point-stabilizer formulas for subgroups $G$ with $\ker(\det_{F, V}) \le G \le \mathrm{GL}_F(V)$ in dimension two over finite fields:

- over any semiring $R$ and left $R$-module $V$, the invariant subset `nonzeroVectors R V` of nonzero vectors as a `SubMulAction (GeneralLinearGroup R V) V`, unconditional faithfulness of the induced action (`instFaithfulSMulNonzeroVectors`), point-stabilizer membership characterization, and basis transport (`equivMatrixGL`, `nonzeroVectorsEquiv`, `natCard_nonzeroVectors_fin`, `natCard_nonzeroVectors_of_finrank_two`) to `TauCeti.nonzeroVectors`;
- over any commutative ring $R$, the normal subgroup `slSubgroup R V = (det (R := R) (M := V)).ker` and its identification with `(SpecialLinearGroup.toGeneralLinearGroup).range`; over any field $F$ with `2 ≤ Module.finrank F V`, transitivity of `slSubgroup F V` (and hence of every subgroup containing `slSubgroup F V`) on `nonzeroVectors F V`;
- for `Module.finrank F V = 2` over a finite field $F$ and any intermediate subgroup `slSubgroup F V ≤ G`, exact multiplicative index and stabilizer cardinality formulas in terms of `Nat.card (G.map det)`, arithmetic bounds when `slSubgroup F V < G` (`3 ≤ Nat.card F` and `2 ≤ Nat.card (G.map det) < Nat.card F`), positive rank-two witnesses over `ZMod 5` and `ZMod 3`, and sharpness over `ZMod 2` (`slSubgroup_eq_top_zmod_two`).

**Main declarations**

- `LinearMap.GeneralLinearGroup.nonzeroVectors`, `LinearMap.GeneralLinearGroup.instFaithfulSMulNonzeroVectors`, `LinearMap.GeneralLinearGroup.mem_stabilizer_nonzeroVectors_iff`: coordinate-free `GL_R(V)`-set of nonzero vectors, unconditional faithfulness, and point-stabilizer characterization.
- `LinearMap.GeneralLinearGroup.equivMatrixGL`, `LinearMap.GeneralLinearGroup.nonzeroVectorsEquiv`, `LinearMap.GeneralLinearGroup.natCard_nonzeroVectors_fin`, `LinearMap.GeneralLinearGroup.natCard_nonzeroVectors_of_finrank_two`: basis transport to matrix `GL` and `TauCeti.nonzeroVectors`, together with finite-field nonzero-vector counts.
- `LinearMap.GeneralLinearGroup.slSubgroup`, `LinearMap.GeneralLinearGroup.exists_smul_eq_mem_slSubgroup_of_ne_zero`, `LinearMap.GeneralLinearGroup.isPretransitive_slSubgroup_nonzeroVectors`, `LinearMap.GeneralLinearGroup.isPretransitive_nonzeroVectors_of_slSubgroup_le`: coordinate-free special linear normal subgroup and transitivity on nonzero vectors for `2 ≤ Module.finrank F V`.
- `LinearMap.GeneralLinearGroup.natCard_slSubgroup_fin_two`, `LinearMap.GeneralLinearGroup.mem_of_det_mem_map_det`, `LinearMap.GeneralLinearGroup.natCard_eq_natCard_slSubgroup_mul_natCard_map_det`, `LinearMap.GeneralLinearGroup.natCard_fin_two_of_slSubgroup_le`, `LinearMap.GeneralLinearGroup.natCard_stabilizer_nonzeroVectors_fin_two`: rank-two finite-field subgroup and point-stabilizer orders for `slSubgroup F V ≤ G`.
- `LinearMap.GeneralLinearGroup.two_le_natCard_map_det_of_slSubgroup_lt`, `LinearMap.GeneralLinearGroup.natCard_map_det_dvd_card_sub_one`, `LinearMap.GeneralLinearGroup.three_le_natCard_of_slSubgroup_lt`, `LinearMap.GeneralLinearGroup.natCard_map_det_lt_card_of_slSubgroup_lt`: determinant-image bounds for subgroups strictly containing `slSubgroup F V`.
- `LinearMap.GeneralLinearGroup.pmOneDetSubgroupZModFive`, `LinearMap.GeneralLinearGroup.exists_proper_intermediate_slSubgroup_zmod_five`, `LinearMap.GeneralLinearGroup.slSubgroup_lt_top_zmod_three`, `LinearMap.GeneralLinearGroup.slSubgroup_eq_top_zmod_two`: concrete rank-two witnesses over `ZMod 5` and `ZMod 3` and field-size sharpness over `ZMod 2`.

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*


### Parabolic Submodule Stabilizers, Levi Exact Sequences, Unipotent Shears, and Flag Nilpotency

`PaperLib.LinearAlgebra.GeneralLinearGroup.ParabolicSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/ParabolicSubgroup.lean) · 87 public theorems · 23 definitions · 936 lines

Fixing an $R$-submodule $W \le M$ defines the parabolic stabilizer $P_R(M, W) \le \mathrm{GL}_R(M)$ and, over a ring $R$, the Levi homomorphism $L_W : P_R(M, W) \to \mathrm{GL}_R(W) \times \mathrm{GL}_R(M / W)$. Its kernel $U_R(M, W) = \ker(L_W)$ is unconditionally isomorphic to $\mathrm{Hom}_R(M / W, W)$ via shears $\mathrm{id}_M + \iota_W \circ \varphi \circ q_W$, while a complement $W'$ splits $L_W$ into an explicit semidirect product. Automorphisms acting trivially on successive quotients of a finite submodule filtration form a unipotent subgroup of $\mathrm{GL}_R(M)$.

**Main declarations**

- `submoduleStabilizer`, `submoduleStabilizerCongr`, `mem_submoduleStabilizer_iff_mapsTo`, `bilateralShiftGL`, `nonnegFinsuppSubmodule`: parabolic stabilizer over semirings, one-sided finite-dimensional criterion over division rings, and infinite-dimensional shift sharpness.
- `restrictSubmoduleHom`, `quotientSubmoduleHom`, `leviHom`, `unipotentRadical`, `unipotentShear`, `unipotentShearHom`, `unipotentShearEquiv`: Levi morphism, normal unipotent radical, and unconditional group isomorphism `Multiplicative ((M ⧸ W) →ₗ[R] W) ≃* unipotentRadical W`.
- `leviSection`, `leviMulAut`, `parabolicSemidirectEquiv`, `not_surjective_leviHom_span_five`: complemented Levi splitting, explicit semidirect product, and `5ℤ ≤ ℤ` uncomplemented sharpness.
- `flagUnipotentSubgroup`, `stdThreeFlag`, `heisenbergUpper12`, `heisenbergUpper23`: finite-flag unipotent subgroup and non-abelian Heisenberg witness on `Fin 3 → ℤ`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*


### Projective Special Linear Groups: Transposition, Positive-Determinant Descent, and Scaling

`PaperLib.LinearAlgebra.GeneralLinearGroup.ProjectiveSpecialLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/ProjectiveSpecialLinear.lean) · 55 public theorems · 8 definitions · 527 lines

This module develops reusable algebraic infrastructure for special and projective special linear groups, positive-determinant real $2 \times 2$ matrices, and diagonal scaling under standard Lean axioms:

- **Transposition on $\mathrm{SL}(n, R)$ and $\mathrm{PSL}(n, R)$**: algebraic laws for `Matrix.SpecialLinearGroup.transpose` and the induced anti-involution `Matrix.ProjectiveSpecialLinearGroup.transpose` on $\mathrm{PSL}(n, R)$.
- **Descent $\mathrm{GL}_2^+(\mathbb{R}) \to \mathrm{PSL}_2(\mathbb{R})$**: entrywise constructor `Matrix.GeneralLinearGroup.ofEntries`, properties of the projective descent `glPosToPSL2R`, scalar-center kernel characterization, transposition compatibility, and the center-quotient isomorphism `Matrix.GeneralLinearGroup.glPosQuotCenterEquivPSL2R`.
- **Diagonal scaling & witnesses**: `glPosScaleDiag`, `ProjectiveSpecialLinearGroup.scaleDiag` (with translation conjugation), field-polymorphic `ProjGenLinGroup.scaleDiag`, `toPGL_scaleDiag`, and concrete non-commutativity and scalar-kernel witnesses.

**Main declarations**

- `Matrix.SpecialLinearGroup.transpose_one`, `Matrix.SpecialLinearGroup.transpose_mul`, `Matrix.SpecialLinearGroup.transpose_transpose`, `Matrix.SpecialLinearGroup.transpose_inv`, `Matrix.SpecialLinearGroup.transpose_injective`, `Matrix.SpecialLinearGroup.transpose_inj`, `Matrix.SpecialLinearGroup.transpose_neg`, `Matrix.SpecialLinearGroup.transpose_mem_center_iff`
- `Matrix.ProjectiveSpecialLinearGroup.transpose`, `transpose_def`, `mk_transpose`, `transpose_one`, `transpose_mul`, `transpose_transpose`, `transpose_inv`, `transpose_injective`, `transpose_inj`, `transpose_eq_one_iff`
- `Matrix.GeneralLinearGroup.ofEntries`, `ofEntries_def`, `coe_ofEntries`, `det_coe_ofEntries`, `glPosToPSL2R_toGLPos`, `glPosToPSL2R_surjective`, `glPosToPSL2R_eq_one_iff`, `mem_center_glPos_iff`, `center_glPos_eq_ker_glPosToPSL2R`, `glPosQuotCenterEquivPSL2R`, `glPosScaleDiag`, `glPosToPSL2R_ofEntries_transpose`, `ofEntries_two_scalar_ne_one_and_glPosToPSL2R_eq_one`
- `Matrix.ProjectiveSpecialLinearGroup.scaleDiag`, `scaleDiag_def`, `scaleDiag_one`, `scaleDiag_mul`, `scaleDiag_inv`, `scaleDiag_transpose`, `scaleDiag_mul_upperRightHom_mul_inv`, `scaleDiag_two_mul_upperRightHom_one_ne`
- `Matrix.ProjGenLinGroup.scaleDiag`, `scaleDiag_def`, `scaleDiag_one`, `scaleDiag_mul`, `scaleDiag_inv`, `toPGL_scaleDiag`, `scaleDiag_neg_one_notMem_range_toPGL`

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*


### Quotient-Fixing Parabolic Subgroups, Rank-Two Pair Bases, and Coset Intersections

`PaperLib.LinearAlgebra.GeneralLinearGroup.QuotientFixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/QuotientFixing.lean) · 28 public theorems · 5 definitions · 687 lines

Given an $R$-submodule $W \le M$ over an associative ring $R$, the *quotient-fixing subgroup* $Q_R(M, W) \coloneqq \{g \in \mathrm{GL}_R(M) \mid \forall x \in M,\; g(x) - x \in W\}$ consists of all linear automorphisms inducing the identity on the quotient module $M / W$:

- unconditionally (without finiteness or direct-summand hypotheses), `quotientFixingSubgroup W` is a subgroup of `GeneralLinearGroup R M` satisfying the normal filtration `unipotentRadical W ≤ quotientFixingSubgroup W ≤ submoduleStabilizer W`, equals the ambient image of `(quotientSubmoduleHom W).ker`, and transports naturally under linear isomorphisms (`conj_quotientFixingSubgroup`);
- on a two-dimensional vector space `V` over an arbitrary field `F`, any nonzero vector `v` and vector `w ∉ F ∙ v` form an ordered basis `pairBasis hV hv hw : Module.Basis (Fin 2) F V`, giving explicit $2 \times 2$ matrix characterizations of point stabilizers, line stabilizers, and `quotientFixingSubgroup (F ∙ w)`, from which any two elements `g₁, g₂ ∈ quotientFixingSubgroup (F ∙ w)` over *any* field `F` (finite or infinite) agree on a common nonzero vector (`exists_ne_zero_smul_eq_of_mem_quotientFixingSubgroup`);
- for any subgroup `slSubgroup F V ≤ G`, `(quotientFixingSubgroup (F ∙ w)).subgroupOf G` is in explicit bijection with `F × G.map det` (`quotientFixingSpanEquivProdDet`), yielding the exact cardinality identity `|F| * |G.map det|` (`natCard_quotientFixing_comap_span_fin_two`), together with a concrete rank-two witness over `ZMod 5` exhibiting strictness of both inclusions `(unipotentRadical W).map _ < quotientFixingSubgroup W < submoduleStabilizer W`.

**Main declarations**

- `LinearMap.GeneralLinearGroup.quotientFixingSubgroup`, `LinearMap.GeneralLinearGroup.quotientFixingSubgroup_le_submoduleStabilizer`, `LinearMap.GeneralLinearGroup.map_ker_quotientSubmoduleHom_eq_quotientFixingSubgroup`, `LinearMap.GeneralLinearGroup.unipotentRadical_map_le_quotientFixingSubgroup`, `LinearMap.GeneralLinearGroup.conj_quotientFixingSubgroup`: unconditional quotient-fixing subgroup and its position between the unipotent radical and the parabolic stabilizer.
- `LinearMap.GeneralLinearGroup.linearIndependent_pair_of_notMem_span`, `LinearMap.GeneralLinearGroup.pairBasis`, `LinearMap.GeneralLinearGroup.mem_stabilizer_nonzeroVectors_iff_matrix`, `LinearMap.GeneralLinearGroup.mem_submoduleStabilizer_span_iff_matrix`, `LinearMap.GeneralLinearGroup.mem_quotientFixingSubgroup_span_iff_matrix`, `LinearMap.GeneralLinearGroup.smul_of_mem_quotientFixingSubgroup_span`: rank-two ordered pair basis and $2 \times 2$ matrix characterizations.
- `LinearMap.GeneralLinearGroup.exists_ne_zero_smul_eq_self_of_mem_quotientFixingSubgroup`, `LinearMap.GeneralLinearGroup.exists_ne_zero_smul_eq_of_mem_quotientFixingSubgroup`: common nonzero vector agreement for pairs in `quotientFixingSubgroup (F ∙ w)` over arbitrary fields.
- `LinearMap.GeneralLinearGroup.quotientFixingSpanEquivProdDet`, `LinearMap.GeneralLinearGroup.natCard_quotientFixing_comap_span_fin_two`: explicit product bijection with `F × G.map det` and exact finite-field cardinality when `slSubgroup F V ≤ G`.
- `LinearMap.GeneralLinearGroup.zmodFiveSecondLine`, `LinearMap.GeneralLinearGroup.unipotentRadical_map_lt_quotientFixingSubgroup_zmod_five`, `LinearMap.GeneralLinearGroup.quotientFixingSubgroup_lt_submoduleStabilizer_zmod_five`: strict three-step parabolic chain witness on `Fin 2 → ZMod 5`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*


### Centralizers of Finite- and Infinite-Order Elements in $\mathrm{GL}_2(\mathbb{Z})$

`PaperLib.LinearAlgebra.GeneralLinearGroup.RankTwoCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/RankTwoCentralizer.lean) · 5 public theorems · 2 definitions · 1,478 lines

This module explicitly determines the centralizer $C_{\mathrm{GL}_2(\mathbb{Z})}(g)$ of every element $g \in \mathrm{GL}_2(\mathbb{Z}) = \mathrm{GL}(\mathrm{Fin}\;2, \mathbb{Z})$:

- For torsion elements $g$ of order $2$ ($g \neq -I_2$) or order $4$, $C_{\mathrm{GL}_2(\mathbb{Z})}(g) = \{\pm I_2, \pm g\}$.
- For torsion elements $g$ of order $3$ or order $6$, $C_{\mathrm{GL}_2(\mathbb{Z})}(g) = \{\pm I_2, \pm g, \pm g^{-1}\}$.
- For infinite-order elements $g$ (both parabolic with $\mathrm{tr}(g)^2 - 4\det(g) = 0$ and hyperbolic with $\mathrm{tr}(g)^2 - 4\det(g) > 0$), there exists an infinite-order element $b \in \mathrm{GL}_2(\mathbb{Z})$ such that $C_{\mathrm{GL}_2(\mathbb{Z})}(g) = \{\pm b^m \mid m \in \mathbb{Z}\}$.

**Main declarations**

- `Matrix.GeneralLinearGroup.centralizer_eq_of_orderOf_eq_two`: centralizer of an order-$2$ involution $g \neq -1$ is `{1, -1, g, -g}`.
- `Matrix.GeneralLinearGroup.centralizer_eq_of_orderOf_eq_four`: centralizer of an order-$4$ element $g$ is `{1, -1, g, -g}`.
- `Matrix.GeneralLinearGroup.centralizer_eq_of_orderOf_eq_three`: centralizer of an order-$3$ element $g$ is `{1, -1, g, -g, g⁻¹, -g⁻¹}`.
- `Matrix.GeneralLinearGroup.centralizer_eq_of_orderOf_eq_six`: centralizer of an order-$6$ element $g$ is `{1, -1, g, -g, g⁻¹, -g⁻¹}`.
- `Matrix.GeneralLinearGroup.exists_orderOf_eq_zero_centralizer_eq`: centralizer of an infinite-order element $g$ has the form `{h | ∃ m : ℤ, h = b ^ m ∨ h = -(b ^ m)}` for some infinite-order element `b : GL (Fin 2) ℤ`.

**Sources**: [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*; [Baake & Roberts 1997](https://doi.org/10.1088/0305-4470/30/5/020), *Reversing symmetry group of GL(2, Z) and PGL(2, Z) matrices with connections to cat maps and trace maps*


### Real Projective Line Action and Intrinsic Möbius Interval Calculus for `PSL(2, ℝ)`

`PaperLib.LinearAlgebra.GeneralLinearGroup.RealMobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/RealMobius.lean) · 48 public theorems · 4 definitions · 507 lines

Flags: 2 formalization caveats

This module connects the projective descent `glPosToPSL2R` and diagonal scaling elements to the Möbius action on the projective line `OnePoint ℝ`, and develops both the coordinate real Möbius calculus (`Real.mobiusFun`) and the intrinsic coordinate-free real Möbius evaluation calculus (`Matrix.ProjectiveSpecialLinearGroup.evalReal`) on intervals under standard Lean axioms:

- **`OnePoint` action bridges & scaling injectivity**: compatibility of `glPosToPSL2R` and `ofEntries` with the Möbius action on `OnePoint ℝ`, explicit action formulas and injectivity for `Matrix.ProjectiveSpecialLinearGroup.scaleDiag` and `Matrix.ProjGenLinGroup.scaleDiag`.
- **Coordinate real Möbius calculus (`Real.mobiusFun`)**: strict monotonicity, continuity, and half-open interval bijectivity of `x ↦ (a * x + b) / (c * x + d)` when `0 < a * d - b * c` and `c * x + d ≠ 0` on `[u, v]`, together with a concrete benchmark on `[0, 1) → [1, 3 / 2)`.
- **Intrinsic `PSL(2, ℝ)` real Möbius evaluation (`HasNoPoleAt`, `HasNoPoleOn`, `evalReal`)**: pole-avoidance predicates, real evaluation on `ℝ`, identity/scaling/translation/composition/ inversion laws, agreement with `Real.mobiusFun` on `glPosToPSL2R (ofEntries a b c d hdet)`, and coordinate-free strict monotonicity, continuity, and `[u, v)` bijectivity on pole-free intervals, plus a concrete transpose product-reversal witness on `OnePoint ℝ`.

**Main declarations**

- `OnePoint.glPosToPSL2R_smul`, `OnePoint.ofEntries_smul_coe_eq_ite`, `OnePoint.ofEntries_smul_infty_eq_ite`, `OnePoint.glPosToPSL2R_ofEntries_smul_coe_eq_ite`, `OnePoint.glPosToPSL2R_ofEntries_smul_infty_eq_ite`, `OnePoint.ofEntries_smul_coe_eq_mobiusFun`, `OnePoint.glPosToPSL2R_ofEntries_smul_coe_eq_mobiusFun`
- `Matrix.ProjectiveSpecialLinearGroup.scaleDiag_smul_coe`, `Matrix.ProjectiveSpecialLinearGroup.scaleDiag_smul_infty`, `Matrix.ProjectiveSpecialLinearGroup.scaleDiag_inj`, `Matrix.ProjectiveSpecialLinearGroup.scaleDiag_eq_one_iff`
- `Matrix.ProjGenLinGroup.scaleDiag_smul_coe`, `Matrix.ProjGenLinGroup.scaleDiag_smul_infty`, `Matrix.ProjGenLinGroup.scaleDiag_inj`, `Matrix.ProjGenLinGroup.scaleDiag_eq_one_iff`
- `Real.mobiusFun`, `Real.mobiusFun_def`, `Real.mobiusFun_apply`, `Real.strictMonoOn_mobiusFun_Icc`, `Real.strictMonoOn_mobiusFun_Ico`, `Real.continuousOn_mobiusFun_Icc`, `Real.continuousOn_mobiusFun_Ico`, `Real.bijOn_mobiusFun_Ico`, `Real.bijOn_mobiusFun_Ico_benchmark`
- `Matrix.ProjectiveSpecialLinearGroup.HasNoPoleAt`, `Matrix.ProjectiveSpecialLinearGroup.HasNoPoleOn`, `Matrix.ProjectiveSpecialLinearGroup.evalReal`, `Matrix.ProjectiveSpecialLinearGroup.coe_evalReal`, `Matrix.ProjectiveSpecialLinearGroup.evalReal_one`, `Matrix.ProjectiveSpecialLinearGroup.evalReal_scaleDiag`, `Matrix.ProjectiveSpecialLinearGroup.evalReal_upperRightHom`, `Matrix.ProjectiveSpecialLinearGroup.hasNoPoleAt_mul`, `Matrix.ProjectiveSpecialLinearGroup.evalReal_mul`, `Matrix.ProjectiveSpecialLinearGroup.hasNoPoleAt_inv_evalReal`, `Matrix.ProjectiveSpecialLinearGroup.evalReal_inv_evalReal`, `Matrix.ProjectiveSpecialLinearGroup.exists_eq_glPosToPSL2R_ofEntries`, `Matrix.ProjectiveSpecialLinearGroup.hasNoPoleAt_glPosToPSL2R_ofEntries_iff`, `Matrix.ProjectiveSpecialLinearGroup.evalReal_glPosToPSL2R_ofEntries`, `Matrix.ProjectiveSpecialLinearGroup.strictMonoOn_evalReal_Icc`, `Matrix.ProjectiveSpecialLinearGroup.continuousOn_evalReal_Icc`, `Matrix.ProjectiveSpecialLinearGroup.strictMonoOn_evalReal_Ico`, `Matrix.ProjectiveSpecialLinearGroup.continuousOn_evalReal_Ico`, `Matrix.ProjectiveSpecialLinearGroup.bijOn_evalReal_Ico`, `Matrix.ProjectiveSpecialLinearGroup.transpose_mul_ne_mul_transpose_scaleDiag_upperRightHom`

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Relative Normal Closure and Relative Elementary Linear Subgroups

`PaperLib.LinearAlgebra.GeneralLinearGroup.RelativeElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/RelativeElementary.lean) · 42 public theorems · 3 definitions · 472 lines

This module develops two reusable foundational components for elementary linear groups under standard Lean axioms:

1. **Relative normal closure (`Subgroup.normalClosureIn`)**: given subgroups `H G : Subgroup Γ`, `Subgroup.normalClosureIn H G` is the subgroup generated by all `G`-conjugates `g * h * g⁻¹` of elements `h ∈ H` with `g ∈ G`, together with its universal property (`Subgroup.normalClosureIn_le_iff`), conjugation stability under `G` (`Subgroup.normalClosureIn_conj_mem`), functoriality (`Subgroup.map_normalClosureIn`), generator characterization (`Subgroup.normalClosureIn_eq_closure_gen_conj`), and lattice laws.
2. **Relative elementary linear subgroups (`Matrix.GeneralLinearGroup.elementaryIdealSubgroup`, `Matrix.GeneralLinearGroup.relElementarySubgroup`)**: for a left ideal `I : Ideal R`, `elementaryIdealSubgroup n I` is generated by elementary transvections `e_{ij}(x)` with `x ∈ I`, and `relElementarySubgroup n R I` is its normal closure in `TauCeti.elementarySubgroup n R`. Over a commutative ring `R`, every element has determinant `1`, reduces to `1` modulo `I`, and is closed under inverse-transpose and transposition.

**Main declarations**

- `Subgroup.normalClosureIn`, `Subgroup.normalClosureIn_def`, `Subgroup.normalClosureIn_le`, `Subgroup.le_normalClosureIn`, `Subgroup.normalClosureIn_conj_mem`, `Subgroup.normalClosureIn_le_iff`, `Subgroup.normalClosureIn_eq_closure_gen_conj`, `Subgroup.map_normalClosureIn`, `Subgroup.normalClosureIn_mono`, `Subgroup.normalClosureIn_top_right`, `Subgroup.normalClosureIn_self`, `Subgroup.normalClosureIn_bot_left`.
- `Matrix.GeneralLinearGroup.elementaryIdealSubgroup`, `Matrix.GeneralLinearGroup.elementaryIdealSubgroup_def`, `Matrix.GeneralLinearGroup.transvectionUnit_mem_elementaryIdealSubgroup`, `Matrix.GeneralLinearGroup.elementaryIdealSubgroup_le_iff`, `Matrix.GeneralLinearGroup.elementaryIdealSubgroup_le_elementarySubgroup`, `Matrix.GeneralLinearGroup.map_elementaryIdealSubgroup_le`.
- `Matrix.GeneralLinearGroup.relElementarySubgroup`, `Matrix.GeneralLinearGroup.relElementarySubgroup_def`, `Matrix.GeneralLinearGroup.relElementarySubgroup_le_elementarySubgroup`, `Matrix.GeneralLinearGroup.elementaryIdealSubgroup_le_relElementarySubgroup`, `Matrix.GeneralLinearGroup.relElementarySubgroup_conj_mem`, `Matrix.GeneralLinearGroup.mem_elementarySubgroup_det_eq_one`, `Matrix.GeneralLinearGroup.mem_relElementarySubgroup_det_eq_one`, `Matrix.GeneralLinearGroup.relElementarySubgroup_le_ker_map`, `Matrix.GeneralLinearGroup.inverseTranspose_mem_elementarySubgroup`, `Matrix.GeneralLinearGroup.inverseTranspose_mem_relElementarySubgroup`, `Matrix.GeneralLinearGroup.transpose_mem_elementarySubgroup`, `Matrix.GeneralLinearGroup.transpose_mem_relElementarySubgroup`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Milnor 1971](https://openalex.org/W1600092771), *Introduction to Algebraic K-Theory*; [Bak 1982](https://doi.org/10.1007/bfb0061897), *Subgroups of the general linear group normalized by relative elementary groups*; [You 2011](https://doi.org/10.1016/j.jpaa.2011.12.003), *Subgroups of classical groups normalized by relative elementary groups*


### Scalar Homotheties, Transvections, Center Classification, and the Projective General Linear Group

`PaperLib.LinearAlgebra.GeneralLinearGroup.ScalarCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/ScalarCenter.lean) · 59 public theorems · 12 definitions · 832 lines

This module develops the coordinate-free theory of scalar homotheties, elementary transvections, the center of $\mathrm{GL}_R(M)$, and the projective general linear group $\mathrm{PGL}_R(M)$:

- over any commutative semiring $R$ and $R$-module $M$, the scalar homothety homomorphism `LinearMap.GeneralLinearGroup.scalar` ($R^\times \to \mathrm{GL}_R(M)$), its centrality, injectivity on faithful modules, transport under linear equivalences, and compatibility with matrix scalar homotheties along finite bases;
- over any associative ring $R$ and additive-group left $R$-module $M$, coordinate-free elementary transvections `LinearMap.GeneralLinearGroup.transvection`, their unipotence of index two, the pointwise commutator criterion `LinearMap.GeneralLinearGroup.commute_transvection_iff`, and an explicit pair of unipotent transvections on $\mathbb{Z} \times \mathbb{Z}$ whose product is not unipotent;
- over any commutative ring $R$ and free $R$-module $M$ of arbitrary (finite, infinite, or zero) rank, the center classification `LinearMap.GeneralLinearGroup.center_eq_range_scalar` ($Z(\mathrm{GL}_R(M)) = \mathrm{im}(\sigma_{R, M})$), the canonical group isomorphism `LinearMap.GeneralLinearGroup.scalarEquivCenter` ($R^\times \simeq Z(\mathrm{GL}_R(M))$) on faithful free modules, non-vacuity witnesses on $\mathbb{Q} \times \mathbb{Q}$, and a sharp non-free counterexample `LinearMap.GeneralLinearGroup.shearIntZModTwo` on the faithful finitely generated $\mathbb{Z}$-module $\mathbb{Z} \times (\mathbb{Z}/2\mathbb{Z})$ showing $\mathrm{im}(\sigma_{\mathbb{Z}, M}) \subsetneq Z(\mathrm{GL}_{\mathbb{Z}}(M))$;
- over any semiring $R$ and left $R$-module $M$ (and specialized to commutative rings and free modules), the coordinate-free projective general linear group `LinearMap.ProjGenLinGroup`, its universal quotient projection and lifting over free modules, functorial transport under linear equivalences, finite-basis isomorphism with `Matrix.ProjGenLinGroup`, and canonical left action on the submodule lattice `Submodule R M` when $M$ is free over $R$.

**Main declarations**

- `LinearMap.GeneralLinearGroup.scalar`: the scalar homothety homomorphism $R^\times \to \mathrm{GL}_R(M)$ induced by `algebraMap R (Module.End R M)`.
- `LinearMap.GeneralLinearGroup.scalar_commute`, `LinearMap.GeneralLinearGroup.range_scalar_le_center`, `LinearMap.GeneralLinearGroup.scalar_injective`, `LinearMap.GeneralLinearGroup.congrLinearEquiv_scalar`, `LinearMap.GeneralLinearGroup.toLin'_scalar`: centrality, faithfulness, functoriality, and matrix-basis compatibility of scalar homotheties.
- `LinearMap.GeneralLinearGroup.transvection`, `LinearMap.GeneralLinearGroup.sub_one_transvection_sq`, `LinearMap.GeneralLinearGroup.isUnipotent_transvection`, `LinearMap.GeneralLinearGroup.commute_transvection_iff`: coordinate-free elementary transvections in $\mathrm{GL}_R(M)$, their unipotence, and their commutation criterion.
- `LinearMap.GeneralLinearGroup.intTransvectionUpper`, `LinearMap.GeneralLinearGroup.intTransvectionLower`, `LinearMap.GeneralLinearGroup.not_isUnipotent_intTransvectionUpper_mul_lower`: unipotent transvections on $\mathbb{Z} \times \mathbb{Z}$ whose product is not unipotent.
- `LinearMap.GeneralLinearGroup.center_eq_range_scalar`, `LinearMap.GeneralLinearGroup.mem_center_iff_of_free`, `LinearMap.GeneralLinearGroup.scalarEquivCenter`: center classification and unit-group isomorphism for $\mathrm{GL}_R(M)$ over arbitrary-rank free modules.
- `LinearMap.GeneralLinearGroup.shearIntZModTwo`, `LinearMap.GeneralLinearGroup.range_scalar_lt_center_int_prod_zmod_two`: non-scalar central shear on the faithful finitely generated non-free $\mathbb{Z}$-module $\mathbb{Z} \times (\mathbb{Z}/2\mathbb{Z})$.
- `LinearMap.ProjGenLinGroup`, `LinearMap.ProjGenLinGroup.mk`, `LinearMap.ProjGenLinGroup.liftOfFree`, `LinearMap.ProjGenLinGroup.congrLinearEquiv`, `LinearMap.ProjGenLinGroup.equivMatrixPGL`, `LinearMap.ProjGenLinGroup.instMulActionSubmodule`: coordinate-free projective general linear group, universal lifting, functoriality, matrix identification, and submodule lattice action.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Elementary Subgroups of `SL_n`, `GE_2`-Rings, and Transvection Generation

`PaperLib.LinearAlgebra.GeneralLinearGroup.SpecialLinearElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/SpecialLinearElementary.lean) · 32 public theorems · 12 definitions · 924 lines

For a finite index type `n` and a commutative ring `R`, this module develops the elementary subgroup `Matrix.SpecialLinearGroup.elementaryGroup n R` of `SL_n(R)` (the preimage of `TauCeti.elementarySubgroup n R` along `Matrix.SpecialLinearGroup.toGL`), characterizes P. M. Cohn's `GE_2`-ring class `Ring.IsGE2Ring R` (from `PaperLib.RingTheory.UnimodularRow.KrullStableRank`) in terms of `elementaryGroup (Fin 2) R`, proves transvection generation of `SL_m(R)` over fields, `ℤ`, Euclidean domains, and Laurent polynomial rings over fields, and develops `GL_n(R)`-conjugation on `SL_n(R)`.

**Main declarations**

- `Matrix.SpecialLinearGroup.elementaryGroup`, `Matrix.SpecialLinearGroup.elementaryGroup_eq_closure`, `Matrix.SpecialLinearGroup.map_toGL_elementaryGroup`, `Matrix.SpecialLinearGroup.map_elementaryGroup_le`: the elementary subgroup of `SL_n(R)` and its closure and functoriality properties.
- `Ring.isGE2Ring_iff_elementaryGroup_eq_top`: characterization of Cohn's `GE_2`-ring property `Ring.IsGE2Ring R` as `E_2(R) = SL_2(R)`.
- `Matrix.SpecialLinearGroup.elementaryGroup_eq_top_of_field`, `Matrix.SpecialLinearGroup.elementaryGroup_fin_int_eq_top`, `Matrix.SpecialLinearGroup.elementaryGroup_eq_top_of_euclideanDomain`, `Matrix.SpecialLinearGroup.elementaryGroup_laurentPolynomial_eq_top`: transvection generation over fields, `ℤ`, Euclidean domains, and Laurent polynomial rings `F[T;T⁻¹]` over a field `F`, with `GE_2` corollaries `Ring.isGE2Ring_of_field`, `Ring.isGE2Ring_of_euclideanDomain`, `Ring.isGE2Ring_polynomial`, `Ring.isGE2Ring_laurentPolynomial`, and `Ring.isGE2Ring_laurentPolynomial_rat`.
- `Matrix.SpecialLinearGroup.conjByGL`, `Matrix.SpecialLinearGroup.conjByGL_finTwo_eq_conjGL`, `Matrix.SpecialLinearGroup.conjGL_apply_coe`, `Matrix.SpecialLinearGroup.conjGL_map`, `Matrix.SpecialLinearGroup.conjGL_transvection_zero_one_diag`, `Matrix.SpecialLinearGroup.conjGL_transvection_one_zero_diag`, `Matrix.SpecialLinearGroup.diag2nUnit_inv_eq_transvection_word`, `Matrix.SpecialLinearGroup.diag2nUnit_inv_zpow_conj_transvection_same`, `Matrix.SpecialLinearGroup.diag2nUnit_inv_zpow_conj_transvection_symm`: conjugation of `SL_n(R)` by `GL_n(R)`, identification on `Fin 2` with `conjGL`, and explicit `2 × 2` diagonal conjugation formulas.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Cohn 1966](https://doi.org/10.1007/bf02684355), *On the structure of the G L 2 of a ring*; [Milnor 1971](https://openalex.org/W1600092771), *Introduction to Algebraic K-Theory*


### Suslin's Elementary Transvection Lemma

`PaperLib.LinearAlgebra.GeneralLinearGroup.SuslinElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/SuslinElementary.lean) · 26 public theorems · 1 definitions · 582 lines

This module constructs orthogonal rank-one transvections `unimodularOrthUnit d w hdw` and proves Suslin's elementary transvection lemma (both left-sided and right-sided, absolute and relative to an ideal `I`) under standard Lean axioms.

**Main declarations**

- `Matrix.GeneralLinearGroup.one_add_vecMulVec_mul_one_sub`, `Matrix.GeneralLinearGroup.one_sub_vecMulVec_mul_one_add`, `Matrix.GeneralLinearGroup.unimodularOrthUnit`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_def`, `Matrix.GeneralLinearGroup.coe_unimodularOrthUnit`, `Matrix.GeneralLinearGroup.coe_inv_unimodularOrthUnit`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_zero`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_inv`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_add`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_add_left`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_comm_same_left`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_smul_single_smul_single`, `Matrix.GeneralLinearGroup.commutatorElement_unimodularOrthUnit`, `Matrix.GeneralLinearGroup.map_unimodularOrthUnit`, `Matrix.GeneralLinearGroup.det_unimodularOrthUnit`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_transpose`.
- `Matrix.GeneralLinearGroup.eq_zero_of_dotProduct_eq_zero_of_card_eq_one`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_eq_one_of_card_eq_one`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_mem_relElementarySubgroup_of_card_eq_one`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_mem_elementarySubgroup_of_card_eq_one`.
- `Matrix.GeneralLinearGroup.unimodularOrthUnit_mem_relElementarySubgroup`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_mem_elementarySubgroup`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_right_mem_relElementarySubgroup`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_right_mem_elementarySubgroup`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_int_finThree_mem_elementarySubgroup`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_int_finThree_ne_one`, `Matrix.GeneralLinearGroup.unimodularOrthUnit_int_finThree_mem_relElementarySubgroup`.

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Suslin 1977](https://doi.org/10.1070/im1977v011n02abeh001709), *On the structure of the special linear group over polynomial rings*


### Cardinality of Finite General Linear Groups over $\mathbb{Z}/d\mathbb{Z}$

`PaperLib.LinearAlgebra.GeneralLinearGroup.ZModCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/ZModCard.lean) · 18 public theorems · 4 definitions · 436 lines

This module establishes the Chinese remainder decomposition and exact cardinality formulas for the finite general linear groups $\mathrm{GL}_r(\mathbb{Z}/d\mathbb{Z})$:

- `Matrix.GeneralLinearGroup.glPiEquiv`: product-of-rings isomorphism $\mathrm{GL}_n(\prod_i R_i) \simeq^* \prod_i \mathrm{GL}_n(R_i)$ for arbitrary rings $R_i$.
- `Matrix.GeneralLinearGroup.glZModEquivPiPrimePow`: Chinese remainder decomposition $\mathrm{GL}_n(\mathbb{Z}/d\mathbb{Z}) \simeq^* \prod_{p \mid d} \mathrm{GL}_n(\mathbb{Z}/p^{v_p(d)}\mathbb{Z})$.
- `Matrix.GeneralLinearGroup.map_zmodCastHom_surjective`, `Matrix.GeneralLinearGroup.kerMapZModCastHomEquiv`, and `Matrix.GeneralLinearGroup.natCard_ker_map_zmodCastHom`: for every prime $p$ and $m \ge 1$, the reduction $\mathrm{GL}_r(\mathbb{Z}/p^{m+1}\mathbb{Z}) \to \mathrm{GL}_r(\mathbb{Z}/p^m\mathbb{Z})$ is surjective with kernel isomorphic to $(M_r(\mathbb{Z}/p\mathbb{Z}), +)$ of cardinality $p^{r^2}$.
- `Matrix.GeneralLinearGroup.natCard_zmod_prime_pow_eq_prod`, `Matrix.GeneralLinearGroup.natCard_zmod_prime_pow_eq_cardGL`, `Matrix.GeneralLinearGroup.natCard_zmod_prime_pow_pos`: exact prime-power cardinality $|\mathrm{GL}_r(\mathbb{Z}/p^m\mathbb{Z})| = p^{(m - 1)r^2} \prod_{j=0}^{r-1} (p^r - p^j)$.
- `Matrix.GeneralLinearGroup.natCard_zmod`, `Matrix.GeneralLinearGroup.natCard_zmod_eq_prod`, `Matrix.GeneralLinearGroup.natCard_zmod_pos`: exact cardinality of $\mathrm{GL}_r(\mathbb{Z}/d\mathbb{Z})$ for any nonzero $d \in \mathbb{N}$.
- `Matrix.GeneralLinearGroup.natCard_zmod_zero_dim`, `Matrix.GeneralLinearGroup.natCard_zmod_four_two`, `Matrix.GeneralLinearGroup.natCard_zmod_six_two`: concrete evaluations.

**Public declarations** (extracted from source; the module docstring lists none)

`glPiEquiv`, `glPiEquiv_def`, `glPiEquiv_apply`, `glPiEquiv_symm_apply`, `glZModEquivPiPrimePow`, `glZModEquivPiPrimePow_def`, `glZModEquivPiPrimePow_apply`, `map_zmodCastHom_surjective`, `kerMapZModCastHomEquiv`, `kerMapZModCastHomEquiv_apply`, `kerMapZModCastHomEquiv_symm_apply`, `natCard_ker_map_zmodCastHom`, `natCard_zmod_prime_pow_eq_cardGL`, `natCard_zmod_prime_pow_eq_prod`, `natCard_zmod_prime_pow_pos`, `natCard_zmod`, `natCard_zmod_eq_prod`, `natCard_zmod_pos`, `natCard_zmod_zero_dim`, `natCard_zmod_four_two`, `natCard_zmod_six_two`

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*


### Zariski Closure, Solvability Persistence, Metabelian Borels, and Semisimple Triviality in GL

`PaperLib.LinearAlgebra.GeneralLinearGroup.ZariskiClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/GeneralLinearGroup/ZariskiClosure.lean) · 79 public theorems · 17 definitions · 1,431 lines

This module develops the polynomial Zariski closure inside `Matrix.GeneralLinearGroup ι R` and coordinate-free `LinearMap.GeneralLinearGroup R M` over an arbitrary commutative ring $R$, proves persistence of commutators, derived series, and solvability under Zariski closure, establishes metabelianness of upper-triangular Borel subgroups in $\mathrm{GL}_2(R)$, $\mathrm{SL}_2(R)$, and indexed products $\mathrm{SL}_2(R)^\iota$, and proves solvable-semisimple triviality and finite-index finiteness corollaries.

**Main declarations**

- `Matrix.GeneralLinearGroup.coordEval`, `Matrix.GeneralLinearGroup.vanishingIdeal`, `Matrix.GeneralLinearGroup.zariskiClosure`, `Matrix.GeneralLinearGroup.zariskiClosureSubgroup`: coordinate-ring evaluation on $\mathrm{GL}_\iota(R)$ (matrix entries and inverse determinant), vanishing ideal, Zariski closure operator, and Zariski-closed subgroup construction.
- `Matrix.GeneralLinearGroup.image_zariskiClosure_subset_of_pullback`, `Matrix.GeneralLinearGroup.conj_zariskiClosure`, `Matrix.GeneralLinearGroup.reindexEquiv_zariskiClosure`: polynomial pullback continuity, conjugation equivariance, and coordinate-reindexing equivariance of Zariski closure.
- `Matrix.GeneralLinearGroup.commutator_zariskiClosureSubgroup_le`, `Matrix.GeneralLinearGroup.map_derivedSeries_zariskiClosureSubgroup_le`, `Matrix.GeneralLinearGroup.derivedSeries_zariskiClosureSubgroup_eq_bot_iff`, `Matrix.GeneralLinearGroup.derivedWord_zariskiClosureSubgroup_eq_one`, `Matrix.GeneralLinearGroup.isSolvable_zariskiClosureSubgroup_iff`, `Matrix.GeneralLinearGroup.isMulCommutative_zariskiClosureSubgroup`: persistence of commutators, derived series, derived words, solvability, abelianness, and metabelianness under Zariski closure.
- `LinearMap.GeneralLinearGroup.zariskiClosureOfBasis`, `LinearMap.GeneralLinearGroup.zariskiClosureOfBasis_eq`, `LinearMap.GeneralLinearGroup.zariskiClosure`, `LinearMap.GeneralLinearGroup.zariskiClosureSubgroup`, `LinearMap.GeneralLinearGroup.derivedSeries_zariskiClosureSubgroup_eq_bot_iff`, `LinearMap.GeneralLinearGroup.isSolvable_zariskiClosureSubgroup_iff`: basis-independent Zariski closure and solvability persistence on finitely generated free modules.
- `Matrix.GeneralLinearGroup.derivedSeries_upperTriangularSubgroup_two`, `Matrix.GeneralLinearGroup.isSolvable_upperTriangularSubgroup`, `Matrix.GeneralLinearGroup.map_toLin_upperTriangularSubgroup`, `Matrix.SpecialLinearGroup.upperTriangularSubgroup`, `Matrix.SpecialLinearGroup.derivedSeries_upperTriangularSubgroup_two`, `Matrix.SpecialLinearGroup.piUpperTriangularSL2`, `Matrix.SpecialLinearGroup.derivedSeries_piUpperTriangularSL2_two`: metabelianness and solvability of upper-triangular subgroups in $\mathrm{GL}_2(R)$, $\mathrm{SL}_2(R)$, and $\mathrm{SL}_2(R)^\iota$, and identification with `LinearMap.GeneralLinearGroup.submoduleStabilizer` of the standard line in $R^2$.
- `Group.subsingleton_of_isSolvable_of_derivedSeries_one_eq_top`, `Group.subsingleton_of_isSolvable_of_no_nontrivial_abelian_normal`, `Group.eq_bot_and_finite_of_isSolvable_of_derivedSeries_one_eq_top`, `Group.eq_bot_and_finite_of_isSolvable_of_no_nontrivial_abelian_normal`, `Matrix.GeneralLinearGroup.eq_bot_and_finite_of_isSolvable_zariskiClosure`, `LinearMap.GeneralLinearGroup.eq_bot_and_finite_of_isSolvable_zariskiClosure`: solvable semisimple triviality and finite-index finiteness corollaries for Zariski closures.
- Concrete nontrivial witnesses over $\mathbb{Q}$: `Matrix.GeneralLinearGroup.derivedSeries_upperTriangularSubgroup_one_ne_bot_rat`, `Matrix.GeneralLinearGroup.strict_lt_zariskiClosureSubgroup_zpowers_shear_rat`, and `Matrix.SpecialLinearGroup.isPerfect_and_not_isSolvable_fin_two_rat`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Wehrfritz 1973](https://doi.org/10.1007/978-3-642-87081-1), *Infinite Linear Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


