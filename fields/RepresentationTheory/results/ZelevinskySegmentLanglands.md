# Zelevinsky Segment Langlands

Area `PaperLib.RepresentationTheory.ZelevinskySegmentLanglands` of DeepMind's PaperLib: 10 modules, 552 public theorems, 163 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BruhatPrincipalSeries` | 59 | Bruhat Open-Cell Model for $\mathrm{GL}_2(F)$ Principal Series |
| `GL2PrincipalSeries` | 23 | Principal Series Classification for $\mathrm{GL}_2(F)$ |
| `LanglandsClassification` | 78 | Langlands Quotients, Standard Modules, and Zelevinsky Classification for $\mathrm{GL}_n$ |
| `LinkedSegmentInduction` | 87 | Zelevinsky Hopf Algebra, Generalized Steinberg Classes, and Bernstein–Zelevinsky Derivatives |
| `LocalFieldHarmonic` | 43 | One-Dimensional Harmonic Analysis over Non-Archimedean Local Fields |
| `LocalSchwartzSubspaces` | 2 | Translation- and Dilation-Invariant Subspaces of $C_c^\infty(F)$ |
| `PadicGLPrimitives` | 85 | Primitives for Smooth Representations of $p$-adic $\mathrm{GL}_n$ |
| `PrincipalSeriesTrichotomy` | 5 | Subrepresentation Trichotomy and Jacquet Whittaker Functional for $\mathrm{GL}_2(F)$ |
| `SupercuspidalSegments` | 112 | Supercuspidal Segments, Precedence, Linkedness, and the Zelevinsky Poset |
| `ZelevinskyLanglandsQuotient` | 58 | Zelevinsky–Langlands Quotient Theory and Concrete $\mathrm{GL}_3$ Unramified Classification |

### Bruhat Open-Cell Model for $\mathrm{GL}_2(F)$ Principal Series

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.BruhatPrincipalSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/BruhatPrincipalSeries.lean) · 59 public theorems · 19 definitions · 1,150 lines

Under standard Lean axioms, this module establishes the foundational Bruhat open-cell theory for normalized smooth principal series $\mathrm{Ind}_{B_2}^{\mathrm{GL}_2}(\chi_1 \boxtimes \chi_2)$ over any non-Archimedean local field $F$:

1. Smooth $\mathrm{GL}_1(F)$-characters `gl1CharRep`, half-integer shifts `nuHalfShift`, principal series `principalSeriesGL2`, and the smooth, irreducible, non-generic determinant character representation `detCharRepGL2`.
2. Explicit Bruhat decomposition (`gl2Weyl`, `gl2Unipotent`, `gl2Diag`, `gl2_bruhat_decomp`) and the open-cell Schwartz identification `evOne`, `bruhatRestrict`, `bruhatExtend`.

**Public declarations** (extracted from source; the module docstring lists none)

`gl1CharRep`, `nuHalfShift`, `principalSeriesGL2`, `isSmooth_principalSeriesGL2`, `detCharGL2`, `detCharRepGL2`, `isOpen_ker_detCharGL2`, `isSmooth_detCharRepGL2`, `isIrreducible_detCharRepGL2`, `gl2Weyl`, `gl2Unipotent`, `gl2Diag`, `not_isGeneric_detCharRepGL2`, `gl2_bruhat_decomp`, `principalSeriesGL2Carrier`, `borelIndChar`, `evOne`, `bruhatRestrict`, `bruhatExtend`

**Literature-linked results**

- *theorem, exact match* — Bruhat decomposition of GL₂(F) and identification of ker(ev₁) in the principal series with the local Schwartz space C_c^∞(F). (6 declarations; Bushnell & Henniart 2006; Bump 1997)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Principal Series Classification for $\mathrm{GL}_2(F)$

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.GL2PrincipalSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/GL2PrincipalSeries.lean) · 23 public theorems · 11 definitions · 1,463 lines

Under standard Lean axioms, this module completes the unconditional classification of normalized smooth principal series $\mathrm{Ind}_{B_2}^{\mathrm{GL}_2}(\chi_1 \boxtimes \chi_2)$ over any non-Archimedean local field $F$ in the linked and dual-linked regimes (building on the unlinked irreducibility and genericity in `PrincipalSeriesTrichotomy`):

1. **Linked regime** ($\chi_2 = \nu\chi_1$, i.e. $\chi_1 = \nu^{-1/2}\chi$, $\chi_2 = \nu^{1/2}\chi$): unique proper nonzero subrepresentation `detCharSubrepGL2` equivalent to `detCharRepGL2` (`detCharSubrepGL2Equiv`, `unique_proper_subrep_principalSeriesGL2_linked`), irreducible generic quotient `steinbergGL2` (`isSmooth_steinbergGL2`, `isIrreducible_steinbergGL2`, `isGeneric_steinbergGL2`), and nonsplitting (`not_exists_splitting_principalSeriesGL2_linked`).
2. **Dual-linked regime** ($\chi_1 = \nu\chi_2$, i.e. $\chi_1 = \nu^{1/2}\chi$, $\chi_2 = \nu^{-1/2}\chi$): $\mathrm{GL}_2(F)$-equivariant Haar-integral surjection `dualLinkedIntMap`, unique proper nonzero subrepresentation `dualLinkedSubrepGL2` which is irreducible and generic (`unique_proper_subrep_principalSeriesGL2_dualLinked`, `isIrreducible_dualLinkedSubrepGL2`, `isGeneric_dualLinkedSubrepGL2`), $1$-dimensional non-generic quotient `dualLinkedQuotientEquiv`, and nonsplitting (`not_exists_splitting_principalSeriesGL2_dualLinked`).

**Public declarations** (extracted from source; the module docstring lists none)

`detSectionGL2`, `detCharSubrepGL2`, `detCharSubrepGL2Equiv`, `steinbergGL2`, `isSmooth_steinbergGL2`, `unique_proper_subrep_principalSeriesGL2_linked`, `existsUnique_proper_subrep_principalSeriesGL2_linked`, `isIrreducible_steinbergGL2`, `not_exists_splitting_principalSeriesGL2_linked`, `isGeneric_steinbergGL2`, `dualLinkedIntMap`, `dualLinkedSubrepGL2`, `unique_proper_subrep_principalSeriesGL2_dualLinked`, `existsUnique_proper_subrep_principalSeriesGL2_dualLinked`, `isIrreducible_dualLinkedSubrepGL2`, `isGeneric_dualLinkedSubrepGL2`, `dualLinkedQuotientEquiv`, `not_exists_splitting_principalSeriesGL2_dualLinked`

**Literature-linked results**

- *theorem, exact match* — Uniqueness of the proper subrepresentation, irreducibility, genericity of the Steinberg representation, and nonsplitting in both reducible regimes of GL₂(F). (8 declarations; Bushnell & Henniart 2006; Zelevinsky 1980)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*


### Langlands Quotients, Standard Modules, and Zelevinsky Classification for $\mathrm{GL}_n$

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.LanglandsClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/LanglandsClassification.lean) · 78 public theorems · 19 definitions · 1,089 lines

Under standard Lean axioms, this module formalizes the standard-module $\mathbb{Z}$-bases and an axiomatic unitriangular Grothendieck-ring interface for the Langlands and Zelevinsky classification on the Zelevinsky Grothendieck Hopf algebra $R(\alpha)$ associated to an arbitrary cuspidal shift carrier $\alpha$ (Zelevinsky 1980, *Ann. Sci. ÉNS* 13, §§6–9; Rodier 1982, Séminaire Bourbaki 587; Moeglin–Waldspurger 1986):

1. **Standard modules and $\mathbb{Z}$-bases** (`standardModule`, `zelevinskyStandard`, `orderedStandardModule`, `zelevinskyStandardBasis`, `standardModuleBasis`): proves unconditionally that both the Zelevinsky standard products $\zeta(\mathfrak{a}) = \prod_{\Delta \in \mathfrak{a}} [Z(\Delta)]$ and the Langlands standard products $I(\mathfrak{a}) = \prod_{\Delta \in \mathfrak{a}} [Q(\Delta)]$ form $\mathbb{Z}$-bases of `ZelevinskyRing α` interchanged by `zelInvolution`, and that `topDeriv (standardModule a) = 1` for every multiset $\mathfrak{a}$.
2. **Finite cuspidal blocks and two-segment merges** (`CuspidalFiber`, `fiberFinset`, `strictBelowFinset`, `unlinkedMin`, `mergedMultiset`): proves unconditionally that each cuspidal support fiber is finite with unique unlinked minimum `unlinkedMin a`, and that every linked pair $\{\Delta_1, \Delta_2\}$ has singleton strict lower set `strictBelowFinset {Δ₁, Δ₂} = {mergedMultiset Δ₁ Δ₂ h}`.
3. **Axiomatic unitriangular classification interface and Grothendieck-ring consequences** (`ZelevinskyClassification α`): packages the unitriangular decomposition, top-derivative nonnegativity, and generic-constituent occurrence axioms satisfied by the irreducible Langlands quotients in $R(\alpha)$, and derives unconditionally for every model:
- **Unitriangular basis & classification bijections** (`langlandsClassBasis`, `zelevinskyClassBasis`, `langlandsClass_injective`, `zelevinskyClass_injective`).
- **Block multiplicity matrix with determinant $1$** (`multMatrix`, `det_multMatrix`, `isUnit_det_multMatrix`), proved by reindexing any finite cuspidal block by a linear extension of the squared-length potential `sqLenPotential`.
- **Zelevinsky's genericity & irreducibility theorem** (`topDeriv_langlandsClass`, `isGeneric_langlandsClass_iff`, `langlandsClass_eq_standardModule_iff`, `existsUnique_generic_of_cuspidalSupport`): $[L(\mathfrak{a})]$ is generic iff $\mathfrak{a}$ is unlinked iff $I(\mathfrak{a}) = L(\mathfrak{a})$, and every cuspidal support fiber admits a unique generic constituent, occurring with multiplicity $1$ in every standard module of that support (`mult_unlinked_eq_one`).
- **Exact two-segment length-2 decomposition** (`langlandsClass_twoSegment_unlinked`, `twoSegment_linked_decomp`, `langlandsClass_twoSegment_adjacent`, `zelevinskyClass_twoSegment_adjacent`), uniquely forced across all models. Note that these Grothendieck-ring axioms alone do not uniquely characterize $[L(\mathfrak{a})]$ for multisets of $\ge 3$ segments (in representation theory, the higher multiplicities are given by Kazhdan–Lusztig polynomials).
4. **Minimal unitriangular consistency witness** (`canonicalZelevinskyClassification α`, aliased as `minimalUnitriangularWitness α`): constructs an explicit degenerate inhabitant of `ZelevinskyClassification α` for every cuspidal shift carrier $\alpha$ (with `mult a b = 0` for all intermediate `b` strictly between `unlinkedMin a` and `a`). This witness certifies non-vacuity of the Grothendieck-ring axioms; it is *not* the genuine Kazhdan–Lusztig / Zelevinsky–Langlands classification of irreducible $\mathrm{GL}_n$-representations (which already differs on 3-segment chains such as $\{[\rho], [\nu\rho], [\nu^2\rho]\}$).

**Main declarations**

- `ZelevinskyLanglands.standardModule`, `zelevinskyStandard`, `orderedStandardModule`, `zelevinskyStandardBasis`, `standardModuleBasis`.
- `ZelevinskyLanglands.CuspidalFiber`, `fiberFinset`, `strictBelowFinset`, `unlinkedMin`, `mergedMultiset`.
- `ZelevinskyLanglands.ZelevinskyClassification`, `langlandsClassBasis`, `zelevinskyClassBasis`, `langlandsClass_injective`, `zelevinskyClass_injective`, `multMatrix`, `det_multMatrix`, `topDeriv_langlandsClass`, `isGeneric_langlandsClass_iff`, `langlandsClass_eq_standardModule_iff`, `existsUnique_generic_of_cuspidalSupport`, `twoSegment_linked_decomp`, `canonicalZelevinskyClassification`, `minimalUnitriangularWitness`.

**Literature-linked results**

- *theorem, exact match* — Exchange of Zelevinsky and Langlands standard modules under the Zelevinsky involution, unimodularity of the multiplicity matrix, and two-segment decompositions. (6 declarations; Zelevinsky 1980; Moeglin & Waldspurger 1986)

**Sources**: [Zelevinsky 1981](https://openalex.org/W1484349018), *Representations of Finite Classical Groups: A Hopf Algebra Approach*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*; [Moeglin & Waldspurger 1986](https://doi.org/10.1515/crll.1986.372.136), *Sur l'involution de Zelevinski*


### Zelevinsky Hopf Algebra, Generalized Steinberg Classes, and Bernstein–Zelevinsky Derivatives

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.LinkedSegmentInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/LinkedSegmentInduction.lean) · 87 public theorems · 20 definitions · 1,433 lines

Under standard Lean axioms, this module constructs the graded Zelevinsky Grothendieck Hopf algebra $R(\alpha) = \bigoplus_{n \ge 0} R_n(\alpha)$ over a cuspidal shift carrier $\alpha$ (Zelevinsky 1980, *Ann. Sci. ÉNS* 13, §§1, 3–4, 7, 9; Zelevinsky 1981, Springer LNM 869):

1. **Zelevinsky Grothendieck ring** (`ZelevinskyLanglands.ZelevinskyRing α`): free commutative $\mathbb{Z}$-algebra generated by the Zelevinsky segment classes $[Z(\Delta)]$ (`ZClass Δ`), with product modeling normalized parabolic induction $\times$ and weighted degree grading `homogPart n` by total segment degree $\deg(\Delta)$.
2. **Generalized Steinberg classes** (`QClass Δ` / `segQ ρ k`): defined by the exact alternating recursion $Q([\rho, \nu^{k-1}\rho]) = \sum_{j=1}^k (-1)^{j-1} Z([\rho, \nu^{j-1}\rho]) \cdot Q([\nu^j\rho, \nu^{k-1}\rho])$, together with its right-handed counterpart (`segQ_rec_right`) and dual inversion formula (`segZ_rec_Q`).
3. **Hopf algebra structure** (`instHopfAlgebraZelevinskyRing`): comultiplication $m^*$ (`comulAlgHom`, modeling the total Jacquet functor), counit $\varepsilon$ (`counitAlgHom`), and antipode $S([Z(\Delta)]) = (-1)^{\ell(\Delta)} [Q(\Delta)]$ (`antipodeAlgHom`), proving the exact order-reversing Jacquet formula $m^*([Q(\Delta)]) = \sum_{m=0}^k [Q(\Delta_{\ge m})] \otimes [Q(\Delta_{<m})]$ (`comulAlgHom_segQ`, `comulAlgHom_QClass`) and full `HopfAlgebra ℤ (ZelevinskyRing α)`.
4. **Zelevinsky involution** (`zelInvolution`, `zelInvolutionEquiv`): the involutive ring automorphism and anti-coalgebra automorphism swapping $[Z(\Delta)] \leftrightarrow [Q(\Delta)]$ (`zelInvolution_ZClass`, `zelInvolution_QClass`, `zelInvolution_involutive`, `comul_zelInvolution`).
5. **Bernstein–Zelevinsky total derivative** (`bzDerivative`, `bzDerivAt`, `topDeriv`): the ring endomorphism $\mathcal{D}$ satisfying $\mathcal{D}([Z(\Delta)]) = [Z(\Delta)] + [Z(\Delta^-)]$ (degenerate highest derivative) and $\mathcal{D}([Q(\Delta)]) = \sum_{m=0}^{\ell(\Delta)} [Q(\Delta_{\ge m})]$ (`bzDerivative_segQ`, `bzDerivative_QClass`), together with the multiplicative top-derivative functional `topDeriv = ε ∘ 𝒟` satisfying `topDeriv (QClass Δ) = 1` and `topDeriv (ZClass Δ) = δ_{ℓ(Δ), 1}`.

**Main declarations**

- `ZelevinskyLanglands.ZelevinskyRing`, `ZClass`, `segZ`, `segQ`, `QClass`, `segQ_rec_right`, `segZ_rec_Q`.
- `ZelevinskyLanglands.ZelevinskyRing.zelInvolution`, `zelInvolutionEquiv`, `zelInvolution_ZClass`, `zelInvolution_QClass`, `zelInvolution_involutive`.
- `ZelevinskyLanglands.ZelevinskyRing.comulAlgHom`, `counitAlgHom`, `antipodeAlgHom`, `instBialgebraZelevinskyRing`, `instHopfAlgebraZelevinskyRing`, `comulAlgHom_QClass`, `comul_zelInvolution`, `antipodeAlgHom_ZClass`, `antipodeAlgHom_QClass`.
- `ZelevinskyLanglands.ZelevinskyRing.bzDerivative`, `bzDerivative_ZClass`, `bzDerivative_QClass`, `topDeriv`, `topDeriv_ZClass`, `topDeriv_QClass`, `homogPart`, `isHomogOfDeg_ZClass`, `isHomogOfDeg_QClass`, `twoSegment_adjacent_decomp`, `topDeriv_twoSegment_residual`.

**Literature-linked results**

- *theorem, exact match* — Involutivity of the Zelevinsky involution swapping Z(Δ) and Q(Δ), Hopf-algebra compatibility, and Bernstein–Zelevinsky derivative formulas. (7 declarations; Zelevinsky 1980; Moeglin & Waldspurger 1986)

**Sources**: [Zelevinsky 1981](https://openalex.org/W1484349018), *Representations of Finite Classical Groups: A Hopf Algebra Approach*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*; [Bernstein & Zelevinsky 1977](https://doi.org/10.24033/asens.1333), *Induced representations of reductive ${\germ p}$-adic groups. I*; [Moeglin & Waldspurger 1986](https://doi.org/10.1515/crll.1986.372.136), *Sur l'involution de Zelevinski*


### One-Dimensional Harmonic Analysis over Non-Archimedean Local Fields

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.LocalFieldHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/LocalFieldHarmonic.lean) · 43 public theorems · 8 definitions · 810 lines

Under standard Lean axioms, this module develops self-contained 1D harmonic analysis over any non-Archimedean local field $F$, building directly on `Mathlib` and `TauCeti` (`TauCeti.normalizedAbsoluteValue`, `TauCeti.normalizedValuation`, `TauCeti.MeasureTheory.Group.LocalFieldScaling`, `TauCeti.RingTheory.Valuation.ValuationRing`, `TauCeti.Topology.Algebra.ValuativeRel.AdicTopology`).

**Main declarations**

- `ZelevinskyLanglands.valBall`, `valBallAddSubgroup`, `exists_coset_representatives_valBall`.
- `ZelevinskyLanglands.integerPositiveCompacts`, `haarMeasure`, `haarMeasure_smul_units`, `haarMeasure_valBall`.
- `ZelevinskyLanglands.schwartzSpace`, `puncturedSchwartzSpace`, `schwartz_integrable`, `schwartz_exists_support_bound`.
- `ZelevinskyLanglands.IsSmoothUnitaryChar`, `exists_conductor`, `fourier1D`, `fourier1D_mem_schwartz`, `fourier1D_injective`.

**Literature-linked results**

- *theorem, exact match* — Existence of conductors, translation/dilation covariance, Schwartz preservation, and injectivity of the local Fourier transform. (5 declarations; Ramakrishnan & Valenza 1999; Weil 1967)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*


### Translation- and Dilation-Invariant Subspaces of $C_c^\infty(F)$

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.LocalSchwartzSubspaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/LocalSchwartzSubspaces.lean) · 2 public theorems · 0 definitions · 527 lines

Under standard Lean axioms, this module proves two foundational harmonic-analysis results over any non-Archimedean local field $F$:

1. `exists_isSmoothUnitaryChar`: unconditional existence of a smooth nontrivial unitary additive character $\psi : F \to \mathbb{C}^\times$ via Baer injectivity of $\mathbb{R}/\mathbb{Z}$ on $F / \mathcal{O}_F$.
2. `subspace_localSchwartz_trichotomy`: every $\mathbb{C}$-subspace of `schwartzSpace F` invariant under translations $x \mapsto x + b$ and nonzero dilations $x \mapsto t x$ is either $\{0\}$, the zero-integral subspace with respect to `haarMeasure F`, or the full Schwartz space $C_c^\infty(F)$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isSmoothUnitaryChar`, `subspace_localSchwartz_trichotomy`

**Literature-linked results**

- *theorem, exact match* — Existence of a nontrivial smooth unitary additive character on a non-Archimedean local field. (1 declaration; Weil 1967; Ramakrishnan & Valenza 1999)
- *theorem, exact match* — Trichotomy classifying translation- and dilation-invariant subspaces of C_c^∞(F): {0}, zero-integral functions, or all of C_c^∞(F). (1 declaration; Bushnell & Henniart 2006)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*


### Primitives for Smooth Representations of $p$-adic $\mathrm{GL}_n$

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.PadicGLPrimitives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/PadicGLPrimitives.lean) · 85 public theorems · 28 definitions · 1,469 lines

Under standard Lean axioms, this module provides the core group-theoretic, analytic, topological, and representation-theoretic primitives for $\mathrm{GL}_n(F)$ over a non-Archimedean local field $F$, building directly on `Mathlib`, `TauCeti`, and `PaperLib`:

- Elementary $\mathrm{GL}_n$ isomorphisms, block-diagonal and upper-left embeddings (`embedBlockDiag`, `embedUpperLeft`), and the odd-dimensional symplectic embedding (`antiDiagSymplecticOdd`).
- Local-field topological group instances on $\mathrm{GL}_n(F)$, normalized determinant characters $\nu$ and $\nu^s$ (`nuChar`, `nuComplexChar`), and the symplectic affine group $\mathcal{A}(W_r) = \mathrm{Sp}_{2r}(F) \ltimes F^{2r}$ (`symplecticAffineGroup`).
- Two-block parabolic subgroups $P_{a,b}(R)$ (`twoBlockPartition`, `twoBlockParabolic`), their Levi projections (`twoBlockLeviProj`), unipotent radicals $U_{a,b}(R)$ (`twoBlockUnipotent`), subspace-stabilizer characterization, closedness, and square-root modular characters.
- Character representations, external tensor products, normalized smooth parabolic induction, $\nu^s$-twists, supercuspidality, generic and split unipotent characters (`genericUnipotentChar`, `splitSuperdiagSum`, `splitGenericChar`), Whittaker spaces, and $\mathrm{GL}_r(\mathcal{O}_F)$.

**Main definitions**

- `PaperLib.ZelevinskyLanglands.gl1MulEquivUnits`, `glCastEquiv`, `diagUnit`, `embedBlockDiag`, `embedUpperLeft`, `antiDiagSymplecticOdd`.
- `PaperLib.ZelevinskyLanglands.nuChar`, `nuComplexChar`, `twoBlockPartition`, `twoBlockParabolic`, `twoBlockLeviProj`, `twoBlockUnipotent`, `twoBlockModularSqrtUnit`.
- `PaperLib.ZelevinskyLanglands.charRep`, `extTensor`, `parabolicInd`, `nuTwist`, `nuTwistEquivOfEquiv`, `IsSupercuspidal`, `genericUnipotentChar`, `splitSuperdiagSum`, `splitGenericChar`, `WhittakerSpace`, `IsGeneric`, `glIntCompactSubgroup`, `symplecticAffineGroup`.

**Main results**

- `PaperLib.ZelevinskyLanglands.isLocallyConstant_nuChar`, `continuous_nuChar`, `isOpen_ker_nuComplexChar`, `mem_twoBlockParabolic_iff`, `mem_twoBlockParabolic_iff_of_field`, `isClosed_twoBlockParabolic`, `twoBlockLeviProj_surjective`, `twoBlockParabolic_eq_stabilizer_span`.
- `PaperLib.ZelevinskyLanglands.splitSuperdiagSum_mul`, `splitGenericChar_eq_one_of_mem_twoBlockUnipotent`, `embedBlockDiag_mem_maxUnipotent`, `splitGenericChar_embedBlockDiag`.
- `PaperLib.ZelevinskyLanglands.isIrreducible_charRep`, `isSmooth_parabolicInd`, `IsSmooth.nuTwist`, `IsIrreducible.nuTwist`, `isSupercuspidal_iff_jacquet_eq_zero`, `isOpen_glIntCompactSubgroup`, `isCompact_glIntCompactSubgroup`.

**Literature-linked results**

- *theorem, exact match* — Subspace-stabilizer characterization and closedness of P_{a, b}, Levi surjectivity, Jacquet-module vanishing characterization of supercuspidality, split generic character properties, and genericity of GL₁(F) characters. (8 declarations; Bernstein & Zelevinsky 1977; Shalika 1974)
- *theorem, close match* — Membership of Sp_{2n} inside GL_{2n+1}, continuity of symplectic affine group projections, and nontriviality of the symplectic affine group. (5 declarations; Heumos & Rallis 1990)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Bernstein & Zelevinsky 1977](https://doi.org/10.24033/asens.1333), *Induced representations of reductive ${\germ p}$-adic groups. I*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*; [Shalika 1974](https://doi.org/10.2307/1971071), *The Multiplicity One Theorem for GL_n*; [Heumos & Rallis 1990](https://doi.org/10.2140/pjm.1990.146.247), *Symplectic-Whittaker models for Gl_n*


### Subrepresentation Trichotomy and Jacquet Whittaker Functional for $\mathrm{GL}_2(F)$

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.PrincipalSeriesTrichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/PrincipalSeriesTrichotomy.lean) · 5 public theorems · 0 definitions · 802 lines

Under standard Lean axioms, this module proves the structural subrepresentation trichotomy and stabilized Jacquet Whittaker functional for normalized smooth principal series `principalSeriesGL2 F χ₁ χ₂` over any non-Archimedean local field $F$:

1. `subrep_principalSeriesGL2_trichotomy`: every subrepresentation is `⊥`, `⊤`, the $1$-dimensional determinant subrepresentation (forcing $\chi_2 = \nu\chi_1$), or a codimension-$1$ zero-integral-lift subrepresentation (forcing $\chi_1 = \nu\chi_2$).
2. `isIrreducible_principalSeriesGL2_of_unlinked`: irreducibility whenever $\chi_1 \neq \nu\chi_2$ and $\chi_2 \neq \nu\chi_1$.
3. `exists_jacquetWhittaker`, `isGeneric_principalSeriesGL2`, `isGeneric_principalSeriesGL2_of_unlinked`: stabilized Jacquet Whittaker functionals and unconditional $\psi$-genericity.

**Public declarations** (extracted from source; the module docstring lists none)

`subrep_principalSeriesGL2_trichotomy`, `isIrreducible_principalSeriesGL2_of_unlinked`, `exists_jacquetWhittaker`, `isGeneric_principalSeriesGL2`, `isGeneric_principalSeriesGL2_of_unlinked`

**Literature-linked results**

- *theorem, exact match* — Subrepresentation trichotomy and irreducibility of normalized GL₂(F) principal series in the unlinked regime χ₁ ≠ ν^{±1} χ₂. (2 declarations; Bushnell & Henniart 2006; Bump 1997)
- *theorem, exact match* — Existence of the stabilized Jacquet Whittaker functional and genericity of GL₂(F) principal series. (3 declarations; Shalika 1974; Casselman & Shalika 1980; Bushnell & Henniart 2006)

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Shalika 1974](https://doi.org/10.2307/1971071), *The Multiplicity One Theorem for GL_n*; [Casselman & Shalika 1980](https://openalex.org/W93116817), *The unramified principal series of p-adic groups. II. The Whittaker function*


### Supercuspidal Segments, Precedence, Linkedness, and the Zelevinsky Poset

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.SupercuspidalSegments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/SupercuspidalSegments.lean) · 112 public theorems · 40 definitions · 1,498 lines

Under standard Lean axioms, this module develops the foundational combinatorics and $p$-adic $\mathrm{GL}_n(F)$ realizations of Zelevinsky segments and multisets of segments (Zelevinsky 1980, *Ann. Sci. ÉNS* 13, §§3–4, 7):

1. **Cuspidal shift typeclass** (`ZelevinskyLanglands.CuspidalShift`): universe-polymorphic typeclass equipping a carrier of supercuspidal classes with positive degrees and a free $\mathbb{Z}$-action modeling twisting by the normalized determinant character $\nu(g) = |\det g|_F$.
2. **Concrete $p$-adic $\mathrm{GL}_n(F)$ realizations**: unconditional `CuspidalShift` instances over any non-Archimedean local field $F$ for the unramified character line (`UnramifiedChar`), all smooth characters of $\mathrm{GL}_1(F)$ (`SmoothGL1Char`), and equivalence classes of smooth irreducible supercuspidal representations of $\mathrm{GL}_d(F)$ with central character (`SupercuspidalClass`), with freeness of $\nu$-twisting proved from the uniformizer modulus $|\varpi|_F = q^{-1} < 1$.
3. **Segments** (`Segment α`): finite arithmetic progressions $\Delta = [\rho, \nu^{k-1}\rho]$ with endpoints, total degree, cuspidal support multiset, left/right truncations `dropLeft` and `dropRight`, containment, precedence $\Delta_1 \prec \Delta_2$ (`Precedes`), linkedness (`Linked`), and union/intersection of linked segments (`precUnion`, `precInter`, `linkedUnion`, `linkedInter`) preserving cuspidal support and strictly increasing the squared-length potential.
4. **Multisets of segments and Zelevinsky partial order** (`SegmentMultiset α`, `ElemOp`, `ZelLE`): existence of standard (does-not-precede) orderings (`exists_standardOrder`), antisymmetry and well-foundedness, finiteness of fixed-support blocks (`finite_cuspidalSupport_fiber`), and the **confluence / unique-minimum theorem** (`existsUnique_unlinked_of_cuspidalSupport`): every cuspidal support admits a unique unlinked multiset, which is the unique global minimum of its block under `ZelLE`.

**Main declarations**

- `ZelevinskyLanglands.CuspidalShift`, `CuspidalShift.SameLine`, `UnramifiedChar`, `instCuspidalShiftUnramifiedChar`, `SmoothGL1Char`, `instCuspidalShiftSmoothGL1Char`, `SupercuspidalCentralRep`, `SupercuspidalClass`, `instCuspidalShiftSupercuspidalClass`.
- `ZelevinskyLanglands.Segment`, `Segment.beginElem`, `Segment.endElem`, `Segment.totalDeg`, `Segment.support`, `Segment.dropLeft`, `Segment.dropRight`, `Segment.Contains`, `Segment.Precedes`, `Segment.Linked`, `Segment.precUnion`, `Segment.precInter`, `Segment.linkedUnion`, `Segment.linkedInter`.
- `ZelevinskyLanglands.SegmentMultiset`, `SegmentMultiset.totalDeg`, `SegmentMultiset.cuspidalSupport`, `SegmentMultiset.sqLenPotential`, `SegmentMultiset.IsUnlinked`, `SegmentMultiset.IsStandardOrder`, `SegmentMultiset.exists_standardOrder`, `SegmentMultiset.ElemOp`, `SegmentMultiset.ZelLE`, `SegmentMultiset.ZelLT`, `SegmentMultiset.isMin_zelLE_iff_isUnlinked`, `SegmentMultiset.exists_unlinked_zelLE`, `SegmentMultiset.finite_cuspidalSupport_fiber`, `SegmentMultiset.existsUnique_unlinked_of_cuspidalSupport`.

**Literature-linked results**

- *theorem, exact match* — Antisymmetry and well-foundedness of the Zelevinsky poset, finiteness of cuspidal-support fibers, and unique minimal unlinked multiset. (7 declarations; Zelevinsky 1980)

**Sources**: [Zelevinsky 1981](https://openalex.org/W1484349018), *Representations of Finite Classical Groups: A Hopf Algebra Approach*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*


### Zelevinsky–Langlands Quotient Theory and Concrete $\mathrm{GL}_3$ Unramified Classification

`PaperLib.RepresentationTheory.ZelevinskySegmentLanglands.ZelevinskyLanglandsQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ZelevinskySegmentLanglands/ZelevinskyLanglandsQuotient.lean) · 58 public theorems · 18 definitions · 1,119 lines

Under standard Lean axioms, this module serves as the unified entry point for the Zelevinsky segment and Langlands quotient classification on $\mathrm{GL}_n$, and provides a complete, unconditional, zero-`sorry` realization of the $\mathrm{GL}_3$ unramified Steinberg/trivial block $\{\rho, \nu\rho, \nu^2\rho\}$ over any cuspidal shift carrier $\alpha$ (`[CuspidalShift α]`, and in particular over `UnramifiedChar` linked via `unramifiedCharRep F` and over `SmoothGL1Char F` for any non-Archimedean local field $F$):

1. **Exact $4$-element $\mathrm{GL}_3$ Zelevinsky poset (Boolean diamond $B_2$)** (`gl3Steinberg`, `gl3MidLeft`, `gl3MidRight`, `gl3Trivial`, `mem_gl3_fiber_iff`, `strictBelowFinset_gl3Trivial`): proves that the cuspidal support fiber $\{\rho, \nu\rho, \nu^2\rho\}$ consists of exactly $4$ segment multisets forming the Boolean diamond $\mathfrak{a}_0 < \mathfrak{a}_1, \mathfrak{a}_2 < \mathfrak{a}_3$, with $\mathfrak{a}_0 = \{[\rho, \nu^2\rho]\}$ the unique unlinked minimum.
2. **Exact $\mathrm{GL}_3$ irreducible classes and Kazhdan–Lusztig / Zelevinsky multiplicities** (`gl3Irr0`, `gl3Irr1`, `gl3Irr2`, `gl3Irr3`, `standardModule_gl3Trivial_decomp`, `gl3MultMatrix`, `gl3InvMatrix`, `gl3MultMatrix_mul_inv`, `det_gl3MultMatrix`): proves the exact $4 \times 4$ unitriangular multiplicity matrix with $\det = 1$ and explicit Möbius inverse, recovering all $4$ genuine irreducibles $\mathrm{St}_3$, $L([\rho], [\nu\rho, \nu^2\rho])$, $L([\rho, \nu\rho], [\nu^2\rho])$, and $\mathbf{1}_3 = Z([\rho, \nu^2\rho])$.
3. **Exact Moeglin–Waldspurger / Zelevinsky involution and Bernstein–Zelevinsky derivatives** (`zelInvolution_gl3Irr0`, `zelInvolution_gl3Irr1`, `zelInvolution_gl3Irr2`, `zelInvolution_gl3Irr3`, `topDeriv_gl3Irr0`, `topDeriv_gl3Irr1`, `topDeriv_gl3Irr2`, `topDeriv_gl3Irr3`, `bzDerivative_gl3Irr0`, `bzDerivative_gl3Irr3`): proves that $\iota$ interchanges $\mathrm{St}_3 \leftrightarrow \mathbf{1}_3$ and $L(\mathfrak{a}_1) \leftrightarrow L(\mathfrak{a}_2)$, and that $\mathrm{St}_3$ is the unique generic constituent in the block.
4. **Genuine $\mathrm{GL}_3$-exact `ZelevinskyClassification α` instance** (`gl3ExactClassification`, `unramifiedGL3_classification`, `padicGL3_unramified_classification`, `padicGL3_smoothGL1_classification`): exhibits an unconditional `ZelevinskyClassification α` whose values on the $\mathrm{GL}_3$ block equal the exact Kazhdan–Lusztig / Zelevinsky irreducibles and multiplicities, specialized to `UnramifiedChar` (with `unramifiedCharRep F`) and `SmoothGL1Char F` over any non-Archimedean local field $F$.

**Main declarations**

- `ZelevinskyLanglands.gl3Steinberg`, `gl3MidLeft`, `gl3MidRight`, `gl3Trivial`, `gl3Support`, `mem_gl3_fiber_iff`.
- `ZelevinskyLanglands.gl3Irr0`, `gl3Irr1`, `gl3Irr2`, `gl3Irr3`, `gl3MultMatrix`, `gl3InvMatrix`, `gl3MultMatrix_mul_inv`, `det_gl3MultMatrix`.
- `ZelevinskyLanglands.zelInvolution_gl3Irr0`, `zelInvolution_gl3Irr1`, `zelInvolution_gl3Irr2`, `zelInvolution_gl3Irr3`, `topDeriv_gl3Irr0`, `topDeriv_gl3Irr1`, `topDeriv_gl3Irr2`, `topDeriv_gl3Irr3`.
- `ZelevinskyLanglands.gl3ExactClassification`, `unramifiedGL3_classification`, `padicGL3_unramified_classification`, `padicGL3_smoothGL1_classification`.

**Literature-linked results**

- *theorem, exact match* — Explicit Zelevinsky–Langlands classification on the unramified and smooth GL₁-supported GL₃ Steinberg/trivial block. (5 declarations; Zelevinsky 1980)

**Sources**: [Zelevinsky 1981](https://openalex.org/W1484349018), *Representations of Finite Classical Groups: A Hopf Algebra Approach*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*; [Moeglin & Waldspurger 1986](https://doi.org/10.1515/crll.1986.372.136), *Sur l'involution de Zelevinski*


