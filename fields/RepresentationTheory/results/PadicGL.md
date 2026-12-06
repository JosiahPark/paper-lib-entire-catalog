# Padic GL

Area `PaperLib.RepresentationTheory.PadicGL` of DeepMind's PaperLib: 18 modules, 495 public theorems, 220 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntiDiagSymplectic` | 55 | Anti-Diagonal Symplectic Groups and Mirabolic Subgroups |
| `CliffordExact` | 4 | Unconditional Klingen Mirabolic Criterion |
| `CliffordFourier` | 10 | Smooth Abelian Lattice Fourier Decomposition and Abstract `p`-Adic Clifford Theory |
| `CompactIndMeasure` | 33 | Compact Smooth Induction, Elementary Sections, and Averaging Surjectivity |
| `Defs` | 89 | Smooth Representation Theory Definitions for `p`-Adic General Linear Groups |
| `DistinctionConjecture` | 15 | Odd Tempered Symplectic Distinction Conjecture for `p`-Adic General Linear Groups |
| `FrobeniusIntegral` | 2 | Unimodular Frobenius Reciprocity Quotient-Measure Integral Formula |
| `FrobeniusReciprocity` | 3 | Twisted Frobenius Reciprocity on Unimodular Locally Profinite Groups |
| `GL5Orbit` | 13 | Odd Parabolic Double-Coset Classification and `GL_5` Orbit Geometry |
| `GeometricLemma` | 25 | Bernstein--Zelevinsky Geometric Lemma and Closed-Orbit Distinction |
| `KlingenClifford` | 56 | Klingen Unipotent Characters and Rank-4 Clifford Models |
| `KlingenInduction` | 35 | General-Rank Klingen Subgroups and Symplectic Transvection Sections |
| `OrbitFiltration` | 35 | Orbit Filtrations, Iwasawa Compactness, Baire Homeomorphism, and Clopen Lifting |
| `ParabolicStabilizer` | 26 | Parabolic-Mirabolic Decomposition, Stabilizer Subgroups, and Closed-Orbit Levi Images |
| `Rank4Clifford` | 6 | Rank-4 Smooth Clifford Exact Sequence and Torus Intertwining Formula |
| `StabilizerBlock` | 24 | Parabolic-Mirabolic Intersections and Grassmannian Stabilizer Block Structure |
| `ThirdOrbitLevi` | 4 | Third Second-Cell Odd Parabolic Levi Projection ($M_{3,a}$) |
| `WittOrbit` | 60 | Symplectic Grassmannian Orbits, Closed Identity Orbits, and Mirabolic Factorization |

### Anti-Diagonal Symplectic Groups and Mirabolic Subgroups

`PaperLib.RepresentationTheory.PadicGL.AntiDiagSymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/AntiDiagSymplectic.lean) · 55 public theorems · 13 definitions · 866 lines

Foundational linear-algebraic and topological infrastructure for the anti-diagonal permutation matrix `w_{0,r}`, the `#`-involution `g ↦ w_{0,r} (g⁻¹)ᵀ w_{0,r}`, the anti-diagonal symplectic form `J_{2r}` and group `Sp_{2r}`, and the mirabolic subgroups `Q_r` and `P(Sp_{2r})`.

**Main declarations**

- `PadicGL.antiDiagMat`, `PadicGL.antiDiagMat_transpose`, `PadicGL.antiDiagMat_mul_self`, `PadicGL.antiDiagUnit`, `PadicGL.antiDiagUnit_inv`, `PadicGL.antiDiagInvTranspose`, `PadicGL.antiDiagInvTranspose_involutive`, `PadicGL.det_antiDiagInvTranspose`, `PadicGL.continuous_antiDiagInvTranspose`, `PadicGL.antiDiagInvTranspose_mem_maxUnipotentSubgroup`, `PadicGL.superdiagSum_antiDiagInvTranspose`, `PadicGL.genericUnipotentChar_antiDiagInvTranspose`.
- `PadicGL.antiDiagJ`, `PadicGL.antiDiagJ_transpose`, `PadicGL.antiDiagJ_mul_self`, `PadicGL.symplecticBilinForm`, `PadicGL.symplecticBilinForm_isAlt`, `PadicGL.symplecticBilinForm_nondegenerate`, `PadicGL.antiDiagSymplectic`, `PadicGL.antiDiagSymplecticEquivGLSymplecticFin`, `PadicGL.det_antiDiagSymplectic_eq_one`, `PadicGL.isClosed_antiDiagSymplectic`, `PadicGL.antiDiagSymplectic_zero_eq_top`.
- `PadicGL.mirabolicSubgroup`, `PadicGL.isClosed_mirabolicSubgroup`, `PadicGL.mirabolicSubgroup_one_eq_bot`, `PadicGL.mem_mirabolicSubgroup_iff_dual_fixes_e1`, `PadicGL.symplecticMirabolic`, `PadicGL.symplecticMirabolic_le_antiDiagSymplectic`, `PadicGL.isClosed_symplecticMirabolic`, `PadicGL.symplecticMirabolic_one_eq_maxUnipotent`.
- `PadicGL.exists_antiDiagSymplectic_nontrivial`, `PadicGL.exists_mirabolicSubgroup_nontrivial`.

**Literature-linked results**

- *theorem, close match* — Involutivity, determinant, continuity, unipotent preservation, and equivalence of anti-diagonal Sp_{2r} with standard symplectic groups. (44 declarations; Heumos & Rallis 1990)
- *theorem, close match* — Closedness, subgroup inclusions, rank-one unipotent coincidence, and nontriviality of mirabolic and symplectic-mirabolic subgroups. (11 declarations; Bernstein & Zelevinsky 1976)

**Sources**: [Heumos & Rallis 1990](https://doi.org/10.2140/pjm.1990.146.247), *Symplectic-Whittaker models for Gl_n*; [Bernstein & Zelevinsky 1976](https://doi.org/10.1070/rm1976v031n03abeh001532), *Representations of the group GL(n, F) where F is a non-Archimedean local field*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Unconditional Klingen Mirabolic Criterion

`PaperLib.RepresentationTheory.PadicGL.CliffordExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/CliffordExact.lean) · 4 public theorems · 14 definitions · 1,318 lines

Under standard Lean axioms, unconditional proof of Dijols--Prasad's general-rank Klingen mirabolic distinction criterion (Dijols--Prasad 2019, Prop. 1 & Cor. 1):

1. **Symplectic and symplectic-mirabolic unimodularity**: `PadicGL.isUnimodularGroup_antiDiagSymplectic`, `PadicGL.isClosed_mirabolicInSymplectic`, and `PadicGL.isUnimodularGroup_mirabolicInSymplectic`.
2. **Unconditional general-rank Klingen mirabolic criterion**: `PadicGL.dijolsPrasad_klingen_exists_char_of_isSmooth`.

**Main declarations**

- `PadicGL.isUnimodularGroup_antiDiagSymplectic`, `PadicGL.isClosed_mirabolicInSymplectic`, `PadicGL.isUnimodularGroup_mirabolicInSymplectic`
- `PadicGL.dijolsPrasad_klingen_exists_char_of_isSmooth`

**Literature-linked results**

- *theorem, close match* — Unimodularity of anti-diagonal symplectic and symplectic-mirabolic subgroups and unconditional general-rank Klingen mirabolic distinction criterion. (4 declarations; Offen & Sayag 2008)

**Sources**: [Offen & Sayag 2008](https://doi.org/10.1016/j.jfa.2008.01.004), *Uniqueness and disjointness of Klyachko models*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Smooth Abelian Lattice Fourier Decomposition and Abstract `p`-Adic Clifford Theory

`PaperLib.RepresentationTheory.PadicGL.CliffordFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/CliffordFourier.lean) · 10 public theorems · 7 definitions · 1,252 lines

Under standard Lean axioms, smooth character-orthogonality decomposition on $F^d$ and abstract Mackey--Clifford isomorphism for smooth representations over a nonarchimedean local field $F$:

1. **Standard dot pairing and twisted character coinvariant kernels**: `PadicGL.dotPair`, `PadicGL.twistedSpan`, `PadicGL.sub_mem_twistedSpan`, and `PadicGL.dotPair_nontrivial_witness`.
2. **Smooth finite-coset Fourier idempotent decomposition on $F^d$**: for any smooth additive action $\alpha$ of $(F^d, +)$ on $W$ and smooth unitary additive character $\psi : F \to \mathbb{C}^\times$, averaging over $L_m / L_n$ splits every $w \in W$ into its trivial component and finitely many nonzero character-isotypic components, identifying `twistedSpan α ψ 0` with vectors supported on nonzero characters.
3. **Abstract smooth $p$-adic Clifford Mackey isomorphism** (`PadicGL.abstract_clifford_equiv`): for a locally profinite group $S$ acting compatibly on $W$ and linearly/transitively on $F^d \setminus \{0\}$ with stabilizer $N = \mathrm{Stab}_S(e_0)$ and open local continuous sections $F^d \setminus \{0\} \to S$, evaluating isotypic stalk projections along $S$ gives an $S$-equivariant isomorphism `twistedSpan α ψ 0 ≃ₗ[ℂ] c-Ind_N^S(W / twistedSpan α ψ e₀)`.

**Main declarations**

- `PadicGL.dotPair`, `PadicGL.dotPair_nontrivial_witness`
- `PadicGL.twistedSpan`, `PadicGL.twistedSpan_def`, `PadicGL.sub_mem_twistedSpan`
- `PadicGL.abstract_clifford_equiv`

**Literature-linked results**

- *theorem, close match* — Finite lattice-coset Fourier idempotent decomposition on F^d and abstract Mackey-Clifford isomorphism for smooth representations over nonarchimedean local fields. (10 declarations; Bernstein & Zelevinsky 1976)

**Sources**: [Bernstein & Zelevinsky 1976](https://doi.org/10.1070/rm1976v031n03abeh001532), *Representations of the group GL(n, F) where F is a non-Archimedean local field*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Compact Smooth Induction, Elementary Sections, and Averaging Surjectivity

`PaperLib.RepresentationTheory.PadicGL.CompactIndMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/CompactIndMeasure.lean) · 33 public theorems · 10 definitions · 1,393 lines

This module develops (under standard Lean axioms) harmonic analysis and compact-induction infrastructure for closed subgroups of locally profinite groups, with specialization to closed subgroups of $\mathrm{GL}_r(F)$ over a non-Archimedean local field $F$:

1. **Compactly supported smooth functions and distributions**: `PadicGL.compactSmoothFun` ($C_c^\infty(G)$), `PadicGL.SmoothDistribution`, left/right translations (`PadicGL.leftTranslateCompactSmooth`, `PadicGL.rightTranslateCompactSmooth`), `PadicGL.cIndChar`, and the distribution-vanishing criterion `PadicGL.homSpace_cInd_eq_zero_of_distribution_vanish`.
2. **Locally profinite quotient topology and clopen elementary-section decomposition**: for any closed subgroup $K$ of a locally profinite group $S$, the right-coset space $K \backslash S$ is Hausdorff, locally compact, and admits clopen neighborhoods $\pi(s U)$ for compact open subgroups $U \le S$; every section in `Representation.compactSmoothIndSubmodule K τ` decomposes as a finite sum of elementary sections supported on double cosets $K s U$.
3. **Compact-induction averaging surjectivity**: for closed unimodular $R \le \mathrm{GL}_r(F)$ and an open-kernel character $\chi : R \to \mathbb{C}$, Haar averaging produces a surjective $(R, \chi^{-1})$-left, $G$-right equivariant map $C_c^\infty(\mathrm{GL}_r(F)) \to \mathrm{c\text{-}Ind}_R^G(\chi)$ (`PadicGL.cInd_averaging_surjective`, `PadicGL.homSpace_cInd_eq_zero_of_all_distributions_vanish`).
4. **Modular character, clopen indicators, and conjugated compact open subgroups**: positivity and triviality of $\delta_K$ on compact subgroups, continuity of clopen indicators, and conjugated open-subgroup helpers for Frobenius reciprocity and orbit filtrations.

**Main declarations**

- `PadicGL.compactSmoothFun`, `PadicGL.SmoothDistribution`, `PadicGL.leftTranslateCompactSmooth`, `PadicGL.rightTranslateCompactSmooth`, `PadicGL.cIndChar`, `PadicGL.homSpace_cInd_eq_zero_of_distribution_vanish`.
- `PadicGL.leftCosetMul`, `PadicGL.frobeniusIntegral_leftCosetMul`, `PadicGL.frobeniusQuotientIntegrand`, `PadicGL.frobeniusQuotientIntegrand_mk`.
- `PadicGL.isLocallyProfinite_gl`, `PadicGL.isLocallyProfinite_of_isClosed_subgroup`.
- `PadicGL.cInd_averaging_surjective`, `PadicGL.homSpace_cInd_eq_zero_of_all_distributions_vanish`.
- `PadicGL.modularCharComplex`, `PadicGL.modularCharacter_pos_real`, `PadicGL.modularCharacter_eq_one_of_mem_compactSubgroup`.

**Literature-linked results**

- *theorem, close match* — Distribution vanishing criteria for Hom spaces of compact smooth induction, clopen elementary-section generation, and right-coset quotient integration. (33 declarations; Bernstein & Zelevinsky 1976)

**Sources**: [Bernstein & Zelevinsky 1976](https://doi.org/10.1070/rm1976v031n03abeh001532), *Representations of the group GL(n, F) where F is a non-Archimedean local field*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Smooth Representation Theory Definitions for `p`-Adic General Linear Groups

`PaperLib.RepresentationTheory.PadicGL.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/Defs.lean) · 89 public theorems · 53 definitions · 1,385 lines

Foundational (under standard Lean axioms) definitions and composable API for the smooth representation theory of $\mathrm{GL}_r(F)$ over a non-Archimedean local field $F$: complex determinant twists `nuComplexChar` and `nuTwist`, anti-diagonal `#`-twists `dualizeRep`, two- and three-block parabolic subgroups with modular characters (`twoBlockModularChar`, `twoBlockModularSqrtUnit`, `threeBlockParabolic`, `threeBlockLeviProj`, `threeBlockUnipotent`), normalized parabolic induction (`parabolicInd`) and Jacquet modules (`normJacquet`, `normJacquetThree`) built on `Representation.smoothParabolicInd` and `Representation.jacquet`, twisted coinvariants $\pi_{U,\chi}$ (`twistedCoinvariants`, `twistedCoinvariantsHomEquiv`, `twistedCoinvariantsAction`), $(H, \chi)$-distinction (`HomSpace`, `IsDistinguished`, `IsTrivDistinguished`), Whittaker spaces and genericity (`genericUnipotentChar`, `WhittakerSpace`, `IsGeneric`), smooth unitarity, supercuspidality, square-integrability, temperedness, Hilbert completions, the tempered dual `TemperedDual`, and the Whittaker--Schwartz space `whittakerSchwartzSubmodule`.

**Main declarations**

- `PadicGL.nuChar_pos`, `PadicGL.nuChar_antiDiagInvTranspose`, `PadicGL.isOpen_ker_nuChar`, `PadicGL.nuComplexChar`, `PadicGL.nuComplexChar_zero`, `PadicGL.nuComplexChar_add`, `PadicGL.nuComplexChar_antiDiagInvTranspose`, `PadicGL.isOpen_ker_nuComplexChar`, `PadicGL.nuTwist`, `PadicGL.nuTwist_zero`, `PadicGL.nuTwist_nuTwist`, `PadicGL.IsSmooth.nuTwist`, `PadicGL.isIrreducible_nuTwist_iff`.
- `PadicGL.dualizeRep`, `PadicGL.dualizeRep_dualizeRep`, `PadicGL.IsSmooth.dualizeRep`, `PadicGL.isIrreducible_dualizeRep_iff`.
- `PadicGL.twoBlockModularChar`, `PadicGL.twoBlockModularSqrtUnit`, `PadicGL.twoBlockParabolicModularChar`, `PadicGL.extTensor`, `PadicGL.parabolicInd`, `PadicGL.isSmooth_parabolicInd`, `PadicGL.normJacquet`.
- `PadicGL.threeBlockPartition`, `PadicGL.threeBlockParabolic`, `PadicGL.threeBlockLeviProj`, `PadicGL.threeBlockUnipotent`, `PadicGL.threeBlockLeviProj_surjective`, `PadicGL.threeBlockModularChar`, `PadicGL.threeBlockModularSqrtUnit`, `PadicGL.normJacquetThree`.
- `PadicGL.charRep`, `PadicGL.HomSpace`, `PadicGL.IsDistinguished`, `PadicGL.IsTrivDistinguished`, `PadicGL.isDistinguished_congr`, `PadicGL.twistedCoinvariantsSubmodule`, `PadicGL.twistedCoinvariants`, `PadicGL.twistedCoinvariantsHomEquiv`, `PadicGL.twistedCoinvariantsAction`, `PadicGL.genericUnipotentChar`, `PadicGL.WhittakerSpace`, `PadicGL.IsGeneric`, `PadicGL.isGeneric_congr`.
- `PadicGL.IsUnitarySmooth`, `PadicGL.isUnitarySmooth_congr`, `PadicGL.IsSupercuspidal`, `PadicGL.isSupercuspidal_congr`, `PadicGL.isSupercuspidal_iff_jacquet_eq_zero`, `PadicGL.IsEssentiallySquareIntegrable`, `PadicGL.IsSquareIntegrable`, `PadicGL.IsTempered`, `PadicGL.IsHilbertCompletionOf`, `PadicGL.GLRep`, `PadicGL.SmoothGLRep`, `PadicGL.TemperedDual`.
- `PadicGL.glIntCompactSubgroup`, `PadicGL.diagLogHeight`, `PadicGL.borelModularChar`, `PadicGL.whittakerSchwartzSubmodule`.
- `[Nontrivial]` witnesses: `PadicGL.exists_isDistinguished_and_not`, `PadicGL.exists_isUnitarySmooth_and_not`, `PadicGL.exists_isGeneric_gl1`.

**Literature-linked results**

- *theorem, close match* — Smoothness preservation, functoriality, modular character positivity, twisted coinvariant Hom-space adjunctions, and non-vacuity witnesses for smooth GL_r(F)-representations. (89 declarations; Bernstein & Zelevinsky 1977)

**Sources**: [Bernstein & Zelevinsky 1977](https://doi.org/10.24033/asens.1333), *Induced representations of reductive ${\germ p}$-adic groups. I*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Odd Tempered Symplectic Distinction Conjecture for `p`-Adic General Linear Groups

`PaperLib.RepresentationTheory.PadicGL.DistinctionConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/DistinctionConjecture.lean) · 15 public theorems · 4 definitions · 247 lines

Flags: states conjecture(s)

Formalization of the **Odd Tempered Symplectic Distinction Conjecture** for $(\mathrm{GL}_{2n+1}(F), \mathrm{Sp}_{2n}(F))$ over a non-Archimedean local field $F$, together with its half-block induction predicate, rank decomposition, and conditional equivalence.

**Main declarations**

- `PadicGL.IsInducedFromHalfBlocks`, `PadicGL.isInducedFromHalfBlocks_def`, `PadicGL.isInducedFromHalfBlocks_iff`, `PadicGL.isInducedFromHalfBlocks_congr`, `PadicGL.isInducedFromHalfBlocks_of_parabolicInd`, `PadicGL.IsInducedFromHalfBlocks.isSmooth`: half-block parabolic induction $\pi \simeq \sigma_1 \times \sigma_2$.
- `PadicGL.OddTemperedSymplecticDistinctionAt`, `PadicGL.oddTemperedSymplecticDistinctionAt_def`, `PadicGL.oddTemperedSymplecticDistinctionAt_iff`: rank-$n$ necessity for $\mathrm{Sp}_{2n}(F)$-distinguished irreducible tempered representations.
- `PadicGL.OddTemperedSymplecticDistinctionConjecture`, `PadicGL.oddTemperedSymplecticDistinctionConjecture_def`, `PadicGL.oddTemperedSymplecticDistinctionConjecture_iff`, `PadicGL.OddTemperedSymplecticDistinctionAllRanks`, `PadicGL.oddTemperedSymplecticDistinctionAllRanks_def`, `PadicGL.oddTemperedSymplecticDistinctionAllRanks_iff_forall`, `PadicGL.oddTemperedSymplecticDistinctionAllRanks_iff`: open conjecture ($n \ge 3$), all-ranks form ($n \ge 1$), and rank-$1, 2$ vs. $n \ge 3$ splitting.
- `PadicGL.OddTemperedSymplecticDistinctionAt.distinguished_iff_of_sufficient`, `PadicGL.OddTemperedSymplecticDistinctionConjecture.distinguished_iff_of_sufficient`, `PadicGL.OddTemperedSymplecticDistinctionAllRanks.distinguished_iff_of_sufficient`: conditional characterizations under sufficiency of half-block parabolic induction.

**Literature-linked results**

- *conjecture, close match* — Open Odd Tempered Symplectic Distinction Conjecture (n ≥ 3) and all-ranks / rank-n necessity predicates asserting that every Sp_{2n}(F)-distinguished irreducible tempered representation of GL_{2n+1}(F) is parabolically induced from tempered representations of GL_n(F) × GL_{n+1}(F). (3 declarations; Offen & Sayag 2008)
- *theorem, close match* — Invariance under representation equivalence, realization by normalized parabolic induction, and smoothness of half-block induced representations. (5 declarations; Heumos & Rallis 1990)
- *theorem, close match* — Rank-1, rank-2, and n ≥ 3 decomposition of all-ranks symplectic distinction necessity and conditional iff characterizations under half-block sufficiency. (10 declarations; Sakellaridis & Venkatesh 2018)

**Sources**: [Offen & Sayag 2008](https://doi.org/10.1016/j.jfa.2008.01.004), *Uniqueness and disjointness of Klyachko models*; [Heumos & Rallis 1990](https://doi.org/10.2140/pjm.1990.146.247), *Symplectic-Whittaker models for Gl_n*; [Sakellaridis & Venkatesh 2018](https://doi.org/10.24033/ast.1040), *Periods and harmonic analysis on spherical varieties*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*


### Unimodular Frobenius Reciprocity Quotient-Measure Integral Formula

`PaperLib.RepresentationTheory.PadicGL.FrobeniusIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/FrobeniusIntegral.lean) · 2 public theorems · 1 definitions · 771 lines

This module proves the (under standard Lean axioms) quotient-measure integration formula for compact smooth induction $\mathrm{c\text{-}Ind}_K^S(\tau)$ on closed unimodular subgroups $K \le S \le \mathrm{GL}_r(F)$ over a non-Archimedean local field $F$:

- `PadicGL.integrable_frobeniusQuotientIntegrand`: integrability of `PadicGL.frobeniusQuotientIntegrand K lam f` against any locally finite Borel measure on $K \backslash S$.
- `PadicGL.frobeniusQuotientIntertwining`: the $S$-invariant linear form obtained by integrating `frobeniusQuotientIntegrand` against a right-$S$-invariant Borel quotient measure $\nu$.
- `PadicGL.unimodular_frobenius_integral_formula`: Riesz--Markov--Kakutani existence of a right-$S$-invariant Borel quotient measure $\nu$ on $K \backslash S$ and proof that integration against any such $\nu$ defines a $\mathbb{C}$-linear isomorphism $\mathrm{Hom}_K(\tau, \mathbf{1}) \simeq_{\mathbb{C}} \mathrm{Hom}_S(\mathrm{c\text{-}Ind}_K^S(\tau), \mathbf{1})$.

**Public declarations** (extracted from source; the module docstring lists none)

`frobeniusQuotientIntertwining`, `unimodular_frobenius_integral_formula`

**Literature-linked results**

- *theorem, close match* — Integrability of the Frobenius quotient integrand and Riesz-Markov-Kakutani existence of invariant quotient-measure Frobenius reciprocity integrals on unimodular subgroups of GL_r(F). (2 declarations; Mackey 1953)

**Sources**: [Mackey 1953](https://doi.org/10.2307/1969786), *Induced Representations of Locally Compact Groups II. The Frobenius Reciprocity Theorem*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Twisted Frobenius Reciprocity on Unimodular Locally Profinite Groups

`PaperLib.RepresentationTheory.PadicGL.FrobeniusReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/FrobeniusReciprocity.lean) · 3 public theorems · 1 definitions · 819 lines

This module proves (under standard Lean axioms) modular Bruhat cutoffs and general twisted Frobenius reciprocity for compact smooth induction $\mathrm{c\text{-}Ind}_K^S(\tau)$ on any closed subgroup $K$ of a second-countable locally profinite unimodular group $S$:

1. **Modular Bruhat cutoffs and Fubini vanishing** (`PadicGL.exists_modular_bruhat_cutoff`, `PadicGL.modular_bruhat_integral_eq_zero`): for any compact subset $C \subseteq S$, there exists a continuous compactly supported nonnegative function $\beta : S \to \mathbb{R}$ satisfying $\int_K \delta_K(k) \beta(k s)\,d\mu_K(k) = 1$ for all $s \in K \cdot C$, and Fubini's theorem implies that $\int_S h(s)\,\lambda(f(s))\,d\mu_S(s)$ depends only on the $\delta_K$-twisted fiber integral of $h$ along $\mathrm{supp}\,f$.
2. **General twisted Frobenius reciprocity** (`PadicGL.frobeniusReciprocityCompactSmoothInd`): for unimodular $S$ and any closed subgroup $K \le S$ (not necessarily unimodular), $\mathrm{Hom}_S(\mathrm{c\text{-}Ind}_K^S(\tau), \mathbf{1}) \simeq_{\mathbb{C}} \mathrm{Hom}_K(\tau, \delta_K)$.

**Main declarations**

- `PadicGL.exists_modular_bruhat_cutoff`
- `PadicGL.modular_bruhat_integral_eq_zero`
- `PadicGL.continuous_comp_compactSmoothIndSubmodule`
- `PadicGL.frobeniusReciprocityCompactSmoothInd`

**Literature-linked results**

- *theorem, close match* — Existence of modular Bruhat cutoff functions, Fubini fiber-integral vanishing, and continuity of compact smooth induction evaluations. (3 declarations; Bernstein & Zelevinsky 1976)

**Sources**: [Bernstein & Zelevinsky 1976](https://doi.org/10.1070/rm1976v031n03abeh001532), *Representations of the group GL(n, F) where F is a non-Archimedean local field*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Odd Parabolic Double-Coset Classification and `GL_5` Orbit Geometry

`PaperLib.RepresentationTheory.PadicGL.GL5Orbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/GL5Orbit.lean) · 13 public theorems · 6 definitions · 1,046 lines

General Appendix A `(P_{l,2n+1-l}, Sp_{2n})` double-coset classification `oddParabolicOrbit_decomp` in `GL_{2n+1}(F)` and the explicit 3-orbit geometry of `P_{1,4}(F) \ GL_5(F) / Sp_4(F)` (`gl5_three_orbit_decomp`, openness of the affine chart and open orbit, and Levi projections of all three orbit stabilizers).

**Main declarations**

- `PadicGL.oddParabolicOrbit_decomp`: unique double-coset decomposition of `GL_{2n+1}(F)` indexed by `PadicGL.OddOrbitIndex`.
- `PadicGL.gl5ShiftPerm`, `PadicGL.gl5ShiftUnit`, `PadicGL.gl5ClosedBlock`.
- `PadicGL.gl5_three_orbit_decomp`, `PadicGL.gl5_isOpen_affineChart`, `PadicGL.gl5_isOpen_openOrbit`.
- `PadicGL.gl5_stab_omega_leviProj_range`, `PadicGL.gl5_stab_open_leviProj_range`, `PadicGL.gl5_stab_closed_leviProj_contains`, `PadicGL.exists_wittOrbit_nontrivial`.

**Literature-linked results**

- *theorem, close match* — General (P_{l, 2n+1-l}, Sp_{2n}) double-coset decomposition in GL_{2n+1}(F), explicit 3-orbit decomposition for GL_5 / Sp_4, openness of the open orbit, and stabilizer Levi projections. (13 declarations; Offen & Sayag 2007)

**Sources**: [Offen & Sayag 2007](https://doi.org/10.1093/imrn/rnm136), *Global Mixed Periods and Local Klyachko Models for the General Linear Group*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*


### Bernstein--Zelevinsky Geometric Lemma and Closed-Orbit Distinction

`PaperLib.RepresentationTheory.PadicGL.GeometricLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/GeometricLemma.lean) · 25 public theorems · 12 definitions · 1,278 lines

This module proves under standard Lean axioms Hom-space exactness along filtrations, closed-orbit restriction surjectivity and Frobenius reciprocity, and the finite-orbit Bernstein--Zelevinsky geometric lemma filtration on $\mathrm{GL}_{a+b}(F)$ over any non-Archimedean local field $F$.

**Main declarations**

- `PadicGL.precompIntertwining`, `PadicGL.precompHomSpace`, `PadicGL.homSpace_injective_of_surjective`, `PadicGL.isDistinguished_of_surjective_to_rep`, `PadicGL.isDistinguished_of_surjective_intertwining`, `PadicGL.homSpace_exact_injective`, `PadicGL.subrepComap`, `PadicGL.subrepInclusion`, `PadicGL.subrepQuotient`, `PadicGL.subrepMkQ`, `PadicGL.homSpace_exact_injective_subrep`, `PadicGL.exists_filtration_quotient_nontrivial_of_nontrivial`.
- `PadicGL.orbitStabilizerFrobeniusEquiv`, `PadicGL.exists_compact_mul_subgroupOf_twoBlockParabolic`, `PadicGL.restrictToClosedOrbitMap_surjective`, `PadicGL.closedOrbitFrobeniusEquiv`, `PadicGL.closedOrbit_restrict_and_frobenius`, `PadicGL.closedOrbit_distinguished_of_stabilizer_hom`.
- `PadicGL.orbitFiltrationSubquotientEquiv`, `PadicGL.orbitFiltrationFrobeniusEquiv`, `PadicGL.geometricLemma_filtration_hom`, `PadicGL.exists_orbit_stabilizer_hom_of_isTrivDistinguished`.
- `PadicGL.openSubgroupCompactSmoothIndHomEquiv`, `PadicGL.discrete_restrictToClosedOrbit_surjective`, `PadicGL.exists_nonclosed_subgroup_restrict_not_mem_compactSmoothInd`, `PadicGL.exists_twoBlockParabolic_modulus_sharpness`, `PadicGL.not_injective_precompIntertwining_of_nontrivial_quotient`.

**Literature-linked results**

- *theorem, close match* — Hom-space left-exactness, closed-orbit restriction surjectivity, finite-orbit Bernstein-Zelevinsky geometric lemma filtration, and non-closed / modulus sharpness counterexamples. (25 declarations; Bernstein & Zelevinsky 1977)

**Sources**: [Bernstein & Zelevinsky 1977](https://doi.org/10.24033/asens.1333), *Induced representations of reductive ${\germ p}$-adic groups. I*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Klingen Unipotent Characters and Rank-4 Clifford Models

`PaperLib.RepresentationTheory.PadicGL.KlingenClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/KlingenClifford.lean) · 56 public theorems · 26 definitions · 942 lines

Under standard Lean axioms, algebraic and topological infrastructure for Klingen degenerate unipotent characters $\psi_{\boldsymbol{\epsilon}}$ on $N_{2n}(R)$, explicit rank-4 Klingen subgroups ($S \simeq \mathrm{SL}_2$, $U = U_{1,2,1}$, $U' = U \cap P(\mathrm{Sp}_4)$, $N \le S$), torus normalizers, the smooth Clifford induction model $\mathrm{c\text{-}Ind}_N^S(\sigma_{U,\xi})$, and unconditional base-case and separation witnesses.

**Main declarations**

- Klingen characters: `PadicGL.klingenSuperdiagSum`, `PadicGL.klingenUnipotentChar`, `PadicGL.twoBlockUnipotent_reindex_mem_maxUnipotent`, `PadicGL.klingenUnipotentChar_eq_one_on_twoBlockUnipotent`.
- Rank-4 Klingen subgroups, $\xi$, torus elements & Clifford model: `PadicGL.gl4MiddleSL2Hom`, `PadicGL.gl4MiddleSL2`, `PadicGL.gl4U121`, `PadicGL.gl4U121Unit`, `PadicGL.gl4U121CapMirabolic`, `PadicGL.gl4MiddleUnipotent`, `PadicGL.symplecticMirabolic_two_eq_mul`, `PadicGL.maxUnipotent_four_eq_mul`, `PadicGL.gl4XiChar`, `PadicGL.gl4TorusA`, `PadicGL.gl4TorusS`, `PadicGL.gl4TorusD`, `PadicGL.gl4SubgroupNInS`, `PadicGL.gl4UPrimeCoinvRep`, `PadicGL.gl4UCoinvRep`, `PadicGL.gl4UPrimeToU`, `PadicGL.gl4CliffordInd`, `PadicGL.gl4CliffordTorusA`.
- Base cases & witnesses: `PadicGL.dijolsPrasad_klingen_base_one`, `PadicGL.gl4U121CapMirabolic_nontrivial_witness`, `PadicGL.klingenUnipotentChar_nontrivial_two`.

**Literature-linked results**

- *theorem, close match* — Semidirect Klingen mirabolic factorizations, local symplectic transvection sections, and rank-4 smooth Clifford exact sequence and torus intertwining formulas (KlingenClifford). (56 declarations; Dijols & Prasad 2018)

**Sources**: [Dijols & Prasad 2018](https://doi.org/10.1090/tran/7651), *Symplectic models for unitary groups*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### General-Rank Klingen Subgroups and Symplectic Transvection Sections

`PaperLib.RepresentationTheory.PadicGL.KlingenInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/KlingenInduction.lean) · 35 public theorems · 12 definitions · 1,353 lines

Under standard Lean axioms, algebraic and topological infrastructure for Dijols--Prasad's inductive Klingen mirabolic analysis on $\mathrm{GL}_{2n}(F)$:

1. **Symplectic transvections and open local continuous sections**: `PadicGL.exists_unit_sq_ne_one_local`, `PadicGL.modularChar_eq_one_of_mem_commutator`, and `PadicGL.antiDiagSymplectic_local_sections`.
2. **General-rank Klingen subgroups and semidirect decompositions**: `PadicGL.klingenEnvelope`, `PadicGL.klingenUnit`, `PadicGL.klingenU`, `PadicGL.klingenUPrime`, `PadicGL.klingenMiddleHom`, `PadicGL.symplecticMirabolic_succ_factor`, and `PadicGL.maxUnipotent_succ_factor`.

**Main declarations**

- `PadicGL.exists_unit_sq_ne_one_local`, `PadicGL.modularChar_eq_one_of_mem_commutator`, `PadicGL.antiDiagSymplectic_local_sections`
- `PadicGL.klingenEnvelope`, `PadicGL.klingenUnit`, `PadicGL.klingenU`, `PadicGL.klingenUPrime`, `PadicGL.klingenMiddleHom`
- `PadicGL.symplecticMirabolic_succ_factor`, `PadicGL.maxUnipotent_succ_factor`
- `PadicGL.klingenU_nontrivial_witness`

**Literature-linked results**

- *theorem, close match* — Semidirect Klingen mirabolic factorizations, local symplectic transvection sections, and rank-4 smooth Clifford exact sequence and torus intertwining formulas (KlingenInduction). (35 declarations; Dijols & Prasad 2018)

**Sources**: [Dijols & Prasad 2018](https://doi.org/10.1090/tran/7651), *Symplectic models for unitary groups*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Orbit Filtrations, Iwasawa Compactness, Baire Homeomorphism, and Clopen Lifting

`PaperLib.RepresentationTheory.PadicGL.OrbitFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/OrbitFiltration.lean) · 35 public theorems · 19 definitions · 1,264 lines

This module develops (under standard Lean axioms) topological and representation-theoretic foundations for parabolic restriction and double-coset filtrations on $\mathrm{GL}_r(F)$ over a non-Archimedean local field $F$:

1. **Parabolic restriction and orbit-support subrepresentations**: `PadicGL.subgroupOfToLeft`, `PadicGL.parabolicSubgroupRep`, `PadicGL.restrictToSubgroupMap`, `PadicGL.restrictToClosedOrbitMap`, `PadicGL.doubleCoset`, `PadicGL.orbitPartialUnion`, `PadicGL.orbitInducingSubgroup`, `PadicGL.conjSubgroupToParabolic`, `PadicGL.orbitInducingRep`, `PadicGL.orbitStabilizerSubgroup`, `PadicGL.inflateTwoBlockRep`, `PadicGL.orbitModulusChar`, `PadicGL.orbitSupportSubmodule`, and `PadicGL.orbitSupportSubrep`.
2. **standard Lean axioms Iwasawa compactness**: for every $a, b \in \mathbb{N}$, $P_{a,b}(F) \cdot \mathrm{GL}_{a+b}(\mathcal{O}_F) = \mathrm{GL}_{a+b}(F)$ (`PadicGL.exists_isCompact_twoBlockParabolic_mul_eq_univ`), so $P_{a,b}(F) \backslash \mathrm{GL}_{a+b}(F)$ is compact Hausdorff (`PadicGL.compactSpace_quotient_twoBlockParabolic`).
3. **Under standard Lean axioms, smoothness, modular-character transport, Baire orbit homeomorphism, and clopen partition lifting**: for any locally closed double coset $P \eta H \subseteq Y$, Baire category gives $(H \cap \eta^{-1} P \eta) \backslash H \simeq_{\mathrm{top}} \pi(P \eta H)$ (`PadicGL.orbitQuotientHomeomorph`), and clopen partition lifting produces smooth parabolic lifts (`PadicGL.exists_parabolicInd_lift_of_orbit_locallyClosed`).

**Main declarations**

- `PadicGL.subgroupOfToLeft`, `PadicGL.parabolicSubgroupRep`, `PadicGL.restrictToSubgroupMap`, `PadicGL.restrictToClosedOrbitMap`, `PadicGL.doubleCoset`, `PadicGL.orbitPartialUnion`, `PadicGL.orbitSupportSubmodule`, `PadicGL.orbitSupportSubrep`, `PadicGL.orbitStabilizerSubgroup`, `PadicGL.isClosed_orbitStabilizerSubgroup`, `PadicGL.orbitInducingSubgroup`, `PadicGL.conjSubgroupToParabolic`, `PadicGL.orbitInducingRep`, `PadicGL.orbitModulusChar`, `PadicGL.inflateTwoBlockRep`.
- `PadicGL.exists_isCompact_twoBlockParabolic_mul_eq_univ`, `PadicGL.compactSpace_quotient_twoBlockParabolic`.
- `PadicGL.continuous_twoBlockLeviProj`, `PadicGL.isSmooth_twoBlockParabolicRep`, `PadicGL.intertwiningMapCharTwistEquiv`, `PadicGL.modularCharacter_map_homeomorph`, `PadicGL.orbitQuotientFun`, `PadicGL.orbitQuotientHomeomorph`, `PadicGL.exists_compact_mul_of_isCompact_quotient`, `PadicGL.exists_parabolicInd_lift_of_orbit_locallyClosed`.

**Literature-linked results**

- *theorem, close match* — Iwasawa compactness of P_{a, b} \ GL_{a+b}(F), Baire orbit-quotient homeomorphism for locally closed orbits, and clopen section lifting for parabolic induction. (35 declarations; Bernstein & Zelevinsky 1977)

**Sources**: [Bernstein & Zelevinsky 1977](https://doi.org/10.24033/asens.1333), *Induced representations of reductive ${\germ p}$-adic groups. I*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Parabolic-Mirabolic Decomposition, Stabilizer Subgroups, and Closed-Orbit Levi Images

`PaperLib.RepresentationTheory.PadicGL.ParabolicStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/ParabolicStabilizer.lean) · 26 public theorems · 11 definitions · 1,070 lines

Flags: 1 formalization caveat

The last-coordinate swap `swapLastUnit`, the disjoint `(P_{l,2n+1-l}, Q_{2n+1})` double-coset decomposition `GL_{2n+1} = P Q ⊔ P ω Q`, the Grassmannian stabilizer `S_{k,a}`, Appendix A orbit representatives (`oddOrbitRep1`, `oddOrbitRep2`, `OddOrbitIndex`, `oddOrbitRepOfIndex`) and stabilizer subgroups (`oddOrbitStabH1`, `oddOrbitStabP1`, `oddOrbitStabH`, `oddOrbitStabP`), stabilizer transitivity on the symplectic quotient fiber (`exists_stabilizer_orbit_fiber`), and exact Levi projections of the closed-orbit stabilizers `P_{n,n+1} ∩ Sp_{2n}` and `P_{n,n} ∩ P(Sp_{2n})`.

**Main declarations**

- `PadicGL.swapLastUnit`, `PadicGL.swapLastUnit_inv`, `PadicGL.stdSpan_map_swapLastUnit`, `PadicGL.mirabolicDoubleCoset_decomp`.
- `PadicGL.grassmannStabilizer`, `PadicGL.grassmannStabilizer_def`, `PadicGL.mem_grassmannStabilizer_iff`.
- `PadicGL.oddOrbitRep1`, `PadicGL.oddOrbitFiberVec`, `PadicGL.oddOrbitRep2`, `PadicGL.OddOrbitIndex`, `PadicGL.oddOrbitRepOfIndex`.
- `PadicGL.oddOrbitStabH1`, `PadicGL.oddOrbitStabP1`, `PadicGL.oddOrbitStabH`, `PadicGL.oddOrbitStabP`, `PadicGL.omega_conj_mirabolic_mem`.
- `PadicGL.exists_stabilizer_orbit_fiber`.
- `PadicGL.siegelStabilizer_leviProj_range`, `PadicGL.evenClosedOrbitStab_leviProj_range`.

**Literature-linked results**

- *theorem, close match* — Disjoint (P_{l, 2n+1-l}, Q_{2n+1}) double-coset decomposition, stabilizer fiber transitivity, and exact Levi projections of closed-orbit symplectic and mirabolic stabilizers. (26 declarations; Heumos & Rallis 1990)

**Sources**: [Heumos & Rallis 1990](https://doi.org/10.2140/pjm.1990.146.247), *Symplectic-Whittaker models for Gl_n*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*


### Rank-4 Smooth Clifford Exact Sequence and Torus Intertwining Formula

`PaperLib.RepresentationTheory.PadicGL.Rank4Clifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/Rank4Clifford.lean) · 6 public theorems · 10 definitions · 895 lines

Under standard Lean axioms, unconditional proof of Dijols--Prasad's rank-4 smooth Clifford exact sequence and $a_t$-intertwining formula (Dijols--Prasad 2019, Prop. 1 & Rem. 2):

1. **Closedness and unimodularity of the rank-4 middle $\mathrm{SL}_2$ and $N$ subgroups**: `PadicGL.isClosed_gl4MiddleSL2`, `PadicGL.isUnimodularGroup_gl4MiddleSL2`, `PadicGL.isClosed_gl4SubgroupNInS`, and `PadicGL.isUnimodularGroup_gl4SubgroupNInS`.
2. **Unconditional rank-4 smooth Clifford exact sequence & $a_t$-intertwining**: `PadicGL.dijolsPrasad_gl4_clifford_exact_of_isSmooth`.

**Main declarations**

- `PadicGL.isClosed_gl4MiddleSL2`, `PadicGL.isUnimodularGroup_gl4MiddleSL2`, `PadicGL.isClosed_gl4SubgroupNInS`, `PadicGL.isUnimodularGroup_gl4SubgroupNInS`
- `PadicGL.dijolsPrasad_gl4_clifford_exact_of_isSmooth`
- `PadicGL.gl4MiddleSL2_nontrivial_witness`

**Literature-linked results**

- *theorem, close match* — Semidirect Klingen mirabolic factorizations, local symplectic transvection sections, and rank-4 smooth Clifford exact sequence and torus intertwining formulas (Rank4Clifford). (6 declarations; Dijols & Prasad 2018)

**Sources**: [Dijols & Prasad 2018](https://doi.org/10.1090/tran/7651), *Symplectic models for unitary groups*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Parabolic-Mirabolic Intersections and Grassmannian Stabilizer Block Structure

`PaperLib.RepresentationTheory.PadicGL.StabilizerBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/StabilizerBlock.lean) · 24 public theorems · 7 definitions · 989 lines

General-rank ($0 \le k \le n$, $0 \le 2a \le k$) algebraic structure for the parabolic-mirabolic intersections `P_{l,2n+1-l} ∩ Q_{2n+1}` and `Q_{2n+1} ∩ ω⁻¹ P_{l,2n+1-l} ω`, the five-block decomposition of the Grassmannian stabilizer `S_{k,a}`, its characteristic-zero $Z$-block parametrization, its Levi subgroup embedding `Sp_{2a} × GL_r × Sp_m ↪ S_{k,a}`, and its quotient action on `Y_{k,a} ⊕ R_{k,a}^\vee`.

**Main declarations**

- `PadicGL.unipotentLastCol_mul_embedUpperLeft_inj`, `PadicGL.mem_twoBlockParabolicFin_inter_mirabolic_iff`, `PadicGL.mem_mirabolic_inter_conj_twoBlockParabolicFin_iff`.
- `PadicGL.grassmannBlockEquiv`, `PadicGL.grassmannStabBlockMat`, `PadicGL.grassmannStabilizer_block_iff`, `PadicGL.grassmannStabilizer_blockZ_charZero_iff`, `PadicGL.grassmannStabilizerLeviHom`, `PadicGL.grassmannStabilizerLeviHom_injective`, `PadicGL.grassmannComplY`, `PadicGL.grassmannComplR`, `PadicGL.grassmannStabilizer_quotient_action`, `PadicGL.exists_grassmannCompl_nontrivial`.

**Literature-linked results**

- *theorem, close match* — Witt-extension transitivity of Sp_{2n} and P(Sp_{2n}), symplectic Grassmannian double-coset decomposition, mirabolic unipotent factorization, and five-block stabilizer Levi structure (StabilizerBlock). (24 declarations; Offen & Sayag 2006)

**Sources**: [Offen & Sayag 2006](https://doi.org/10.1016/j.jnt.2006.10.018), *On unitary representations of GL2n distinguished by the symplectic group*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Third Second-Cell Odd Parabolic Levi Projection ($M_{3,a}$)

`PaperLib.RepresentationTheory.PadicGL.ThirdOrbitLevi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/ThirdOrbitLevi.lean) · 4 public theorems · 1 definitions · 419 lines

Explicit block-triangular Levi model subgroup $M_{3,a}$ inside $M_{l,2n+1-l} = \mathrm{GL}_l(F) \times \mathrm{GL}_{2n+1-l}(F)$ ($1 \le l \le n$, $2a + 1 \le l - 1$) and exact conjugacy identification of the Levi projection $\mathrm{pr}_M(P_{3,a})$ (`oddOrbitStabP` at $i = 2$), together with an explicit nontriviality and properness example over `ℚ`.

**Main declarations**

- `PadicGL.secondCellLeviModel3`, `PadicGL.secondCellLeviModel3_def`, `PadicGL.mem_secondCellLeviModel3_iff`.
- `PadicGL.oddOrbitStabP_two_leviProj_range`.
- `PadicGL.exists_secondCellLeviModel3_nontrivial`.

**Literature-linked results**

- *theorem, close match* — Witt-extension transitivity of Sp_{2n} and P(Sp_{2n}), symplectic Grassmannian double-coset decomposition, mirabolic unipotent factorization, and five-block stabilizer Levi structure (ThirdOrbitLevi). (4 declarations; Offen & Sayag 2006)

**Sources**: [Offen & Sayag 2006](https://doi.org/10.1016/j.jnt.2006.10.018), *On unitary representations of GL2n distinguished by the symplectic group*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Symplectic Grassmannian Orbits, Closed Identity Orbits, and Mirabolic Factorization

`PaperLib.RepresentationTheory.PadicGL.WittOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PadicGL/WittOrbit.lean) · 60 public theorems · 13 definitions · 1,097 lines

Flags: 1 formalization caveat

Witt-extension transitivity for `PadicGL.antiDiagSymplectic` and `PadicGL.symplecticMirabolic`, closedness of the identity double cosets `P_{l,2n+1-l} · Sp_{2n}` in `GL_{2n+1}` and `P_{n,n} · P(Sp_{2n})` in `GL_{2n}`, the symplectic Grassmannian orbit classification `GL_{2n} = ⨆_{a ≤ k/2} P_{k,2n-k} w_{k,a} Sp_{2n}`, and the last-column unipotent shear factorization of the mirabolic subgroup `Q_{m+1}`.

**Main declarations**

- `PadicGL.stdSpan`, `PadicGL.stdSpan_def`, `PadicGL.mem_stdSpan_iff`, `PadicGL.finrank_stdSpan`.
- `PadicGL.IsTotallyIsotropicAntiDiagSymplectic`, `PadicGL.exists_antiDiagSymplectic_extend`, `PadicGL.exists_antiDiagSymplectic_map_stdSpan_eq`, `PadicGL.exists_symplecticMirabolic_map_stdSpan_eq`.
- `PadicGL.twoBlockParabolicFin`, `PadicGL.mem_twoBlockParabolicFin_iff_map_stdSpan`, `PadicGL.mem_twoBlockParabolic_mul_antiDiagSymplecticOdd_iff`, `PadicGL.isClosed_twoBlockParabolic_mul_antiDiagSymplecticOdd`, `PadicGL.isClosed_quotient_twoBlockParabolic_mul_antiDiagSymplecticOdd`, `PadicGL.mem_twoBlockParabolic_mul_symplecticMirabolic_iff`, `PadicGL.isClosed_twoBlockParabolic_mul_symplecticMirabolic`, `PadicGL.isClosed_quotient_twoBlockParabolic_mul_symplecticMirabolic`.
- `PadicGL.permUnit`, `PadicGL.grassmannPerm`, `PadicGL.grassmannRep`, `PadicGL.grassmannModelSubspace`, `PadicGL.wittGrassmannOrbit_decomp`, `PadicGL.unipotentLastCol`, `PadicGL.unipotentLastCol_mul_embedUpperLeft`, `PadicGL.mirabolicSubgroup_factor`.

**Literature-linked results**

- *theorem, close match* — Witt-extension transitivity of Sp_{2n} and P(Sp_{2n}), symplectic Grassmannian double-coset decomposition, mirabolic unipotent factorization, and five-block stabilizer Levi structure (WittOrbit). (60 declarations; Offen & Sayag 2006)

**Sources**: [Offen & Sayag 2006](https://doi.org/10.1016/j.jnt.2006.10.018), *On unitary representations of GL2n distinguished by the symplectic group*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


