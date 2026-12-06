# GIT

Area `PaperLib.AlgebraicGeometry.GIT` of DeepMind's PaperLib: 11 modules, 790 public theorems, 178 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChamberFan` | 64 | Unconditional Polyhedral Chamber Fans, Rational Ray Generation, and Stratified GIT Openness |
| `ConstructibleStability` | 85 | Constructible Stability, Analytic-to-Zariski Openness, and Separated Orbifold Quotients |
| `GitBranchingCone/DirectSumFlag` | 54 | Direct-Sum Complete Flag Triples, Transverse Sum Bases, and Stabilizer Rigidity |
| `GitBranchingCone/HornFactorization` | 33 | Row Sub-Diagrams, Levi-Trace Horn Inequalities, and Block-Diagonal Face Factorization |
| `GitBranchingCone/LittlewoodRichardson` | 51 | Littlewood–Richardson Semigroups, Pieri & Rank-Two Horn Rules, and Stretched Tableaux |
| `GitBranchingCone/SemigroupCone` | 57 | Additive Semigroup Cones, Admissible Cocharacters, and Hilbert–Veronese Face Separation |
| `HilbertMumford` | 97 | The Hilbert–Mumford Numerical Criterion, Maximal Torus Weights, and Binary Forms |
| `HilbertMumfordKempfNess/HilbertMumfordMoment` | 62 | Toric Hilbert–Mumford Criterion and the Kempf–Ness Moment Map Theorem |
| `LinearizedSection` | 78 | Invertible Sheaf Section Strata, Piecewise-Linear Polarizations, and Polyhedral Ray Positivity |
| `ProjectiveSemistable` | 67 | Projective Semistable Loci, Graded Group Actions, and the Binary Quadric Discriminant |
| `Variation` | 142 | Plücker Weight Pairings, VGIT Wall-Crossing, and Flat-Limit Quadric Nets |

### Unconditional Polyhedral Chamber Fans, Rational Ray Generation, and Stratified GIT Openness

`PaperLib.AlgebraicGeometry.GIT.ChamberFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/ChamberFan.lean) · 64 public theorems · 13 definitions · 1,235 lines

Domain-agnostic Layer 3 theory of polyhedral chamber fans, rational/integral ray generation, and unconditional constructible ray stratifications for formal differences of piecewise-linear torus weights in Geometric Invariant Theory (GIT):

1. **Maximizer chambers and finite polyhedral covers**: `maximizerChamber` and `diffMaximizerChamber` as `PointedCone`s covering the cocharacter space on which `mumfordMaxWeight` and `diffSupportWeight` are cone-linear (`PointedCone.IsLinearOn`).
2. **Unconditional finite ray generation (Minkowski–Weyl and Gordan's lemma)**: halfspace duality (`PointedCone.DualFG`) and finite generation (`PointedCone.FG`) over any linearly ordered field and finite-dimensional space; Gordan finite generation (`AddMonoidHom.fg_nonnegSubmonoid`) of `intDiffMaximizerSubmonoid`; and simultaneous integral ray generation across all linearly ordered field extensions (`ℚ`, `ℝ`, …).
3. **Unconditional admissible polyhedral ray covers**: `diffChamberCones`, finite `Fin N`-indexed covers for `diffSupportWeight` and `mumfordMaxWeight`, and simultaneous integral ray covers valid for every linearly ordered field $K$ and scalar $l \in K$.
4. **Unconditional constructible ray stratifications and Zariski openness**: automatic `IsConstructibleRayStratification` for `pointwiseDiffWeight` on schemes carrying two finite basepoint-free global section families of invertible sheaves, yielding constructibility of torus-stable, torus-semistable, and $G$-weight stable loci and analytic-to-Zariski openness.
5. **Concrete witnesses on `Fin 2 → ℚ` and $\mathbb{P}^1_K$**: a four-chamber rational fan on `Fin 2 → ℚ` with explicit ray generators, distinct chambers, negative membership, unconditional constructibility on $\mathbb{P}^1_K$ for $\mathcal{O}_{\mathbb{P}^1_K}(1)$, and a non-basepoint- free sharpness witness.

**Main declarations**

- `AlgebraicGeometry.maximizerChamber`, `AlgebraicGeometry.diffMaximizerChamber`, `AlgebraicGeometry.exists_mem_diffMaximizerChamber`, `AlgebraicGeometry.isLinearOn_diffMaximizerChamber_diffSupportWeight`
- `AlgebraicGeometry.dualFG_diffMaximizerChamber`, `AlgebraicGeometry.fg_diffMaximizerChamber`, `AlgebraicGeometry.intDiffMaximizerSubmonoid`, `AlgebraicGeometry.fg_intDiffMaximizerSubmonoid`, `AlgebraicGeometry.castIntVec`, `AlgebraicGeometry.castRatVec`, `AlgebraicGeometry.extendIntForm`, `AlgebraicGeometry.extendRatForm`, `AlgebraicGeometry.hull_eq_diffMaximizerChamber_of_closure_eq_intDiffMaximizerSubmonoid`, `AlgebraicGeometry.exists_int_rays_diffMaximizerChamber_of_intForms`, `AlgebraicGeometry.exists_int_rays_diffMaximizerChamber_of_ratForms`
- `AlgebraicGeometry.diffChamberCones`, `AlgebraicGeometry.isAdmissibleRayCover_diffChamberCones`, `AlgebraicGeometry.exists_isAdmissibleRayCover_diffSupportWeight`, `AlgebraicGeometry.exists_fin_isAdmissibleRayCover_diffSupportWeight`, `AlgebraicGeometry.exists_isAdmissibleRayCover_mumfordMaxWeight`, `AlgebraicGeometry.exists_int_isAdmissibleRayCover_diffSupportWeight`
- `AlgebraicGeometry.isConstructibleRayStratification_pointwiseDiffWeight`, `AlgebraicGeometry.isTopConstructible_torusStableLocus_pointwiseDiffWeight`, `AlgebraicGeometry.isTopConstructible_torusSemistableLocus_pointwiseDiffWeight`, `AlgebraicGeometry.isTopConstructible_pointwiseDiffWeight_groupStableLocus`, `AlgebraicGeometry.isOpen_zariski_pointwiseDiffWeight_groupStableLocus`
- `AlgebraicGeometry.twoDimCoordForms`, `AlgebraicGeometry.twoDimSignForms`, `AlgebraicGeometry.diffMaximizerChamber_twoDim_zero_one_eq_hull`, `AlgebraicGeometry.diffMaximizerChamber_twoDim_one_zero_eq_hull`, `AlgebraicGeometry.isAdmissibleRayCover_twoDim`, `AlgebraicGeometry.isTopConstructible_torusStableLocus_p1TwistingOne_diff`, `AlgebraicGeometry.not_isBasepointFreeFamily_p1TwistingOneSection_const_zero`

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Dolgachev & Hu 1998](https://doi.org/10.1007/bf02698859), *Variation of geometric invariant theory quotients*; [Thaddeus 1996](https://doi.org/10.1090/s0894-0347-96-00204-4), *Geometric invariant theory and flips*; [Hu & Keel 2000](https://doi.org/10.1307/mmj/1030132722), *Mori dream spaces and GIT.*


### Constructible Stability, Analytic-to-Zariski Openness, and Separated Orbifold Quotients

`PaperLib.AlgebraicGeometry.GIT.ConstructibleStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/ConstructibleStability.lean) · 85 public theorems · 18 definitions · 1,017 lines

This module develops the group-action, constructibility, analytic-refinement, and orbifold-quotient foundations of Geometric Invariant Theory (GIT) on `Mathlib`, `TauCeti`, and `PaperLib.Topology`:

1. **Maximal-torus conjugacy and Chevalley constructibility**: $G$-orbit saturations `MulAction.orbitSaturation` (`PaperLib.MulAction.IsInvariantSet`), group- and torus-weight stability `AlgebraicGeometry.IsGroupWeightStable` / `AlgebraicGeometry.IsTorusWeightStable`, conjugacy reduction to $H_{\mathrm{normal}} \setminus (G \cdot Z_T)$, and Chevalley constructible-image maps `Topology.IsConstructibleImageMap`.
2. **Analytic refinements and Zariski openness**: analytic refinements `Topology.IsAnalyticRefinement` preserving constructible closures, Zariski openness of analytic-open constructible loci, and the affine-line Zariski topology `Topology.affineLineZariskiTopology` on infinite $T_1$ spaces without isolated points.
3. **Orbit specialization-closedness and separated orbifold quotients**: closedness of the orbit relation `MulAction.IsOrbitSpecializationClosed`, finite-stabilizer loci `MulAction.HasFiniteStabilizersOn`, unobstructed deformation vanishing `AlgebraicGeometry.IsUnobstructedDeformationOn`, and separated orbifold quotients `MulAction.IsSeparatedOrbifoldQuotient` / `MulAction.HasSeparatedOrbifoldQuotient` with good-quotient upgrade, orbit homeomorphism $U / G \simeq_t M$, universal continuous descent, local finite-quotient chart injectivity $V_\alpha / \Gamma_\alpha \hookrightarrow M$, finite-group realizations, and $\mathbb{Z}/2\mathbb{Z}$ witnesses on $\mathbb{R}$.

**Main declarations**

- `MulAction.orbitSaturation`, `AlgebraicGeometry.IsGroupWeightStable`, `AlgebraicGeometry.IsTorusWeightStable`, `Topology.IsConstructibleImageMap`, `AlgebraicGeometry.isTopConstructible_preimage_groupStableLocus`.
- `Topology.IsAnalyticRefinement`, `Topology.affineLineZariskiTopology`, `AlgebraicGeometry.isOpen_zariski_groupStableLocus`.
- `MulAction.IsOrbitSpecializationClosed`, `MulAction.HasFiniteStabilizersOn`, `AlgebraicGeometry.IsUnobstructedDeformationOn`, `MulAction.IsSeparatedOrbifoldQuotient`, `MulAction.HasSeparatedOrbifoldQuotient`, `MulAction.localChartQuotientDesc`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Dolgachev & Hu 1998](https://doi.org/10.1007/bf02698859), *Variation of geometric invariant theory quotients*; [Thaddeus 1996](https://doi.org/10.1090/s0894-0347-96-00204-4), *Geometric invariant theory and flips*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Direct-Sum Complete Flag Triples, Transverse Sum Bases, and Stabilizer Rigidity

`PaperLib.AlgebraicGeometry.GIT.GitBranchingCone.DirectSumFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/GitBranchingCone/DirectSumFlag.lean) · 54 public theorems · 17 definitions · 1,366 lines

This module develops endomorphism stabilizer subalgebras for complete flags in `Fin n → K` and direct-sum flag triples in `Fl_e(K^e) × Fl_f(K^f) × Fl_{e+f}(K^e ⊕ K^f)` over any field `K`, proves conjugation equivariance along `GL_e(K) × GL_f(K)`-orbits, constructs the characteristic-free generic transverse sum flag and split contrast flag, proves generic scalar stabilizer rigidity (`finrank = 1`), and derives the Chevalley fiber-dimension identities.

**Main definitions**

- `PaperLib.AlgebraicGeometry.GIT.flagEndStabilizer`: the `K`-subalgebra of `Matrix (Fin n) (Fin n) K` preserving every subspace of a complete flag `F`.
- `PaperLib.AlgebraicGeometry.GIT.flagEndStabilizerStdLinearEquiv`: `K`-linear identification of `flagEndStabilizer K (stdCompleteFlag K n)` with upper-triangular entry functions.
- `PaperLib.AlgebraicGeometry.GIT.flagEndStabilizerSmulAlgEquiv`: `K`-algebra isomorphism induced by conjugation along `GL_n(K)`-action on complete flags.
- `PaperLib.AlgebraicGeometry.GIT.DirectSumFlagTriple`: configuration space of direct-sum complete flag triples in `Fl_e(K^e) × Fl_f(K^f) × Fl_{e+f}((Fin e → K) × (Fin f → K))`.
- `PaperLib.AlgebraicGeometry.GIT.blockDiagLinEquiv`: block-diagonal `K`-linear automorphism of `(Fin e → K) × (Fin f → K)` induced by `g ∈ GL_e(K) × GL_f(K)`.
- `PaperLib.AlgebraicGeometry.GIT.flagTripleEndStabilizer`: endomorphism stabilizer subalgebra in `M_e(K) × M_f(K)` of a direct-sum flag triple `(F₁, F₂, H)`.
- `PaperLib.AlgebraicGeometry.GIT.flagTripleEndStabilizerSmulAlgEquiv`: `GL_e(K) × GL_f(K)` conjugation isomorphism on triple endomorphism stabilizers.
- `PaperLib.AlgebraicGeometry.GIT.splitSumLinearEquiv`, `PaperLib.AlgebraicGeometry.GIT.splitSumBasis`, `PaperLib.AlgebraicGeometry.GIT.splitSumCompleteFlag`: coordinate-splitting equivalence, concatenated block-sum basis, and split block-sum complete flag.
- `PaperLib.AlgebraicGeometry.GIT.flagTripleEndStabilizerSplitSumLinearEquiv`: `K`-linear identification of the split sum triple stabilizer with the product of factor Borel stabilizers.
- `PaperLib.AlgebraicGeometry.GIT.genericSumVecPos`, `PaperLib.AlgebraicGeometry.GIT.genericSumInvMapPos`, `PaperLib.AlgebraicGeometry.GIT.genericSumLinearEquivPos`, `PaperLib.AlgebraicGeometry.GIT.genericSumLinearEquiv`, `PaperLib.AlgebraicGeometry.GIT.genericSumBasis`, `PaperLib.AlgebraicGeometry.GIT.genericSumCompleteFlag`: characteristic-free generic transverse sum basis and complete flag in `(Fin e → K) × (Fin f → K)`.

**Main results**

- `PaperLib.AlgebraicGeometry.GIT.mem_flagEndStabilizer_stdCompleteFlag_iff`, `PaperLib.AlgebraicGeometry.GIT.flagEndStabilizer_stdCompleteFlag_eq_blockTriangularSubalgebra`, `PaperLib.AlgebraicGeometry.GIT.finrank_flagEndStabilizer_stdCompleteFlag`: Borel upper-triangular characterization and dimension `(n + 1).choose 2`.
- `PaperLib.AlgebraicGeometry.GIT.mem_flagEndStabilizer_smul_iff`, `PaperLib.AlgebraicGeometry.GIT.mem_flagTripleEndStabilizer_smul_iff`, `PaperLib.AlgebraicGeometry.GIT.finrank_flagTripleEndStabilizer_smul`: conjugation equivariance and orbit-dimension invariance for `flagTripleEndStabilizer`.
- `PaperLib.AlgebraicGeometry.GIT.mem_flagTripleEndStabilizer_splitSum_iff`, `PaperLib.AlgebraicGeometry.GIT.finrank_flagTripleEndStabilizer_splitSum`: product characterization and dimension `(e + 1).choose 2 + (f + 1).choose 2` of the split sum stabilizer.
- `PaperLib.AlgebraicGeometry.GIT.mem_flagTripleEndStabilizer_genericSum_iff`, `PaperLib.AlgebraicGeometry.GIT.finrank_flagTripleEndStabilizer`, `PaperLib.AlgebraicGeometry.GIT.stabilizer_genericDirectSumFlagTriple_iff`: generic scalar stabilizer rigidity (`finrank = 1`, group stabilizer equal to diagonal scalar `Kˣ`).
- `PaperLib.AlgebraicGeometry.GIT.choose_two_sum_flag_triple_dim_int`, `PaperLib.AlgebraicGeometry.GIT.choose_two_sum_flag_triple_dim_nat`, `PaperLib.AlgebraicGeometry.GIT.exists_directSumFlagTriple_chevalley_bound`: Chevalley fiber-dimension identities equating the generic fiber dimension to `(e - 1) * (f - 1)`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*


### Row Sub-Diagrams, Levi-Trace Horn Inequalities, and Block-Diagonal Face Factorization

`PaperLib.AlgebraicGeometry.GIT.GitBranchingCone.HornFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/GitBranchingCone/HornFactorization.lean) · 33 public theorems · 7 definitions · 1,004 lines

Row sub-diagrams `PaperLib.YoungDiagram.rowSubdiagram` along subsets `I : Finset (Fin n)`, initial Levi index sets `PaperLib.YoungDiagram.initialLeviFinset`, rectangular Horn complement index sets `PaperLib.YoungDiagram.hornComplementFinset`, sub-diagram cardinality and complement identities, the unconditional Levi-trace Horn inequality on `TauCeti.LRTableau`, and the constructive block-diagonal bijection yielding exact Horn-face multiplicity factorization.

**Main definitions**

- `PaperLib.YoungDiagram.rowSubdiagram`, `PaperLib.YoungDiagram.initialLeviFinset`, `PaperLib.YoungDiagram.hornComplementFinset`: row sub-diagrams along index subsets, initial Levi index sets, and rectangular Horn complement index sets.
- `PaperLib.AlgebraicGeometry.GIT.LRTableau.leviFaceTop`, `PaperLib.AlgebraicGeometry.GIT.LRTableau.leviFaceBot`, `PaperLib.AlgebraicGeometry.GIT.LRTableau.leviFaceGlue`, `PaperLib.AlgebraicGeometry.GIT.lrTableauLeviFaceEquiv`: top and bottom Levi-block restrictions, block-diagonal tableau gluing, and the canonical Horn-face equivalence.

**Main results**

- `PaperLib.YoungDiagram.rowSubdiagram_def`, `PaperLib.YoungDiagram.rowLen_rowSubdiagram_of_lt`, `PaperLib.YoungDiagram.rowLen_rowSubdiagram_of_ge`, `PaperLib.YoungDiagram.colLen_zero_rowSubdiagram_le`, `PaperLib.YoungDiagram.card_rowSubdiagram`, `PaperLib.YoungDiagram.rowSubdiagram_mono`: basic API for row sub-diagrams.
- `PaperLib.YoungDiagram.initialLeviFinset_def`, `PaperLib.YoungDiagram.mem_initialLeviFinset_iff`, `PaperLib.YoungDiagram.card_initialLeviFinset`, `PaperLib.YoungDiagram.card_initialLeviFinset_compl`, `PaperLib.YoungDiagram.rowLen_rowSubdiagram_initialLeviFinset`, `PaperLib.YoungDiagram.rowLen_rowSubdiagram_initialLeviFinset_compl`, `PaperLib.YoungDiagram.rowLen_rowSubdiagram_initialLeviFinset_compl_eq`, `PaperLib.YoungDiagram.card_rowSubdiagram_initialLeviFinset`, `PaperLib.YoungDiagram.card_rowSubdiagram_initialLeviFinset_compl`: initial Levi index set row lengths and cardinalities.
- `PaperLib.YoungDiagram.hornComplementFinset_def`, `PaperLib.YoungDiagram.mem_hornComplementFinset_iff`, `PaperLib.YoungDiagram.mem_hornComplementFinset_compl_iff`, `PaperLib.YoungDiagram.card_rowSubdiagram_add_compl`, `PaperLib.YoungDiagram.rowSubdiagram_hornComplementFinset_compl`, `PaperLib.YoungDiagram.rowSubdiagram_hornComplementFinset`: rectangular Horn complement identities and sub-diagram complement relations.
- `PaperLib.AlgebraicGeometry.GIT.sum_range_rowLen_le_of_lrTableau`, `PaperLib.AlgebraicGeometry.GIT.sum_range_rowLen_le_of_natCard_lrTableau_ne_zero`: unconditional Levi-trace Horn inequalities.
- `PaperLib.AlgebraicGeometry.GIT.rowCount_eq_zero_of_leviFace_eq`, `PaperLib.AlgebraicGeometry.GIT.LRTableau.rowCount_leviFaceTop`, `PaperLib.AlgebraicGeometry.GIT.LRTableau.rowCount_leviFaceBot`, `PaperLib.AlgebraicGeometry.GIT.LRTableau.rowCount_leviFaceGlue`, `PaperLib.AlgebraicGeometry.GIT.rowCount_lrTableauLeviFaceEquiv_fst`, `PaperLib.AlgebraicGeometry.GIT.rowCount_lrTableauLeviFaceEquiv_snd`, `PaperLib.AlgebraicGeometry.GIT.rowCount_lrTableauLeviFaceEquiv_symm`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_leviFace_eq_mul`: off-diagonal vanishing, row-count characterization, and exact Horn-face multiplicity factorization.
- `PaperLib.AlgebraicGeometry.GIT.exists_nontrivial_leviFace_factorization`, `PaperLib.AlgebraicGeometry.GIT.hook21_staircase321_strict_leviTrace`: positive `[Nontrivial]` Levi-face factorization and strict Levi-trace separation witnesses.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Horn 1962](https://doi.org/10.2140/pjm.1962.12.225), *Eigenvalues of sums of Hermitian matrices*; [Klyachko 1998](https://doi.org/10.1007/s000290050037), *Stable bundles, representation theory and Hermitian operators*; [Knutson, Tao & Woodward 2003](https://doi.org/10.1090/s0894-0347-03-00441-7), *The honeycomb model of GL_n(ℂ) tensor products II: Puzzles determine facets of the Littlewood–Richardson cone*; [Ressayre 2011](https://doi.org/10.5802/aif.2647), *Geometric Invariant Theory and Generalized Eigenvalue Problem II*; [Belkale 2005](https://doi.org/10.1090/s1056-3911-05-00420-0), *Geometric proofs of Horn and saturation conjectures*


### Littlewood–Richardson Semigroups, Pieri & Rank-Two Horn Rules, and Stretched Tableaux

`PaperLib.AlgebraicGeometry.GIT.GitBranchingCone.LittlewoodRichardson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/GitBranchingCone/LittlewoodRichardson.lean) · 51 public theorems · 9 definitions · 1,055 lines

Rowwise cancellative commutative monoid structure on `YoungDiagram` (scoped under `PaperLib.YoungDiagram`; enable with `open scoped PaperLib.YoungDiagram`), constructive row-count addition and stretching monotonicity of `TauCeti.LRTableau`, Brion–Knop / Zelevinsky Littlewood–Richardson additive submonoids, unconditional Pieri horizontal-strip formulas, exact `GL_2` Horn characterization and saturation, and the stretched staircase `(3, 2, 1) / (2, 1)` multiplicity equivalence of degree `1`.

**Main definitions**

- `PaperLib.YoungDiagram.instDecidableLEYoungDiagram`, `PaperLib.YoungDiagram.instDecidableInterlacedByHorn`, `PaperLib.YoungDiagram.instZero`, `PaperLib.YoungDiagram.instAdd`, `PaperLib.YoungDiagram.instSMulNat`, `PaperLib.YoungDiagram.instAddCancelCommMonoid`: scoped decidability and rowwise cancellative commutative additive monoid structure on `YoungDiagram`.
- `PaperLib.AlgebraicGeometry.GIT.LRTableau.ofRowCountMatrix`, `PaperLib.AlgebraicGeometry.GIT.LRTableau.add`, `PaperLib.AlgebraicGeometry.GIT.LRTableau.nsmul`: constructive row-count synthesis, addition, and stretching of `TauCeti.LRTableau`.
- `PaperLib.YoungDiagram.lrAddSubmonoid`, `PaperLib.YoungDiagram.lrBoundedAddSubmonoid`: Brion–Knop / Zelevinsky Littlewood–Richardson additive submonoids.
- `PaperLib.YoungDiagram.hook21`, `PaperLib.YoungDiagram.staircase321`, `PaperLib.AlgebraicGeometry.GIT.lrTableauStaircaseEquivFin`: hook `(2, 1)`, staircase `(3, 2, 1)`, and the bijection identifying stretched `(3, 2, 1) / (2, 1)` tableaux with `Fin (n + 1)`.

**Main results**

- `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_le_add_right`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_le_add_left`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_add_ne_zero`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_le_nsmul`: Fulton–King–Tollu–Toumazet monotonicity, Littlewood–Richardson semigroup closure, and stretching monotonicity.
- `PaperLib.AlgebraicGeometry.GIT.subsingleton_lrTableau_of_colLen_le_one`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_of_colLen_le_one`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_nsmul_of_colLen_le_one`: Pieri uniqueness, horizontal-strip formula, and stretching invariance.
- `PaperLib.AlgebraicGeometry.GIT.subsingleton_lrTableau_of_colLen_le_two`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_of_colLen_le_two`, `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_nsmul_ne_zero_iff_of_colLen_le_two`: rank-`2` uniqueness, exact Horn multiplicity formula, and unconditional rank-`2` saturation.
- `PaperLib.AlgebraicGeometry.GIT.natCard_lrTableau_nsmul_staircase`, `PaperLib.AlgebraicGeometry.GIT.nontrivial_lrTableau_hook21_staircase321`, `PaperLib.AlgebraicGeometry.GIT.hook21_staircase321_mem_lrBoundedAddSubmonoid`, `PaperLib.AlgebraicGeometry.GIT.hook21_hook21_hook21_notMem_lrBoundedAddSubmonoid`, `PaperLib.YoungDiagram.exists_mem_and_notMem_lrAddSubmonoid`: stretched staircase polynomial `n + 1` and non-vacuity / non-tautology witnesses.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Knutson & Tao 1999](https://doi.org/10.1090/s0894-0347-99-00299-4), *The honeycomb model of GL_n(ℂ) tensor products I: Proof of the saturation conjecture*; [Zelevinsky 1999](https://doi.org/10.1017/9781009701587.010), *Littlewood-Richardson Semigroups*; [Derksen & Weyman 2000](https://doi.org/10.1090/s0894-0347-00-00331-3), *Semi-invariants of quivers and saturation for Littlewood-Richardson coefficients*; [Knutson 2000](https://doi.org/10.1016/s0024-3795(00)00220-2), *The symplectic and algebraic geometry of Horn's problem*; [Belkale & Kumar 2009](https://doi.org/10.1090/s1056-3911-09-00517-7), *Eigencone, saturation and Horn problems for symplectic and odd orthogonal groups*


### Additive Semigroup Cones, Admissible Cocharacters, and Hilbert–Veronese Face Separation

`PaperLib.AlgebraicGeometry.GIT.GitBranchingCone.SemigroupCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/GitBranchingCone/SemigroupCone.lean) · 57 public theorems · 13 definitions · 1,038 lines

Given a polarized algebraic variety or projective scheme with a graded family of invariant section spaces indexed by an additive monoid `Pic`, the nonvanishing degrees form an additive submonoid (the section semigroup) generating a rational pointed cone inside the rationalized Picard space. When a one-parameter subgroup or Schubert-twisted branching linear form has nonpositive (or nonnegative) weights across all invariant sections, intersecting the semigroup cone with the kernel hyperplane cuts out an exposed face generated by the zero-weight submonoid. Combining this exposed face structure with centralizer section restriction, primitive admissible cocharacters, and Veronese polynomial growth bounds yields the algebraic-geometric foundation for determining faces of GIT branching cones and separating non-faces via modal Hilbert–Samuel degree bounds.

**Main definitions**

- `PaperLib.AddSubmonoid.IsSaturated`, `PaperLib.AddSubmonoid.intNonnegSubmonoid`, `PaperLib.AddSubmonoid.intNumericalGapSubmonoid`: saturation under positive natural multiples and canonical `[Nontrivial]` `ℤ` witnesses.
- `PaperLib.PointedCone.zeroWeightSubmonoid`: zero-weight submonoid cut out by a linear functional on `E`.
- `PaperLib.AlgebraicGeometry.sectionSemigroup`, `PaperLib.AlgebraicGeometry.restrictSectionsLinearEquiv`: graded invariant section semigroups in a domain and linear restriction equivalences for centralizer subalgebras.
- `PaperLib.AlgebraicGeometry.IsIndivisibleCochar`, `PaperLib.AlgebraicGeometry.finDotPairing`, `PaperLib.AlgebraicGeometry.IsAdmissibleCochar`, `PaperLib.AlgebraicGeometry.finCharToRat`, `PaperLib.AlgebraicGeometry.finRatDotPairing`, `PaperLib.AlgebraicGeometry.rankTwoRootWeights`, `PaperLib.AlgebraicGeometry.branchingLinearForm`: indivisible and admissible cocharacters, rank-2 root weights, and Schubert-twisted branching linear forms.

**Main results**

- `PaperLib.AddSubmonoid.IsSaturated.top`, `PaperLib.AddSubmonoid.IsSaturated.inf`, `PaperLib.AddSubmonoid.IsSaturated.comap`, `PaperLib.AddSubmonoid.isSaturated_intNonnegSubmonoid`, `PaperLib.AddSubmonoid.not_isSaturated_intNumericalGapSubmonoid`: closure properties and `ℤ` witnesses for additive submonoid saturation.
- `PaperLib.PointedCone.le_latticePoints_semigroupCone`, `PaperLib.AddSubmonoid.isSaturated_iff_latticePoints_semigroupCone_eq`, `PaperLib.PointedCone.isFaceOf_semigroupCone_inf_ker_of_nonpos`, `PaperLib.PointedCone.isFaceOf_semigroupCone_inf_ker_of_nonneg`, `PaperLib.PointedCone.semigroupCone_inf_ker_eq_zeroWeightSubmonoid`: saturation–lattice-point equivalence, exposed faces, and the rational kernel-section identity for `PointedCone.semigroupCone ℚ toRat S ⊓ ker ψ`.
- `PaperLib.AlgebraicGeometry.mem_sectionSemigroup_iff_finrank_pos`, `PaperLib.AlgebraicGeometry.finrank_invSections_eq_of_bijOn`, `PaperLib.AlgebraicGeometry.isHilbertMumfordSemistable_singleton_iff`: section semigroup dimension positivity, restriction dimension equality, and singleton Hilbert–Mumford bridge.
- `PaperLib.AlgebraicGeometry.isIndivisibleCochar_smul_iff`, `PaperLib.AlgebraicGeometry.isIndivisibleCochar_finDotPairing_iff`, `PaperLib.AlgebraicGeometry.isIndivisibleCochar_finTwo_e0`, `PaperLib.AlgebraicGeometry.not_isIndivisibleCochar_finTwo_two_zero`, `PaperLib.AlgebraicGeometry.isAdmissibleCochar_smul_iff`, `PaperLib.AlgebraicGeometry.isAdmissibleCochar_finTwo_ones`, `PaperLib.AlgebraicGeometry.not_isAdmissibleCochar_finTwo_e0`, `PaperLib.AlgebraicGeometry.branchingLinearForm_mul_stabilizer`: Weyl invariance, `TauCeti.IsPrimitive` bridge, rank-2 witnesses, and parabolic stabilizer coset invariance.
- `PaperLib.Polynomial.eq_of_eval_nat_eq`, `PaperLib.Polynomial.degree_le_of_abs_eval_nat_le_pow`, `PaperLib.Polynomial.natDegree_le_of_abs_eval_nat_le_pow`, `PaperLib.Polynomial.not_exists_degree_lt_of_veronese_lower_bound`, `PaperLib.Polynomial.degree_eq_of_veronese_bounds`, `PaperLib.Set.not_subset_of_veronese_hilbert_natDegree_lt`, `PaperLib.PointedCone.not_le_of_veronese_hilbert_natDegree_lt`, `PaperLib.PointedCone.ne_of_veronese_hilbert_natDegree_lt`: polynomial determination, growth degree bounds, Veronese lower bounds, and point-level Veronese Hilbert–Samuel face separation.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Hu & Keel 2000](https://doi.org/10.1307/mmj/1030132722), *Mori dream spaces and GIT.*; [Berenstein & Sjamaar 2000](https://doi.org/10.1090/s0894-0347-00-00327-1), *Coadjoint orbits, moment polytopes, and the Hilbert-Mumford criterion*; [Ressayre 2011](https://doi.org/10.5802/aif.2647), *Geometric Invariant Theory and Generalized Eigenvalue Problem II*; [Dolgachev & Hu 1998](https://doi.org/10.1007/bf02698859), *Variation of geometric invariant theory quotients*


### The Hilbert–Mumford Numerical Criterion, Maximal Torus Weights, and Binary Forms

`PaperLib.AlgebraicGeometry.GIT.HilbertMumford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/HilbertMumford.lean) · 97 public theorems · 13 definitions · 940 lines

This module develops the combinatorial, order-theoretic, and convex-geometric foundations of the Hilbert–Mumford numerical criterion in Geometric Invariant Theory (GIT):

1. **Minimal and maximal support and state weights**: the Hilbert–Mumford minimal numerical weight $\mu(S, \lambda) = \min_{m \in S} \langle m, \lambda \rangle$ and Mumford's dual maximal torus weight $\lambda_{\max}(S, \lambda) = \max_{m \in S} \langle m, \lambda \rangle$ on nonempty finite supports $S \subseteq M$ and nonzero finitely supported state vectors $x : M \to_0 F$.
2. **Numerical stability predicates**: pairing semistability ($\mu \le 0$), stability ($\mu < 0$ on nontrivial cocharacters), strict semistability, instability, and bridges to `AlgebraicGeometry.hilbertMumfordWeight`, `AlgebraicGeometry.IsHilbertMumfordSemistable`, and `AlgebraicGeometry.IsHilbertMumfordStable`.
3. **Sign duality and convexity**: involution identities relating $\mu$ and $\lambda_{\max}$ under negating the weight pairing, scalar extension from integer cocharacter pairings, subadditivity, nonnegative homogeneity, and convexity of $\lambda_{\max}(S, -)$ on the cocharacter module.
4. **Opposite cocharacter pairing and the weighted centroid criterion**: inclusion functoriality, opposite-sign support characterizations along $\pm \lambda$, and sufficient conditions for semistability and stability from $\sum_{m \in S} w(m) \langle m, \lambda \rangle = 0$.
5. **Binary forms on $\mathbb{P}^1$ and quadratic witnesses**: the $\mathrm{SL}_2$ diagonal cocharacter pairing $\langle j, r \rangle_d = (d - 2j) r$ on degree-$d$ binary monomials $X_0^{d - j} X_1^j$, its bridge to `AlgebraicGeometry.binaryFormWeight`, the half-degree criterion, and concrete stable ($X_0^2 + X_1^2$), strictly semistable ($X_0 X_1$), and unstable ($X_0^2$) binary quadratic witnesses ($d = 2$).

**Main declarations**

- `AlgebraicGeometry.mumfordMinWeight`, `AlgebraicGeometry.mumfordMinStateWeight`: the Hilbert–Mumford minimal numerical weight $\mu(S, \lambda)$ and $\mu(x, \lambda)$.
- `AlgebraicGeometry.mumfordMaxWeight`, `AlgebraicGeometry.mumfordStateWeight`: Mumford's dual maximal torus weight $\lambda_{\max}(S, \lambda)$ and $\lambda_{\max}(x, \lambda)$.
- `AlgebraicGeometry.IsPairingSemistable`, `AlgebraicGeometry.IsPairingStable`, `AlgebraicGeometry.IsPairingStrictlySemistable`, `AlgebraicGeometry.IsPairingUnstable`: numerical stability and instability predicates for general pairings, bridged to bilinear pairings via `AlgebraicGeometry.hilbertMumfordWeight_eq_mumfordMaxWeight`, `AlgebraicGeometry.hilbertMumfordWeight_eq_neg_mumfordMinWeight`, `AlgebraicGeometry.isHilbertMumfordSemistable_iff_isPairingSemistable`, and `AlgebraicGeometry.isHilbertMumfordStable_iff_isPairingStable`.
- `AlgebraicGeometry.mumfordMaxWeight_eq_neg_mumfordMinWeight`, `AlgebraicGeometry.convexOn_mumfordMaxWeight`, `AlgebraicGeometry.convexOn_univ_mumfordMaxWeight`: sign duality and convexity on the cocharacter module.
- `AlgebraicGeometry.isPairingSemistable_of_sum_weight_eq_zero`, `AlgebraicGeometry.isPairingStable_of_sum_weight_eq_zero`: the weighted centroid criterion.
- `AlgebraicGeometry.binaryFormPairing`, `AlgebraicGeometry.binaryFormPairing_coe_eq_binaryFormWeight_mul`, `AlgebraicGeometry.isPairingSemistable_binaryFormPairing_iff`, `AlgebraicGeometry.isPairingStable_binaryFormPairing_iff`, `AlgebraicGeometry.stableQuadraticSupport`, `AlgebraicGeometry.stableQuadraticState`, `AlgebraicGeometry.strictlySemistableQuadraticSupport`, `AlgebraicGeometry.unstableQuadraticSupport`: the half-degree criterion and quadratic witnesses.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Berenstein & Sjamaar 2000](https://doi.org/10.1090/s0894-0347-00-00327-1), *Coadjoint orbits, moment polytopes, and the Hilbert-Mumford criterion*


### Toric Hilbert–Mumford Criterion and the Kempf–Ness Moment Map Theorem

`PaperLib.AlgebraicGeometry.GIT.HilbertMumfordKempfNess.HilbertMumfordMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/HilbertMumfordKempfNess/HilbertMumfordMoment.lean) · 62 public theorems · 16 definitions · 1,412 lines

Analytic, algebraic, and symplectic theory of diagonal $(\mathbb{C}^\times)^r$ actions on $\mathbb{C}^n$, bridging the combinatorial Hilbert–Mumford numerical criterion with closedness of orbits and the Kempf–Ness moment map criterion under standard Lean axioms.

**Main declarations**

- `torusAction`, `torusOrbit`, `torusStabilizer`, `weightSupport`, `weightPolytope`, `torusWeightSpace`, `iSup_torusWeightSpace_eq_top`, `torusWeightSpace_iSupIndep`, `torusWeightSpace_isInternal`
- `hilbertMumfordTorusWeight`, `hilbertMumfordTorusWeight_eq_mumfordMinWeight`, `hilbertMumfordTorusWeight_eq_neg_hilbertMumfordWeight`
- `torusNormSq`, `kempfNessPotential`, `torusMomentMap`, `convexOn_kempfNessPotential`, `hasDerivAt_kempfNessPotential_dir`, `kempfNess_normSqCrit_iff_momentZero`, `kempfNess_exists_min_iff_closedOrbit_iff_momentZero`, `kempfNess_momentZero_unique_mod_unitary`
- `torusSemistable_tfae`, `torusSemistable_iff_zeroInWeightPolytope`, `torusStable_tfae`, `torusStable_iff_zeroInInteriorWeightPolytope`
- `witness_scaling1D_stable`, `witness_scaling1D_unstable`, `witness_semistable1D_strict`, `witness_triangle2D_stable`

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Kempf & Ness 1979](https://doi.org/10.1007/bfb0066647), *The length of vectors in representation spaces*; [Berenstein & Sjamaar 2000](https://doi.org/10.1090/s0894-0347-00-00327-1), *Coadjoint orbits, moment polytopes, and the Hilbert-Mumford criterion*


### Invertible Sheaf Section Strata, Piecewise-Linear Polarizations, and Polyhedral Ray Positivity

`PaperLib.AlgebraicGeometry.GIT.LinearizedSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/LinearizedSection.lean) · 78 public theorems · 16 definitions · 1,054 lines

This module develops the scheme-theoretic and polyhedral-convex machinery connecting global sections of invertible $\mathcal{O}_X$-modules, formal difference polarizations, and polyhedral ray positivity in Geometric Invariant Theory (GIT):

1. **Invertible sheaf global section strata and pointwise Mumford weights**: basepoint-free global section families `AlgebraicGeometry.IsBasepointFreeFamily` on `L : X.Modules`, global generation upgrade on `TauCeti.AlgebraicGeometry.InvertibleSheaf X`, finite active supports `AlgebraicGeometry.sectionActiveSupport`, locally closed constructible support strata `AlgebraicGeometry.sectionSupportStratum`, Mumford's pointwise torus weight `AlgebraicGeometry.pointwiseMumfordWeight`, and $\mathcal{O}_{\mathbb{P}^1_K}(1)$ witnesses on `TauCeti.AlgebraicGeometry.projectiveLine K`.
2. **Formal difference weights and joint/product support strata**: difference linear forms `AlgebraicGeometry.diffLinearForm`, locally closed `AlgebraicGeometry.jointSupportStratum` and constructible `AlgebraicGeometry.productSupportStratum`, formal difference support weights `AlgebraicGeometry.diffSupportWeight`, and scheme-level `AlgebraicGeometry.pointwiseDiffWeight`.
3. **Polyhedral cone-linear ray positivity on `PointedCone`**: finite-ray hull characterization `PointedCone.mem_hull_image_finset_iff`, cone-linearity `PointedCone.IsLinearOn` with chamber linearity at common ray maximizers, cone nonnegativity and positivity reductions, and admissible polyhedral ray covers `AlgebraicGeometry.IsAdmissibleRayCover`.
4. **Stratified torus and group stability constructibility and Zariski openness**: constructible ray stratifications `AlgebraicGeometry.IsConstructibleRayStratification`, stratum-union formulas and constructibility of torus-stable and torus-semistable loci (instantiated on $\mathbb{P}^1_K$ and $\mathbb{R}$), and end-to-end Chevalley constructibility and analytic-to-Zariski openness of the group-weight stable locus.

**Main declarations**

- `AlgebraicGeometry.IsBasepointFreeFamily`, `AlgebraicGeometry.sectionActiveSupport`, `AlgebraicGeometry.sectionSupportStratum`, `AlgebraicGeometry.pointwiseMumfordWeight`, `AlgebraicGeometry.p1TwistingOneSection`, `AlgebraicGeometry.p1ChartZeroPoint`.
- `AlgebraicGeometry.diffLinearForm`, `AlgebraicGeometry.jointSupportStratum`, `AlgebraicGeometry.productSupportStratum`, `AlgebraicGeometry.diffSupportWeight`, `AlgebraicGeometry.pointwiseDiffWeight`.
- `PointedCone.mem_hull_image_finset_iff`, `PointedCone.IsLinearOn`, `AlgebraicGeometry.activeRaySet`, `AlgebraicGeometry.IsAdmissibleRayCover`, `AlgebraicGeometry.IsAdmissibleRayCover.forall_pos_iff`, `AlgebraicGeometry.IsAdmissibleRayCover.forall_nonneg_iff`.
- `AlgebraicGeometry.IsConstructibleRayStratification`, `AlgebraicGeometry.isTopConstructible_stratified_groupStableLocus`, `AlgebraicGeometry.isOpen_zariski_stratified_groupStableLocus`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Dolgachev & Hu 1998](https://doi.org/10.1007/bf02698859), *Variation of geometric invariant theory quotients*; [Hu & Keel 2000](https://doi.org/10.1307/mmj/1030132722), *Mori dream spaces and GIT.*; [Thaddeus 1996](https://doi.org/10.1090/s0894-0347-96-00204-4), *Geometric invariant theory and flips*


### Projective Semistable Loci, Graded Group Actions, and the Binary Quadric Discriminant

`PaperLib.AlgebraicGeometry.GIT.ProjectiveSemistable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/ProjectiveSemistable.lean) · 67 public theorems · 18 definitions · 964 lines

Given an `ℕ`-graded commutative ring `𝒜` with underlying ring `A` and `F : Finset A`, this module defines the projective semistable open locus `U^{\mathrm{ss}}_F = ⨆ f ∈ F, D₊(f)` in `Proj 𝒜`, its open immersion, and the complementary Zariski-closed projective nullcone `N_F = V₊(F)`. Building directly on `FixedPoints.subring`, `TauCeti.AffineInvariantQuotient`, and the graded action infrastructure in `PaperLib.AlgebraicGeometry.Stability.HilbertMumford`, we establish:

1. **Graded group actions, semi-invariants, and affine chart quotients**: `Proj.IsUnitSemiInvariant`, bridges `Proj.semistableOpen_le_gitSemistableOpens` and `Proj.semistableOpen_eq_gitSemistableOpens_of_le_radical`, functoriality and semi-invariant pullback invariance for `gradedActionHom` and `projActionIso`, induced monoid actions `Proj.awayMulSemiringAction` on `HomogeneousLocalization.Away 𝒜 f`, and `G`-invariant chart projections via `TauCeti.AffineInvariantQuotient.projection`.
2. **Coordinate projective space `ℙⁿ_R` (`AlgebraicGeometry`)**: `MvProjSpace`, `mvProjToSpec`, diagonal unit scaling `mvDiagScaleGradedHom` / `mvProjDiagMap` / `mvProjDiagIso` over `Spec R`, and `k`-th coordinate-vertex sections `mvProjVertexSection` with quadratic basic-open pullback dichotomy `mvProjVertexSection_preimage_quadricBasicOpen`.
3. **Homogeneous ray points and binary quadric discriminant (`AlgebraicGeometry`)**: `mvProjRayPoint`, `mvProjRayPoint_mem_basicOpen_iff`, `rayCoordSupport`, `binaryQuadricDiscriminant`, `binaryQuadricSemistableOpen`, and the `[0 : 1 : 0]`, `[1 : 0 : 0]`, and `[1 : 0 : 1]` (`(2 : K) ≠ 0`) witnesses on `ℙ²_K`.

**Main declarations**

- `AlgebraicGeometry.Proj.semistableOpen`, `AlgebraicGeometry.Proj.semistableSubscheme`, `AlgebraicGeometry.Proj.semistableInclusion`, `AlgebraicGeometry.Proj.nullcone`, `AlgebraicGeometry.Proj.isClosed_nullcone`, `AlgebraicGeometry.Proj.nullcone_eq_compl_semistableOpen`, `AlgebraicGeometry.Proj.semistableOpen_le_gitSemistableOpens`, `AlgebraicGeometry.Proj.semistableOpen_eq_gitSemistableOpens_of_le_radical`.
- `AlgebraicGeometry.Proj.IsUnitSemiInvariant`, `AlgebraicGeometry.gradedActionHom_one`, `AlgebraicGeometry.gradedActionHom_mul`, `AlgebraicGeometry.projActionIso_one`, `AlgebraicGeometry.projActionIso_mul`, `AlgebraicGeometry.projActionIso_hom_preimage_basicOpen`, `AlgebraicGeometry.projActionIso_hom_preimage_semistableOpen`, `AlgebraicGeometry.projActionIso_hom_preimage_nullcone`, `AlgebraicGeometry.Proj.awayMulSemiringAction`, `AlgebraicGeometry.Proj.away_specComap_projection`.
- `AlgebraicGeometry.MvProjSpace`, `AlgebraicGeometry.mvProjToSpec`, `AlgebraicGeometry.mvDiagScaleGradedHom`, `AlgebraicGeometry.mvProjDiagMap`, `AlgebraicGeometry.mvProjDiagIso`, `AlgebraicGeometry.mvAwayVertexEval`, `AlgebraicGeometry.mvProjVertexSection`, `AlgebraicGeometry.mvProjVertexSection_preimage_quadricBasicOpen`.
- `AlgebraicGeometry.mvProjRayPoint`, `AlgebraicGeometry.mvProjRayPoint_mem_basicOpen_iff`, `AlgebraicGeometry.rayCoordSupport`, `AlgebraicGeometry.binaryQuadricDiscriminant`, `AlgebraicGeometry.binaryQuadricSemistableOpen`, `AlgebraicGeometry.binaryQuadricPoint_mem_semistableOpen_iff`, `AlgebraicGeometry.hyperbolicQuadricPoint_mem_semistableOpen`, `AlgebraicGeometry.doubleRootQuadricPoint_mem_nullcone`, `AlgebraicGeometry.nondegenerateQuadricPoint_mem_semistableOpen`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Plücker Weight Pairings, VGIT Wall-Crossing, and Flat-Limit Quadric Nets

`PaperLib.AlgebraicGeometry.GIT.Variation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/GIT/Variation.lean) · 142 public theorems · 38 definitions · 1,095 lines

This module develops variation of Geometric Invariant Theory (VGIT) for pointed nets of quadrics in $\mathbb{P}^4$ (marked at `AlgebraicGeometry.mvProjVertexSection` $4$ $R$ $4$), together with the flat-limit quadric net under the standard $\mathrm{SL}_5$ cocharacter and its centralizer-torus orbit classification via the $\overline{M}_{0,4}$ cross-ratio on $\mathbb{P}^1$:

1. **Special-linear cocharacters and Plücker weights**: $\Lambda_{\mathrm{SL}_n}$, quadratic monomial weights $w_r(i, j) = r_i + r_j$, rank-$m$ dual Plücker weights $W_r(\iota)$, and the $\mathcal{O}_X(a, b)$ and $\mathcal{O}_X(3, 2)$ pairings on $\mathbb{P}^4$.
2. **Test-curve pairings, flag-adapted bounds, and VGIT wall-crossing**: $(a, b) \mapsto (8a, b)$ and its inverse on $\{p \mid 8 \mid p_1\}$; flag-adapted bounds ($\Sigma(\iota) \le 15$), wall non-stability at $\mathcal{O}_X(3, 2)$, strict semistability at $\iota_0$, and the sign flip $W_\varepsilon(\iota_0) = 3\varepsilon$.
3. **Flat-limit quadric nets on $\mathbb{P}^4_K$ and torus equivariance**: for $c : \mathrm{Fin}\,3 \to K$, the forms $Q_1(c), Q_2(c), Q_3$, homogeneous polynomials $P_1(c), P_2(c), P_3$, locus $V_+(P_1(c), P_2(c), P_3) \subseteq \mathbb{P}^4_K$, centralizer torus in $\mathrm{SL}_5(K)$, linear action on $K^3$, and locus equivariance under `AlgebraicGeometry.mvProjDiagMap`.
4. **Torus normalizability and $\overline{M}_{0,4}$ cross-ratio orbits**: $R(c) = (c_2 c_0, c_1)$, torus-normalizable triples ($\mathbb{Q}$-witnesses), $\mathrm{cr}(c) = (c_2 c_0) / c_1$, normal form $(1, 1, \mathrm{cr}(c))$, $\mathrm{Spec}\,F$-section of `projectiveLine F`, and complete $(F^\times \times F^\times)$-orbit equivalences.

**Main declarations**

- `IsSLCochar`, `slCocharSubgroup`, `quadricMonomialWeightFor`, `pluckerWeightFor`, `oxMonomialWeightFor`, `oxThreeTwoPairing`, `quadricNetTestCurveHom`, `recoverFromTestCurvePairing`, `IsAdaptedPluckerIndex`, `pluckerIndexSum`, `standardSL5Weight`, `standardSL5Cochar`, `pluckerCoordWeight`, `oxThreeTwoMonomialWeight`, `leadingAdaptedPluckerIndex`, `standardSL5RayPairing`, `vgitPerturbedWeight`.
- `flatLimitQ1`, `flatLimitQ2`, `flatLimitQ3`, `flatLimitPolyQ1`, `flatLimitPolyQ2`, `flatLimitPolyQ3`, `flatLimitNetIdeal`, `flatLimitZeroLocus`, `centralizerTorusUnits`, `centralizerTorusDiag`, `centralizerTorusSL5`, `centralizerTorusEnd`, `centralizerTorusProjMap`, `centralizerTorusProjIso`, `centralizerTorusCoeffRep`, `centralizerTorusCoeffMulAction`, `preimage_flatLimitZeroLocus`, `markedPointR`, `IsTorusNormalizable`, `m04CrossRatio`, `flatLimitNormalForm`, `markedCrossRatioSection`, `exists_torus_eq_iff_m04CrossRatio_eq`, `exists_torus_eq_iff_markedCrossRatioSection_eq`, `orbit_eq_orbit_iff_m04CrossRatio_eq`, `orbit_eq_orbit_iff_markedCrossRatioSection_eq`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Dolgachev & Hu 1998](https://doi.org/10.1007/bf02698859), *Variation of geometric invariant theory quotients*; [Thaddeus 1996](https://doi.org/10.1090/s0894-0347-96-00204-4), *Geometric invariant theory and flips*; [Ballard, Favero & Katzarkov 2016](https://doi.org/10.1515/crelle-2015-0096), *Variation of geometric invariant theory quotients and derived categories*


