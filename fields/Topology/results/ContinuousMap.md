# Continuous Map

Area `PaperLib.Topology.ContinuousMap` of DeepMind's PaperLib: 42 modules, 1,693 public theorems, 353 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AscoliSpace` | 52 | Ascoli, $k_{\mathbb{R}}$, and $s_{\mathbb{R}}$ Spaces |
| `BanachStone` | 34 | The Banach–Stone Theorem for $C_0$ and $C$ |
| `BoundedPointwise` | 28 | Bounded Continuous Functions and Continuous Linear Functionals in Pointwise Convergence |
| `CEmbedded` | 32 | $C$-Embedded and $C^*$-Embedded Subsets, Countable-Factor Product Factorization, and |
| `CTypeRing` | 31 | $C$-Type Intermediate Rings of Continuous Real-Valued Functions |
| `Cocompact/Basic` | 30 | Cocompact Maps, Properness Dictionary, and Pullbacks on $C_0$ |
| `Cocompact/Density` | 23 | Compact-Support Density and Urysohn Bump Functions on $C_0$ |
| `Cocompact/Order` | 34 | Pointwise Order, Lattice Structure, and Real-Part Splitting on $C_0$ |
| `Cocompact/ZeroExtension` | 17 | Isometric Open Zero-Extension on $C_0$ |
| `ContinuousSelection` | 26 | Lower Semicontinuous Set-Valued Maps, Michael's Selection Theorem, and Slater Feasibility |
| `CountableRange` | 27 | Rings of Countable-Range Continuous Functions and $c$-Realcompact Spaces |
| `ExtremePoints` | 19 | Extreme Points of Function-Space Unit Balls and the Arens–Kelley Theorem |
| `FSpace` | 14 | $F$-Spaces, Bézout Function Rings, and Pseudocomplemented Prime Spectra |
| `FeeblyContinuous` | 12 | Feebly Continuous Maps |
| `FunctionallyCountable` | 48 | Functionally Countable Spaces, Discrete Countable Chain Condition, and Countable Extent |
| `HorvathExtension` | 19 | Horvath's Extension Theorem for $c$-Structures and $mc$-Spaces |
| `Ideals/Basic` | 49 | Non-Unital Algebra Equivalences and Closed Ideals of $C_0(X, \mathbb{K})$ |
| `Ideals/GelfandKolmogorov` | 38 | Character Spectrum and Gelfand–Kolmogorov Theory for $C_0(X, \mathbb{K})$ |
| `IntermediateRing` | 57 | Intermediate Rings of Continuous Real-Valued Functions |
| `IntermediateSpectrum` | 40 | Maximal Spectrum and Stone--Čech Compactification of Real Intermediate Rings |
| `LatticeIsomorphism/Basic` | 37 | Linear Lattice Isomorphisms on $C_0(X, \mathbb{R})$ and $C(X, \mathbb{R})$ |
| `LatticeIsomorphism/Bounded` | 32 | Stone–Čech Metric Characterization, $C_b(X, \mathbb{R})$ Lattice Isomorphisms, and Witnesses |
| `MibuFactorization` | 4 | Mibu's Coordinate Factorization Theorem for Compact Hausdorff Products |
| `MichaelSelection` | 19 | Lower Semicontinuous Set-Valued Maps and Michael's Continuous Selection Theorem |
| `ModuleStoneWeierstrass` | 95 | The Nachbin–Prolla Stone–Weierstrass Theorem for Modules |
| `Multiplier` | 62 | Multiplier Algebras of Continuous Functions Vanishing at Infinity |
| `NonnegSemiring` | 54 | The Semiring $C_+(X)$ of Nonnegative Continuous Functions and Realcompact Rigidity |
| `NormParallelPreserver` | 29 | Norm-Parallel and Triangle Equality Attaining Preservers on Function Spaces |
| `OrderedField/Basic` | 61 | Ordered-Field Continuous Functions, Complete $F$-Regularity, and Intermediate Rings |
| `OrderedField/Spaces` | 31 | Cofinality, Cauchy Completeness, $P_F$-Spaces, and Almost $P_F$-Spaces |
| `OrderedField/Ultrafilter` | 71 | $z_F$-Filters, $z_F$-Ultrafilters, Stone Topology, and Maximal Ideals of $C(X, F)$ |
| `PointwiseConvergence` | 94 | Spaces of Continuous Maps with the Topology of Pointwise Convergence |
| `PrimeIdealChain` | 21 | Residue Fields and Prime Ideal Chains in $C(X, \mathbb{R})$ |
| `Quasicontinuous` | 144 | Quasicontinuous Maps and Spaces of Pointwise Quasicontinuous Functions |
| `StoneWeierstrass/Approximation` | 22 | Locally Compact Stone–Weierstrass Approximation and Sharpness Witnesses |
| `StoneWeierstrass/LipschitzDensity` | 11 | Uniform Density of Lipschitz Functions on Compact Metric Spaces |
| `StoneWeierstrass/Unitization` | 36 | Point Separation, Separated Products, and Isometric One-Point Unitization on $C_0$ |
| `StoneWeierstrass/ZeroLocus` | 4 | Zero-Locus Stone–Weierstrass Theorem and Separable-Product Density |
| `SupportIdeal` | 73 | Ideals of Closed Sets, Support Ideals, and Vanishing Subrings |
| `UniformMap` | 68 | Uniform Extended Metric Spaces of Continuous Maps and Lipschitz Composition Estimates |
| `ZeroSetGraph/Basic` | 68 | Zero-Set Intersection Graphs of $C(X, \mathbb{R})$ and $C(X, \mathbb{R}_{\ge 0})$ |
| `ZeroSetGraph/Rigidity` | 27 | Bose--Das Realcompact Graph Rigidity for $\Gamma(C(X))$ |

### Ascoli, $k_{\mathbb{R}}$, and $s_{\mathbb{R}}$ Spaces

`PaperLib.Topology.ContinuousMap.AscoliSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/AscoliSpace.lean) · 52 public theorems · 7 definitions · 1,069 lines

General theory of $k$-continuous functions (`TopologicalSpace.IsKContinuous`), $k_{\mathbb{R}}$-spaces (`TopologicalSpace.IsKRSpace`), $s_{\mathbb{R}}$-spaces (`TopologicalSpace.IsSRSpace`), Ascoli spaces (`TopologicalSpace.IsAscoliSpace`), sequentially Ascoli spaces (`TopologicalSpace.IsSeqAscoliSpace`), $\mathbb{R}$-quotient maps (`TopologicalSpace.IsRQuotientMap`), and locally functionally bounded spaces (`TopologicalSpace.IsLocallyFunctionallyBounded`), together with:

- the implication chain from sequential and compactly generated spaces to $k_{\mathbb{R}}$-spaces, $s_{\mathbb{R}}$-spaces, Ascoli spaces, and sequentially Ascoli spaces (`TopologicalSpace.IsKRSpace.of_compactlyGeneratedSpace`, `TopologicalSpace.IsKRSpace.isAscoliSpace`, `TopologicalSpace.IsAscoliSpace.isSeqAscoliSpace`, `TopologicalSpace.IsSRSpace.of_sequentialSpace`, `TopologicalSpace.IsSRSpace.isSeqAscoliSpace`),
- Arhangel'skii's characterization of $\mathbb{R}$-quotient maps onto Tychonoff spaces via closedness of the adjoint image in $C_p(X)$ (`TopologicalSpace.isRQuotientMap_iff_isClosed_range_comp`),
- the Okunev--Páramo product theorem for $\mathbb{R}$-quotient maps with weakly locally compact cofactors (`TopologicalSpace.IsRQuotientMap.prod_id_of_weaklyLocallyCompactSpace`),
- Narici--Beckenstein's completeness characterization of Tychonoff $k_{\mathbb{R}}$-spaces (`TopologicalSpace.isKRSpace_iff_completeSpace_compactOpen`),
- characterizations of Tychonoff $k_{\mathbb{R}}$-spaces and $s_{\mathbb{R}}$-spaces as $\mathbb{R}$-quotients of disjoint sums of compact Hausdorff spaces and convergent-sequence compactifications (`TopologicalSpace.isKRSpace_iff_exists_rQuotient_sigma_compact`, `TopologicalSpace.isSRSpace_iff_exists_rQuotient_sigma_onePointNat`), and
- stability of Ascoli and sequentially Ascoli spaces under arbitrary topological disjoint sums (`TopologicalSpace.IsAscoliSpace.sigma`, `TopologicalSpace.IsSeqAscoliSpace.sigma`).

**Main declarations**

- `TopologicalSpace.IsKContinuous`, `TopologicalSpace.IsKRSpace`, `TopologicalSpace.IsSRSpace`, `TopologicalSpace.IsAscoliSpace`, `TopologicalSpace.IsSeqAscoliSpace`, `TopologicalSpace.IsRQuotientMap`, `TopologicalSpace.IsLocallyFunctionallyBounded`.
- `TopologicalSpace.isAscoliSpace_iff_continuous_eval`.
- `TopologicalSpace.IsKRSpace.of_compactlyGeneratedSpace`, `TopologicalSpace.IsKRSpace.isAscoliSpace`, `TopologicalSpace.IsAscoliSpace.isSeqAscoliSpace`, `TopologicalSpace.IsSRSpace.of_sequentialSpace`, `TopologicalSpace.IsSRSpace.isSeqAscoliSpace`.
- `TopologicalSpace.isRQuotientMap_iff_isClosed_range_comp`, `TopologicalSpace.IsRQuotientMap.prod_id_of_weaklyLocallyCompactSpace`.
- `TopologicalSpace.isKRSpace_iff_completeSpace_compactOpen`.
- `TopologicalSpace.IsKRSpace.of_isRQuotientMap`, `TopologicalSpace.isKRSpace_iff_exists_rQuotient_sigma_compact`, `TopologicalSpace.IsSRSpace.of_isRQuotientMap`, `TopologicalSpace.isSRSpace_iff_exists_rQuotient_sigma_onePointNat`.
- `TopologicalSpace.IsAscoliSpace.sigma`, `TopologicalSpace.IsSeqAscoliSpace.sigma`.

**Literature-linked results**

- *theorem, exact match* — Definitions of k-continuous functions, kR-spaces, sR-spaces, Ascoli and sequential Ascoli spaces, R-quotient maps, and local functional boundedness. (7 declarations; Gabriyelyan, Grebík, Kąkol & Zdomskyy 2016; Arkhangel'skii 1992)
- *theorem, exact match* — Characterizations of kR-spaces and sR-spaces via compact-open completeness and R-quotients of disjoint unions, permanence under disjoint unions, and Ascoli properties of ℝ. (15 declarations; Gabriyelyan, Grebík, Kąkol & Zdomskyy 2016; Arkhangel'skii 1992)

**Sources**: [Arkhangel'skii 1992](https://doi.org/10.1007/978-94-011-2598-7), *Topological Function Spaces*; Engelking 1989, *General Topology*; [Gabriyelyan, Grebík, Kąkol & Zdomskyy 2016](https://doi.org/10.1016/j.topol.2016.08.026), *The Ascoli property for function spaces*


### The Banach–Stone Theorem for $C_0$ and $C$

`PaperLib.Topology.ContinuousMap.BanachStone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/BanachStone.lean) · 34 public theorems · 9 definitions · 666 lines

For $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, this module establishes the locally compact and compact Banach–Stone theorems via the Arens–Kelley characterization of dual extreme points:

1. **Locally compact Banach–Stone theorem**: Every surjective $\mathbb{K}$-linear isometry $T \colon C_0(X, \mathbb{K}) \simeq_{\ell i} C_0(Y, \mathbb{K})$ between locally compact Hausdorff spaces is uniquely given by $(T f)(y) = u(y) f(\varphi(y))$ for a homeomorphism $\varphi \colon Y \simeq_{\mathrm{top}} X$ (`ZeroAtInftyContinuousMap.banachStoneHomeomorph`) and a continuous unimodular weight $u \in C(Y, \mathbb{K})$ (`ZeroAtInftyContinuousMap.banachStoneWeight`) satisfying $\|u(y)\| = 1$ everywhere. In particular, $X$ and $Y$ are homeomorphic if and only if $C_0(X, \mathbb{K})$ and $C_0(Y, \mathbb{K})$ are $\mathbb{K}$-linearly isometric.
2. **Compact Banach–Stone theorem**: On compact Hausdorff spaces $X$ and $Y$, every surjective $\mathbb{K}$-linear isometry $T \colon C(X, \mathbb{K}) \simeq_{\ell i} C(Y, \mathbb{K})$ is uniquely given by $(T f)(y) = u(y) f(\varphi(y))$ with $u = T(1)$ and $\|u(y)\| = 1$ everywhere, so $X$ and $Y$ are homeomorphic if and only if $C(X, \mathbb{K})$ and $C(Y, \mathbb{K})$ are $\mathbb{K}$-linearly isometric.
3. **Strictness over multiplicative algebra isomorphisms**: On any nonempty topological space $X$, negation $f \mapsto -f$ on $C_b(X, \mathbb{K})$ (and on $C(X, \mathbb{K})$ when $X$ is compact, such as $[0, 1]$) is a surjective $\mathbb{K}$-linear isometry with weight $-1$ that fails to preserve multiplication.

**Main declarations**

- `ZeroAtInftyContinuousMap.weightedCompLinearIsometryEquiv`, `ZeroAtInftyContinuousMap.banachStoneHomeomorph`, `ZeroAtInftyContinuousMap.banachStoneWeight`, `ZeroAtInftyContinuousMap.existsUnique_banachStone`, `ZeroAtInftyContinuousMap.nonempty_homeomorph_iff_nonempty_linearIsometryEquiv`
- `ContinuousMap.weightedCompLinearIsometryEquiv`, `ContinuousMap.banachStoneHomeomorph`, `ContinuousMap.banachStoneWeight`, `ContinuousMap.banachStoneWeight_eq_apply_one`, `ContinuousMap.existsUnique_banachStone`, `ContinuousMap.nonempty_homeomorph_iff_nonempty_linearIsometryEquiv`
- `BoundedContinuousFunction.not_map_mul_negLinearIsometryEquiv`, `ContinuousMap.not_map_mul_negLinearIsometryEquiv`, `ContinuousMap.exists_linearIsometryEquiv_not_map_mul_Icc`

**Literature-linked results**

- *theorem, exact match* — Weighted composition linear isometric equivalences and canonical Banach–Stone homeomorphism and unimodular weight extractors on C₀(X, 𝕜) and C(X, 𝕜). (6 declarations; Stone 1937; Conway 1985)
- *theorem, exact match* — Existence and uniqueness of the Banach–Stone weighted composition factorization for linear isometric equivalences of C₀(X, 𝕜) and compact Hausdorff C(X, 𝕜). (9 declarations; Stone 1937; Conway 1985)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Bounded Continuous Functions and Continuous Linear Functionals in Pointwise Convergence

`PaperLib.Topology.ContinuousMap.BoundedPointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/BoundedPointwise.lean) · 28 public theorems · 5 definitions · 998 lines

This module develops the linear subspace $C_p^*(X)$ of bounded continuous real-valued functions inside $C_p(X, \mathbb{R})$, density properties of subspaces in $C_p(X, \mathbb{R})$ and $\mathbb{R}^X$, supports and finite-support representations of continuous linear functionals, continuous linear extensions to $\mathbb{R}^X$, and extensions of continuous linear surjections and uniform equivalences.

**Main declarations**

- `PointwiseContinuousMap.boundedSubmodule`, `PointwiseContinuousMap.boundedSubmodule_def`, `PointwiseContinuousMap.mem_boundedSubmodule_iff`, `PointwiseContinuousMap.mem_boundedSubmodule_iff_exists_abs_le`, `PointwiseContinuousMap.const_mem_boundedSubmodule`: the linear subspace $C_p^*(X) \le C_p(X, \mathbb{R})$ of bounded continuous real-valued functions.
- `PointwiseContinuousMap.FunctionSpaceChoice`, `PointwiseContinuousMap.functionSpaceSubmodule`, `PointwiseContinuousMap.functionSpaceSubmodule_continuous`, `PointwiseContinuousMap.functionSpaceSubmodule_boundedContinuous`: selector between $C_p(X, \mathbb{R})$ and $C_p^*(X)$.
- `PointwiseContinuousMap.dense_boundedSubmodule`, `PointwiseContinuousMap.dense_functionSpaceSubmodule`, `PointwiseContinuousMap.denseRange_coeFn`, `PointwiseContinuousMap.denseRange_coeFn_of_dense`: density of $C_p^*(X)$ in $C_p(X, \mathbb{R})$ and density in $\mathbb{R}^X$ of dense subspaces of $C_p(X, \mathbb{R})$ and $C_p^*(X)$ for Tychonoff spaces.
- `PointwiseContinuousMap.functionalSupport`, `PointwiseContinuousMap.functionalSupport_def`, `PointwiseContinuousMap.mem_functionalSupport_iff`, `PointwiseContinuousMap.mem_functionalSupport_iff_nhds`: support of a functional on a linear subspace of $C_p(X, \mathbb{R})$.
- `PointwiseContinuousMap.exists_finset_linear_representation`, `PointwiseContinuousMap.exists_finset_linear_representation_of_bump`, `PointwiseContinuousMap.exists_finset_linear_representation_functionSpaceSubmodule`, `PointwiseContinuousMap.not_forall_functionalSupport_eq_of_denseRange`, `PointwiseContinuousMap.eq_of_sum_eq_on_dense`: finite-support representation, support identities and sharpness counterexample on polynomials, and uniqueness on dense subspaces.
- `PointwiseContinuousMap.continuousLinearExtension`, `PointwiseContinuousMap.continuousLinearExtension_apply_coe`, `PointwiseContinuousMap.continuousLinearExtension_unique`, `PointwiseContinuousMap.exists_finset_continuousLinearExtension`, `PointwiseContinuousMap.functionalSupport_continuousLinearExtension`, `PointwiseContinuousMap.functionalSupport_continuousLinearExtension_eq_of_bump`, `PointwiseContinuousMap.functionalSupport_continuousLinearExtension_functionSpaceSubmodule`, `PointwiseContinuousMap.exists_continuousLinear_surjective_extension`, `PointwiseContinuousMap.exists_uniformEquiv_extension`: continuous linear extensions to $\mathbb{R}^X$ with preserved finite support, surjective continuous linear extensions, and uniform equivalence extensions.

**Literature-linked results**

- *theorem, close match* — Bounded continuous submodule in C_p(X), functional support of linear functionals on function spaces, and canonical continuous linear extension from dense subspaces. (5 declarations; Arkhangel'skii 1992)
- *theorem, close match* — Pointwise density of C_b(X) in C_p(X) and unique finite-point evaluation representation and extension of continuous linear functionals. (10 declarations; Arkhangel'skii 1992; Bourbaki 1987)

**Sources**: [Arkhangel'skii 1992](https://doi.org/10.1007/978-94-011-2598-7), *Topological Function Spaces*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*


### $C$-Embedded and $C^*$-Embedded Subsets, Countable-Factor Product Factorization, and

`PaperLib.Topology.ContinuousMap.CEmbedded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/CEmbedded.lean) · 32 public theorems · 5 definitions · 1,399 lines

**Main declarations**

- `TopologicalSpace.IsCEmbedded`, `TopologicalSpace.isCEmbedded_def`, `TopologicalSpace.isCEmbedded_iff`, `TopologicalSpace.IsClosedCopyOfNat`, `TopologicalSpace.isClosedCopyOfNat_def`, `TopologicalSpace.isClosedCopyOfNat_iff`, `TopologicalSpace.isClosedCopyOfNat_iff_isClosed_discrete_countable_infinite`: definitions and basic characterizations.
- `TopologicalSpace.IsCEmbedded.isCStarEmbedded`, `TopologicalSpace.isCStarEmbedded_iff_unitInterval`, `TopologicalSpace.isCStarEmbedded_iff_continuous_bounded`, `TopologicalSpace.IsCEmbedded.trans`, `TopologicalSpace.IsCEmbedded.image_of_isEmbedding`, `TopologicalSpace.IsCStarEmbedded.image_of_isEmbedding`, `TopologicalSpace.IsCEmbedded.of_image_of_isEmbedding`, `TopologicalSpace.IsCStarEmbedded.of_image_of_isEmbedding`, `Homeomorph.isCEmbedded_image_iff`, `Homeomorph.isClosedCopyOfNat_image_iff`, `IsClosed.isCEmbedded`, `TopologicalSpace.IsCEmbedded.isPseudocompact`, `TopologicalSpace.not_isCEmbedded_of_isPseudocompact_of_isClosedCopyOfNat`, `TopologicalSpace.isClosedEmbedding_eval_of_isRealcompactSpace`, `TopologicalSpace.isCEmbedded_range_eval_of_isRealcompactSpace`, `TopologicalSpace.IsCStarEmbedded.isClosed_of_discreteTopology_of_metrizableSpace`, `TopologicalSpace.IsCStarEmbedded.isCEmbedded_of_discreteTopology_of_metrizableSpace`, `TopologicalSpace.isCEmbedded_empty`, `TopologicalSpace.isCEmbedded_univ`: basic properties of $C$-embedding and $C^*$-embedding.
- `TopologicalSpace.exists_countable_factor_pi_real`: Gleason--Mazur countable-factor factorization theorem on arbitrary powers $\mathbb{R}^\kappa$.
- `TopologicalSpace.exists_isClosedCopyOfNat_isCEmbedded_subset_of_not_isCompact_closure`: existence of closed $C$-embedded copies of $\mathbb{N}$ inside subsets of realcompact spaces with non-compact closure.
- `TopologicalSpace.isCStarEmbedded_union_of_isCEmbedded_isCStarEmbedded`, `TopologicalSpace.isCEmbedded_union_of_isCEmbedded`: union theorems for closed copies of $\mathbb{N}$ in completely regular spaces.
- `TopologicalSpace.isCEmbedded_range_natCast_real`, `TopologicalSpace.isClosedCopyOfNat_range_natCast_real`, `TopologicalSpace.not_isCStarEmbedded_invSucc_real`, `TopologicalSpace.exists_isCEmbedded_and_not_isCStarEmbedded_real`: concrete positive and negative witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Definitions of C-embedded subsets and closed discrete countably infinite copies of ℕ. (2 declarations; Gillman & Jerison 1960; Hewitt 1948)
- *theorem, exact match* — Tietze C-embedding of closed sets in normal spaces, realcompact closed C-embedding into ℝ^{C(X)}, and C-embedded copies of ℕ outside compact closures. (11 declarations; Gillman & Jerison 1960; Hewitt 1948; Engelking 1989)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Hewitt 1948](https://doi.org/10.1090/s0002-9947-1948-0026239-9), *Rings of Real-Valued Continuous Functions. I*


### $C$-Type Intermediate Rings of Continuous Real-Valued Functions

`PaperLib.Topology.ContinuousMap.CTypeRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/CTypeRing.lean) · 31 public theorems · 8 definitions · 945 lines

This module develops the general theory of $C$-type real intermediate rings $A \in \Sigma(X)$ lying between $C^*(X)$ and $C(X, \mathbb{R})$:

1. **Stone one-point real extensions and the space $\upsilon_A X$ (`ContinuousMap.stoneRealExt`, `ContinuousMap.upsilonA`, `ContinuousMap.upsilonARestrictHom`)**: the canonical continuous extension $f^* \colon \beta X \to \mathbb{R} \cup \{\infty\}$ of every $f \in C(X, \mathbb{R})$, the intermediate subspace $\upsilon_A X = \{p \in \beta X \mid \forall f \in A,\; f^*(p) \neq \infty\}$, the injective restriction homomorphism $A \to C(\upsilon_A X, \mathbb{R})$, and the complete classification of real ring homomorphisms $A \to \mathbb{R}$ as point evaluations at unique points of $\upsilon_A X$.
2. **$C$-type intermediate rings and the De--Acharyya theorem (`ContinuousMap.IsCType`, `ContinuousMap.IsIntermediateRing.isCType_iff_upsilonA`)**: an intermediate ring $A \in \Sigma(X)$ is isomorphic to $C(Y, \mathbb{R})$ for some Tychonoff space $Y$ (indeed for any topological space $Y$ in any universe) if and only if the canonical restriction homomorphism $A \to C(\upsilon_A X, \mathbb{R})$ is surjective, and equivalently if and only if $A \cong C(\upsilon_A X, \mathbb{R})$.
3. **Domínguez--Gómez--Mulero theorem (`ContinuousMap.boundedAddIdeal`, `ContinuousMap.isCType_boundedAddIdeal`)**: for every ideal $I$ of $C(X, \mathbb{R})$, the intermediate ring $C^*(X) + I$ is $C$-type.
4. **Acharyya--Bag--Bhunia--Rooj characterization**: for a completely regular space $X$, every $C$-type intermediate ring in $\Sigma(X)$ has the form $C^*(X) + I$ for some ideal $I$ of $C(X, \mathbb{R})$ if and only if $X$ is pseudocompact, accompanied by concrete witnesses on $\mathbb{R}$.

**Main declarations**

- `ContinuousMap.stoneRealExt`, `ContinuousMap.upsilonA`, `ContinuousMap.upsilonARestrictHom`, `ContinuousMap.IsIntermediateRing.existsUnique_upsilonA_of_ringHom`: Stone one-point extensions, the subspace $\upsilon_A X \subseteq \beta X$, and classification of real characters of $A \in \Sigma(X)$.
- `ContinuousMap.IsCType`, `ContinuousMap.IsIntermediateRing.surjective_upsilonARestrictHom_of_ringEquiv`, `ContinuousMap.IsIntermediateRing.upsilonARingEquivOfSurjective`, `ContinuousMap.IsIntermediateRing.isCType_iff_surjective_upsilonARestrictHom`, `ContinuousMap.IsIntermediateRing.isCType_iff_upsilonA`: $C$-type rings and the De--Acharyya characterization.
- `ContinuousMap.boundedAddIdeal`, `ContinuousMap.instIsIntermediateRingBoundedAddIdeal`, `ContinuousMap.isCType_boundedAddIdeal`: the intermediate ring $C^*(X) + I$ and the Domínguez--Gómez--Mulero theorem.
- `ContinuousMap.exists_isCType_not_eq_boundedAddIdeal_of_not_isPseudocompact`, `ContinuousMap.isPseudocompact_iff_forall_isCType_eq_boundedAddIdeal`, `ContinuousMap.isCType_boundedSubring_real`, `ContinuousMap.not_isCType_bot_real`, `ContinuousMap.exists_isCType_not_eq_boundedAddIdeal_real`: the Acharyya--Bag--Bhunia--Rooj theorem and concrete witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Stone extension to ℝ∞ on βX, the real-valuedness subspace υ_A X ⊆ βX of an intermediate ring A, C-type intermediate rings, and the bounded additive subgroup C*(X). (6 declarations; Domínguez, Gómez & Mulero 1997; Plank 1969; Redlin & Watson 1987)
- *theorem, close match* — Characterization of C-type intermediate rings via surjectivity onto C(υ_A X) and characterization of pseudocompactness via C-type additive ideals. (8 declarations; Domínguez, Gómez & Mulero 1997; Plank 1969; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Domínguez, Gómez & Mulero 1997](https://doi.org/10.1016/s0166-8641(96)00136-8), *Intermediate algebras between C*(X) and C(X) as rings of fractions of C*(X)*; [Plank 1969](https://doi.org/10.4064/fm-64-1-41-54), *On a class of subalgebras of C(X) with applications to βX\X*; [Redlin & Watson 1987](https://doi.org/10.1090/s0002-9939-1987-0894451-2), *Maximal ideals in subalgebras of C(X)*


### Cocompact Maps, Properness Dictionary, and Pullbacks on $C_0$

`PaperLib.Topology.ContinuousMap.Cocompact.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Cocompact/Basic.lean) · 30 public theorems · 7 definitions · 387 lines

This module develops the relationship between cocompact continuous maps and Bourbaki-proper maps, together with contravariant pullbacks on $C_0$:

1. **Properness dictionary**: Every Bourbaki-proper map (in particular, every closed topological embedding) defines a cocompact continuous map. On Hausdorff compactly coherent codomains, cocompact maps coincide bijectively with Bourbaki-proper maps; the Hausdorff hypothesis is sharp on a two-point space (`CocompactMap.discreteToIndiscreteBool`).
2. **Contravariant pullbacks**: Precomposition with a cocompact map defines a contractive continuous linear map (`ZeroAtInftyContinuousMap.compCLM`) and a non-unital $^*$-algebra homomorphism (`ZeroAtInftyContinuousMap.compNonUnitalStarAlgHom`) on $C_0$, which becomes a linear isometry (`ZeroAtInftyContinuousMap.compLinearIsometry`) whenever the cocompact map has dense range.

**Main declarations**

- `IsProperMap.toCocompactMap`, `Topology.IsClosedEmbedding.toCocompactMap`
- `CocompactMap.isProperMap`, `CocompactMap.range_coe`, `CocompactMap.exists_coe_eq_iff`, `CocompactMap.equivProperMap`
- `CocompactMap.discreteToIndiscreteBool`, `CocompactMap.not_isClosedMap_discreteToIndiscreteBool`, `CocompactMap.not_isProperMap_discreteToIndiscreteBool`, `CocompactMap.exists_nontrivial_not_isProperMap`
- `ZeroAtInftyContinuousMap.norm_comp_le`, `ZeroAtInftyContinuousMap.norm_comp_of_denseRange`, `ZeroAtInftyContinuousMap.norm_comp_of_surjective`, `ZeroAtInftyContinuousMap.compCLM`, `ZeroAtInftyContinuousMap.compLinearIsometry`, `ZeroAtInftyContinuousMap.opNorm_compCLM_le`, `ZeroAtInftyContinuousMap.compNonUnitalStarAlgHom`

**Literature-linked results**

- *theorem, exact match* — Conversions between proper maps and cocompact maps and induced continuous linear, isometric, and non-unital *-algebra composition maps on C₀. (7 declarations; Bourbaki 1989; Folland 2016)
- *theorem, exact match* — Equivalence of cocompactness and properness on locally compact Hausdorff codomains, failure without Hausdorffness, and norm properties of C₀ composition operators. (6 declarations; Bourbaki 1989; Folland 2016)

**Sources**: [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Compact-Support Density and Urysohn Bump Functions on $C_0$

`PaperLib.Topology.ContinuousMap.Cocompact.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Cocompact/Density.lean) · 23 public theorems · 4 definitions · 396 lines

This module establishes the uniform density of compactly supported continuous maps in $C_0(X, E)$, provides Urysohn bump functions in $C_0$ on locally compact spaces, and exhibits a strict inclusion witness:

1. **Canonical inclusion and uniform density**: The canonical injection `CompactlySupportedContinuousMap.toZeroAtInfty : C_c(X, E) → C₀(X, E)` is linear and a non-unital $^*$-algebra homomorphism, and has dense range on any locally compact regular space $X$ for any seminormed real vector space $E$. Equivalently, the closure of $C_{cb}(X, E)$ in $C_b(X, E)$ equals the image of $C_0(X, E)$.
2. **Urysohn bump functions**: On locally compact $R_1$ and Hausdorff spaces, compact sets inside open sets and distinct points are separated by functions in $C_0(X, \mathbb{R})$ and $C_0(X, \mathbb{K})$.
3. **Strict inclusion witness**: $x \mapsto (1 + x^2)^{-1}$ (`ZeroAtInftyContinuousMap.invOneAddSq`) belongs to $C_0(\mathbb{R}, \mathbb{R}) \setminus C_c(\mathbb{R}, \mathbb{R})$.

**Main declarations**

- `CompactlySupportedContinuousMap.toZeroAtInfty`, `CompactlySupportedContinuousMap.toZeroAtInfty_injective`, `CompactlySupportedContinuousMap.toZeroAtInftyLinearMap`, `CompactlySupportedContinuousMap.toZeroAtInftyNonUnitalStarAlgHom`, `CompactlySupportedContinuousMap.denseRange_toZeroAtInfty`
- `ZeroAtInftyContinuousMap.exists_eqOn_one_of_isCompact_subset_isOpen`, `ZeroAtInftyContinuousMap.exists_apply_eq_one_of_isOpen`, `ZeroAtInftyContinuousMap.exists_apply_eq_one`, `ZeroAtInftyContinuousMap.exists_apply_eq_one_apply_eq_zero`
- `BoundedContinuousFunction.closure_compactlySupported_eq_range_toBCF`
- `ZeroAtInftyContinuousMap.invOneAddSq`, `ZeroAtInftyContinuousMap.not_hasCompactSupport_invOneAddSq`, `ZeroAtInftyContinuousMap.invOneAddSq_notMem_range_toZeroAtInfty`

**Literature-linked results**

- *theorem, exact match* — Inclusion of C_c(X) into C₀(X) as a linear map and non-unital *-algebra homomorphism, together with the witness (1 + x²)⁻¹ ∈ C₀(ℝ) \ C_c(ℝ). (4 declarations; Folland 2016; Conway 1985)
- *theorem, exact match* — Uniform density of C_c(X) in C₀(X), locally compact Urysohn separation lemmas, and strictness of C_c(ℝ) ⊂ C₀(ℝ). (6 declarations; Folland 2016; Conway 1985)

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Pointwise Order, Lattice Structure, and Real-Part Splitting on $C_0$

`PaperLib.Topology.ContinuousMap.Cocompact.Order` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Cocompact/Order.lean) · 34 public theorems · 5 definitions · 432 lines

This module develops the pointwise order, distributive lattice structure, and real-part splitting on continuous maps vanishing at infinity $C_0(X, E)$:

1. **Order and distributive lattice structure**: Pointwise order and continuous binary lattice operations lift to $C_0(X, L)$, inducing modulus (`abs`) and positive/negative part decompositions (`posPart`, `negPart`) with $\| |f| \| = \|f\|$ on $C_0(X, \mathbb{R})$.
2. **Real-part splitting**: Over an `RCLike` scalar field $\mathbb{K}$, postcomposition with $\mathbb{R} \hookrightarrow \mathbb{K}$ yields a linear isometric, order, and non-unital $^*$-algebra embedding $C_0(X, \mathbb{R}) \hookrightarrow C_0(X, \mathbb{K})$ onto the self-adjoint subspace `selfAdjoint C₀(X, 𝕜)`, with contractive left inverse given by the pointwise real-part map `reCLM`.

**Main declarations**

- `ZeroAtInftyContinuousMap.instPartialOrder`, `ZeroAtInftyContinuousMap.le_def`, `ZeroAtInftyContinuousMap.lt_def`, `ZeroAtInftyContinuousMap.instAddLeftMono`, `ZeroAtInftyContinuousMap.instAddRightMono`, `ZeroAtInftyContinuousMap.instIsOrderedAddMonoid`, `ZeroAtInftyContinuousMap.instSemilatticeSup`, `ZeroAtInftyContinuousMap.instSemilatticeInf`, `ZeroAtInftyContinuousMap.instLattice`, `ZeroAtInftyContinuousMap.instDistribLattice`, `ZeroAtInftyContinuousMap.posPart_sub_negPart_eq`, `ZeroAtInftyContinuousMap.posPart_add_negPart_eq_abs`, `ZeroAtInftyContinuousMap.norm_abs`
- `ZeroAtInftyContinuousMap.ofRealLI`, `ZeroAtInftyContinuousMap.ofRealNonUnitalStarAlgHom`, `ZeroAtInftyContinuousMap.ofRealLI_le_ofRealLI_iff`, `ZeroAtInftyContinuousMap.ofRealOrderEmbedding`, `ZeroAtInftyContinuousMap.reCLM`, `ZeroAtInftyContinuousMap.opNorm_reCLM_le`, `ZeroAtInftyContinuousMap.reCLM_ofRealLI`, `ZeroAtInftyContinuousMap.range_ofRealLI`, `ZeroAtInftyContinuousMap.range_ofRealLI_eq_setOf_star_eq`, `ZeroAtInftyContinuousMap.selfAdjointLinearIsometryEquiv`

**Literature-linked results**

- *theorem, exact match* — Real-to-complex isometric order/star-algebra embeddings, continuous real-part projection, and the self-adjoint linear isometric equivalence on C₀(X). (5 declarations; Conway 1985; Folland 2016)
- *theorem, exact match* — Pointwise lattice identities on C₀(X, ℝ) and characterization of the image of C₀(X, ℝ) as the self-adjoint subspace of C₀(X, ℂ). (8 declarations; Conway 1985; Meyer-Nieberg 1991)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Isometric Open Zero-Extension on $C_0$

`PaperLib.Topology.ContinuousMap.Cocompact.ZeroExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Cocompact/ZeroExtension.lean) · 17 public theorems · 3 definitions · 314 lines

This module constructs and characterizes extension by zero from an open subset $U \subseteq X$ of an $R_1$ (preregular) topological space $X$:

- Extending any $f \in C_0(U, E)$ by $0$ outside $U$ yields a continuous map vanishing at infinity $j_!(f) \in C_0(X, E)$ (`ZeroAtInftyContinuousMap.extendZero`).
- The map $j_!$ is injective with range precisely $\{g \in C_0(X, E) : \forall x \notin U,\, g(x) = 0\}$ (`ZeroAtInftyContinuousMap.range_extendZero`), which is closed whenever $E$ is a normed additive commutative group (`ZeroAtInftyContinuousMap.isClosed_range_extendZero`).
- Algebraically and metrically, $j_!$ upgrades to a $\mathbb{K}$-linear isometry (`ZeroAtInftyContinuousMap.extendZeroLinearIsometry`) and a non-unital $^*$-algebra homomorphism (`ZeroAtInftyContinuousMap.extendZeroNonUnitalStarAlgHom`).

**Main declarations**

- `ZeroAtInftyContinuousMap.extendZero`, `ZeroAtInftyContinuousMap.extendZero_coe`, `ZeroAtInftyContinuousMap.extendZero_apply_of_mem`, `ZeroAtInftyContinuousMap.extendZero_apply_of_notMem`, `ZeroAtInftyContinuousMap.extendZero_injective`, `ZeroAtInftyContinuousMap.range_extendZero`
- `ZeroAtInftyContinuousMap.norm_extendZero`, `ZeroAtInftyContinuousMap.extendZeroLinearIsometry`, `ZeroAtInftyContinuousMap.isClosed_range_extendZero`, `ZeroAtInftyContinuousMap.extendZeroNonUnitalStarAlgHom`

**Literature-linked results**

- *theorem, exact match* — Extension-by-zero map from C₀(U) into C₀(X) for open U ⊆ X, packaged as a linear isometry and non-unital *-algebra homomorphism. (3 declarations; Folland 2016; Dales 2001)
- *theorem, exact match* — Isometry, closed range, and vanishing-outside-U characterization of extension by zero from C₀(U) to C₀(X). (4 declarations; Folland 2016; Dales 2001)

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*


### Lower Semicontinuous Set-Valued Maps, Michael's Selection Theorem, and Slater Feasibility

`PaperLib.Topology.ContinuousMap.ContinuousSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/ContinuousSelection.lean) · 26 public theorems · 1 definitions · 955 lines

This module develops lower semicontinuous set-valued maps (`PaperLib.SetValued.IsLowerSemicontinuous`), approximate continuous selections via convex partitions of unity, Ernest Michael's continuous selection theorem (1956, Theorem 3.2'') for lower semicontinuous closed-convex-valued correspondences from normal paracompact spaces into Banach spaces (together with specializations to $R_1$ paracompact and pseudometric domains), Slater-type convex feasibility correspondences for jointly continuous affine/convex-in-control norm constraints (both via Michael's theorem and via direct partition-of-unity selection without `CompleteSpace`), and domain-authentic positive and sharpness witnesses on $\mathbb{R}$ and `TopologicalSpace.ThreePointOverlap`.

**Main declarations**

- `PaperLib.SetValued.IsLowerSemicontinuous`, `PaperLib.SetValued.isLowerSemicontinuous_def`, `PaperLib.SetValued.isLowerSemicontinuous_iff`, `PaperLib.SetValued.isLowerSemicontinuous_iff_lowerHemicontinuous`, `PaperLib.SetValued.IsLowerSemicontinuous.lowerHemicontinuous`, `PaperLib.SetValued.isLowerSemicontinuous_iff_nhds`, `PaperLib.SetValued.IsLowerSemicontinuous.preimage_nhds`, `PaperLib.SetValued.IsLowerSemicontinuous.inter_openBall`: lower semicontinuous correspondences, equivalence with `LowerHemicontinuous` and neighborhood characterizations, and stability under intersection with open metric balls centered at continuous functions.
- `PaperLib.SetValued.exists_continuous_approx_selection`: Michael's approximate continuous selection lemma via `exists_continuous_forall_mem_convex_of_local_const` for normal paracompact domains and real normed codomains.
- `PaperLib.SetValued.michael_selection`, `PaperLib.SetValued.michael_selection_of_r1Space`, `PaperLib.SetValued.michael_selection_of_pseudoMetricSpace`: Michael's continuous selection theorem on normal paracompact, $R_1$ paracompact, and pseudometric domains into Banach spaces.
- `PaperLib.SetValued.strictlyFeasible_isLowerSemicontinuous`, `PaperLib.SetValued.strictlyFeasible_closed_convex`, `PaperLib.SetValued.exists_continuous_selection_strictlyFeasible`, `PaperLib.SetValued.exists_continuous_selection_strictlyFeasible_direct`: Slater-type convex feasibility under finitely many jointly continuous segment-affine constraints, together with the `IsAffineMap` variants (`PaperLib.SetValued.strictlyFeasible_isLowerSemicontinuous_of_isAffineMap`, `PaperLib.SetValued.strictlyFeasible_closed_convex_of_isAffineMap`, `PaperLib.SetValued.exists_continuous_selection_strictlyFeasible_of_isAffineMap`, `PaperLib.SetValued.exists_continuous_selection_strictlyFeasible_direct_of_isAffineMap`).
- `PaperLib.SetValued.exists_nontrivial_strictlyFeasible_selection_real`, `PaperLib.SetValued.exists_nontrivial_michael_selection_real`, `PaperLib.SetValued.not_michael_selection_threePointOverlap`, `PaperLib.SetValued.not_normalSpace_threePointOverlap`, `PaperLib.SetValued.not_r1Space_threePointOverlap`, `PaperLib.SetValued.not_michael_selection_nonconvex_real`, `PaperLib.SetValued.not_michael_selection_not_lsc_real`: domain-authentic positive witness on $\mathbb{R}$ and sharpness counterexamples for normality/$R_1$, convexity, and lower semicontinuity.

**Literature-linked results**

- *theorem, exact match* — Michael's selection theorem for closed-convex-valued lower semicontinuous maps into Banach spaces over paracompact R₁ and pseudometric spaces, Slater feasibility selections, and necessity counterexamples. (9 declarations; Michael 1956; Przesławski & Rybiński 1990; Granas & Dugundji 2003)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; Engelking 1989, *General Topology*; [Michael 1956](https://doi.org/10.2307/1969615), *Continuous Selections. I*; [Przesławski & Rybiński 1990](https://doi.org/10.1090/s0002-9939-1990-1002163-x), *Michael selection theorem under weak lower semicontinuity assumption*


### Rings of Countable-Range Continuous Functions and $c$-Realcompact Spaces

`PaperLib.Topology.ContinuousMap.CountableRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/CountableRange.lean) · 27 public theorems · 14 definitions · 1,357 lines

For a topological space $X$, the subring $C_c(X) \subseteq C(X, \mathbb{R})$ (`ContinuousMap.countableRangeSubring`) consists of all continuous real-valued functions on $X$ whose image is countable. This module develops the ideal and residue-field theory of $C_c(X)$ and the resulting notion of $c$-realcompact spaces (`TopologicalSpace.IsCRealcompact`) introduced by Karamzadeh and Keshtkar:

- algebraic and lattice properties of $C_c(X)$: characterization of units via empty zero sets, the $z$-ideal property of every maximal ideal, positive/negative part decomposition, and clopen separation of disjoint zero sets of $C_c(X)$;
- the total order on the residue field $C_c(X)/M$ for any maximal ideal $M$, equivalence between real maximal ideals ($C_c(X)/M \simeq+* \mathbb{R}$) and Archimedean residue fields (absence of infinitely large elements), and Karamzadeh--Keshtkar's characterization of infinitely large residue classes $|M(f)|$ via unboundedness of $f$ on every $Z(g)$ ($g \in M$);
- for a zero-dimensional $T_1$ space $X$, the bijective correspondence between maximal ideals of $C_c(X)$ and points $p \in \beta_0 X$ via $M_c^p = \{f \in C_c(X) : p \in \mathrm{cl}_{\beta_0 X} Z(f)\}$, characterization of fixed maximal ideals via $p \in \eta_0(X)$, and characterization of real maximal ideals via $f^*(p) \ne \omega$ for all $f \in C(X, \mathbb{Z})$;
- fixed ideals (`TopologicalSpace.IsFixedIdeal`) and $c$-realcompact spaces (`TopologicalSpace.IsCRealcompact`).

**Main declarations**

- `ContinuousMap.countableRangeSubring`, `ContinuousMap.countableRangeSubalgebra`, `ContinuousMap.mem_countableRangeSubring_iff`, `ContinuousMap.intCastCountableRange`, `ContinuousMap.clopenIndicatorCountableRange`: the ring and $\mathbb{R}$-algebra $C_c(X)$ and canonical elements.
- `ContinuousMap.countableRange_isUnit_iff_zeroSet_eq_empty`, `ContinuousMap.countableRange_zeroSet_nonempty_of_mem_ideal`, `ContinuousMap.countableRange_isZIdeal_of_isMaximal`, `ContinuousMap.posPartCountableRange`, `ContinuousMap.negPartCountableRange`, `ContinuousMap.exists_isClopen_sep_zeroSet_of_disjoint`: units, $z$-ideals, lattice parts, and clopen separation of zero sets.
- `ContinuousMap.QuotientNonneg`, `ContinuousMap.quotientNonneg_iff`, `ContinuousMap.quotientNonneg_total`, `ContinuousMap.quotientNonneg_antisymm`, `ContinuousMap.IsInfinitelyLargeQuotient`, `ContinuousMap.quotientAbs`, `ContinuousMap.isInfinitelyLarge_quotientAbs_iff_forall_zeroSet_unbounded`, `ContinuousMap.isRealMaximalIdeal_iff_not_exists_infinitelyLarge`: order structure and real maximal ideals of $C_c(X)/M$.
- `ContinuousMap.banaschewskiMaximalIdeal`, `ContinuousMap.banaschewskiMaximalIdeal_isMaximal`, `ContinuousMap.existsUnique_banaschewskiMaximalIdeal_eq`, `ContinuousMap.isFixedIdeal_banaschewskiMaximalIdeal_iff`, `ContinuousMap.isRealMaximalIdeal_banaschewskiMaximalIdeal_tfae`: Banaschewski parameterization and realness criterion for maximal ideals of $C_c(X)$.
- `TopologicalSpace.IsFixedIdeal`, `TopologicalSpace.IsCRealcompact`, `TopologicalSpace.IsCRealcompact.of_homeomorph`, `TopologicalSpace.isCRealcompact_nat`: $c$-realcompact topological spaces and witnesses.

**Literature-linked results**

- *theorem, close match* — Countable-range subring C_c(X), ordered residue-field positivity and infinitely large elements, Banaschewski maximal ideals, and c-realcompactness. (11 declarations; Ghadermazi, Karamzadeh & Namdari 2013; Gillman & Jerison 1960)
- *theorem, close match* — Clopen separation of disjoint zero sets in C_c(X), total ordering of residue fields modulo maximal ideals, and Banaschewski maximal-ideal characterizations of c-realcompactness. (9 declarations; Ghadermazi, Karamzadeh & Namdari 2013; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Ghadermazi, Karamzadeh & Namdari 2013](https://doi.org/10.4171/rsmup/129-4), *On the Functionally Countable Subalgebra of C(X)*


### Extreme Points of Function-Space Unit Balls and the Arens–Kelley Theorem

`PaperLib.Topology.ContinuousMap.ExtremePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/ExtremePoints.lean) · 19 public theorems · 3 definitions · 834 lines

For $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, this module characterizes the real extreme points of primal and dual closed unit balls of continuous function spaces:

1. **Primal unit-ball extreme points and non-isomorphicity**: On any topological space $X$ (with no separation or compactness assumptions), $f \in C_b(X, \mathbb{K})$ is a real extreme point of the closed unit ball if and only if $\|f(x)\| = 1$ for all $x \in X$; this specializes to $C(X, \mathbb{K})$ on compact spaces and to $\{1, -1\}$ on preconnected compact spaces over $\mathbb{R}$. On any noncompact locally compact Hausdorff space $X$, the closed unit ball of $C_0(X, \mathbb{K})$ has no real extreme points, so $C_0(X, \mathbb{K})$ is never $\mathbb{R}$-linearly or $\mathbb{K}$-linearly isometric to $C(K, \mathbb{K})$ for compact $K$.
2. **Arens–Kelley theorem for dual unit balls**: On any nonempty locally compact Hausdorff space $X$, the real extreme points of the closed unit ball of $C_0(X, \mathbb{K})^*$ are the unimodular multiples $\zeta \, \mathrm{ev}_x$ ($x \in X$, $\|\zeta\| = 1$), specializing to $C(X, \mathbb{K})^*$ when $X$ is compact Hausdorff.

**Main declarations**

- `LinearIsometryEquiv.mem_extremePoints_closedBall_iff`, `LinearIsometryEquiv.dualReal`, `ContinuousMap.liftZeroAtInftyLinearIsometryEquiv`
- `BoundedContinuousFunction.mem_extremePoints_closedBall_one_iff`, `BoundedContinuousFunction.extremePoints_closedBall_one_eq`, `ContinuousMap.mem_extremePoints_closedBall_one_iff`, `ContinuousMap.extremePoints_closedBall_one_eq`, `ContinuousMap.extremePoints_closedBall_one_real_of_preconnected`
- `ZeroAtInftyContinuousMap.extremePoints_closedBall_one_eq_empty`, `ZeroAtInftyContinuousMap.isEmpty_linearIsometryEquiv_continuousMap_real`, `ZeroAtInftyContinuousMap.isEmpty_linearIsometryEquiv_continuousMap`, `ZeroAtInftyContinuousMap.isEmpty_linearIsometryEquiv_real_Icc`
- `ZeroAtInftyContinuousMap.mem_extremePoints_dual_closedBall_one_iff`, `ZeroAtInftyContinuousMap.extremePoints_dual_closedBall_one_eq`, `ContinuousMap.mem_extremePoints_dual_closedBall_one_iff`, `ContinuousMap.extremePoints_dual_closedBall_one_eq`

**Literature-linked results**

- *theorem, close match* — Dual linear isometric equivalence of real normed spaces and continuous-linear-functional lifting across C₀(X) unitization. (2 declarations; Arens & Kelley 1947; Conway 1985)
- *theorem, exact match* — Characterization of extreme points of unit balls of C_b(X), C(X), and C₀(X), non-isometry between C₀(X) and C(Y) for non-compact X, and Arens–Kelley characterization of dual extreme points as signed point evaluations. (7 declarations; Arens & Kelley 1947; Conway 1985)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Arens & Kelley 1947](https://doi.org/10.2307/1990467), *Characterizations of the Space of Continuous Functions Over a Compact Hausdorff Space*


### $F$-Spaces, Bézout Function Rings, and Pseudocomplemented Prime Spectra

`PaperLib.Topology.ContinuousMap.FSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/FSpace.lean) · 14 public theorems · 3 definitions · 797 lines

This module develops topological $F$-spaces (`TopologicalSpace.IsFSpace`), defined by requiring every finitely generated ideal of $C(X, \mathbb{R})$ to be principal (`IsBezout C(X, ℝ)`), proves that every compact Hausdorff basically disconnected space is an $F$-space, establishes the Bezhanishvili--Tressl pseudocomplemented-spectrum characterization of basic disconnectedness on compact Hausdorff spaces, and provides separating positive and negative witnesses:

1. **$F$-spaces and homeomorphism invariance**: `TopologicalSpace.IsFSpace`, `TopologicalSpace.isFSpace_iff`, and `Homeomorph.isFSpace_iff`.
2. **Basically disconnected compact Hausdorff spaces are $F$-spaces**:
- absolute-value principalization on basically disconnected spaces (`ContinuousMap.abs_mem_span_singleton`, `ContinuousMap.span_abs_eq_span`);
- nonnegative ideal domination on compact Hausdorff basically disconnected spaces via Nakano's Dedekind $\sigma$-completeness theorem and Urysohn bump bounds (`ContinuousMap.mem_span_singleton_of_nonneg_le`);
- principalization of two-generator ideals (`ContinuousMap.span_pair_eq_span_add_abs`), Bézoutness (`TopologicalSpace.IsBasicallyDisconnected.isBezout_continuousMap`), and the induced $F$-space instance (`TopologicalSpace.IsBasicallyDisconnected.toIsFSpace`).
3. **Bezhanishvili--Tressl PC-spectrum theorem**: on any compact Hausdorff space $X$, $X$ is basically disconnected if and only if the meet-semilattice `CompactOpens (PrimeSpectrum C(X, ℝ))` is pseudocomplemented (`TopologicalSpace.isBasicallyDisconnected_of_isPseudocomplemented_compactOpens_primeSpectrum`, `TopologicalSpace.isPseudocomplemented_compactOpens_primeSpectrum_of_isBasicallyDisconnected`, `TopologicalSpace.isBasicallyDisconnected_iff_isPseudocomplemented_compactOpens_primeSpectrum`), proved via prime-ideal solidity, the subexponential growth barrier `r ↦ (Real.log (2 + 1 / r))⁻¹`, and clopen indicator basic opens.
4. **Positive and negative witnesses**: Stone--Čech compactifications of discrete spaces are $F$-spaces (`StoneCech.isFSpace_of_discrete`, `StoneCech.isFSpace_nat`), whereas the closed unit interval `[0, 1]` fails both `IsFSpace` (`TopologicalSpace.not_isFSpace_Icc_zero_one`) and pseudocomplementedness of `CompactOpens (PrimeSpectrum C([0, 1], ℝ))` (`TopologicalSpace.not_isPseudocomplemented_compactOpens_primeSpectrum_Icc_zero_one`).

**Main declarations**

- `TopologicalSpace.IsFSpace`, `TopologicalSpace.isFSpace_iff`, `Homeomorph.isFSpace_iff`: topological $F$-spaces via Bézoutness of $C(X, \mathbb{R})$ and homeomorphism invariance.
- `ContinuousMap.abs_mem_span_singleton`, `ContinuousMap.span_abs_eq_span`, `ContinuousMap.mem_span_singleton_of_nonneg_le`, `ContinuousMap.span_pair_eq_span_add_abs`: modulus principalization and nonnegative domination in $C(X, \mathbb{R})$.
- `TopologicalSpace.IsBasicallyDisconnected.isBezout_continuousMap`, `TopologicalSpace.IsBasicallyDisconnected.toIsFSpace`: compact Hausdorff basically disconnected spaces are $F$-spaces.
- `TopologicalSpace.isBasicallyDisconnected_of_isPseudocomplemented_compactOpens_primeSpectrum`, `TopologicalSpace.isPseudocomplemented_compactOpens_primeSpectrum_of_isBasicallyDisconnected`, `TopologicalSpace.isBasicallyDisconnected_iff_isPseudocomplemented_compactOpens_primeSpectrum`: Bezhanishvili--Tressl PC-spectrum characterization of basic disconnectedness.
- `StoneCech.isFSpace_of_discrete`, `StoneCech.isFSpace_nat`, `TopologicalSpace.not_isFSpace_Icc_zero_one`, `TopologicalSpace.not_isPseudocomplemented_compactOpens_primeSpectrum_Icc_zero_one`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Definition of an F-space via the Bézout condition on C(X, ℝ). (1 declaration; Gillman & Henriksen 1956; Gillman & Jerison 1960)
- *theorem, exact match* — Gillman–Henriksen characterization of F-spaces, equivalence of basic disconnectedness with pseudocomplementation of compact opens in Spec C(X), F-space property of βℕ, and failure on [0, 1]. (6 declarations; Gillman & Henriksen 1956; Vermeer 1984; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Gillman & Henriksen 1956](https://doi.org/10.1090/s0002-9947-1956-0078980-4), *Rings of Continuous Functions in Which Every Finitely Generated Ideal is Principal*; [Vermeer 1984](https://doi.org/10.1016/0166-8641(84)90043-9), *The smallest basically disconnected preimage of a space*


### Feebly Continuous Maps

`PaperLib.Topology.ContinuousMap.FeeblyContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/FeeblyContinuous.lean) · 12 public theorems · 1 definitions · 208 lines

This module defines *feebly continuous* maps between topological spaces and establishes their fundamental characterizations and invariance properties under standard Lean axioms:

1. **Definition (`Topology.FeeblyContinuous`)**: A function `f : X → Y` between topological spaces is feebly continuous if `interior (f ⁻¹' U)` is nonempty for every nonempty open subset `U ⊆ Y`. Note that this condition implies `DenseRange f`; it coincides with Gentry and Hoyle's *somewhat continuous* maps (which only require `(interior (f ⁻¹' U)).Nonempty` whenever `(f ⁻¹' U).Nonempty`) on surjective maps, whereas for general maps a constant map into a nontrivial `T₁` space is somewhat continuous without being feebly continuous.
2. **Dense-image characterization and Gentry–Hoyle theorem**:
- Every feebly continuous map has dense range (`Topology.FeeblyContinuous.denseRange`).
- A map is feebly continuous if and only if it maps every dense subset of the domain to a dense subset of the codomain (`Topology.feeblyContinuous_iff_dense_image`), extending Gentry and Hoyle's dense-image characterization from surjections to arbitrary maps.
- Feeble continuity is closed under composition (`Topology.FeeblyContinuous.comp`).
- Every continuous map with dense range—and in particular every continuous surjection—is feebly continuous (`Topology.feeblyContinuous_of_continuous_denseRange`, `Function.Surjective.feeblyContinuous_of_continuous`).
- Witnessing non-feeble continuity via a dense subset whose image fails to be dense (`Topology.not_feeblyContinuous_of_dense_not_dense_image`).
3. **Homeomorphism invariance and witnesses**: pre- and post-composition with homeomorphisms preserve feeble continuity (`Homeomorph.feeblyContinuous_comp_iff`, `Homeomorph.comp_feeblyContinuous_iff`), illustrated by general identity and constant-map results (`Topology.feeblyContinuous_id`, `Topology.not_feeblyContinuous_const`, `Topology.not_feeblyContinuous_const_of_t1`) and their specializations to `ℝ` (`Topology.feeblyContinuous_id_real`, `Topology.not_feeblyContinuous_const_real`).

**Main definitions**

- `Topology.FeeblyContinuous`: feeble continuity of a map between topological spaces.

**Main results**

- `Topology.feeblyContinuous_def`, `Topology.feeblyContinuous_iff`: definitional characterizations.
- `Topology.FeeblyContinuous.denseRange`, `Topology.FeeblyContinuous.dense_image`, `Topology.FeeblyContinuous.of_dense_image`, `Topology.feeblyContinuous_iff_dense_image`, `Topology.not_feeblyContinuous_of_dense_not_dense_image`: dense-image characterization and dense-range consequences.
- `Topology.FeeblyContinuous.comp`: closure of feeble continuity under composition.
- `Topology.feeblyContinuous_of_continuous_denseRange`, `Function.Surjective.feeblyContinuous_of_continuous`: every continuous map with dense range (in particular every continuous surjection) is feebly continuous.
- `Homeomorph.feeblyContinuous_comp_iff`, `Homeomorph.comp_feeblyContinuous_iff`: invariance under pre- and post-composition with homeomorphisms.
- `Topology.feeblyContinuous_id`, `Topology.not_feeblyContinuous_const`, `Topology.not_feeblyContinuous_const_of_t1`, `Topology.feeblyContinuous_id_real`, `Topology.not_feeblyContinuous_const_real`: identity and constant-map witnesses.

**Literature-linked results**

- *theorem, close match* — Definition of feebly (somewhat) continuous maps via dense preimages of open sets with dense image. (1 declaration; Gentry & Hoyle 1971)
- *theorem, close match* — Characterization of feebly continuous maps by preservation of dense subsets and invariance under composition with homeomorphisms. (6 declarations; Gentry & Hoyle 1971)

**Sources**: Engelking 1989, *General Topology*; Willard 2004, *General topology*; [Gentry & Hoyle 1971](https://doi.org/10.21136/cmj.1971.100999), *Somewhat continuous functions*


### Functionally Countable Spaces, Discrete Countable Chain Condition, and Countable Extent

`PaperLib.Topology.ContinuousMap.FunctionallyCountable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/FunctionallyCountable.lean) · 48 public theorems · 4 definitions · 719 lines

This module develops functionally countable topological spaces (`TopologicalSpace.IsFunctionallyCountable`), limit points of indexed families of subsets (`TopologicalSpace.IsFamilyLimitPoint`) extending `TopologicalSpace.IsDiscreteFamily` from `PaperLib.Topology.InfiniteDimensionalManifolds.DiscreteCells`, the discrete countable chain condition DCCC (`TopologicalSpace.HasDiscreteCCC`), and countable extent (`TopologicalSpace.HasCountableExtent`).

**Main declarations**

- `TopologicalSpace.IsFunctionallyCountable`, `TopologicalSpace.isFunctionallyCountable_def`, `TopologicalSpace.isFunctionallyCountable_iff`, `TopologicalSpace.IsFunctionallyCountable.countable_range`, `TopologicalSpace.IsFunctionallyCountable.countable_image`, `TopologicalSpace.IsFunctionallyCountable.of_continuous_surjective`, `Homeomorph.isFunctionallyCountable_iff`, `TopologicalSpace.IsFunctionallyCountable.of_countable`, `TopologicalSpace.IsFunctionallyCountable.of_compl_diagonal`, `TopologicalSpace.isFunctionallyCountable_nat`, `TopologicalSpace.isFunctionallyCountable_rat`, `TopologicalSpace.not_isFunctionallyCountable_real`, `TopologicalSpace.not_isFunctionallyCountable_of_preconnectedSpace_of_exists_continuous_ne`, `TopologicalSpace.not_isFunctionallyCountable_of_connectedSpace_normalSpace`: functionally countable spaces, permanence properties, connected obstructions, and witnesses.
- `TopologicalSpace.IsFamilyLimitPoint`, `TopologicalSpace.isFamilyLimitPoint_def`, `TopologicalSpace.isFamilyLimitPoint_iff`, `TopologicalSpace.IsFamilyLimitPoint.mono`, `TopologicalSpace.IsFamilyLimitPoint.of_homeomorph`, `Homeomorph.isFamilyLimitPoint_iff`, `TopologicalSpace.IsDiscreteFamily.closure`, `TopologicalSpace.IsDiscreteFamily.pairwise_disjoint_closure`, `TopologicalSpace.IsDiscreteFamily.not_isFamilyLimitPoint`, `TopologicalSpace.exists_open_nhd_subsingleton_of_not_isFamilyLimitPoint`, `TopologicalSpace.isDiscreteFamily_iff_pairwise_disjoint_closure_and_no_limitPoint`, `TopologicalSpace.isDiscreteFamily_preimage_of_nhds`, `TopologicalSpace.isDiscreteFamily_preimage_of_pairwise_disjoint_closure`, `TopologicalSpace.isFamilyLimitPoint_inv_nat_zero_real`, `TopologicalSpace.not_isFamilyLimitPoint_nat_real`: limit points of set families, characterization and preimage criteria for discrete families, and witnesses on $\mathbb{R}$.
- `TopologicalSpace.HasDiscreteCCC`, `TopologicalSpace.hasDiscreteCCC_def`, `TopologicalSpace.hasDiscreteCCC_iff`, `TopologicalSpace.HasDiscreteCCC.countable_index`, `TopologicalSpace.hasDiscreteCCC_iff_forall_indexed`, `TopologicalSpace.not_hasDiscreteCCC_of_uncountable_discreteFamily`, `TopologicalSpace.HasDiscreteCCC.of_hasSuslinProperty`, `TopologicalSpace.HasDiscreteCCC.of_secondCountableTopology`, `Homeomorph.hasDiscreteCCC_iff`, `TopologicalSpace.IsFunctionallyCountable.hasDiscreteCCC`, `TopologicalSpace.not_isFunctionallyCountable_of_uncountable_discreteFamily`, `TopologicalSpace.hasDiscreteCCC_real`, `TopologicalSpace.not_hasDiscreteCCC_discrete_real`: the discrete countable chain condition, universe-polymorphic indexed formulations, comparison with the Suslin property, Tkachuk's implication for completely regular spaces, and witnesses.
- `TopologicalSpace.HasCountableExtent`, `TopologicalSpace.hasCountableExtent_def`, `TopologicalSpace.hasCountableExtent_iff`, `TopologicalSpace.HasCountableExtent.of_countable`, `TopologicalSpace.HasCountableExtent.of_secondCountableTopology`, `TopologicalSpace.HasCountableExtent.isClosed_subtype`, `Homeomorph.hasCountableExtent_iff`, `TopologicalSpace.IsFunctionallyCountable.hasCountableExtent`, `TopologicalSpace.hasCountableExtent_real`, `TopologicalSpace.not_hasCountableExtent_discrete_real`: countable extent, closed-subspace heredity, homeomorphism invariance, Tietze-extension implication for normal functionally countable spaces, and witnesses.

**Literature-linked results**

- *theorem, exact match* — Definitions of functionally countable spaces, limit points of indexed families, discrete countable chain condition, and countable extent. (4 declarations; Ghadermazi, Karamzadeh & Namdari 2013; Engelking 1989)
- *theorem, exact match* — Preservation of functional countability under continuous surjections and implications from functional countability to discrete CCC and countable extent. (7 declarations; Ghadermazi, Karamzadeh & Namdari 2013; Engelking 1989)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Ghadermazi, Karamzadeh & Namdari 2013](https://doi.org/10.4171/rsmup/129-4), *On the Functionally Countable Subalgebra of C(X)*


### Horvath's Extension Theorem for $c$-Structures and $mc$-Spaces

`PaperLib.Topology.ContinuousMap.HorvathExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/HorvathExtension.lean) · 19 public theorems · 19 definitions · 1,083 lines

This module develops Horvath's abstract convexity framework ($c$-structures, $F$-sets, and $mc$-spaces) and proves Horvath's continuous extension theorem for maps into $mc$-spaces:

1. **$c$-structures (`Topology.CStructure`)**: an assignment $A \mapsto F(A)$ of nonempty contractible subsets of a topological space $X$ to nonempty finite subsets $A \subseteq X$, monotone under inclusion ($A \subseteq B \implies F(A) \subseteq F(B)$).
2. **$F$-sets (`Topology.CStructure.IsFSet`)**: nonempty subsets $E \subseteq X$ closed under finite $c$-hulls ($A \subseteq E$ finite nonempty $\implies F(A) \subseteq E$), together with closure under nonempty intersections.
3. **$mc$-spaces (`Topology.CStructure.IsMCSpace`)**: topological spaces equipped with a $c$-structure admitting local neighborhood bases of $F$-sets at every point.
4. **Convex hull $c$-structure (`Topology.CStructure.convexHull`)**: on any real topological vector space $E$, the ordinary convex hull $A \mapsto \mathrm{conv}(A)$ defines a $c$-structure, making every real normed space an $mc$-space.
5. **Horvath's extension theorem (`Topology.CStructure.exists_continuous_extension_of_isMCSpace`)**: every continuous map $f \colon A \to Y$ from a nonempty closed subset $A$ of a metric space $X$ into an $mc$-space $(Y, F)$ admits a continuous extension $g \in C(X, Y)$ such that $g(X) \subseteq E$ for every $F$-set $E \subseteq Y$ containing $f(A)$.

**Main declarations**

- `Topology.CStructure`: $c$-structure on a topological space.
- `Topology.CStructure.IsFSet`, `Topology.CStructure.isFSet_univ`, `Topology.CStructure.IsFSet.inter`, `Topology.CStructure.IsFSet.iInter`: $F$-sets and their closure under nonempty intersections.
- `Topology.CStructure.IsMCSpace`: locally $F$-set ($mc$-space) predicate.
- `Topology.CStructure.convexHull`, `Topology.CStructure.isFSet_convexHull_of_convex`, `Topology.CStructure.isMCSpace_convexHull`: convex hull $c$-structure on real topological vector spaces (and $mc$-space structure on real normed spaces).
- `Topology.CStructure.exists_continuous_extension_of_isMCSpace`: Horvath's continuous extension theorem for closed subsets of metric spaces into $mc$-spaces.

**Literature-linked results**

- *theorem, exact match* — Horvath c-structures, generalized convex F-sets, metric c-spaces (MC-spaces), and the standard convex-hull c-structure on real normed spaces. (4 declarations; Horvath 1991; Horvath 1993)
- *theorem, exact match* — Intersection stability of F-sets, MC-space property of normed spaces, and Horvath's continuous extension theorem from closed subsets of metric spaces into MC-spaces. (6 declarations; Horvath 1993; Horvath 1991)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; Engelking 1989, *General Topology*; [Horvath 1991](https://doi.org/10.1016/0022-247x(91)90402-l), *Contractibility and generalized convexity*; [Horvath 1993](https://doi.org/10.5802/afst.766), *Extension and Selection theorems in Topological spaces with a generalized convexity structure*


### Non-Unital Algebra Equivalences and Closed Ideals of $C_0(X, \mathbb{K})$

`PaperLib.Topology.ContinuousMap.Ideals.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Ideals/Basic.lean) · 49 public theorems · 12 definitions · 706 lines

This module introduces bundled non-unital algebra equivalences (`NonUnitalAlgEquiv`) and classifies the closed two-sided ring ideals of the algebra $C_0(X, \mathbb{K})$ of continuous functions vanishing at infinity on a locally compact Hausdorff space $X$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$.

**Main declarations**

- `NonUnitalAlgEquiv` (`A ≃ₙₐ[R] B`): bundled non-unital `R`-algebra equivalences extending `A ≃+* B` by compatibility with scalar multiplication, equipped with `EquivLike` and `NonUnitalAlgEquivClass` instances.
- `TwoSidedIdeal.instOrderTopSubtypeIsClosed`: `OrderTop` instance on the subtype of closed two-sided ideals of a topological ring.
- `ZeroAtInftyContinuousMap.idealOfSet`, `ZeroAtInftyContinuousMap.setOfIdeal`, `ZeroAtInftyContinuousMap.opensOfIdeal`, `ZeroAtInftyContinuousMap.isOpen_setOfIdeal`, `ZeroAtInftyContinuousMap.isClosed_idealOfSet`, `ZeroAtInftyContinuousMap.ideal_gc`: vanishing two-sided ideals $I_0(S) \subseteq C_0(X, R)$, open cozero supports $U_0(I) \subseteq X$, closedness of $I_0(S)$, and the Galois connection $(U_0, I_0)$.
- `ZeroAtInftyContinuousMap.idealOfSet_setOfIdeal_eq_topologicalClosure`, `ZeroAtInftyContinuousMap.idealOfSet_setOfIdeal_of_isClosed`, `ZeroAtInftyContinuousMap.setOfIdeal_idealOfSet_eq_interior`, `ZeroAtInftyContinuousMap.setOfIdeal_idealOfSet_of_isOpen`, `ZeroAtInftyContinuousMap.smul_mem_of_isClosed`, `ZeroAtInftyContinuousMap.star_mem_of_isClosed`, `ZeroAtInftyContinuousMap.idealOpensGI`, `ZeroAtInftyContinuousMap.closedIdealOrderIsoOpens`, `ZeroAtInftyContinuousMap.isCoatom_closedIdeal_iff`, `ZeroAtInftyContinuousMap.isCoatom_idealOfSet_compl_zero_real`, `ZeroAtInftyContinuousMap.idealOfSet_compl_zero_real_ne_bot_and_ne_top`, `ZeroAtInftyContinuousMap.setOfIdeal_idealOfSet_Icc_ne_Icc`: closure and interior identities $I_0(U_0(I)) = \overline{I}$ and $U_0(I_0(S)) = S^\circ$, automatic $\mathbb{K}$-linearity and $\star$-invariance of closed two-sided ring ideals, the Galois insertion and order isomorphism with $\mathcal{O}(X)$, classification of maximal proper closed two-sided ideals as point kernels $I_0(X \setminus \{x\})$, and concrete witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Non-unital algebra equivalences, vanishing ideals and common non-zero loci in C₀(X, 𝕜), and the Galois insertion and order isomorphism between closed ideals and Opens X. (6 declarations; Dales 2001; Conway 1985)
- *theorem, exact match* — Closure and interior formulas for the ideal-set Galois connection, automatic *-invariance and scalar closure of closed ring ideals in C₀(X, 𝕜), and maximal closed ideals as point kernels. (7 declarations; Dales 2001; Folland 2016)

**Sources**: [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Character Spectrum and Gelfand–Kolmogorov Theory for $C_0(X, \mathbb{K})$

`PaperLib.Topology.ContinuousMap.Ideals.GelfandKolmogorov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Ideals/GelfandKolmogorov.lean) · 38 public theorems · 9 definitions · 727 lines

This module develops the non-unital character spectrum and locally compact Gelfand–Kolmogorov rigidity for the algebra $C_0(X, \mathbb{K})$ of continuous functions vanishing at infinity on a locally compact Hausdorff space $X$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$:

1. **Automatic continuity and character spectrum**: Every non-unital $\mathbb{K}$-algebra homomorphism $\psi \colon C_0(X, \mathbb{K}) \to \mathbb{K}$ is contractive (hence continuous), and every nonzero one is point evaluation at a unique point of $X$ with operator norm $1$. Point evaluation defines a homeomorphism $X \simeq_{\mathrm{top}} \Omega(C_0(X, \mathbb{K}))$ onto the weak-$\star$ character spectrum.
2. **Locally compact Gelfand–Kolmogorov theorems**: Every non-unital $\mathbb{K}$-algebra isomorphism $C_0(X, \mathbb{K}) \simeq C_0(Y, \mathbb{K})$ is induced by precomposition with a unique homeomorphism $Y \simeq_{\mathrm{top}} X$ and is automatically $\star$-preserving and isometric. Over $\mathbb{R}$, every pure ring homomorphism $C_0(X, \mathbb{R}) \to C_0(Y, \mathbb{R})$ is automatically $\mathbb{R}$-linear, giving pure-ring Gelfand–Kolmogorov rigidity and automatic isometricity.

**Main declarations**

- `ZeroAtInftyContinuousMap.norm_nonUnitalAlgHom_apply_le`, `ZeroAtInftyContinuousMap.continuous_of_nonUnitalAlgHom`, `ZeroAtInftyContinuousMap.toCLMOfNonUnitalAlgHom`, `ZeroAtInftyContinuousMap.opNorm_toCLMOfNonUnitalAlgHom_le_one`, `ZeroAtInftyContinuousMap.norm_evalCLM`, `ZeroAtInftyContinuousMap.existsUnique_eval_of_nonUnitalAlgHom`, `ZeroAtInftyContinuousMap.opNorm_toCLMOfNonUnitalAlgHom_eq_one`, `WeakDual.CharacterSpace.zeroAtInftyEval`, `WeakDual.CharacterSpace.opNorm_toCLM_zeroAtInftyEval`, `WeakDual.CharacterSpace.zeroAtInftyEval_bijective`, `WeakDual.CharacterSpace.zeroAtInftyHomeoEval`: automatic continuity, norm $1$, and point-evaluation homeomorphism $X \simeq_{\mathrm{top}} \Omega(C_0(X, \mathbb{K}))$ for the non-unital character spectrum.
- `WeakDual.CharacterSpace.zeroAtInftyCharacterComap`, `WeakDual.CharacterSpace.zeroAtInftyCharacterCongr`, `ZeroAtInftyContinuousMap.existsUnique_homeomorph_of_nonUnitalAlgEquiv`, `ZeroAtInftyContinuousMap.homeomorphOfNonUnitalAlgEquiv`, `ZeroAtInftyContinuousMap.map_star_of_nonUnitalAlgEquiv`, `ZeroAtInftyContinuousMap.norm_map_of_nonUnitalAlgEquiv`, `ZeroAtInftyContinuousMap.map_smul_of_nonUnitalRingHom`, `ZeroAtInftyContinuousMap.toNonUnitalAlgEquivOfRingEquiv`, `ZeroAtInftyContinuousMap.existsUnique_homeomorph_of_ringEquiv`, `ZeroAtInftyContinuousMap.homeomorphOfRingEquiv`, `ZeroAtInftyContinuousMap.norm_map_of_ringEquiv`: locally compact Gelfand–Kolmogorov theorems, automatic $\star$-preservation, automatic $\mathbb{R}$-linearity, and automatic isometricity.

**Literature-linked results**

- *theorem, exact match* — Automatic continuity of characters on C₀(X, 𝕜), evaluation homeomorphism with the weak-* character space, and induced homeomorphisms from algebra and ring equivalences. (7 declarations; Dales 2001; Gillman & Jerison 1960)
- *theorem, exact match* — Bijectivity of point evaluation onto the character space of C₀(X, 𝕜) and unique Gelfand–Kolmogorov homeomorphism and automatic isometry of ring isomorphisms C₀(X, ℝ) ≃+* C₀(Y, ℝ). (7 declarations; Dales 2001; Gillman & Jerison 1960; Hewitt 1948)

**Sources**: [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Hewitt 1948](https://doi.org/10.1090/s0002-9947-1948-0026239-9), *Rings of Real-Valued Continuous Functions. I*


### Intermediate Rings of Continuous Real-Valued Functions

`PaperLib.Topology.ContinuousMap.IntermediateRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/IntermediateRing.lean) · 57 public theorems · 6 definitions · 726 lines

This module develops the general theory of absolutely convex ideals in lattice-ordered rings and of real intermediate rings $A \in \Sigma(X)$ lying between the bounded subring $C^*(X)$ and $C(X, \mathbb{R})$:

1. **Absolutely convex ideals (`Ideal.IsAbsolutelyConvex`)**: solidness $|x| \le |y|,\, y \in I \implies x \in I$ for ideals of lattice-ordered rings, complete-lattice intersection closure, equivalences with `AddSubgroup.IsConvexLatticeSubgroup` and `LatticeOrderedAddCommGroup.IsSolid`, and nontrivial witnesses on $\mathbb{R}$ and $\mathbb{Z}$.
2. **Bounded subring and intermediate rings (`ContinuousMap.boundedSubring`, `ContinuousMap.IsIntermediateRing`)**: the bounded subring $C^*(X) \le C(X, \mathbb{R})$, its bounded-range characterization and pseudocompactness criterion $C^*(X) = C(X, \mathbb{R})$, the explicit ring isomorphism $C^*(X) \simeq+* (X \to^{\mathrm{b}} \mathbb{R})$, and the class `ContinuousMap.IsIntermediateRing` of subrings $A$ with $C^*(X) \le A$.
3. **Domínguez--Gómez--Mulero absolute convexity and lattice structure**: every intermediate ring $A \in \Sigma(X)$ is absolutely convex in $C(X, \mathbb{R})$, closed under $|\cdot|$, $\sqcup$, $\sqcap$, and $\sqrt{|\cdot|}$, and inherits canonical `DistribLattice` and `IsOrderedAddMonoid` structures compatible with coercion to $C(X, \mathbb{R})$.
4. **Byun--Watson absolute convexity of prime ideals**: every prime ideal, maximal ideal, and ring $z$-ideal of an intermediate ring $A \in \Sigma(X)$ is absolutely convex.
5. **Fixed ideals, zero divisors, and non-von Neumann regularity**: fixed ideals (`ContinuousMap.IsFixedIdeal`), fixed maximal ideals (`ContinuousMap.fixedMaximalIdeal`), bounded Urysohn bump functions on completely regular spaces, the zero-divisor characterization $f \in Z(A) \iff \mathrm{int}(Z(f)) \neq \emptyset$, and the theorem that no proper intermediate ring $A \neq C(X, \mathbb{R})$ is von Neumann regular.

**Main declarations**

- `Ideal.IsAbsolutelyConvex`, `Ideal.isAbsolutelyConvex_iff_isConvexLatticeSubgroup`, `Ideal.isAbsolutelyConvex_iff_isSolid`: absolutely convex ideals of lattice-ordered rings.
- `ContinuousMap.boundedSubring`, `ContinuousMap.boundedSubring_eq_top_iff_isPseudocompact`, `ContinuousMap.boundedSubringRingEquiv`, `ContinuousMap.IsIntermediateRing`: the bounded subring $C^*(X)$ and intermediate rings $A \in \Sigma(X)$.
- `ContinuousMap.IsIntermediateRing.mem_of_forall_abs_le`, `ContinuousMap.IsIntermediateRing.sqrt_abs_mem`, `ContinuousMap.IsIntermediateRing.instDistribLattice`, `ContinuousMap.IsIntermediateRing.instIsOrderedAddMonoid`: absolute convexity and induced lattice-ordered ring structure on intermediate rings.
- `ContinuousMap.IsIntermediateRing.isAbsolutelyConvex_of_isPrime`, `ContinuousMap.IsIntermediateRing.isAbsolutelyConvex_of_isMaximal`, `ContinuousMap.IsIntermediateRing.isAbsolutelyConvex_of_isZIdeal`: Byun--Watson absolute convexity of prime, maximal, and ring $z$-ideals in $A \in \Sigma(X)$.
- `ContinuousMap.IsFixedIdeal`, `ContinuousMap.fixedMaximalIdeal`, `ContinuousMap.exists_mem_eq_one_cozeroSet_subset`, `ContinuousMap.IsIntermediateRing.mem_zeroDivisors_iff`, `ContinuousMap.IsIntermediateRing.mem_nonZeroZeroDivisors_iff`, `ContinuousMap.IsIntermediateRing.not_isVonNeumannRegular_of_ne_top`: fixed ideals, zero divisors, and non-von Neumann regularity of proper intermediate rings.

**Literature-linked results**

- *theorem, exact match* — Absolutely convex ideals in lattice-ordered rings, the bounded subring C*(X) ⊆ C(X, ℝ), intermediate rings, and fixed maximal ideals. (6 declarations; Plank 1969; Redlin & Watson 1987; Gillman & Jerison 1960)
- *theorem, close match* — Prime-ideal absolute convexity, zero-divisor characterization in intermediate rings, and the theorem that C(X) is the unique von Neumann regular intermediate ring. (7 declarations; Plank 1969; Redlin & Watson 1987; Domínguez, Gómez & Mulero 1997; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Plank 1969](https://doi.org/10.4064/fm-64-1-41-54), *On a class of subalgebras of C(X) with applications to βX\X*; [Redlin & Watson 1987](https://doi.org/10.1090/s0002-9939-1987-0894451-2), *Maximal ideals in subalgebras of C(X)*; [Domínguez, Gómez & Mulero 1997](https://doi.org/10.1016/s0166-8641(96)00136-8), *Intermediate algebras between C*(X) and C(X) as rings of fractions of C*(X)*


### Maximal Spectrum and Stone--Čech Compactification of Real Intermediate Rings

`PaperLib.Topology.ContinuousMap.IntermediateSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/IntermediateSpectrum.lean) · 40 public theorems · 7 definitions · 698 lines

This module develops the structure space (maximal spectrum) $\mathrm{Max}(A)$ of an arbitrary real intermediate ring $A \in \Sigma(X)$ ($C^*(X) \le A \le C(X, \mathbb{R})$):

1. **Gelfand ring property and Hausdorffness of $\mathrm{Max}(A)$**: every intermediate ring $A \in \Sigma(X)$ and the full ring $C(X, \mathbb{R})$ are Gelfand rings (`Ring.IsGelfandRing`), so `MaximalSpectrum A` and `MaximalSpectrum C(X, ℝ)` are compact Hausdorff spaces.
2. **Gillman--Jerison fixed-ideal theorem on compact spaces**: every proper ideal of $C(Y, \mathbb{R})$ on a compact space $Y$ is fixed, every maximal ideal of $C(Y, \mathbb{R})$ is the kernel of point evaluation at a (unique, when $Y$ is Hausdorff) point of $Y$, and every prime ideal of $C(Y, \mathbb{R})$ on a compact Hausdorff space $Y$ vanishes at a unique point of $Y$.
3. **The compactification $(\eta_A, \mathrm{Max}(A))$**: the fixed-maximal-ideal map $\eta_A \colon X \to \mathrm{Max}(A)$, $x \mapsto M_x^A$, is continuous with dense range for every topological space $X$, is an inducing map for completely regular $X$, and is a Hausdorff compactification (`TopologicalSpace.IsHausdorffCompactification`) for Tychonoff ($T_{3\frac{1}{2}}$) spaces $X$.
4. **Universal extension property and equivalence with $\beta X$**: every continuous map $f \colon X \to Y$ into a compact Hausdorff space $Y$ extends uniquely to a continuous map $\mathrm{Max}(A) \to Y$ along $\eta_A$ (Redlin--Watson / Plank); consequently $\mathrm{Max}(A)$ is canonically homeomorphic to `StoneCech X` via `ContinuousMap.maximalSpectrumHomeomorphStoneCech`, and the bundled compactification `ContinuousMap.maximalSpectrumCompactification A` is equivalent to `TopologicalSpace.HausdorffCompactification.stoneCech X`.

**Main declarations**

- `ContinuousMap.IsIntermediateRing.instIsGelfandRing`, `ContinuousMap.instIsGelfandRingReal`, `ContinuousMap.IsIntermediateRing.instT2SpaceMaximalSpectrum`, `ContinuousMap.instT2SpaceMaximalSpectrumReal`: Gelfand ring and Hausdorff maximal spectrum instances for $A \in \Sigma(X)$ and $C(X, \mathbb{R})$.
- `ContinuousMap.isFixedIdeal_of_compactSpace`, `ContinuousMap.exists_eq_ker_eval_of_isMaximal_of_compactSpace`, `ContinuousMap.existsUnique_eq_ker_eval_of_isMaximal_of_compactSpace`, `ContinuousMap.existsUnique_forall_apply_eq_zero_of_isPrime_of_compactSpace`: Gillman--Jerison fixed-ideal theorem and prime-ideal vanishing uniqueness on compact (Hausdorff) spaces.
- `ContinuousMap.fixedMaximalMap`, `ContinuousMap.continuous_fixedMaximalMap`, `ContinuousMap.denseRange_fixedMaximalMap`, `ContinuousMap.isInducing_fixedMaximalMap`, `ContinuousMap.injective_fixedMaximalMap`, `ContinuousMap.isEmbedding_fixedMaximalMap`, `ContinuousMap.isHausdorffCompactification_fixedMaximalMap`, `ContinuousMap.maximalSpectrumCompactification`: the compactification $(\eta_A, \mathrm{Max}(A))$.
- `ContinuousMap.IsIntermediateRing.compRingHom`, `ContinuousMap.IsIntermediateRing.extendMaximalSpectrum`, `ContinuousMap.IsIntermediateRing.existsUnique_continuous_comp_fixedMaximalMap_eq`: universal extension property of $(\eta_A, \mathrm{Max}(A))$ for compact Hausdorff targets.
- `ContinuousMap.maximalSpectrumHomeomorphStoneCech`, `ContinuousMap.apply_maximalSpectrumHomeomorphStoneCech_eq_zero`, `ContinuousMap.boundedSubring_stoneCech_apply_eq_zero_of_mem`, `ContinuousMap.mem_asIdeal_boundedSubring_iff_stoneCech_apply_eq_zero`, `ContinuousMap.maximalSpectrumCompactificationEquivStoneCech`, `ContinuousMap.mk_maximalSpectrumCompactification_eq_top`, `ContinuousMap.maximalSpectrumHomeomorph`: equivalence with `StoneCech X` and Stone--Čech evaluation bridge.
- `ContinuousMap.maximalSpectrum_boundedSubring_real_nontrivial`, `ContinuousMap.exists_notMem_range_fixedMaximalMap_boundedSubring_real`, `ContinuousMap.maximalSpectrum_boundedSubring_fin_two_nontrivial`, `ContinuousMap.surjective_fixedMaximalMap_fin_two`: `[Nontrivial]` witnesses on $\mathbb{R}$ and `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Dense fixed-maximal-ideal embedding X → Max(A) and canonical homeomorphisms identifying Max(A) with βX and across all intermediate rings. (7 declarations; Plank 1969; Redlin & Watson 1987; Gillman & Jerison 1960)
- *theorem, exact match* — Density of fixed maximal ideals in Max(A), canonical Stone–Čech universal equivalence Max(A) ≃ₜ βX, and existence of free maximal ideals on ℝ. (8 declarations; Plank 1969; Redlin & Watson 1987; Walker 1974; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Hindman & Strauss 2011](https://doi.org/10.1515/9783110258356), *Algebra in the Stone-Čech Compactification*; [Plank 1969](https://doi.org/10.4064/fm-64-1-41-54), *On a class of subalgebras of C(X) with applications to βX\X*; [Redlin & Watson 1987](https://doi.org/10.1090/s0002-9939-1987-0894451-2), *Maximal ideals in subalgebras of C(X)*


### Linear Lattice Isomorphisms on $C_0(X, \mathbb{R})$ and $C(X, \mathbb{R})$

`PaperLib.Topology.ContinuousMap.LatticeIsomorphism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/LatticeIsomorphism/Basic.lean) · 37 public theorems · 9 definitions · 884 lines

This module develops ordered-module/separability infrastructure and the representation theorem for linear lattice isomorphisms on spaces of real-valued continuous functions vanishing at infinity and on compact Hausdorff spaces:

1. **Separability and ordered-module instances**: `OnePoint.instSecondCountableTopology` for second-countable locally compact Hausdorff spaces; `ZeroAtInftyContinuousMap.instSecondCountableTopology` and `ZeroAtInftyContinuousMap.instSeparableSpace` via the isometric one-point embedding $C_0(X, E) \hookrightarrow C(X^+, E)$; and `BoundedContinuousFunction.instPosSMulMono` (reusing `ZeroAtInftyContinuousMap.instHasSolidNorm` and `ZeroAtInftyContinuousMap.instPosSMulMono` from `PaperLib.Analysis.Normed.BanachLattice.OrderContinuityExamples`).
2. **Lattice functionals and isomorphisms on $C_0(X, \mathbb{R})$**: Automatic continuity (`ZeroAtInftyContinuousMap.continuous_of_map_sup`, `toContinuousLinearEquiv`), classification of nonzero lattice functionals as $c \, \mathrm{ev}_x$ ($c > 0$, `existsUnique_pos_mul_eval_of_map_sup`), and the representation theorem $(T f)(y) = a(y) f(\varphi(y))$ for $T \colon C_0(X, \mathbb{R}) \simeq C_0(Y, \mathbb{R})$ between locally compact Hausdorff spaces (`latticeHomeomorph`, `latticeWeight`, `existsUnique_latticeEquiv`).
3. **Compact specialization on $C(X, \mathbb{R})$**: `ContinuousMap.latticeHomeomorph`, `ContinuousMap.latticeWeight` ($a = T(1)$), and `ContinuousMap.existsUnique_latticeEquiv` via `ContinuousMap.liftZeroAtInftyLinearIsometryEquiv`.

**Main declarations**

- `BoundedContinuousFunction.instPosSMulMono`, `OnePoint.instSecondCountableTopology`, `ZeroAtInftyContinuousMap.instSecondCountableTopology`, `ZeroAtInftyContinuousMap.instSeparableSpace`
- `LinearEquiv.map_sup_symm`, `ZeroAtInftyContinuousMap.continuous_of_map_sup`, `ZeroAtInftyContinuousMap.toContinuousLinearEquiv`, `ZeroAtInftyContinuousMap.existsUnique_pos_mul_eval_of_map_sup`, `ZeroAtInftyContinuousMap.weightedLatticeEquiv`, `ZeroAtInftyContinuousMap.latticeHomeomorph`, `ZeroAtInftyContinuousMap.latticeWeight`, `ZeroAtInftyContinuousMap.apply_eq_latticeWeight_mul`, `ZeroAtInftyContinuousMap.exists_bounds_latticeWeight`, `ZeroAtInftyContinuousMap.sInf_range_latticeWeight_pos`, `ZeroAtInftyContinuousMap.bddAbove_range_latticeWeight`, `ZeroAtInftyContinuousMap.existsUnique_latticeEquiv`, `ZeroAtInftyContinuousMap.latticeWeight_eq_one_of_isometry`
- `ContinuousMap.latticeHomeomorph`, `ContinuousMap.latticeWeight`, `ContinuousMap.apply_eq_latticeWeight_mul`, `ContinuousMap.latticeWeight_eq_apply_one`, `ContinuousMap.existsUnique_latticeEquiv`, `ContinuousMap.latticeWeight_eq_one_of_isometry`

**Literature-linked results**

- *theorem, exact match* — Continuous linear equivalences induced by lattice isomorphisms and canonical homeomorphism and positive weight extractors on C₀(X, ℝ) and C(X, ℝ). (6 declarations; Kaplansky 1947; Meyer-Nieberg 1991)
- *theorem, exact match* — Automatic norm continuity of Riesz isomorphisms and existence and uniqueness of strictly positive weights and homeomorphisms representing linear lattice equivalences. (9 declarations; Kaplansky 1947; Jarosz 1990; Meyer-Nieberg 1991)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Sinclair 1976](https://doi.org/10.1017/cbo9780511662355), *Automatic Continuity of Linear Operators*; [Kaplansky 1947](https://doi.org/10.1090/s0002-9904-1947-08856-x), *Lattices of continuous functions*; [Jarosz 1990](https://doi.org/10.4153/cmb-1990-024-2), *Automatic Continuity of Separating Linear Isomorphisms*


### Stone–Čech Metric Characterization, $C_b(X, \mathbb{R})$ Lattice Isomorphisms, and Witnesses

`PaperLib.Topology.ContinuousMap.LatticeIsomorphism.Bounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/LatticeIsomorphism/Bounded.lean) · 32 public theorems · 8 definitions · 886 lines

This module proves the Groenewegen–van Rooij zero-singleton characterization of metric-space points inside `StoneCech X`, classifies `ℝ`-linear lattice isomorphisms on $C_b(X, \mathbb{R}) = (X \to_b \mathbb{R})$ between metric spaces, establishes invariance of and unique determination on $C_0(X, \mathbb{R})$ in the locally compact case, and provides explicit positive and sharpness witnesses, all under standard Lean axioms.

**Main definitions**

- `BoundedContinuousFunction.toContinuousLinearEquiv`: automatic topological upgrade for `⊔`-preserving `ℝ`-linear equivalences `(X →ᵇ ℝ) ≃ₗ[ℝ] (Y →ᵇ ℝ)`.
- `BoundedContinuousFunction.latticeHomeomorph`, `BoundedContinuousFunction.latticeWeight`: the canonical homeomorphism `Y ≃ₜ X` and strictly positive bounded weight `Y →ᵇ ℝ` representing a linear lattice isomorphism `(X →ᵇ ℝ) ≃ₗ[ℝ] (Y →ᵇ ℝ)`.
- `ZeroAtInftyContinuousMap.shiftScaleRealEquiv`, `BoundedContinuousFunction.shiftSinWeight`, `BoundedContinuousFunction.shiftSinScaleRealEquiv`: nontrivial weighted-shift witnesses on `C₀(ℝ, ℝ)` and `ℝ →ᵇ ℝ`.

**Main results**

- `StoneCech.mem_range_stoneCechUnit_iff_exists_zero_singleton`: a point `α : StoneCech X` lies in `Set.range stoneCechUnit` iff `{α}` is the zero set of some `f : C(StoneCech X, ℝ)`.
- `BoundedContinuousFunction.continuous_of_map_sup`: automatic continuity for `⊔`-preserving `ℝ`-linear maps `(X →ᵇ ℝ) →ₗ[ℝ] (Y →ᵇ ℝ)`.
- `BoundedContinuousFunction.apply_eq_latticeWeight_mul`, `BoundedContinuousFunction.latticeWeight_pos`, `BoundedContinuousFunction.exists_lower_bound_latticeWeight`, `BoundedContinuousFunction.norm_latticeWeight`, `BoundedContinuousFunction.existsUnique_latticeEquiv`: representation theorem, operator norm identity $\|a\| = \|T\|$, and uniqueness on $C_b(X, \mathbb{R})$.
- `BoundedContinuousFunction.latticeHomeomorph_refl`, `BoundedContinuousFunction.latticeWeight_refl`, `BoundedContinuousFunction.latticeHomeomorph_symm`, `BoundedContinuousFunction.latticeWeight_symm_apply`, `BoundedContinuousFunction.latticeHomeomorph_trans`, `BoundedContinuousFunction.latticeWeight_trans_apply`, `BoundedContinuousFunction.latticeWeight_eq_one_of_isometry`: functoriality and isometricity.
- `BoundedContinuousFunction.range_comp_toBCF`, `BoundedContinuousFunction.eq_of_eqOn_range_toBCF`: $C_0$-invariance and locally compact uniqueness.
- `ZeroAtInftyContinuousMap.not_map_sup_negLinearIsometryEquiv`, `ZeroAtInftyContinuousMap.not_map_sup_negLinearEquiv`, `BoundedContinuousFunction.opNorm_toContinuousLinearEquiv_shiftSinScaleRealEquiv`: sharpness and operator-norm witnesses.

**Literature-linked results**

- *theorem, close match* — Continuous linear equivalence and Stone–Čech homeomorphism and positive weight extractors for linear lattice equivalences of C_b(X, ℝ), with explicit non-isometric witnesses on ℝ. (6 declarations; Kaplansky 1947; Meyer-Nieberg 1991)
- *theorem, close match* — Automatic continuity and unique weighted Stone–Čech composition representation for linear lattice isomorphisms of C_b(X, ℝ). (7 declarations; Kaplansky 1947; Jarosz 1990; Meyer-Nieberg 1991)

**Sources**: [Meyer-Nieberg 1991](https://doi.org/10.1007/978-3-642-76724-1), *Banach Lattices*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Kaplansky 1947](https://doi.org/10.1090/s0002-9904-1947-08856-x), *Lattices of continuous functions*; [Jarosz 1990](https://doi.org/10.4153/cmb-1990-024-2), *Automatic Continuity of Separating Linear Isomorphisms*


### Mibu's Coordinate Factorization Theorem for Compact Hausdorff Products

`PaperLib.Topology.ContinuousMap.MibuFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/MibuFactorization.lean) · 4 public theorems · 0 definitions · 322 lines

Every continuous real-valued function on a product $\prod_{a \in A} F_a$ of compact Hausdorff spaces depends on at most countably many coordinates and factors continuously through the corresponding countable subproduct projection. By Tietze extension on compact Hausdorff products and separation of points by countable dense subsets, the same countable coordinate factorization extends to continuous maps from closed subsets $P \subseteq \prod_{a \in A} F_a$ into arbitrary separable metric spaces and countable subproducts of compact metric factors. All results are proved under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.exists_countable_factor_real`: Mibu's theorem for continuous real-valued functions on arbitrary products of compact Hausdorff spaces.
- `TopologicalSpace.exists_countable_factor_of_isClosed_metric`: countable coordinate factorization for continuous maps from closed subsets of compact Hausdorff products into separable metric spaces.
- `TopologicalSpace.exists_countable_factor_pi_countable`: countable coordinate factorization into countable subproducts for closed subsets of products of compact metric spaces.
- `TopologicalSpace.exists_nontrivial_countable_factor_witness`: non-degenerate witness on the uncountable Cantor cube `Set ℕ → Bool`.

**Literature-linked results**

- *theorem, exact match* — Mibu's 1944 factorization of continuous functions on compact Hausdorff products through countable index sets for ℝ, separable metric spaces, and countable metric products. (4 declarations; Mibu 1944; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Mibu 1944](https://doi.org/10.3792/pia/1195572745), *On Baire functions on infinite product spaces*


### Lower Semicontinuous Set-Valued Maps and Michael's Continuous Selection Theorem

`PaperLib.Topology.ContinuousMap.MichaelSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/MichaelSelection.lean) · 19 public theorems · 1 definitions · 581 lines

This module develops lower semicontinuous set-valued maps (correspondences) between topological spaces and proves **Michael's Continuous Selection Theorem** for compact Hausdorff domains and real Banach codomains (E. Michael, *Continuous selections. I*, Ann. of Math. 63(2) (1956), 361–382, Theorem 3.2'') under standard Lean axioms: every lower semicontinuous correspondence $F : S \to \mathcal{P}(X)$ from a compact Hausdorff space $S$ into a real Banach space $X$ with nonempty closed convex values admits a continuous selection $h \in C(S, X)$ satisfying $h(s) \in F(s)$ for all $s \in S$.

**Main definitions**

- `SetValuedMap.IsLowerSemicontinuous`, `SetValuedMap.isLowerSemicontinuous_def`, `SetValuedMap.isLowerSemicontinuous_iff`: lower semicontinuity of a set-valued map $F : S \to \mathcal{P}(X)$, characterized by openness of lower inverses $\{s \in S \mid F(s) \cap U \neq \emptyset\}$ for open $U \subseteq X$.

**Main results**

- `SetValuedMap.isLowerSemicontinuous_iff_nhds`, `SetValuedMap.isLowerSemicontinuous_iff_isClosed`, `SetValuedMap.isLowerSemicontinuous_const`, `SetValuedMap.isLowerSemicontinuous_singleton`, `SetValuedMap.IsLowerSemicontinuous.comp`, `SetValuedMap.IsLowerSemicontinuous.iUnion`, `SetValuedMap.isLowerSemicontinuous_iff_metric`, `SetValuedMap.IsLowerSemicontinuous.inter_open_graph`, `SetValuedMap.IsLowerSemicontinuous.inter_ball`: neighborhood, closed-set, and metric characterizations and permanence under precomposition, arbitrary unions, and open-ball intersections around continuous maps.
- `SetValuedMap.exists_continuous_approx_of_compactSpace`, `SetValuedMap.exists_continuous_approx_of_isLowerSemicontinuous`: existence of continuous $\varepsilon$-selections on compact Hausdorff spaces via subordinate partitions of unity and convex combinations.
- `SetValuedMap.exists_continuous_selection_of_compactSpace`, `SetValuedMap.exists_continuous_selection_eq_of_compactSpace`: Michael's continuous selection theorem for nonempty closed convex-valued lower semicontinuous correspondences from compact Hausdorff spaces into real Banach spaces, together with prescribed-value extension at a point.
- `SetValuedMap.isLowerSemicontinuous_Icc_shift`, `SetValuedMap.exists_continuous_selection_Icc_shift`, `SetValuedMap.isLowerSemicontinuous_endpointJump`, `SetValuedMap.not_exists_continuous_selection_endpointJump`: concrete interval witness and a non-convex closed-valued lower semicontinuous counterexample showing sharpness of the convexity hypothesis.

**Literature-linked results**

- *theorem, exact match* — Definition of lower semicontinuous set-valued maps X → Set Y. (1 declaration; Michael 1956; Granas & Dugundji 2003)
- *theorem, exact match* — Open-ball stability of lower semicontinuity, approximate continuous selections via partitions of unity, Michael's continuous selection theorem on compact Hausdorff domains, and failure without lower semicontinuity. (6 declarations; Michael 1956; Granas & Dugundji 2003)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; Engelking 1989, *General Topology*; [Michael 1956](https://doi.org/10.2307/1969615), *Continuous Selections. I*


### The Nachbin–Prolla Stone–Weierstrass Theorem for Modules

`PaperLib.Topology.ContinuousMap.ModuleStoneWeierstrass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/ModuleStoneWeierstrass.lean) · 95 public theorems · 16 definitions · 1,360 lines

Let $X$ be a compact topological space and let $V$ be a locally convex (polynormable) or seminormed vector space over $\mathbb{R}$ or $\mathbb{C}$. This module develops the Nachbin–Prolla Stone–Weierstrass theorem characterizing the compact-open (uniform) closure of a linear subspace $W \subseteq C(X, V)$ that is a module over a (unital or non-unital) scalar subalgebra $\mathcal{A} \subseteq C(X, \mathbb{K})$: a continuous map $f \in C(X, V)$ lies in $\overline{W}$ if and only if $f$ can be approximated uniformly by elements of $W$ on each equivalence class $[x]_{\mathcal{A}}$ of $X$ modulo $\mathcal{A}$. No Hausdorff assumption on $X$ is needed, as evaluation into $\mathbb{R}^{\mathcal{A}}$ factors $X$ onto a compact Hausdorff range.

**Main declarations**

- Equivalence modulo a continuous-function family: `ContinuousMap.EquivMod`, `ContinuousMap.equivSetoidMod`, `ContinuousMap.equivClassMod`, `ContinuousMap.isClosed_equivClassMod`, `ContinuousMap.equivMod_closure_iff`, `ContinuousMap.equivMod_nonUnitalAdjoin_iff`, `ContinuousMap.equivMod_adjoin_iff`, `ContinuousMap.equivClassMod_eq_singleton_of_separatesPoints`, `ContinuousMap.forall_equivClassMod_eq_singleton_iff_separatesPoints`.
- Subalgebra modules and unital lifting: `ContinuousMap.IsSubalgebraModule`, `ContinuousMap.isSubalgebraModule_nonUnitalAdjoin_iff`, `ContinuousMap.isSubalgebraModule_adjoin_iff`.
- Seminorm, norm, and guarded-supremum localizability: `ContinuousMap.IsLocalizableBy`, `ContinuousMap.IsNormLocalizableBy`, `ContinuousMap.sSup_norm_sub_equivClassMod_lt_iff`, `ContinuousMap.isNormLocalizableBy_iff_sSup_lt`, `ContinuousMap.isLocalizableBy_iff_isNormLocalizableBy`.
- Prolla's Stone–Weierstrass theorem for real modules: `ContinuousMap.mem_closure_iff_seminorm`, `ContinuousMap.mem_closure_iff_isLocalizableBy_of_isSubalgebraModule`, `ContinuousMap.mem_closure_iff_isLocalizableBy`, `ContinuousMap.mem_closure_iff_isLocalizableBy_nonUnital`, `ContinuousMap.mem_closure_iff_isNormLocalizableBy_of_isSubalgebraModule`, `ContinuousMap.mem_closure_iff_isNormLocalizableBy`, `ContinuousMap.mem_closure_iff_isNormLocalizableBy_nonUnital`, `ContinuousMap.topologicalClosure_eq_top_of_separatesPoints_of_const_mem`, `ContinuousMap.topologicalClosure_eq_top_of_separatesPoints_of_one_mem`.
- Self-adjoint complex reduction and complex module Stone–Weierstrass: `ContinuousMap.reContinuousMap`, `ContinuousMap.ofRealContinuousMap`, `ContinuousMap.realPartSet`, `ContinuousMap.realPartNonUnitalSubalgebra`, `ContinuousMap.realPartSubalgebra`, `ContinuousMap.IsSubalgebraModule.realPartSet_of_star_mem`, `ContinuousMap.isSubalgebraModule_iff_realPartSet`, `ContinuousMap.equivMod_realPartSet_iff`, `ContinuousMap.mem_closure_iff_isLocalizableBy_realPartSet_of_star_mem`, `ContinuousMap.mem_closure_iff_isLocalizableBy_realPartSet_nonUnital_of_star_mem`, `ContinuousMap.mem_closure_iff_isNormLocalizableBy_realPartSet_of_star_mem`, `ContinuousMap.mem_closure_iff_isNormLocalizableBy_realPartSet_nonUnital_of_star_mem`, `ContinuousMap.mem_closure_iff_isLocalizableBy_realPartSet`, `ContinuousMap.mem_closure_iff_isNormLocalizableBy_realPartSet`, `ContinuousMap.mem_closure_iff_isLocalizableBy_starSubalgebra`, `ContinuousMap.mem_closure_iff_isNormLocalizableBy_starSubalgebra`.
- Positive and sharpness witnesses on $[0, 1]$: `ContinuousMap.unitIntervalSymmetricSubalgebra`, `ContinuousMap.mem_closure_unitIntervalSymmetricSubalgebra_iff`, `ContinuousMap.unitIntervalDiscExpSubalgebra`, `ContinuousMap.one_le_norm_star_unitIntervalExpMap_sub`, `ContinuousMap.not_isSubalgebraModule_realPartSet_unitIntervalDiscExpSubalgebra`, `ContinuousMap.exists_isNormLocalizableBy_realPartSet_and_notMem_closure`.

**Literature-linked results**

- *theorem, close match* — Equivalence classes modulo function families, modules over subalgebras, pointwise and uniform localizability, and disc-algebra / symmetric counterexample subalgebras. (9 declarations; Prolla 1971; Prolla 1977)
- *theorem, close match* — Prolla's Stone–Weierstrass theorem characterizing uniform closure of modules over self-adjoint subalgebras by constancy-locus localization, plus failure over non-self-adjoint disc-type algebras. (5 declarations; Prolla 1971; Prolla 1977)

**Sources**: [Prolla 1977](https://doi.org/10.1016/s0304-0208(08)x7177-4), *Approximation of Vector Valued Functions*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Prolla 1971](https://doi.org/10.1007/bf01350331), *Bishop's generalized Stone-Weierstrass theorem for weighted spaces*


### Multiplier Algebras of Continuous Functions Vanishing at Infinity

`PaperLib.Topology.ContinuousMap.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Multiplier.lean) · 62 public theorems · 14 definitions · 971 lines

For a topological space $X$ and scalar field $\mathbb{K}$, bounded continuous functions $m \in C_b(X, \mathbb{K})$ act on $C_0(X, \mathbb{K})$ by pointwise multiplication, yielding double centralizers $\mu(m) = (M_m, M_m) \in \mathcal{M}(\mathbb{K}, C_0(X, \mathbb{K}))$. Over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ on locally compact Hausdorff spaces, $C_0(X, \mathbb{K})$ is essential in $C_b(X, \mathbb{K})$, every double centralizer of $C_0(X, \mathbb{K})$ is symmetric and uniquely represented by a bounded continuous multiplier, and $C_b(X, \mathbb{K}) \simeq \mathcal{M}(\mathbb{K}, C_0(X, \mathbb{K})) \simeq C(\beta X, \mathbb{K})$ isometrically as unital $^*$-algebras. Without Hausdorff separation, $\mu$ can fail to be injective or isometric, as witnessed on $\mathbb{N}$ equipped with the initial-segment topology.

**Main declarations**

- `BoundedContinuousFunction.mulZeroAtInftyCLM`, `BoundedContinuousFunction.toDoubleCentralizer`, `BoundedContinuousFunction.toDoubleCentralizerStarAlgHom`: pointwise multiplication operator and contractive unital $^*$-algebra homomorphism $C_b(X, \mathbb{K}) \to \mathcal{M}(\mathbb{K}, C_0(X, \mathbb{K}))$.
- `BoundedContinuousFunction.opNorm_mulZeroAtInftyCLM`, `BoundedContinuousFunction.norm_toDoubleCentralizer`, `BoundedContinuousFunction.mulZeroAtInftyCLM_eq_zero_iff`: isometricity and essentiality on locally compact Hausdorff spaces.
- `TopologicalSpace.InitialSegmentNat`: $\mathbb{N}$ equipped with the initial-segment topology, witnessing the failure of injectivity and isometricity of `toDoubleCentralizer` without Hausdorff separation.
- `DoubleCentralizer.fst_eq_snd_zeroAtInfty`, `DoubleCentralizer.toBoundedContinuousFunction`, `DoubleCentralizer.existsUnique_boundedContinuousFunction`: symmetry and unique bounded continuous multiplier representation of double centralizers on $C_0(X, \mathbb{K})$.
- `BoundedContinuousFunction.zeroAtInftyMultiplierStarAlgEquiv`, `BoundedContinuousFunction.zeroAtInftyMultiplierLinearIsometryEquiv`, `BoundedContinuousFunction.stoneCechStarAlgEquiv`, `DoubleCentralizer.zeroAtInftyStoneCechStarAlgEquiv`, `DoubleCentralizer.zeroAtInftyStoneCechLinearIsometryEquiv`: isometric unital $^*$-algebra and linear isometry equivalences identifying $C_b(X, \mathbb{K})$, $\mathcal{M}(\mathbb{K}, C_0(X, \mathbb{K}))$, and $C(\beta X, \mathbb{K})$.

**Literature-linked results**

- *theorem, exact match* — Pointwise multiplication of C_b(X) on C₀(X) and canonical *-algebra and linear isometric equivalences M(C₀(X)) ≃⋆ₐ C_b(X) ≃⋆ₐ C(βX). (9 declarations; Busby 1968; Dales 2001)
- *theorem, exact match* — Isometry of the Busby multiplier isomorphism M(C₀(X)) ≅ C_b(X) ≅ C(βX) on locally compact Hausdorff spaces and failure of injectivity on the non-Hausdorff initial-segment topology on ℕ. (5 declarations; Busby 1968; Dales 2001)

**Sources**: [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Busby 1968](https://doi.org/10.1090/s0002-9947-1968-0225175-5), *Double centralizers and extensions of C*-algebras*


### The Semiring $C_+(X)$ of Nonnegative Continuous Functions and Realcompact Rigidity

`PaperLib.Topology.ContinuousMap.NonnegSemiring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/NonnegSemiring.lean) · 54 public theorems · 16 definitions · 1,163 lines

This module develops the ideal theory and isomorphism classification of the commutative semiring $C_+(X) := C(X, \mathbb{R}_{\ge 0})$ of continuous nonnegative real-valued functions on an arbitrary topological space $X$:

1. **Embedding, zero sets, units, and difference generation**: the canonical injective semiring homomorphism `ContinuousMap.nnrealToRealHom : C(X, ℝ≥0) →+* C(X, ℝ)`, the equivalence with `ContinuousMap.nonnegSubsemiring X`, zero sets `ContinuousMap.nnrealZeroSet`, the unit characterization `IsUnit f ↔ ∀ x, f x ≠ 0` on $C_+(X)$, square-root representation $f = (\sqrt{f})^2$, and the Jordan decomposition $h = h^+ - (-h)^+$ generating $C(X, \mathbb{R})$ as the ring of differences of $C_+(X)$.
2. **Vechtomov's ideal correspondence and the Gelfand property of $C_+(X)$**: order-convexity of prime ideals in $C_+(X)$, primality of every maximal ideal in $C_+(X)$, exact bijections between prime (respectively, maximal) ideals of $C(X, \mathbb{R})$ and those of $C_+(X)$ via `Ideal.comap nnrealToRealHom`, and uniqueness of the maximal ideal containing any prime ideal of $C_+(X)$.
3. **Stone--Čech characterization of maximal ideals**: on any Tychonoff space $X$, the maximal ideals of $C(X, \mathbb{R})$ and $C_+(X)$ are precisely the ideals $M^p$ and $M_+^p$ ($p \in \beta X$) of functions whose zero sets contain $p$ in their Stone--Čech closure.
4. **Hewitt's and Ray's isomorphism theorems**: for any spaces $X$ and $Y$, ring isomorphisms $C(X, \mathbb{R}) \simeq+* C(Y, \mathbb{R})$ correspond bijectively to semiring isomorphisms $C_+(X) \simeq+* C_+(Y)$; for realcompact spaces $X$ and $Y$, homeomorphism $X \simeq_{\mathrm{t}} Y$ is equivalent to $C(X, \mathbb{R}) \simeq+* C(Y, \mathbb{R})$ (Hewitt) and to $C_+(X) \simeq+* C_+(Y)$ (Ray), illustrated by positive and negative witnesses on $\mathbb{R}$ and $[0, 1]$.

**Main declarations**

- `ContinuousMap.nnrealToRealHom`, `ContinuousMap.nonnegSubsemiring`, `ContinuousMap.nnrealRingEquivNonnegSubsemiring`, `ContinuousMap.nnrealZeroSet`, `ContinuousMap.isUnit_nnreal_iff_forall_ne_zero`, `ContinuousMap.nnrealSqrt`, `ContinuousMap.posPartNNReal`, `ContinuousMap.absToNNReal`.
- `ContinuousMap.isPrime_comap_nnrealToRealHom`, `ContinuousMap.existsUnique_isPrime_comap_nnrealToRealHom`, `ContinuousMap.isMaximal_comap_nnrealToRealHom`, `ContinuousMap.existsUnique_isMaximal_comap_nnrealToRealHom`, `ContinuousMap.existsUnique_isMaximal_ge_of_isPrime_nnreal`.
- `ContinuousMap.stoneCechMaximalIdeal`, `ContinuousMap.isMaximal_stoneCechMaximalIdeal`, `ContinuousMap.existsUnique_eq_stoneCechMaximalIdeal`, `ContinuousMap.stoneCechNonnegMaximalIdeal`, `ContinuousMap.isMaximal_stoneCechNonnegMaximalIdeal`, `ContinuousMap.existsUnique_eq_stoneCechNonnegMaximalIdeal`.
- `ContinuousMap.ringEquivToNNReal`, `ContinuousMap.nnrealEquivToRing`, `ContinuousMap.existsUnique_point_of_ringHom_of_isRealcompact`, `ContinuousMap.continuous_of_eval_ringHom`, `ContinuousMap.homeomorphOfRealRingEquiv`, `ContinuousMap.homeomorphOfNNRealRingEquiv`, `ContinuousMap.nonempty_homeomorph_iff_nonempty_realRingEquiv`, `ContinuousMap.nonempty_homeomorph_iff_nonempty_nnrealRingEquiv`, `ContinuousMap.not_nonempty_nnrealRingEquiv_real_Icc`.

**Literature-linked results**

- *theorem, close match* — Nonnegative continuous semiring C(X, ℝ≥0), Stone–Čech maximal ideals in C(X, ℝ) and C(X, ℝ≥0), equivalence between ring and semiring isomorphisms, and induced realcompact homeomorphisms. (11 declarations; Gillman & Jerison 1960; Hewitt 1948)
- *theorem, close match* — Classification of maximal ideals via βX and equivalence of topological homeomorphism, C(X, ℝ) ring isomorphism, and C(X, ℝ≥0) semiring isomorphism for realcompact spaces. (6 declarations; Gillman & Jerison 1960; Hewitt 1948)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Hewitt 1948](https://doi.org/10.1090/s0002-9947-1948-0026239-9), *Rings of Real-Valued Continuous Functions. I*


### Norm-Parallel and Triangle Equality Attaining Preservers on Function Spaces

`PaperLib.Topology.ContinuousMap.NormParallelPreserver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/NormParallelPreserver.lean) · 29 public theorems · 2 definitions · 483 lines

Two-sided preservation predicates for triangle equality attaining (TEA) pairs (`NormedSpace.IsTEAPair`) and norm-parallel pairs (`NormedSpace.IsParallelPair`) on arbitrary seminormed and normed spaces, together with invariance under nonzero scalar multiples of linear isometries and applications to `C(X, 𝕜)` and `C₀(X, 𝕜)`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.PreservesTEAPairsBothWays`: two-sided TEA-pair preservation for maps between seminormed additive commutative groups.
- `PaperLib.PreservesNormParallelBothWays`: two-sided norm-parallel preservation for maps between normed spaces over a normed field `𝕜`.

**Main results**

- `PaperLib.PreservesTEAPairsBothWays.preservesNormParallelBothWays`: every `𝕜`-linear map preserving TEA pairs in both directions also preserves norm-parallel pairs in both directions.
- `PaperLib.smul_linearIsometry_preservesTEAPairsBothWays`, `PaperLib.smul_linearIsometry_preservesNormParallelBothWays`: nonzero scalar multiples of linear isometries preserve both TEA pairs and norm-parallel pairs in both directions.
- `PaperLib.ContinuousMap.isTEAPair_iff`, `PaperLib.ContinuousMap.isParallelPair_iff`: pointwise norm-attainment characterizations of TEA and norm-parallel pairs in `C(X, E)` and `C(X, 𝕜)` for compact nonempty `X`.
- `PaperLib.ZeroAtInftyContinuousMap.isTEAPair_iff`, `PaperLib.ZeroAtInftyContinuousMap.isParallelPair_iff`: pointwise norm-attainment characterizations of TEA and norm-parallel pairs in `C₀(X, E)` and `C₀(X, 𝕜)` for nonempty spaces `X`.
- `PaperLib.ContinuousMap.weightedCompLinearIsometryEquiv_preservesTEAPairsBothWays`, `PaperLib.ContinuousMap.weightedCompLinearIsometryEquiv_preservesNormParallelBothWays`, `PaperLib.ContinuousMap.smul_weightedComp_preservesTEAPairsBothWays`, `PaperLib.ContinuousMap.smul_weightedComp_preservesNormParallelBothWays`: two-sided invariance for weighted composition operators and their nonzero scalar multiples on `C(X, 𝕜)`.
- `PaperLib.ZeroAtInftyContinuousMap.weightedCompLinearIsometryEquiv_preservesTEAPairsBothWays`, `PaperLib.ZeroAtInftyContinuousMap.weightedCompLinearIsometryEquiv_preservesNormParallelBothWays`, `PaperLib.ZeroAtInftyContinuousMap.smul_weightedComp_preservesTEAPairsBothWays`, `PaperLib.ZeroAtInftyContinuousMap.smul_weightedComp_preservesNormParallelBothWays`: two-sided invariance for weighted composition operators and their nonzero scalar multiples on `C₀(X, 𝕜)`.

**Literature-linked results**

- *theorem, exact match* — Definitions of two-sided TEA-pair and norm-parallel preserver maps on seminormed and normed spaces. (4 declarations; Seddik 2006; Zamani & Moslehian 2015; Wójcik 2016; Manna, Mandal, Paul & Sain 2026)
- *theorem, close match* — Closure properties, scaled linear-isometry invariance, pointwise norm-attainment characterizations, and weighted-composition invariance on C(X, 𝕜) and C₀(X, 𝕜). (27 declarations; Wójcik 2016; Zamani & Moslehian 2015; Manna, Mandal, Paul & Sain 2026)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Seddik 2006](https://doi.org/10.1016/j.laa.2006.10.003), *Rank one operators and norm of elementary operators*; [Zamani & Moslehian 2015](https://doi.org/10.1016/j.indag.2015.10.008), *Norm-parallelism in the geometry of Hilbert C*-modules*; [Wójcik 2016](https://doi.org/10.1016/j.indag.2016.07.001), *Norm-parallelism in classical M-ideals*; [Manna, Mandal, Paul & Sain 2026](https://doi.org/10.1016/j.laa.2026.08.023), *A study on preservation of parallel pairs and triangle equality attaining pairs*


### Ordered-Field Continuous Functions, Complete $F$-Regularity, and Intermediate Rings

`PaperLib.Topology.ContinuousMap.OrderedField.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/OrderedField/Basic.lean) · 61 public theorems · 10 definitions · 973 lines

This module develops foundational theory for rings $C(X, F)$ of continuous functions valued in a totally ordered field $F$ equipped with its order topology:

1. **Non-reduced Kist theorem and reduced von Neumann regularity**: generalizes Kist's characterization of minimal prime ideals (`a ∈ P ↔ ∃ b ∉ P, IsNilpotent (a * b)`) to arbitrary commutative rings (`Ideal.mem_minimalPrime_iff_exists_notMem_isNilpotent_mul`) and proves that a reduced commutative ring is von Neumann regular if and only if every ideal is a $z^\circ$-ideal (`Ring.isVonNeumannRegular_iff_forall_isZZeroIdeal`).
2. **Zero sets, bounded subrings, and complete $F$-regularity**: defines `ContinuousMap.fZeroSet`, `TopologicalSpace.fZeroSets`, `ContinuousMap.boundedSubringOf` ($B(X, F)$), and `TopologicalSpace.IsCompletelyFRegular` (Hausdorff separation of points from closed sets by functions in $B(X, F)$), proves equivalence with `T35Space X` for $F = \mathbb{R}$ and with `T2Space X ∧ ZeroDimensionalSpace X` when $F$ is not Dedekind-complete, and constructs bounded bump functions (`ContinuousMap.exists_mem_boundedSubringOf_eq_one_compl_subset`).
3. **Ordered intermediate rings, $z^\circ$-ideals, zero divisors, and non-regularity**: defines `ContinuousMap.IsOrderedIntermediateRing` ($B(X, F) \le A \le C(X, F)$), proves absolute convexity (`IsOrderedIntermediateRing.mem_of_forall_abs_le`), induced lattice-ordered ring structure, support ideals `ContinuousMap.orderedSupportIdeal` and `ContinuousMap.orderedIntermediateSupportIdeal` ($C_{\mathcal{P}}(X, F) \cap A(X, F)$), fixed maximal ideals `ContinuousMap.fixedMaximalIdealOf`, the zero-divisor and annihilator characterizations on completely $F$-regular spaces, the characterization and extension of $z^\circ$-ideals via `ClosedSetIdeal`, and the theorem that no proper intermediate ring $A \subsetneq C(X, F)$ is von Neumann regular.

**Main declarations**

- `Ideal.mem_minimalPrime_iff_exists_notMem_isNilpotent_mul`, `Ideal.mem_minimalPrimes_iff_forall_mem_exists_isNilpotent_mul`, `Ring.isVonNeumannRegular_iff_forall_isZZeroIdeal`
- `ContinuousMap.fZeroSet`, `TopologicalSpace.fZeroSets`, `ContinuousMap.boundedSubringOf`, `TopologicalSpace.IsCompletelyFRegular`, `TopologicalSpace.isCompletelyFRegular_real_iff_t35Space`, `TopologicalSpace.IsCompletelyFRegular.of_zeroDimensionalSpace`, `TopologicalSpace.isCompletelyFRegular_iff_zeroDimensionalSpace_of_not_dedekindComplete`, `ContinuousMap.exists_mem_boundedSubringOf_eq_one_compl_subset`
- `ContinuousMap.IsOrderedIntermediateRing`, `ContinuousMap.IsOrderedIntermediateRing.mem_of_forall_abs_le`, `ContinuousMap.orderedSupportIdeal`, `ContinuousMap.orderedIntermediateSupportIdeal`, `ContinuousMap.IsFixedIdealOf`, `ContinuousMap.fixedMaximalIdealOf`, `ContinuousMap.IsOrderedIntermediateRing.mem_zeroDivisors_iff`, `ContinuousMap.IsOrderedIntermediateRing.annihilator_subset_iff`, `ContinuousMap.IsOrderedIntermediateRing.mem_minimalPrimeInter_iff`, `ContinuousMap.IsOrderedIntermediateRing.exists_closedSetIdeal_eq_of_isZZeroIdeal`, `ContinuousMap.IsOrderedIntermediateRing.exists_isZZeroIdeal_le_of_subset_zeroDivisors`, `ContinuousMap.IsOrderedIntermediateRing.not_isVonNeumannRegular_of_ne_top`

**Literature-linked results**

- *theorem, close match* — F-zero sets, F-complete regularity, bounded and intermediate subrings between C*(X, F) and C(X, F), z₀-support ideals, and fixed maximal ideals. (9 declarations; Gillman & Jerison 1960; Kist 1963)
- *theorem, close match* — Kist's minimal-prime characterization, zero-divisor and z₀-ideal properties of ordered intermediate rings, and non-von Neumann regularity of proper ordered intermediate rings. (7 declarations; Kist 1963; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Kist 1963](https://doi.org/10.1112/plms/s3-13.1.31), *Minimal Prime Ideals in Commutative Semigroups*


### Cofinality, Cauchy Completeness, $P_F$-Spaces, and Almost $P_F$-Spaces

`PaperLib.Topology.ContinuousMap.OrderedField.Spaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/OrderedField/Spaces.lean) · 31 public theorems · 5 definitions · 1,134 lines

This module develops the order-theoretic and topological theory of ordered-field function rings:

1. **Countable cofinality and sequential Cauchy completeness**: characterizes `Order.cof F = ℵ₀` via cofinal strictly increasing and coinitial strictly decreasing sequences, defines `PaperLib.OrderedField.IsOrderSeqCauchy` and `PaperLib.OrderedField.IsOrderCauchyComplete` without creating a `UniformSpace` instance, and defines the class $\mathcal{F}$ (`PaperLib.OrderedField.IsCofinalCauchyComplete`). Proves that every `IsCofinalCauchyComplete` field forces every $F$-zero set to be $G_\delta$ and allows uniform infinite series of continuous $F$-valued maps bounded by summable sequences in $F$, yielding the separation lemma for compact subsets of $G_\delta$ sets.
2. **$P_F$-spaces (`PaperLib.TopologicalSpace.IsPFSpace`)**: defined via von Neumann regularity of $C(X, F)$ (`Ring.IsVonNeumannRegular C(X, F)`), proved equivalent to openness of every $F$-zero set (`IsPFSpace.isOpen_fZeroSet`), to every ideal (or proper ideal) of $C(X, F)$ being a $z^\circ$-ideal, and to `IsPSpace X` when `F` is `IsCofinalCauchyComplete`.
3. **Almost $P_F$-spaces (`PaperLib.TopologicalSpace.IsAlmostPFSpace`)**: completely $F$-regular spaces in which every nonempty $F$-zero set has nonempty interior; proves equivalence with regular closedness $Z(f) = \overline{\mathrm{int}(Z(f))}$, coincidence with `IsAlmostPSpace X` when `F` is `IsCofinalCauchyComplete`, fixed maximal $z^\circ$-ideals in intermediate rings $A(X, F)$, direct proof that every maximal ideal of $C(X, F)$ is a $z_F$-ideal and maximal $z^\circ$-ideal characterization on almost $P_F$-spaces, non-maximality witness for $A \neq C(X, F)$, and characterization of $A(X, F) = C(X, F)$ on almost $P_F$-spaces.
4. **Non-archimedean $\mathcal{F}$ witness**: constructs the lexicographically ordered Laurent series field `Lex (HahnSeries ℤ ℚ)` equipped with `Preorder.topology`, proving it satisfies `IsCofinalCauchyComplete` and is non-archimedean.

**Main declarations**

- `PaperLib.Order.exists_strictMono_cofinal_iff_cof_eq_aleph0`, `PaperLib.Order.exists_strictAnti_coinitial_pos_iff_cof_eq_aleph0`, `PaperLib.Order.exists_strictAnti_half_pos_iff_cof_eq_aleph0`
- `PaperLib.OrderedField.IsOrderSeqCauchy`, `PaperLib.OrderedField.IsOrderCauchyComplete`, `PaperLib.OrderedField.IsCofinalCauchyComplete`
- `PaperLib.ContinuousMap.isGδ_fZeroSet_of_cof_eq_aleph0`, `PaperLib.TopologicalSpace.exists_fZeroSet_subset_of_isCompact_of_isGδ`, `PaperLib.TopologicalSpace.exists_fZeroSet_mem_subset_of_isGδ`
- `PaperLib.TopologicalSpace.IsPFSpace`, `PaperLib.TopologicalSpace.isPFSpace_tfae`, `PaperLib.TopologicalSpace.IsPFSpace.isPSpace_of_isCofinalCauchyComplete`, `PaperLib.TopologicalSpace.isPFSpace_iff_isPSpace`, `PaperLib.ContinuousMap.IsOrderedIntermediateRing.eq_top_iff_forall_isZZeroIdeal_of_isPFSpace`
- `PaperLib.TopologicalSpace.IsAlmostPFSpace`, `PaperLib.TopologicalSpace.isAlmostPFSpace_iff_forall_fZeroSet_eq_closure_interior`, `PaperLib.TopologicalSpace.isAlmostPFSpace_iff_isAlmostPSpace`, `PaperLib.ContinuousMap.mem_of_fZeroSet_subset_of_isMaximal`, `PaperLib.TopologicalSpace.isAlmostPFSpace_iff_forall_isMaximal_isZZeroIdeal`, `IsOrderedIntermediateRing.isAlmostPFSpace_iff_forall_fixedMaximal_isZZeroIdeal`, `IsOrderedIntermediateRing.exists_isMaximal_not_isZZeroIdeal_of_ne_top`, `IsOrderedIntermediateRing.eq_top_iff_forall_isMaximal_isZZeroIdeal`
- `PaperLib.HahnSeries.lexIntRat_isCofinalCauchyComplete`, `PaperLib.HahnSeries.lexIntRat_not_archimedean`

**Literature-linked results**

- *theorem, close match* — Sequential order-Cauchy completeness at cofinality ℵ₀ and ordered-field generalizations of P-spaces and almost P-spaces. (5 declarations; Gillman & Jerison 1960)
- *theorem, close match* — Equivalence of P_F-spaces and almost P_F-spaces with classical P-spaces and almost P-spaces for cofinally Cauchy-complete ordered fields, z_F- and z₀-maximal ideal rigidity, and Hahn-series witness. (10 declarations; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*


### $z_F$-Filters, $z_F$-Ultrafilters, Stone Topology, and Maximal Ideals of $C(X, F)$

`PaperLib.Topology.ContinuousMap.OrderedField.Ultrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/OrderedField/Ultrafilter.lean) · 71 public theorems · 12 definitions · 948 lines

This module develops the filter-theoretic and spectral correspondence between $z_F$-ultrafilters on a topological space $X$ and maximal ideals of $C(X, F)$ for a totally ordered field $F$:

1. **$z_F$-filters and $z_F$-ultrafilters (`TopologicalSpace.ZFZeroFilter`)**: filters on the lattice of $F$-zero sets $\mathcal{Z}_F(X)$, closed under finite intersections, upward closed within $\mathcal{Z}_F(X)$, and excluding $\emptyset$; Zorn's lemma extending any proper $z_F$-filter to a $z_F$-ultrafilter (`TopologicalSpace.ZFZeroFilter.exists_le_isUltrafilter`), maximality characterizations, fixed $z_F$-ultrafilters $\mathcal{A}_{p,F}$ (`fixed p`), and the Stone topology on the space of $z_F$-ultrafilters $\beta_F X$ (`TopologicalSpace.ZFZeroUltrafilter`) generated by the closed base $\{\overline{Z} \mid Z \in \mathcal{Z}_F(X)\}$ (`basicClosed`), yielding compactness and $T_1$ separation, plus the canonical continuous dense map $\eta : X \to \beta_F X$ (`unit`), which is injective when $X$ is completely $F$-regular.
2. **Gelfand--Kolmogoroff correspondence for $C(X, F)$**: the map $I \mapsto Z_F[I]$ sends proper ideals of $C(X, F)$ to proper $z_F$-filters, the map $\mathcal{F} \mapsto Z_F^{-1}(\mathcal{F})$ sends proper $z_F$-filters to proper ideals of $C(X, F)$, and they restrict to a bijection (`MaximalSpectrum C(X, F) ≃ ZFZeroUltrafilter X F`), realized concretely by $M^p_F = \{f \in C(X, F) \mid p \in \mathrm{cl}_{\beta_F X}(\eta(Z(f)))\}$ (where `basicClosed Z(f) = closure (unit '' Z(f))`).
3. **Maximal $z^\circ$-ideals of $C(X, F)$ and almost $P_F$-spaces**: proves that a completely $F$-regular space $X$ is an almost $P_F$-space if and only if every maximal ideal of $C(X, F)$ is a $z^\circ$-ideal, and hence an ordered intermediate ring $A(X, F)$ on an almost $P_F$-space satisfies $A(X, F) = C(X, F)$ if and only if every maximal ideal of $A(X, F)$ is a $z^\circ$-ideal.

**Main definitions**

- `TopologicalSpace.ZFZeroFilter`: proper $z_F$-filters on $X$.
- `TopologicalSpace.ZFZeroFilter.IsUltrafilter`: maximal proper $z_F$-filters.
- `TopologicalSpace.ZFZeroUltrafilter`: the Stone space $\beta_F X$ of $z_F$-ultrafilters.
- `TopologicalSpace.ZFZeroUltrafilter.basicClosed`, `TopologicalSpace.ZFZeroUltrafilter.basicOpen`: basic closed and open sets of the Stone topology.
- `TopologicalSpace.ZFZeroUltrafilter.fixed`, `TopologicalSpace.ZFZeroUltrafilter.unit`: fixed $z_F$-ultrafilters and the canonical map $\eta : X \to \beta_F X$.
- `ContinuousMap.fZeroFilterOfIdeal`, `ContinuousMap.idealOfZFZeroFilter`: order-preserving maps between proper ideals of $C(X, F)$ and proper $z_F$-filters.
- `ContinuousMap.maximalSpectrumEquivZFZeroUltrafilter`, `ContinuousMap.maximalIdealOfZFZeroUltrafilter`: Gelfand--Kolmogoroff bijection between `MaximalSpectrum C(X, F)` and `ZFZeroUltrafilter X F`.

**Main results**

- `TopologicalSpace.ZFZeroFilter.exists_le_isUltrafilter`, `TopologicalSpace.ZFZeroFilter.isUltrafilter_iff_forall_mem_of_inter_nonempty`, `TopologicalSpace.ZFZeroFilter.mem_or_mem_of_union_mem`: Zorn extension, intersection dichotomy, and primality of $z_F$-ultrafilters.
- `TopologicalSpace.ZFZeroUltrafilter.instCompactSpace`, `TopologicalSpace.ZFZeroUltrafilter.instT1Space`, `TopologicalSpace.ZFZeroUltrafilter.denseRange_unit`, `TopologicalSpace.ZFZeroUltrafilter.closure_image_unit_eq_basicClosed`, `TopologicalSpace.ZFZeroUltrafilter.injective_unit`: compactness, $T_1$ separation, dense range, closure identity, and injectivity of $\eta$ on completely $F$-regular spaces.
- `ContinuousMap.isUltrafilter_fZeroFilterOfIdeal_of_isMaximal`, `ContinuousMap.isMaximal_idealOfZFZeroFilter`, `ContinuousMap.mem_maximalIdealOfZFZeroUltrafilter_iff_mem_closure`, `ContinuousMap.exists_eq_maximalIdealOfZFZeroUltrafilter`: Gelfand--Kolmogoroff correspondence.
- `TopologicalSpace.isAlmostPFSpace_iff_forall_isMaximal_isZZeroIdeal`, `ContinuousMap.IsOrderedIntermediateRing.eq_top_iff_forall_isMaximal_isZZeroIdeal_almostPF`: maximal $z^\circ$-ideal characterization of almost $P_F$-spaces and of $C(X, F)$ among ordered intermediate rings.
- `Bool.forall_isMaximal_isZZeroIdeal`, `Real.exists_isMaximal_not_isZZeroIdeal_continuousMap`: concrete examples showing that every maximal ideal of $C(\mathrm{Bool}, F)$ is a $z^\circ$-ideal while $C(\mathbb{R}, \mathbb{R})$ admits a non-$z^\circ$ maximal ideal.

**Literature-linked results**

- *theorem, close match* — F-zero-set filters and ultrafilters, Stone compactification topology on F-zero ultrafilters, and order/bijective correspondences with ideals and maximal ideals of C(X, F). (10 declarations; Gillman & Jerison 1960; Hewitt 1948)
- *theorem, close match* — Gelfand–Kolmogorov bijection between maximal ideals of C(X, F) and F-zero-set ultrafilters, topological closure membership criterion, and z₀-maximal characterization of almost P_F-spaces. (6 declarations; Gillman & Jerison 1960; Hewitt 1948)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Hewitt 1948](https://doi.org/10.1090/s0002-9947-1948-0026239-9), *Rings of Real-Valued Continuous Functions. I*


### Spaces of Continuous Maps with the Topology of Pointwise Convergence

`PaperLib.Topology.ContinuousMap.PointwiseConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/PointwiseConvergence.lean) · 94 public theorems · 24 definitions · 1,211 lines

Foundational theory of $C_p(X, Y)$ and $C_p(X, G)$: the space of continuous maps from a topological space $X$ to a topological space $Y$ (or topological monoid/group/module $G$) endowed with the topology of pointwise convergence, i.e., the subspace topology from the product $X \to Y$.

**Main declarations**

- `PointwiseContinuousMap`, `PointwiseContinuousMap.ofContinuousMap`, `PointwiseContinuousMap.const`, `PointwiseContinuousMap.instTopologicalSpace`.
- `PointwiseContinuousMap.isInducing_coeFn`, `PointwiseContinuousMap.isEmbedding_coeFn`, `PointwiseContinuousMap.continuous_coeFn`, `PointwiseContinuousMap.continuous_eval_const`, `PointwiseContinuousMap.continuous_iff_forall_eval`, `PointwiseContinuousMap.tendsto_iff_forall_eval`.
- `PointwiseContinuousMap.subbaseSet`, `PointwiseContinuousMap.isOpen_subbaseSet`, `PointwiseContinuousMap.instTopologicalSpace_eq_generateFrom_subbaseSet`, `PointwiseContinuousMap.setSubbaseSet`, `PointwiseContinuousMap.isOpen_setSubbaseSet_of_finite`.
- Separation and disconnectedness instances: `T0Space`, `T1Space`, `T2Space`, `RegularSpace`, `CompletelyRegularSpace`, `T35Space`, `TotallyDisconnectedSpace`, `TotallySeparatedSpace`.
- Pointwise algebraic and topological-algebra instances (`@[to_additive]`): `One`/`Zero`, `Mul`/`Add`, `Inv`/`Neg`, `Div`/`Sub`, `Monoid`/`AddMonoid`, `CommMonoid`/`AddCommMonoid`, `Group`/`AddGroup`, `CommGroup`/`AddCommGroup`, `ContinuousMul`/`ContinuousAdd`, `ContinuousInv`/`ContinuousNeg`, `ContinuousDiv`/`ContinuousSub`, `IsTopologicalGroup`/`IsTopologicalAddGroup`, `SMul`, `ContinuousConstSMul`, `ContinuousSMul`, `Module`.
- `ContinuousMulEquiv.multiplicativeEquiv`, `PointwiseContinuousMap.multiplicativeEquiv`.
- `PointwiseContinuousMap.precompHom`, `PointwiseContinuousMap.postcompHom`, `PointwiseContinuousMap.congrLeft`, `PointwiseContinuousMap.congrRight`, `PointwiseContinuousMap.prodEquiv`, `PointwiseContinuousMap.piEquiv`, `PointwiseContinuousMap.curryDiscreteEquiv`, `PointwiseContinuousMap.curryHom`, `PointwiseContinuousMap.isEmbedding_curryHom`, `PointwiseContinuousMap.curryRangeEquiv`, `PointwiseContinuousMap.constHom`, `PointwiseContinuousMap.isEmbedding_constHom`, `PointwiseContinuousMap.isClosed_range_constHom`, `PointwiseContinuousMap.constSubgroup`, `PointwiseContinuousMap.constSubgroupEquiv`, `PointwiseContinuousMap.disjointClopenCoverEquiv` (with additive counterparts).
- `PointwiseContinuousMap.homSubspace`, `PointwiseContinuousMap.isClosed_homSubspace`, `PointwiseContinuousMap.homSubgroup`, `PointwiseContinuousMap.homSubgroupCongrLeft`, `PointwiseContinuousMap.homSubgroupCongrRight` (with additive counterparts), and nontrivial witnesses on `ℝ`, `UnitAddCircle`, and `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Space C_p(X, Y) of continuous maps with the subspace topology from X → Y, evaluation subbases, product/coproduct/discrete currying equivalences, and continuous-homomorphism subspaces. (13 declarations; Arkhangel'skii 1992; Engelking 1989)
- *theorem, exact match* — Closedness of continuous group/monoid homomorphisms inside C_p(X, Y) for Hausdorff codomains and concrete additive-character witnesses. (5 declarations; Arkhangel'skii 1992; Engelking 1989)

**Sources**: [Arkhangel'skii 1992](https://doi.org/10.1007/978-94-011-2598-7), *Topological Function Spaces*; Engelking 1989, *General Topology*; [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*


### Residue Fields and Prime Ideal Chains in $C(X, \mathbb{R})$

`PaperLib.Topology.ContinuousMap.PrimeIdealChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/PrimeIdealChain.lean) · 21 public theorems · 17 definitions · 1,310 lines

This module develops the real-closed residue field theorem and the order-theoretic and cardinal structure of prime ideal chains in $C(X, \mathbb{R})$ on an arbitrary topological space $X$:

1. **Absolute convexity and canonical linear order on prime quotients**: every prime ideal $P$ of $C(X, \mathbb{R})$ is absolutely convex (`ContinuousMap.isAbsolutelyConvex_of_isPrime`), and $C(X, \mathbb{R}) / P$ carries a canonical strict-ordered-ring linear order (`ContinuousMap.quotientLinearOrder`, `ContinuousMap.quotientIsStrictOrderedRing`).
2. **Real-closed residue fields (`ContinuousMap.isRealClosed_quotient_of_isMaximal`)**: for every maximal ideal $M$ of $C(X, \mathbb{R})$, $C(X, \mathbb{R}) / M$ is real closed via continuous square roots and continuous ordered real parts of complex roots (`Complex.orderedRootRe`).
3. **Complete linear order on prime ideals above a prime ideal**: the prime ideals containing a prime ideal $P$ form a chain (`ContinuousMap.isChain_primeIdeals_ge`), so $P$ lies in a unique maximal ideal (`ContinuousMap.existsUnique_isMaximal_ge_of_isPrime`), and `ContinuousMap.primeIdealsBetween P M` carries a canonical `CompleteLinearOrder` (`ContinuousMap.completeLinearOrderPrimeIdealsBetween`).
4. **Cardinality bound (`ContinuousMap.two_pow_aleph_one_le_cardinalMk_primeIdealsBetween`)**: via Du Bois-Reymond $\eta_1$-interpolation of continuous growth functions and a transfinite binary tree of height $\omega_1$, whenever $P < M$ with $P$ prime and $M$ maximal, $2^{\aleph_1} \le |\mathrm{primeIdealsBetween}\; P\; M|$.
5. **Non-vacuity witnesses on $\mathbb{R}$**: evaluation at $0$ gives a maximal ideal $M_0$ with real-closed residue field, a prime ideal $P < M_0$, and a verification that $\bot$ is not prime in $C(\mathbb{R}, \mathbb{R})$.

**Main declarations**

- `ContinuousMap.isAbsolutelyConvex_of_isPrime`, `ContinuousMap.isAbsolutelyConvex_of_isMaximal`
- `ContinuousMap.quotientLinearOrder`, `ContinuousMap.quotientLinearOrder_le_iff`, `ContinuousMap.quotientIsStrictOrderedRing`
- `ContinuousMap.isRealClosed_quotient_of_isMaximal`
- `ContinuousMap.isChain_primeIdeals_ge`, `ContinuousMap.existsUnique_isMaximal_ge_of_isPrime`, `ContinuousMap.primeIdealsBetween`, `ContinuousMap.isChain_primeIdealsBetween`, `ContinuousMap.sSup_mem_primeIdealsBetween`, `ContinuousMap.sInf_mem_primeIdealsBetween`, `ContinuousMap.completeLinearOrderPrimeIdealsBetween`
- `ContinuousMap.two_pow_aleph_one_le_cardinalMk_primeIdealsBetween`
- `ContinuousMap.isRealClosed_quotient_evalKer_real`, `ContinuousMap.exists_isPrime_lt_evalKer_real`, `ContinuousMap.not_isPrime_bot_real`

**Literature-linked results**

- *theorem, exact match* — Canonical linear order on C(X, ℝ)/P for prime P and complete linear order structure on closed intervals of prime ideals P ⊆ Q ⊆ M. (3 declarations; Gillman & Jerison 1960; Kohls 1958)
- *theorem, exact match* — Gillman–Jerison–Kohls theorems on prime-ideal absolute convexity, real-closedness of C(X)/M, linear ordering of prime ideals containing P, Dedekind completeness of prime intervals, and cardinality ≥ 2^{ℵ₁} of non-degenerate prime chains. (8 declarations; Gillman & Jerison 1960; Kohls 1958)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Kohls 1958](https://doi.org/10.1215/ijm/1255454113), *Prime ideals in rings of continuous functions*


### Quasicontinuous Maps and Spaces of Pointwise Quasicontinuous Functions

`PaperLib.Topology.ContinuousMap.Quasicontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/Quasicontinuous.lean) · 144 public theorems · 23 definitions · 1,425 lines

Foundational theory of quasicontinuous maps $Q(X, Y)$ (Kempisty, Neubrunn), semi-open subsets and semi-continuous maps (Levine), and the function space $Q_p(X, Y)$ of quasicontinuous maps equipped with the topology of pointwise convergence inherited from the Tychonoff product $X \to Y$.

**Main declarations**

- Pointwise and global quasicontinuity and semi-continuity: `IsQuasicontinuousAt`, `IsQuasicontinuous`, `IsSemiOpen`, `IsSemiContinuous`, `isQuasicontinuous_iff_isSemiContinuous`, `ContinuousAt.isQuasicontinuousAt`, `isQuasicontinuous_of_continuous`, `isQuasicontinuous_of_forall_mem_closure_open_const`, `isQuasicontinuous_ite_mem_closure_of_isOpen`, `Topology.IsInducing.isQuasicontinuous_iff`, `IsQuasicontinuous.comp_isOpenMap`, `isQuasicontinuous_sum_iff`, `isQuasicontinuous_sigma_iff`.
- Bundled quasicontinuous maps: `QuasicontinuousMap`, `QuasicontinuousMap.id`, `QuasicontinuousMap.const`, `QuasicontinuousMap.compContinuous`, `ContinuousMap.toQuasicontinuousMap`.
- Pointwise quasicontinuous function space $Q_p(X, Y)$: `PointwiseQuasicontinuousMap`, `PointwiseQuasicontinuousMap.ofQuasicontinuousMap`, `PointwiseQuasicontinuousMap.ofContinuousMap`, `PointwiseQuasicontinuousMap.const`, `PointwiseQuasicontinuousMap.instTopologicalSpace`, `PointwiseQuasicontinuousMap.isInducing_coeFn`, `PointwiseQuasicontinuousMap.isEmbedding_coeFn`, `PointwiseQuasicontinuousMap.continuous_coeFn`, `PointwiseQuasicontinuousMap.continuous_eval_const`, `PointwiseQuasicontinuousMap.continuous_iff_forall_eval`, `PointwiseQuasicontinuousMap.tendsto_iff_forall_eval`.
- Subbasis, cylinder bases, and separation inheritance on $Q_p(X, Y)$: `PointwiseQuasicontinuousMap.subbaseSet`, `PointwiseQuasicontinuousMap.isOpen_subbaseSet`, `PointwiseQuasicontinuousMap.instTopologicalSpace_eq_generateFrom_subbaseSet`, `PointwiseQuasicontinuousMap.cylinder`, `PointwiseQuasicontinuousMap.isOpen_cylinder`, `PointwiseQuasicontinuousMap.isTopologicalBasis_cylinder_of_isTopologicalBasis`, `PointwiseQuasicontinuousMap.isTopologicalBasis_cylinder_nonempty_of_isTopologicalBasis`, `PointwiseQuasicontinuousMap.tupleCylinder`, `PointwiseQuasicontinuousMap.isOpen_tupleCylinder`, `PointwiseQuasicontinuousMap.isTopologicalBasis_tupleCylinder_of_isTopologicalBasis`, `PointwiseQuasicontinuousMap.hasBasis_nhds_cylinder`, `PointwiseQuasicontinuousMap.hasBasis_nhds_cylinder_of_hasBasis`, and instances for `T0Space`, `T1Space`, `T2Space`, `RegularSpace`, `CompletelyRegularSpace`, `T35Space`, `TotallyDisconnectedSpace`, `TotallySeparatedSpace`.
- Canonical embeddings and homeomorphisms: `PointwiseQuasicontinuousMap.constMap`, `PointwiseQuasicontinuousMap.isEmbedding_constMap`, `PointwiseQuasicontinuousMap.isClosed_range_constMap`, `PointwiseQuasicontinuousMap.ofPointwiseContinuousMap`, `PointwiseQuasicontinuousMap.isEmbedding_ofPointwiseContinuousMap`, `PointwiseQuasicontinuousMap.discreteHomeomorph`, `PointwiseQuasicontinuousMap.sumHomeomorph`, `PointwiseQuasicontinuousMap.sigmaHomeomorph`, `PointwiseQuasicontinuousMap.congrLeft`, `PointwiseQuasicontinuousMap.congrRight`.
- Interpolation and separation by quasicontinuous maps: `exists_quasicontinuousMap_eq_on_finset`, `exists_quasicontinuousMap_eq_fin`, `exists_quasicontinuousMap_eq_of_isCompact_isClosed`, `exists_quasicontinuousMap_eq_of_isClosed`.
- Concrete witnesses: `isQuasicontinuous_sorgenfreyLine_ofReal`, `not_continuousAt_sorgenfreyLine_ofReal`, `not_isQuasicontinuousAt_indicator_singleton_zero`, `not_isQuasicontinuous_indicator_singleton_zero`, `isQuasicontinuous_indicator_Ici_zero`, `isQuasicontinuous_indicator_Ioi_zero`, `exists_isQuasicontinuous_sub_not_isQuasicontinuous`.

**Literature-linked results**

- *theorem, exact match* — Definitions of pointwise and global Kempisty quasicontinuity, Levine semi-open sets and semi-continuous maps, and the pointwise-convergence space Q_p(X, Y). (9 declarations; Kempisty 1932; Levine 1963; Neubrunn 1988)
- *theorem, exact match* — Characterization and open-intersection stability of semi-open sets, Sorgenfrey and half-line indicator examples, and non-closure of quasicontinuous functions under subtraction. (8 declarations; Kempisty 1932; Levine 1963; Neubrunn 1988)

**Sources**: Engelking 1989, *General Topology*; Willard 2004, *General topology*; [Kempisty 1932](https://doi.org/10.4064/fm-19-1-184-197), *Sur les fonctions quasicontinues*; [Levine 1963](https://doi.org/10.1080/00029890.1963.11990039), *Semi-Open Sets and Semi-Continuity in Topological Spaces*; [Neubrunn 1988](https://doi.org/10.2307/44151947), *Quasi-continuity*


### Locally Compact Stone–Weierstrass Approximation and Sharpness Witnesses

`PaperLib.Topology.ContinuousMap.StoneWeierstrass.Approximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/StoneWeierstrass/Approximation.lean) · 22 public theorems · 4 definitions · 497 lines

This module establishes the locally compact Stone–Weierstrass approximation theorems on $C_0(X, \mathbb{R})$ and $C_0(X, \mathbb{K})$ together with sharpness witnesses:

1. **Lattice closure and density on $R_1$ spaces**: On an $R_1$ space $X$, the uniform closure of any non-unital $\mathbb{R}$-subalgebra of $C_0(X, \mathbb{R})$ is a sublattice, and any non-unital $\mathbb{R}$-subalgebra of $C_0(X, \mathbb{R})$ (or non-unital $\star$-subalgebra of $C_0(X, \mathbb{K})$) that separates points and vanishes nowhere is uniformly dense.
2. **Necessary and sufficient characterization on locally compact Hausdorff spaces**: On a locally compact Hausdorff space $X$, point separation and nowhere vanishing are both necessary and sufficient for uniform density.
3. **Sharpness witnesses on $\mathbb{R}$**: Neither point separation nor nowhere vanishing can be omitted, witnessed by `vanishingAtZeroSubalgebra` and `evenSubalgebra`.

**Main declarations**

- `ZeroAtInftyContinuousMap.abs_mem_topologicalClosure`, `ZeroAtInftyContinuousMap.sup_mem_topologicalClosure`, `ZeroAtInftyContinuousMap.inf_mem_topologicalClosure`, `ZeroAtInftyContinuousMap.abs_mem_of_isClosed`, `ZeroAtInftyContinuousMap.sup_mem_of_isClosed`, `ZeroAtInftyContinuousMap.inf_mem_of_isClosed`
- `ZeroAtInftyContinuousMap.nonUnitalStarSubalgebra_topologicalClosure_eq_top`, `ZeroAtInftyContinuousMap.nonUnitalSubalgebra_topologicalClosure_eq_top`, `ZeroAtInftyContinuousMap.nonUnitalStarSubalgebra_topologicalClosure_eq_top_iff`, `ZeroAtInftyContinuousMap.nonUnitalSubalgebra_topologicalClosure_eq_top_iff`
- `ZeroAtInftyContinuousMap.vanishingAtZeroSubalgebra`, `ZeroAtInftyContinuousMap.evenSubalgebra`

**Literature-linked results**

- *theorem, close match* — Closed subalgebras of C₀(ℝ, ℝ) vanishing at 0 (point-separating but not nowhere-vanishing) and consisting of even functions (nowhere-vanishing but not point-separating). (2 declarations; Folland 2016; Conway 1985)
- *theorem, exact match* — Necessary and sufficient point-separation and nowhere-vanishing criteria for uniform density of subalgebras in C₀(X, ℝ) and *-subalgebras in C₀(X, 𝕜), with sharpness witnesses. (5 declarations; Folland 2016; Conway 1985; Stone 1937)

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Uniform Density of Lipschitz Functions on Compact Metric Spaces

`PaperLib.Topology.ContinuousMap.StoneWeierstrass.LipschitzDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/StoneWeierstrass/LipschitzDensity.lean) · 11 public theorems · 2 definitions · 296 lines

This module establishes the compact-domain unital `ℝ`-subalgebra structure of real-valued Lipschitz continuous maps (reusing `Metric.IsLipschitz` from `PaperLib.Topology.MetricSpace.LipschitzSeminorm`) and proves Georganopoulos's theorem (1967) that real-valued Lipschitz functions are uniformly dense in `C(X, ℝ)` on every compact metric space `X`, together with McShane-extended uniform approximation on compact subsets of arbitrary metric spaces and a global non-compactness counterexample on `ℝ`.

**Main definitions**

- `ContinuousMap.lipschitzSubmodule`: the `ℝ`-submodule of `Metric.IsLipschitz` maps in `C(X, ℝ)` on a pseudometric space `X`.
- `ContinuousMap.lipschitzSubalgebra`: the unital `ℝ`-subalgebra of `Metric.IsLipschitz` maps in `C(X, ℝ)` on a compact pseudometric space `X`.

**Main results**

- `ContinuousMap.isLipschitz_mul`: compact-domain product closure for `Metric.IsLipschitz` maps in `C(X, ℝ)`.
- `ContinuousMap.separatesPoints_lipschitzSubalgebra`, `ContinuousMap.lipschitzSubalgebra_topologicalClosure_eq_top`: point separation and uniform density of `ContinuousMap.lipschitzSubalgebra` in `C(X, ℝ)` via the Stone–Weierstrass theorem.
- `ContinuousMap.exists_lipschitzWith_norm_sub_lt`, `ContinuousMap.exists_tendstoUniformly_lipschitzWith`: `ε`-supremum-norm and sequential uniform approximation by globally Lipschitz maps on compact metric spaces.
- `IsCompact.exists_lipschitzOnWith_abs_sub_lt`, `IsCompact.exists_tendstoUniformlyOn_lipschitzOnWith`: global Lipschitz uniform approximation on compact subsets of arbitrary metric spaces via McShane extension.
- `ContinuousMap.not_exists_lipschitzWith_abs_sub_sq_le_one`, `ContinuousMap.not_exists_tendstoUniformly_lipschitzWith_sq_real`: failure of global uniform Lipschitz approximation for `x ↦ x ^ 2` on non-compact `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Submodule and unital subalgebra of Lipschitz continuous real-valued functions on a metric space. (2 declarations; Heinonen 2001; McShane 1934)
- *theorem, exact match* — Subalgebra closure of bounded Lipschitz functions, uniform density of Lipschitz functions on compact metric spaces and compact subsets, and failure on non-compact ℝ. (7 declarations; McShane 1934; Heinonen 2001; Stone 1937)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; Engelking 1989, *General Topology*; [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Point Separation, Separated Products, and Isometric One-Point Unitization on $C_0$

`PaperLib.Topology.ContinuousMap.StoneWeierstrass.Unitization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/StoneWeierstrass/Unitization.lean) · 36 public theorems · 7 definitions · 493 lines

This module develops point separation, nowhere vanishing, common zero loci, separated products, and the isometric one-point unitization dictionary for continuous maps vanishing at infinity $C_0(X, E)$:

1. **Point separation, nowhere vanishing, common zero locus, and separated products**: Defines `SeparatesPoints`, `VanishesNowhere`, and `zeroLocus` for subsets of $C_0(X, E)$, and constructs the separated product $f \boxtimes g \in C_0(X \times Y, R)$ (`prodMul`) for arbitrary topological spaces $X, Y$ and any non-unital seminormed ring $R$.
2. **Isometric one-point embedding and $\mathrm{C}^*$-unitization isomorphism**: On an $R_1$ topological space $X$, extending $f \in C_0(X, E)$ by $0$ at $\infty \in X^+$ gives a linear isometry $C_0(X, E) \hookrightarrow C(X^+, E)$ onto the closed hyperplane $\{g \in C(X^+, E) : g(\infty) = 0\}$, with continuous linear retraction $g \mapsto (x \mapsto g(x) - g(\infty))$ of operator norm at most $2$. When $X$ is locally compact Hausdorff and $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, the canonical unital $\star$-algebra equivalence $\widetilde{C_0}(X, \mathbb{K}) \simeq_{\star\text{-alg}} C(X^+, \mathbb{K})$ is isometric with respect to the canonical $\mathrm{C}^*$-unitization norm.

**Main declarations**

- `ZeroAtInftyContinuousMap.SeparatesPoints`, `ZeroAtInftyContinuousMap.VanishesNowhere`, `ZeroAtInftyContinuousMap.zeroLocus`, `ZeroAtInftyContinuousMap.prodMul`
- `ZeroAtInftyContinuousMap.range_toOnePoint`, `ZeroAtInftyContinuousMap.isClosed_range_toOnePoint`, `ZeroAtInftyContinuousMap.norm_toOnePoint`, `ZeroAtInftyContinuousMap.toOnePointLinearIsometry`
- `ContinuousMap.toZeroAtInfty_toOnePoint`, `ContinuousMap.norm_toZeroAtInfty_le`, `ContinuousMap.toZeroAtInftyCLM`, `ContinuousMap.opNorm_toZeroAtInftyCLM_le`
- `ZeroAtInftyContinuousMap.norm_unitizationEquiv`, `ZeroAtInftyContinuousMap.norm_unitizationStarAlgEquiv`, `ZeroAtInftyContinuousMap.unitizationLinearIsometryEquiv`

**Literature-linked results**

- *theorem, exact match* — Point separation, nowhere-vanishing predicate, common zero locus, separated product map, and isometric identification of the unitization of C₀(X, 𝕜) with C(OnePoint X, 𝕜). (7 declarations; Folland 2016; Conway 1985)
- *theorem, exact match* — Closedness of common zero loci and norm-isometry of the one-point compactification unitization equivalence Unitization 𝕜 C₀(X, 𝕜) ≃ₗᵢ[𝕜] C(X⁺, 𝕜). (6 declarations; Folland 2016; Conway 1985)

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*


### Zero-Locus Stone–Weierstrass Theorem and Separable-Product Density

`PaperLib.Topology.ContinuousMap.StoneWeierstrass.ZeroLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/StoneWeierstrass/ZeroLocus.lean) · 4 public theorems · 5 definitions · 367 lines

This module establishes the zero-locus Stone–Weierstrass characterization and the uniform density of separated products on $C_0$:

1. **Zero-locus Stone–Weierstrass theorem**: On an $R_1$ space $X$, any non-unital $\star$-subalgebra $A \subseteq C_0(X, \mathbb{K})$ (or non-unital $\mathbb{R}$-subalgebra of $C_0(X, \mathbb{R})$) separating points outside its common zero locus $Z(A)$ has uniform closure equal to $\{g : \forall x \in Z(A),\, g(x) = 0\}$.
2. **Separable-product density**: On locally compact Hausdorff spaces $X$ and $Y$, the $\mathbb{K}$-linear span of separated products $f \boxtimes g$ is uniformly dense in $C_0(X \times Y, \mathbb{K})$.

**Main declarations**

- `ZeroAtInftyContinuousMap.topologicalClosure_eq_vanishing_on_zeroLocus`, `ZeroAtInftyContinuousMap.real_topologicalClosure_eq_vanishing_on_zeroLocus`
- `ZeroAtInftyContinuousMap.topologicalClosure_span_prodMul_eq_top`, `ZeroAtInftyContinuousMap.dense_span_prodMul`

**Literature-linked results**

- *theorem, exact match* — Identification of the uniform closure of a point-separating *-subalgebra (or real subalgebra) of C₀(X) with the ideal of functions vanishing on its zero locus, and norm density of finite sums of separated products f(x)g(y). (4 declarations; Stone 1937; Folland 2016; Conway 1985)

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*


### Ideals of Closed Sets, Support Ideals, and Vanishing Subrings

`PaperLib.Topology.ContinuousMap.SupportIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/SupportIdeal.lean) · 73 public theorems · 11 definitions · 1,172 lines

General theory of ideals of closed sets (`TopologicalSpace.ClosedSetIdeal`), local $\mathcal{P}$ spaces (`TopologicalSpace.IsLocallyIn`), bounded subsets (`TopologicalSpace.IsBoundedSubset`), locally pseudocompact spaces (`TopologicalSpace.IsLocallyPseudocompact`), the real support ideal `ContinuousMap.supportIdeal` ($C_{\mathcal{P}}(X)$), and the vanishing-at-$\mathcal{P}$ subring `ContinuousMap.vanishingSubring` ($C_\infty^{\mathcal{P}}(X)$), together with:

- Acharyya--Chattopadhyay--Rooj characterization of Noetherian/Artinian support ideals and vanishing subrings (`ContinuousMap.supportIdeal_noetherian_tfae`),
- Gillman--Jerison primality criterion for $z$-ideals and primality of $C_{\mathcal{P}}(X)$ (`ContinuousMap.isPrime_of_isZIdeal_iff`, `ContinuousMap.isPrime_supportIdeal_iff`),
- Mandelker's theorem (`ContinuousMap.isBoundedSubset_tsupport_iff_isPseudocompact`, `TopologicalSpace.isLocallyPseudocompact_iff_isLocallyIn_bounded`), and
- Azarpanah--Soundararajan / Acharyya--Ghosh ideal characterization of $C_\infty(X)$ (`ContinuousMap.isIdeal_vanishingCompact_iff_isPseudocompact`).

**Main declarations**

- `TopologicalSpace.ClosedSetIdeal`, `ClosedSetIdeal.compact`, `ClosedSetIdeal.bounded`, `TopologicalSpace.IsBoundedSubset`, `TopologicalSpace.IsLocallyIn`, `TopologicalSpace.isLocallyIn_compact_iff_locallyCompactSpace`, `TopologicalSpace.IsLocallyPseudocompact`.
- `ContinuousMap.tsupport_eq_closure_compl_zeroSet`, `ContinuousMap.supportIdeal`, `ContinuousMap.isZIdeal_supportIdeal`, `ContinuousMap.isZeroSetZIdeal_supportIdeal`, `ContinuousMap.vanishingSubring`, `ContinuousMap.supportIdeal_le_vanishingSubring`, `ContinuousMap.mem_vanishingSubring_compact_iff_forall_nat`, `ContinuousMap.mem_vanishingSubring_compact_iff_tendsto_cocompact`.
- `ContinuousMap.supportIdeal_noetherian_tfae`, `ContinuousMap.isNoetherianRing_iff_finite`, `ContinuousMap.isArtinianRing_iff_finite`.
- `ContinuousMap.isPrime_of_isZIdeal_iff`, `ContinuousMap.isPrime_supportIdeal_iff`, `ContinuousMap.isPrime_supportIdeal_bounded_iff`.
- `ContinuousMap.isBoundedSubset_tsupport_iff_isPseudocompact`, `ContinuousMap.mem_supportIdeal_bounded_iff_isPseudocompact`, `TopologicalSpace.isLocallyPseudocompact_iff_isLocallyIn_bounded`, `Real.isBoundedSubset_Ioo_zero_one`, `Real.not_isPseudocompact_Ioo_zero_one`.
- `ContinuousMap.isIdeal_vanishingCompact_iff_isPseudocompact`, `ContinuousMap.exists_ideal_eq_vanishingSubring_compact_iff_isPseudocompact`.

**Literature-linked results**

- *theorem, exact match* — Hereditary finite-union closed-set ideals, compact and functionally bounded closed-set ideals, local pseudocompactness, support ideals {f : supp(f) ∈ I}, and vanishing subrings. (8 declarations; Mandelker 1971; Gillman & Jerison 1960)
- *theorem, exact match* — Equivalence of local pseudocompactness with local functional boundedness and characterization of pseudocompactness by the compact-vanishing subring forming an ideal of C(X, ℝ). (5 declarations; Mandelker 1971; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; Engelking 1989, *General Topology*; [Mandelker 1971](https://doi.org/10.1090/s0002-9947-1971-0275367-4), *Supports of Continuous Functions*


### Uniform Extended Metric Spaces of Continuous Maps and Lipschitz Composition Estimates

`PaperLib.Topology.ContinuousMap.UniformMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/UniformMap.lean) · 68 public theorems · 9 definitions · 749 lines

Given a topological space `X` and an extended pseudometric (or extended metric) space `Y`, the bundled continuous mapping space `C(X, Y)` carries the compact-open topology in Mathlib, which differs from the topology of global uniform convergence whenever `X` is noncompact. Under standard Lean axioms, this module introduces the type wrapper `PaperLib.ContinuousMap.Uniform X Y` equipping bundled continuous maps `X → Y` with the global supremum extended distance `edist f g = ⨆ x : X, edist (f x) (g x)` pulled back isometrically along `UniformFun` (`X →ᵤ Y`), together with the extended optimal Lipschitz constant `PaperLib.EMetric.lipConst f : ℝ≥0∞` and binary and `r`-fold chain-composition distance bounds.

**Main definitions**

- `PaperLib.ContinuousMap.Uniform`, `PaperLib.ContinuousMap.toUniform`, `PaperLib.ContinuousMap.equivUniform`, `PaperLib.ContinuousMap.Uniform.id`, `PaperLib.ContinuousMap.Uniform.const`, `PaperLib.ContinuousMap.Uniform.comp`, `PaperLib.ContinuousMap.Uniform.toUniformFun`, `PaperLib.ContinuousMap.Uniform.chainComp`: bundled continuous maps equipped with the global uniform extended (pseudo)metric, equivalence with `C(X, Y)`, category-like operations, embedding into `X →ᵤ Y`, and `r`-fold chain composition.
- `PaperLib.ContinuousMap.Uniform.instPseudoEMetricSpace`, `PaperLib.ContinuousMap.Uniform.instEMetricSpace`, `PaperLib.ContinuousMap.Uniform.instCompleteSpace`: extended (pseudo)metric and completeness instances.
- `PaperLib.EMetric.lipConst`: extended optimal Lipschitz constant in `ℝ≥0∞`.

**Main results**

- `PaperLib.ContinuousMap.Uniform.edist_eq_iSup`, `PaperLib.ContinuousMap.Uniform.tendsto_iff_tendstoUniformly`, `PaperLib.ContinuousMap.Uniform.tendsto_apply`, `PaperLib.ContinuousMap.Uniform.edist_id_const_eq_top_iff`, `PaperLib.ContinuousMap.Uniform.edist_id_const_zero_real`: uniform/pointwise convergence and infinite-distance characterization of unboundedness.
- `PaperLib.EMetric.lipConst_le_of_lipschitzWith`, `PaperLib.EMetric.lipConst_le_coe_iff_of_pos`, `PaperLib.EMetric.continuous_of_lipConst_lt_top`, `PaperLib.EMetric.lipConst_le_liminf_of_tendsto`, `PaperLib.EMetric.lipConst_le_of_tendsto`, `PaperLib.EMetric.lipConst_le_coe_iff`, `PaperLib.EMetric.edist_le_lipConst_mul_edist`, `PaperLib.EMetric.lipConst_comp_le`: equivalence with `LipschitzWith`, continuity under `lipConst f < ⊤`, pointwise limit lower semicontinuity, and submultiplicativity on metric spaces.
- `PaperLib.ContinuousMap.Uniform.edist_comp_le_of_lipschitzWith`, `PaperLib.ContinuousMap.Uniform.edist_comp_le_of_edist_ne_top`, `PaperLib.ContinuousMap.Uniform.edist_comp_le`, `PaperLib.ContinuousMap.Uniform.edist_chainComp_le`, `PaperLib.ContinuousMap.Uniform.edist_chainComp_le_of_prefix_lipschitzWith`: binary and `r`-fold iterated composition inequalities on metric and extended pseudometric spaces.

**Literature-linked results**

- *theorem, exact match* — Submultiplicativity of Lipschitz constants and uniform extended-distance estimates for composition and finite chains of continuous maps. (4 declarations; Cobzaş, Miculescu & Nicolae 2019; Bourbaki 1989)

**Sources**: [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*


### Zero-Set Intersection Graphs of $C(X, \mathbb{R})$ and $C(X, \mathbb{R}_{\ge 0})$

`PaperLib.Topology.ContinuousMap.ZeroSetGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/ZeroSetGraph/Basic.lean) · 68 public theorems · 14 definitions · 1,271 lines

This module develops general prime cliques in simple graphs together with the zero-set intersection graphs $\Gamma(C(X))$ and $\Gamma(C_+(X))$ of continuous real- and nonnegative real-valued functions:

1. **Prime cliques in simple graphs (`SimpleGraph.IsPrimeClique`, `SimpleGraph.closedCommonNeighbors`)**: a clique $P$ such that any two distinct external vertices adjacent to every vertex of $P$ are mutually adjacent; every prime clique $P$ is contained in a unique maximal clique, namely `G.closedCommonNeighbors P`.
2. **Zero-set intersection graphs (`ContinuousMap.zeroSetGraph`, `ContinuousMap.nnrealZeroSetGraph`)**: simple graphs on nonunit elements of $C(X, \mathbb{R})$ and $C(X, \mathbb{R}_{\ge 0})$ where distinct nonunits are adjacent iff their zero sets meet, together with the canonical induced embedding `ContinuousMap.nnrealToRealGraphEmb`, homeomorphism and ring-isomorphism functoriality, connectedness, triangulation, exact diameter $2$, and exact girth $3$.
3. **Bose--Das ideal and clique theory for $\Gamma(C(X))$**: proper ideals induce cliques, maximal ideals induce maximal cliques, maximal cliques contain zero/nonzero ideal vertex sets and equal unions of principal $z$-ideal neighborhoods via `stoneCechMaximalIdeal`, prime ideals induce prime cliques contained in a unique maximal clique, and the germ ideal `stoneCechGermIdeal` and associated prime clique `primeCliqueOfMaximal` inside any maximal clique.
4. **Closed neighborhood characterization**: containment of closed neighborhoods in $\Gamma(C(X))$ characterizes inclusion of zero sets, so every graph isomorphism of zero-set graphs preserves and reflects zero-set inclusion.

**Main declarations**

- `SimpleGraph.IsPrimeClique`, `SimpleGraph.closedCommonNeighbors`, `SimpleGraph.maximal_isClique_closedCommonNeighbors`, `SimpleGraph.eq_closedCommonNeighbors_of_subset_of_maximal`, `SimpleGraph.existsUnique_maximal_isClique_superset_of_isPrimeClique`.
- `ContinuousMap.isEmpty_nonunit_real_iff`, `ContinuousMap.nonempty_nonunit_real_iff`, `ContinuousMap.zeroSetGraph`, `ContinuousMap.nnrealZeroSetGraph`, `ContinuousMap.nnrealToRealGraphEmb`, `Homeomorph.zeroSetGraphIso`, `Homeomorph.nnrealZeroSetGraphIso`, `RingEquiv.zeroSetGraphIso`, `RingEquiv.nnrealZeroSetGraphIso`, `ContinuousMap.zeroSetGraph_connected`, `ContinuousMap.zeroSetGraph_isTriangulated`, `ContinuousMap.zeroSetGraph_ediam`, `ContinuousMap.zeroSetGraph_diam`, `ContinuousMap.zeroSetGraph_egirth`, `ContinuousMap.zeroSetGraph_girth`.
- `ContinuousMap.realIdealVertices`, `ContinuousMap.isClique_realIdealVertices`, `ContinuousMap.maximal_isClique_realIdealVertices_of_isMaximal`, `ContinuousMap.exists_ideal_subset_of_maximal_isClique`, `ContinuousMap.exists_nonzero_ideal_subset_of_maximal_isClique`, `ContinuousMap.eq_biUnion_biInter_stoneCechMaximalIdeal_of_maximal_isClique`, `ContinuousMap.isPrimeClique_realIdealVertices_of_isPrime`, `ContinuousMap.existsUnique_maximal_isClique_superset_of_isPrime`, `ContinuousMap.stoneCechGermIdeal`, `ContinuousMap.primeCliqueOfMaximal`, `ContinuousMap.primeCliqueOfMaximal_subset_of_maximal`, `ContinuousMap.isPrimeClique_primeCliqueOfMaximal`.
- `ContinuousMap.closedNeighborSet_zeroSetGraph_subset_iff`, `ContinuousMap.zeroSet_subset_iff_of_zeroSetGraph_iso`.

**Literature-linked results**

- *theorem, close match* — Prime cliques and closed common neighborhoods in simple graphs, zero-set intersection graphs of C(X, ℝ) and C(X, ℝ≥0), and Stone–Čech germ ideals. (11 declarations; Azarpanah & Motamedi 2005; Gillman & Jerison 1960)
- *theorem, close match* — Correspondence between prime/maximal ideals of C(X, ℝ) and prime/maximal cliques of the zero-set intersection graph, and graph-theoretic recovery of zero-set inclusion. (7 declarations; Azarpanah & Motamedi 2005; Gillman & Jerison 1960)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Azarpanah & Motamedi 2005](https://doi.org/10.1007/s10474-005-0205-z), *Zero-divisor graph of C(X)*


### Bose--Das Realcompact Graph Rigidity for $\Gamma(C(X))$

`PaperLib.Topology.ContinuousMap.ZeroSetGraph.Rigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ContinuousMap/ZeroSetGraph/Rigidity.lean) · 27 public theorems · 12 definitions · 936 lines

This module develops the poset of nonempty zero sets, the Stone--Čech homeomorphism induced by a zero-set intersection graph isomorphism, and **Bose--Das's graph rigidity theorem** for realcompact spaces. All results are proved unconditionally under standard Lean axioms:

1. **Poset of nonempty zero sets (`ContinuousMap.NonemptyZeroSet`, `ContinuousMap.nonemptyZeroSetOrderIsoOfGraphIso`)**: every graph isomorphism $\varphi \colon \Gamma(C(X)) \simeq_{\mathrm{g}} \Gamma(C(Y))$ induces an order isomorphism $\Psi_\varphi \colon \mathcal{Z}^*(X) \simeq_{\mathrm{o}} \mathcal{Z}^*(Y)$ on nonempty zero sets that preserves and reflects nonempty intersections, unions, and nonempty countable intersections.
2. **Stone--Čech homeomorphism (`ContinuousMap.stoneCechHomeomorphOfZeroSetGraphIso`)**: Every graph isomorphism $\varphi \colon \Gamma(C(X)) \simeq_{\mathrm{g}} \Gamma(C(Y))$ canonically induces a homeomorphism $\beta X \simeq_{\mathrm{t}} \beta Y$ satisfying $p \in \overline{\eta_X(A)}^{\beta X} \iff e(p) \in \overline{\eta_Y(\Psi_\varphi(A))}^{\beta Y}$.
3. **Bose--Das realcompact graph rigidity (`ContinuousMap.homeomorphOfZeroSetGraphIso`, `ContinuousMap.realRingEquivOfZeroSetGraphIso`)**: for any realcompact spaces $X$ and $Y$, every graph isomorphism $\Gamma(C(X)) \simeq_{\mathrm{g}} \Gamma(C(Y))$ restricts to a homeomorphism $X \simeq_{\mathrm{t}} Y$, inducing a ring isomorphism $C(X, \mathbb{R}) \simeq+* C(Y, \mathbb{R})$ and establishing the four-way equivalence among $\Gamma(C(X)) \simeq_{\mathrm{g}} \Gamma(C(Y))$, $X \simeq_{\mathrm{t}} Y$, $C(X, \mathbb{R}) \simeq+* C(Y, \mathbb{R})$, and $C(X, \mathbb{R}_{\ge 0}) \simeq+* C(Y, \mathbb{R}_{\ge 0})$, with concrete witnesses on $\mathbb{R}$ and $[0, 1]$.

**Main definitions**

- `ContinuousMap.NonemptyZeroSet`: bundled nonempty zero sets of $C(X, \mathbb{R})$.
- `ContinuousMap.NonemptyZeroSet.ofNonunit`: map sending a nonunit vertex $u \in V(\Gamma(C(X)))$ to its zero set in `ContinuousMap.NonemptyZeroSet X`.
- `ContinuousMap.nonemptyZeroSetOrderIsoOfGraphIso`: order isomorphism `NonemptyZeroSet X ≃o NonemptyZeroSet Y` induced by a zero-set graph isomorphism.
- `ContinuousMap.stoneCechHomeomorphOfZeroSetGraphIso`: canonical Stone--Čech homeomorphism $\beta X \simeq_{\mathrm{t}} \beta Y$ induced by a zero-set graph isomorphism.
- `ContinuousMap.homeomorphOfZeroSetGraphIso`: restricted homeomorphism $X \simeq_{\mathrm{t}} Y$ for realcompact spaces $X$ and $Y$.
- `ContinuousMap.realRingEquivOfZeroSetGraphIso`: induced ring isomorphism $C(X, \mathbb{R}) \simeq+* C(Y, \mathbb{R})$ for realcompact spaces $X$ and $Y$.

**Main results**

- `ContinuousMap.nonemptyZeroSetOrderIsoOfGraphIso_inter_nonempty_iff`, `ContinuousMap.nonemptyZeroSetOrderIsoOfGraphIso_inter`, `ContinuousMap.nonemptyZeroSetOrderIsoOfGraphIso_union`, `ContinuousMap.nonemptyZeroSetOrderIsoOfGraphIso_iInter_nonempty`: preservation of nonempty intersections, binary joins, and nonempty countable intersections.
- `ContinuousMap.mem_closure_stoneCechUnit_iff_stoneCechHomeomorph`: Stone--Čech closure matching for `ContinuousMap.stoneCechHomeomorphOfZeroSetGraphIso`.
- `ContinuousMap.stoneCechUnit_homeomorphOfZeroSetGraphIso`, `ContinuousMap.mem_zeroSet_homeomorphOfZeroSetGraphIso_iff`: intertwining of `ContinuousMap.homeomorphOfZeroSetGraphIso` with `stoneCechUnit` and zero sets.
- `ContinuousMap.nonempty_zeroSetGraph_iso_iff_nonempty_homeomorph`, `ContinuousMap.nonempty_zeroSetGraph_iso_iff_nonempty_realRingEquiv`, `ContinuousMap.nonempty_zeroSetGraph_iso_iff_nonempty_nnrealRingEquiv`: four-way rigidity equivalences for realcompact spaces.
- `ContinuousMap.not_nonempty_zeroSetGraph_iso_real_Icc`, `ContinuousMap.nonempty_zeroSetGraph_iso_real`, `ContinuousMap.exists_ne_refl_zeroSetGraph_iso_real`: concrete witnesses on $\mathbb{R}$ and $[0, 1]$.

**Literature-linked results**

- *theorem, close match* — Lattice of nonempty zero sets and canonical order-isomorphism, βX homeomorphism, and realcompact homeomorphism induced by a zero-set graph isomorphism. (6 declarations; Azarpanah & Motamedi 2005; Gillman & Jerison 1960; Hewitt 1948)
- *theorem, close match* — Equivalence for realcompact Hausdorff spaces between homeomorphism, C(X, ℝ) ring isomorphism, C(X, ℝ≥0) semiring isomorphism, and zero-set intersection graph isomorphism. (6 declarations; Azarpanah & Motamedi 2005; Gillman & Jerison 1960; Hewitt 1948)

**Sources**: [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Azarpanah & Motamedi 2005](https://doi.org/10.1007/s10474-005-0205-z), *Zero-divisor graph of C(X)*; [Hewitt 1948](https://doi.org/10.1090/s0002-9947-1948-0026239-9), *Rings of Real-Valued Continuous Functions. I*


