# Shimura Variety

Area `PaperLib.AlgebraicGeometry.ShimuraVariety` of DeepMind's PaperLib: 16 modules, 719 public theorems, 203 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChenevierHarrisBrauerDescent/ChebotarevUniquenessRACSDC` | 35 | Chebotarev-Density Uniqueness and Virtual-to-True Root Extraction |
| `ChenevierHarrisBrauerDescent/ConjugateSelfDual` | 34 | Conjugate Self-Duality and the Bellaïche–Chenevier Sign Dichotomy |
| `ChenevierHarrisBrauerDescent/RACSDCGaloisConstruction` | 20 | Cyclic/Solvable Descent, Artin–Brauer Induction, and RACSDC Galois Closure |
| `ChenevierHarrisBrauerDescent/TaylorPseudorepGlue` | 23 | Taylor--Rouquier Pseudotrace Reconstruction and Congruence-Limit Gluing |
| `HigherTheta/CycleDetection` | 24 | Multi-Leg Corank Excess Cycles, Chow 0-Cycle Degree, and Numerical Cycle Detection |
| `HigherTheta/CycleModularity` | 51 | Borcherds–Zhang Weak-to-Strong Cycle Modularity and Cohomological Descent |
| `HigherTheta/FiniteWeilTheta` | 61 | Finite Weil Fourier Transform, Discrete Poisson Summation, and Higher Theta Modularity |
| `HigherTheta/HermitianSiegel` | 68 | Sesquilinear Tuple Gram Matrices, Hermitian Congruence, and Unitary Siegel Parabolic Generators |
| `KottwitzIsogenyFixedPointSum/LefschetzOrbitalAssembly` | 36 | Lefschetz Trace Formula Building Blocks: Minuscule Test Functions and Twisted Orbital Integrals |
| `KottwitzIsogenyFixedPointSum/PelIsogenyTriple` | 42 | Kottwitz PEL $\mathbb{F}_{q^r}$-Isogeny-Class Triples, Frobenius Norms, and $\kappa_G$ |
| `LocalSystem/HeckeCorrespondenceAction` | 61 | Hecke Correspondence Algebra Actions, Smooth Direct Limits, and Poincare Duality |
| `LocalSystem/HighestWeightParam` | 92 | Highest Weights and Regular Algebraic Cohomological Parameters |
| `StabilizedShimuraTraceVirtual/Examples` | 8 | Concrete Spectral-Matching Examples and Sharpness Counterexample |
| `StabilizedShimuraTraceVirtual/IsotypicVirtualRep` | 55 | Spectral Uniqueness, Virtual Eigenvalue Spectra, and Isotypic Trace Isolation |
| `StabilizedShimuraTraceVirtual/KottwitzBaseChange` | 92 | Kottwitz Base-Change Transfer and Spherical Hecke Algebra Identities |
| `StabilizedShimuraTraceVirtual/TraceFormulaMatching` | 17 | Algebraic Spectral-Matching Criterion and Isotypic Frobenius Recovery |

### Chebotarev-Density Uniqueness and Virtual-to-True Root Extraction

`PaperLib.AlgebraicGeometry.ShimuraVariety.ChenevierHarrisBrauerDescent.ChebotarevUniquenessRACSDC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/ChenevierHarrisBrauerDescent/ChebotarevUniquenessRACSDC.lean) · 35 public theorems · 6 definitions · 1,499 lines

Establishes: (1) the reverse characteristic polynomial $\det(1 - T u)$ (`revCharpoly`) with exactness, idempotent, and Jordan--Hölder factorization APIs; (2) characteristic-zero virtual-to-true $a$-th root extraction at the algebra and continuous-representation levels; (3) Chebotarev-density uniqueness and irreducibility diagnostics; and (4) instantiated witnesses plus the sharp Klein four-group counterexample. Proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`revCharpoly`, `revCharpoly_coeff_zero`, `revCharpoly_eval_zero`, `revCharpoly_ne_zero`, `revCharpoly_coeff_one`, `revCharpoly_eq_of_linearEquiv`, `revCharpoly_zero`, `revCharpoly_one`, `charpoly_eq_mul_of_exact`, `revCharpoly_eq_mul_of_exact`, `revCharpoly_prodMap`, `trace_sub_eq_mul_of_revCharpoly_eq_mul_pow`, `revCharpoly_of_isIdempotentElem`, `trace_of_isIdempotentElem`, `revCharpoly_rankOne_idempotent`, `revCharpoly_rankOne_idempotent_of_trace_eq_one`, `eq_of_pow_eq_pow_of_eval_zero_eq`, `revCharpoly_lsmul_congr`, `revCharpoly_lsmul_prod`, `revCharpoly_pi`, `revCharpoly_submodule_mul_quotient`, `revCharpoly_eq_prod_compositionSeries`, `revCharpoly_eq_prod_jordanHolderMultiplicity`, `jordanHolderMultiplicity_le_and_dvd_of_revCharpoly_root`, `virtual_to_true_root_extraction`, `virtual_to_true_root_extraction_of_subsingleton_neg`, `isModuleTopology_submodule_of_finiteDimensional`, `continuousRepSubrepresentation`, `continuousRepSubrepresentation_apply`, `continuousRepPi`, `continuousRepPi_apply`, `chebotarev_uniqueness_of_dense_trace`, `chebotarev_uniqueness_continuousIso_of_dense_trace`, `chebotarev_uniqueness_of_dense_revCharpoly`, `chebotarev_uniqueness_of_dense_charpoly`, `exists_unique_continuous_semisimple_root`, `isSimple_of_semisimple_finrank_end_eq_one`, `isIrreducible_of_irreducible_charpoly`

**Literature-linked results**

- *theorem, close match* — Jordan-Holder multiplicativity of det(1 - T u), Brauer-Nesbitt/Chebotarev uniqueness from dense trace loci, and virtual-to-true root extraction. (7 declarations; Bellaïche & Chenevier 2009; Serre 1997; Shin 2011)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bellaïche & Chenevier 2009](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Serre 1997](https://doi.org/10.1201/9781439863862), *Abelian l-Adic Representations and Elliptic Curves*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*


### Conjugate Self-Duality and the Bellaïche–Chenevier Sign Dichotomy

`PaperLib.AlgebraicGeometry.ShimuraVariety.ChenevierHarrisBrauerDescent.ConjugateSelfDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/ChenevierHarrisBrauerDescent/ConjugateSelfDual.lean) · 34 public theorems · 18 definitions · 1,255 lines

Flags: 1 formalization caveat

Conjugate self-duality for linear and jointly continuous representations with respect to a group automorphism `c : G ≃* G` and multiplier character `μ : G →* kˣ`, reciprocal characteristic polynomial identities, Brauer–Nesbitt descent from dense subsets, and the Bellaïche–Chenevier pairing uniqueness and sign dichotomy.

**Public declarations** (extracted from source; the module docstring lists none)

`conjugateRep`, `conjugateRep_apply`, `conjugateRep_apply_apply`, `conjugateRep_refl`, `conjugateRep_comp`, `continuousConjugateRep`, `toRepresentation_continuousConjugateRep`, `continuousConjugateRep_apply`, `trace_conjugateRep`, `charpoly_conjugateRep`, `IsConjugateSelfDual`, `isConjugateSelfDual_iff`, `IsConjugateSelfDualPairing`, `isConjugateSelfDualPairing_iff`, `reciprocalScale`, `coeff_reciprocalScale`, `coeff_natDegree_reciprocalScale`, `reciprocalCharpoly`, `coeff_reciprocalCharpoly`, `natDegree_reciprocalCharpoly`, `monic_reciprocalCharpoly`, `coeff_natDegree_sub_one_reciprocalCharpoly`, `trace_dualMap`, `charpoly_dualMap`, `trace_charTwist_dual`, `charpoly_charTwist_dual`, `trace_eq_of_charpoly_eq`, `continuous_trace`, `isConjugateSelfDual_of_dense_trace_of_continuous_trace`, `isConjugateSelfDual_of_dense_trace`, `isConjugateSelfDual_of_dense_charpoly_of_continuous_trace`, `isConjugateSelfDual_of_dense_charpoly`, `isConjugateSelfDual_iff_exists_pairing`, `exists_unique_smul_of_isConjugateSelfDualPairing`, `twistedTransposePairing`, `twistedTransposePairing_apply`, `isConjugateSelfDualPairing_twistedTransposePairing`, `pow_finrank_eq_det_of_twistedTranspose_eq`, `bellaicheChenevier_sign_dichotomy`, `bellaicheChenevier_sign_in_pm_one` …

**Literature-linked results**

- *theorem, close match* — Dense-trace descent of conjugate self-duality and the Bellaiche-Chenevier +/-1 sign dichotomy for irreducible conjugate self-dual representations. (6 declarations; Bellaïche & Chenevier 2009; Shin 2011; Curtis & Reiner 1981)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bellaïche & Chenevier 2009](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*


### Cyclic/Solvable Descent, Artin–Brauer Induction, and RACSDC Galois Closure

`PaperLib.AlgebraicGeometry.ShimuraVariety.ChenevierHarrisBrauerDescent.RACSDCGaloisConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/ChenevierHarrisBrauerDescent/RACSDCGaloisConstruction.lean) · 20 public theorems · 14 definitions · 1,498 lines

Proves cyclic and solvable tower Galois descent, twist classification and inert pinning, Artin's induction theorem, finite-index induced continuous representations with Frobenius trace and semisimplicity, Artin/Brauer base-change descent, and master RACSDC Galois closure theorems with instantiated witnesses under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`HasCyclicCosetDecomp`, `hasCyclicCosetDecomp_iff`, `exists_cyclicDescentRep`, `exists_cyclicDescentContinuousRep`, `isEmpty_equiv_charTwist_of_ne_on_quotient`, `cyclicDescent_extensions_equiv_chars`, `cyclicDescent_unique_twist_of_dense_trace`, `cyclicDescent_pin_twist_of_inert_trace`, `exists_solvableTowerDescentRep`, `indTrivChar`, `card_mul_indTrivChar`, `artin_induction_trivial_char`, `indRep`, `indRep_apply`, `indContinuousRep`, `indContinuousRep_apply`, `trace_indRep`, `isSemisimple_indRep`, `indChar`, `indChar_one`, `brauer_baseChange_descent`, `artin_baseChange_descent`, `racsdc_galois_closure_of_artin_baseChange`, `racsdc_galois_closure_of_congruence_limit`, `racsdc_galois_closure_tateTwist`

**Literature-linked results**

- *theorem, close match* — Cyclic and solvable tower descent, Artin's induction theorem, Brauer/Artin base-change descent via pseudorepresentations, and RACSDC Galois closure. (10 declarations; Serre 1977; Bellaïche & Chenevier 2009; Taylor 1991; Shin 2011)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Bellaïche & Chenevier 2009](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*


### Taylor--Rouquier Pseudotrace Reconstruction and Congruence-Limit Gluing

`PaperLib.AlgebraicGeometry.ShimuraVariety.ChenevierHarrisBrauerDescent.TaylorPseudorepGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/ChenevierHarrisBrauerDescent/TaylorPseudorepGlue.lean) · 23 public theorems · 18 definitions · 1,451 lines

Develops representation constructors, formal characteristic polynomials, trace-kernel quotients, and monoid-algebra pushforwards for `PolynomialLaw.TaylorRouquierPseudotrace`, proves the Taylor--Rouquier--Chenevier reconstruction theorem over an algebraically closed field of characteristic `0` with automatic continuity, and establishes the congruence-limit reconstruction theorem for `ϖ`-adically complete rings under standard Lean axioms.

**Main definitions**

- `pseudotraceComap`, `pseudotraceOfMatrixAlgHom`, `pseudotraceOfRepresentation`, `mapMonoidAlgebraPseudotrace`: pullback, representation constructors, and pushforward for `PolynomialLaw.TaylorRouquierPseudotrace`.
- `pseudotraceCharpoly`: formal characteristic polynomial of an algebra element under a degree-`n` pseudotrace over a field.
- `IsNondegeneratePseudotrace`, `pseudotraceKer`, `pseudotraceQuotient`: nondegeneracy, trace kernel, and nondegenerate quotient of a Taylor--Rouquier pseudotrace.

**Main results**

- `aeval_pseudotraceCharpoly_eq_zero`: Cayley--Hamilton identity for nondegenerate pseudotraces in characteristic `0`.
- `taylor_reconstruction`: Taylor--Rouquier--Chenevier reconstruction over an algebraically closed field of characteristic `0`.
- `taylor_reconstruction_continuous`: automatic continuity of reconstruction for topological group algebras.
- `taylor_congruence_limit` and `taylor_congruence_limit_reconstruction`: uniform `ϖ`-adic limit and continuous semisimple reconstruction of compatible congruence families.

**Literature-linked results**

- *theorem, close match* — Cayley-Hamilton identity for Taylor-Rouquier pseudotraces, Taylor-Rouquier-Chenevier semisimple reconstruction, and adic congruence-limit gluing. (8 declarations; Chenevier 2014; Taylor 1991; Rouquier 1996)

**Sources**: [Curtis & Reiner 1981](https://openalex.org/W120124575), *Methods of Representation Theory*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*; [Rouquier 1996](https://doi.org/10.1006/jabr.1996.0083), *Caractérisation des caractères et Pseudo-caractères*


### Multi-Leg Corank Excess Cycles, Chow 0-Cycle Degree, and Numerical Cycle Detection

`PaperLib.AlgebraicGeometry.ShimuraVariety.HigherTheta.CycleDetection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/HigherTheta/CycleDetection.lean) · 24 public theorems · 6 definitions · 474 lines

This module develops the geometric and intersection-theoretic companions to the Borcherds–Zhang weak-to-strong modularity theorem (`PaperLib.AlgebraicGeometry.ShimuraVariety.HigherTheta.CycleModularity`):

1. **Multi-leg corank excess virtual cycles**: `PaperLib.AlgebraicGeometry.HigherTheta.corankExcessFactor` ($\varepsilon_r(\xi, c) := \prod_{k = 0}^{r - 1} \xi_k^c$) and `PaperLib.AlgebraicGeometry.HigherTheta.virtualHigherSpecialCycle` ($Z_r^{\mathrm{vir}}(\xi, c, z) := \varepsilon_r(\xi, c) \cdot z$), together with corank-$0$ and $0$-leg normalizations, Klingen–Siegel corank additivity, and specialization of Fulton's subset-indexed `ExcessIntersection.excessVirtualClass`.
2. **Rationalized Chow $0$-cycle pushforward and degree compatibility**: base-changed $0$-cycle pushforward `PaperLib.AlgebraicGeometry.HigherTheta.ratZeroCyclesPushforward` and degree `PaperLib.AlgebraicGeometry.HigherTheta.ratZeroCyclesDegree` over a field $k$, satisfying $\deg_{k, Y, \mathbb{Q}} \circ f_{*, \mathbb{Q}} = \deg_{k, X, \mathbb{Q}}$ and preserving scalar modularity of $0$-cycle generating series.
3. **Numerical-quotient and Picard–curve intersection modularity detection**: point separation of `PaperLib.AlgebraicGeometry.HigherTheta.ratNumericalEval` on $\mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{LeftNumericalQuotient}(b)$, equivalence between strong $A$-modularity in $\mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{LeftNumericalQuotient}(b)$ and scalar modularity of all pairing series (`PaperLib.AlgebraicGeometry.HigherTheta.isStronglyModular_ratNumerical_iff`), and specialization to families of proper regular integral curves on a scheme $X$ (`PaperLib.AlgebraicGeometry.HigherTheta.isStronglyModular_curveFamily_iff`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.HigherTheta.corankExcessFactor`, `PaperLib.AlgebraicGeometry.HigherTheta.virtualHigherSpecialCycle`: $r$-leg corank-$c$ excess multipliers and virtual higher special cycles.
- `PaperLib.AlgebraicGeometry.HigherTheta.ratZeroCyclesDegree`, `PaperLib.AlgebraicGeometry.HigherTheta.ratZeroCyclesPushforward`: rationalized Chow $0$-cycle degree and pushforward homomorphisms over a field $k$.
- `PaperLib.AlgebraicGeometry.HigherTheta.ratNumericalEval`, `PaperLib.AlgebraicGeometry.HigherTheta.ratNumericalSeries`: evaluation functionals and rationalized numerical quotient generating series attached to an integral bilinear pairing.

**Main results**

- `PaperLib.AlgebraicGeometry.HigherTheta.corankExcessFactor_add`, `PaperLib.AlgebraicGeometry.HigherTheta.virtualHigherSpecialCycle_add`, `PaperLib.AlgebraicGeometry.HigherTheta.excessVirtualClass_corank_factorized`, `PaperLib.AlgebraicGeometry.HigherTheta.excessVirtualClass_corank_zero_transverse`: Klingen–Siegel corank additivity and Fulton excess specialization.
- `PaperLib.AlgebraicGeometry.HigherTheta.ratZeroCyclesDegree_comp_pushforward`, `PaperLib.AlgebraicGeometry.HigherTheta.IsStronglyModular.ratZeroCyclesDegree_mem`, `PaperLib.AlgebraicGeometry.HigherTheta.IsStronglyModular.ratZeroCyclesDegree_pushforward_mem`: pushforward invariance of rationalized Chow $0$-cycle degree and scalar modularity preservation.
- `PaperLib.AlgebraicGeometry.HigherTheta.isSeparatingDualSet_ratNumericalEval`, `PaperLib.AlgebraicGeometry.HigherTheta.isStronglyModular_ratNumerical_iff`, `PaperLib.AlgebraicGeometry.HigherTheta.isStronglyModular_curveFamily_iff`: point separation and modularity criteria on rationalized numerical quotients and Picard–curve intersection pairings.

**Literature-linked results**

- *theorem, close match* — Proves factorization of excess virtual special cycles into transverse lower-rank cycles twisted by exterior powers of tautological excess bundles. (10 declarations; Kudla & Millson 1990)
- *theorem, close match* — Establishes modularity detection for curve-family and numerical 0-cycle generating series via separating dual intersection functionals. (14 declarations; Borcherds 1999)

**Sources**: [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Kudla & Millson 1990](https://doi.org/10.1007/bf02699880), *Intersection numbers of cycles on locally symmetric spaces and Fourier coefficients of holomorphic modular forms in several complex variables*; [Borcherds 1999](https://doi.org/10.1215/s0012-7094-99-09710-7), *The Gross-Kohnen-Zagier theorem in higher dimensions*


### Borcherds–Zhang Weak-to-Strong Cycle Modularity and Cohomological Descent

`PaperLib.AlgebraicGeometry.ShimuraVariety.HigherTheta.CycleModularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/HigherTheta/CycleModularity.lean) · 51 public theorems · 11 definitions · 849 lines

This module formalizes the linear-algebraic weak-to-strong cycle modularity machinery underlying the modularity theorems of Borcherds, Wei Zhang, Yuan–Zhang–Zhang, and Feng–Yun–Zhang, together with formal Fourier annihilator vanishing, cohomological cycle-class descent, and sharpness witnesses. (Multi-leg corank excess virtual cycles, rationalized Chow $0$-cycle degree functoriality, and numerical/curve-intersection detection live in the companion module `PaperLib.AlgebraicGeometry.ShimuraVariety.HigherTheta.CycleDetection`.)

**Main definitions**

- `PaperLib.AlgebraicGeometry.HigherTheta.coeffTensorEval`, `PaperLib.AlgebraicGeometry.HigherTheta.IsStronglyModular`, `PaperLib.AlgebraicGeometry.HigherTheta.stronglyModularSubmodule`: coefficient tensor evaluation $(A \otimes_R W) \to_R (\mathcal{I} \to W)$ and strong $A$-modularity.
- `PaperLib.AlgebraicGeometry.HigherTheta.IsSeparatingDualSet`, `PaperLib.AlgebraicGeometry.HigherTheta.IsWeaklyModular`, `PaperLib.AlgebraicGeometry.HigherTheta.weaklyModularSubmodule`: point-separating dual families and weak $(A, \Lambda)$-modularity.
- `PaperLib.AlgebraicGeometry.HigherTheta.affineLinearRatSubmodule`, `PaperLib.AlgebraicGeometry.HigherTheta.prodCoordDualSet`, `PaperLib.AlgebraicGeometry.HigherTheta.affineLinearPosSeries`, `PaperLib.AlgebraicGeometry.HigherTheta.quadraticNegSeries`, `PaperLib.AlgebraicGeometry.HigherTheta.constRatSubmodule`: explicit rational sequence subspaces and positive/negative witness series.

**Main results**

- `PaperLib.AlgebraicGeometry.HigherTheta.isStronglyModular_iff_exists_fin_sum`, `PaperLib.AlgebraicGeometry.HigherTheta.finsupp_sum_eq_zero_of_isWeaklyModular`: finite tensor expansion and Fourier annihilator vanishing.
- `PaperLib.AlgebraicGeometry.HigherTheta.exists_eval_dual_basis`, `PaperLib.AlgebraicGeometry.HigherTheta.isStronglyModular_iff_isWeaklyModular`, `PaperLib.AlgebraicGeometry.HigherTheta.exists_eval_expansion_of_isWeaklyModular`, `PaperLib.AlgebraicGeometry.HigherTheta.finiteDimensional_span_range_of_isWeaklyModular`, `PaperLib.AlgebraicGeometry.HigherTheta.finrank_span_range_le_of_isWeaklyModular`, `PaperLib.AlgebraicGeometry.HigherTheta.isStronglyModular_iff_cohomological_isWeaklyModular`: Borcherds–Zhang modularity theorem, cycle span finiteness, and cohomological descent.
- `PaperLib.AlgebraicGeometry.HigherTheta.exists_isStronglyModular_and_not_isStronglyModular`, `PaperLib.AlgebraicGeometry.HigherTheta.not_isStronglyModular_finsuppSingle`, `PaperLib.AlgebraicGeometry.HigherTheta.not_isStronglyModular_fst_pair`: explicit witnesses and sharpness counterexamples for both Borcherds–Zhang hypotheses.

**Literature-linked results**

- *theorem, close match* — Proves Borcherds' modularity theorem equating weak modularity against a separating dual family with strong modularity whenever the target module (or coefficient span) is finite-dimensional, along with infinite-dimensional counterexamples. (52 declarations; Borcherds 1999)

**Sources**: [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Borcherds 1999](https://doi.org/10.1215/s0012-7094-99-09710-7), *The Gross-Kohnen-Zagier theorem in higher dimensions*


### Finite Weil Fourier Transform, Discrete Poisson Summation, and Higher Theta Modularity

`PaperLib.AlgebraicGeometry.ShimuraVariety.HigherTheta.FiniteWeilTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/HigherTheta/FiniteWeilTheta.lean) · 61 public theorems · 8 definitions · 1,021 lines

This module develops the discrete Weil Fourier transform, general subgroup Poisson summation, Fourier inversion, Plancherel unitarity, higher-genus Levi–Weyl contragredient intertwining (via `PaperLib.Matrix.tupleAction` and `Matrix.GeneralLinearGroup.inverseTranspose`), unipotent quadratic matrix trace laws, and simultaneous Siegel modular invariance of higher theta functionals on `TauCeti.FiniteBilinearModule` and `TauCeti.FiniteQuadraticModule`.

**Main definitions**

- `PaperLib.FiniteBilinearModule.weilFourier` and `PaperLib.FiniteBilinearModule.subgroupTheta`: the discrete Weil Fourier transform $\mathcal{F}_A$ and subgroup theta functional $\Theta_{A, H}$.
- `PaperLib.FiniteBilinearModule.coordPrecomp`: Levi right precomposition $R_g$ via `PaperLib.Matrix.tupleAction`.
- `PaperLib.FiniteQuadraticModule.quadMatrixTrace` and `PaperLib.FiniteQuadraticModule.siegelUnipotentOp`: the quadratic matrix trace $\mathrm{qtr}_{A, m}(B, x)$ and Siegel unipotent Weil operator $U_{A, m}(B)$.
- `PaperLib.FiniteQuadraticModule.hyperbolicKleinFour` and `PaperLib.FiniteQuadraticModule.hyperbolicKleinFourLagrangian`: domain-authentic `[Nontrivial]` witnesses on $(\mathbb{Z}/2\mathbb{Z})^2$.

**Main results**

- `PaperLib.AddSubgroup.tupleAction_mem_pi_univ`: stability of $H^\iota$ under `PaperLib.Matrix.tupleAction`.
- `PaperLib.FiniteBilinearModule.finsum_expCircle_pairing_subgroup`, `PaperLib.FiniteBilinearModule.subgroupTheta_weilFourier`, and `PaperLib.FiniteBilinearModule.subgroupTheta_weilFourier_of_isLagrangian`: subgroup character orthogonality, general discrete Poisson summation, and its Lagrangian specialization.
- `PaperLib.FiniteBilinearModule.IsNondegenerate.weilFourier_weilFourier`, `PaperLib.FiniteBilinearModule.IsNondegenerate.finsum_weilFourier_mul_conj`, and `PaperLib.FiniteBilinearModule.Isometry.weilFourier_comp`: Fourier inversion, Plancherel identity, and isometry equivariance.
- `PaperLib.FiniteBilinearModule.coordinatePower_pairing_tupleAction`, `PaperLib.FiniteBilinearModule.weilFourier_coordPrecomp`, `PaperLib.FiniteBilinearModule.orthogonalComplement_coordinatePower_pi_univ`, `PaperLib.FiniteBilinearModule.isLagrangian_coordinatePower_pi_univ_iff`, `PaperLib.FiniteBilinearModule.subgroupTheta_coordPrecomp`, and `PaperLib.FiniteBilinearModule.subgroupTheta_coordinatePower_weilFourier_of_isLagrangian`: higher-genus pairing adjointness, Levi contragredient intertwining, dual uniform coordinate subgroups, and higher-genus theta invariance.
- `PaperLib.FiniteQuadraticModule.quadMatrixTrace_add_right`, `PaperLib.FiniteQuadraticModule.quadMatrixTrace_tupleAction`, `PaperLib.FiniteQuadraticModule.coordPrecomp_comp_siegelUnipotentOp`, and `PaperLib.FiniteQuadraticModule.subgroupTheta_siegel_of_isLagrangian`: polarization, congruence, Levi–unipotent intertwining, and simultaneous Siegel theta modularity.

**Literature-linked results**

- *theorem, close match* — Proves finite Poisson summation, Plancherel inversion, Weil-Fourier eigenfunction invariance of Lagrangian subgroup theta indicators, Siegel parabolic invariance on finite quadratic modules, and hyperbolic Klein-four witnesses. (61 declarations; Weil 1964)

**Sources**: [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Sesquilinear Tuple Gram Matrices, Hermitian Congruence, and Unitary Siegel Parabolic Generators

`PaperLib.AlgebraicGeometry.ShimuraVariety.HigherTheta.HermitianSiegel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/HigherTheta/HermitianSiegel.lean) · 68 public theorems · 9 definitions · 891 lines

This module develops the algebraic calculus of sesquilinear tuple Gram matrices, right linear frame transformations, Hermitian congruence automorphisms on `selfAdjoint (Matrix m m R)`, split skew-unitary block matrices over `m ⊕ m`, and the Siegel Levi, unipotent, trace-pairing adjointness, and Bruhat inversion relations over commutative rings with involution.

**Main definitions**

- `PaperLib.LinearMap.tupleGram`: entrywise tuple Gram matrix `Matrix.of fun i j ↦ B (x i) (x j)` of an `m`-tuple `x : m → M` under a `(σ₁, σ₂)`-sesquilinear map `B`.
- `PaperLib.Matrix.tupleAction`: right linear frame transformation `fun j ↦ ∑ i, A i j • x i` of module tuples by rectangular matrices.
- `PaperLib.Matrix.hermitianCongrAddEquiv`: the additive group automorphism `T ↦ gᴴ * T * g` of `selfAdjoint (Matrix m m R)` for `g : GL m R`.
- `PaperLib.Matrix.IsSplitSkewUnitary`, `PaperLib.Matrix.siegelLevi`, `PaperLib.Matrix.siegelLeviGL`, `PaperLib.Matrix.siegelUnipotent`: split skew-unitary matrices and Siegel Levi and unipotent parabolic generators.

**Main results**

- `PaperLib.LinearMap.tupleGram_tupleAction_sesquilinear`, `PaperLib.LinearMap.tupleGram_tupleAction`, `PaperLib.LinearMap.isHermitian_tupleGram`, `PaperLib.LinearMap.isHermitian_tupleGram_tupleAction`, `PaperLib.LinearMap.det_tupleGram_tupleAction`, `PaperLib.Matrix.det_conjTranspose_mul_mul`, `PaperLib.Matrix.mem_selfAdjoint_iff_isHermitian`: sesquilinear and Hermitian congruence transformation of tuple Gram matrices and determinant scaling under Hermitian congruence.
- `PaperLib.Matrix.isSplitSkewUnitary_iff_transpose_mem_symplecticGroup`, `PaperLib.Matrix.isSplitSkewUnitary_siegelLevi`, `PaperLib.Matrix.det_siegelLevi`, `PaperLib.Matrix.isSplitSkewUnitary_siegelUnipotent_iff`, `PaperLib.Matrix.siegelLevi_mul_siegelUnipotent_mul_inv`, `PaperLib.Matrix.trace_mul_conjTranspose_mul_mul`, `PaperLib.Matrix.siegelUnipotent_bruhat_J`, `PaperLib.Matrix.siegelUnipotent_bruhat_neg_J`: symplectic specialization, Siegel Levi and unipotent structure, the Hermitian unipotent criterion, parabolic conjugation, trace-pairing adjointness, and Bruhat Weyl inversion.

**Literature-linked results**

- *theorem, close match* — Establishes group closure and symplectic specialization of split skew-unitary matrices, Hermitian characterization of Siegel unipotent blocks, and Levi-unipotent conjugation and Bruhat decomposition. (68 declarations; Weil 1964)

**Sources**: [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Lefschetz Trace Formula Building Blocks: Minuscule Test Functions and Twisted Orbital Integrals

`PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.LefschetzOrbitalAssembly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/KottwitzIsogenyFixedPointSum/LefschetzOrbitalAssembly.lean) · 36 public theorems · 10 definitions · 1,078 lines

This module provides the local nonarchimedean and orbital-integral building blocks for Kottwitz's point-counting formula on PEL Shimura varieties of Kottwitz--Harris--Taylor type:

1. **Minuscule test functions and Satake transform evaluation**: defining the minuscule spherical Hecke operator $\phi_r = T_\varpi^{(1)} \in \mathcal{H}(\mathrm{GL}_n(L_m), K_0; R)$ and its contragredient partner, and proving the explicit Satake evaluation $S(\phi_r)(x_0, \dots, x_{n-1}) = q^{r(n-1)/2} \sum_{i=0}^{n-1} x_i$ (and the general $e_j$ and contragredient evaluations).
2. **Standard $\mathcal{O}_F$-lattices and Cartan--Dieudonné classification**: defining the standard $\mathcal{O}_F$-lattice $M_0 = \mathcal{O}_F^n \subset F^n$ and the $\mathrm{GL}_n(F)$-action on $\mathcal{O}_F$-submodules, proving $\mathrm{Stab}(M_0) = K_0$, and establishing the exact equivalence between double-coset membership $g \in K_0 \mathrm{diag}(\varpi^{(j)}, 1^{(n-j)}) K_0$ and the minuscule lattice sandwich $\varpi M_0 \subseteq g M_0 \subseteq M_0$ with $\mathrm{val}(\det g) = j$.
3. **Frobenius-twisted lattice condition and twisted orbital integrals**: showing that for an $\mathcal{O}_F$-preserving field automorphism $\sigma_F$, the twisted double-coset condition $g^{-1} \delta \sigma(g) \in K_0 \varpi^{(j)} K_0$ is equivalent to the Dieudonné lattice condition $\varpi M \subseteq \delta \sigma(M) \subseteq M$ on $M = g M_0$, and proving $\sigma$-conjugacy invariance (`rightSigmaConj`) and lattice-count evaluation of twisted orbital sums $\mathrm{TO}_{\delta\sigma}(\phi)$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.satakeParamHom`, `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.satakeParamEval`: evaluation of the spherical Satake algebra at Satake parameters `x : Fin n → Rˣ`.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.khtMinusculeHecke`, `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.khtContragredientHecke`: the $(1, n-1)$ minuscule spherical Hecke element and its contragredient.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.standardLattice`, `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.latticeAct`, `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.uniformizerSubLattice`: the standard $\mathcal{O}_F$-lattice in $F^n$ and its $\mathrm{GL}_n(F)$-action.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.frobLatticeMap`, `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.twistedOrbitalSum`: Frobenius action on lattices and finite-quotient twisted orbital sums.

**Main results**

- `PaperLib...KottwitzIsogenyFixedPointSum.satakeEval_khtMinusculeHecke_pow`: $S(\phi_r)(x) = q^{r(n-1)/2} \sum_i x_i$.
- `PaperLib...KottwitzIsogenyFixedPointSum.latticeAct_standardLattice_eq_self_iff`: $\mathrm{Stab}_{\mathrm{GL}_n(F)}(M_0) = K_0$.
- `PaperLib...KottwitzIsogenyFixedPointSum.mem_doubleCoset_minusculeDiag_iff_lattice`: Cartan double cosets of minuscule coweights equal minuscule $\mathcal{O}_F$-lattices.
- `PaperLib...KottwitzIsogenyFixedPointSum.mem_doubleCoset_minusculeDiag_twisted_iff_lattice`: Dieudonné lattice characterization of $g^{-1}\delta\sigma(g) \in K_0 \varpi^{(j)} K_0$.
- `PaperLib...KottwitzIsogenyFixedPointSum.twistedOrbitalSum_rightSigmaConj`: invariance of twisted orbital sums under `rightSigmaConj`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Lefschetz Trace Formula Building Blocks: Minuscule Test Functions and Twisted Orbital Integrals. (36 declarations; Kottwitz 1992; Harris & Taylor 2002)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Milne 2005](https://openalex.org/W190387743), *Introduction to Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*


### Kottwitz PEL $\mathbb{F}_{q^r}$-Isogeny-Class Triples, Frobenius Norms, and $\kappa_G$

`PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.PelIsogenyTriple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/KottwitzIsogenyFixedPointSum/PelIsogenyTriple.lean) · 42 public theorems · 13 definitions · 802 lines

This module develops the foundational PEL point-counting triple $(\gamma_0; \gamma, \delta)$ at a good-reduction split prime $w \mid p$ with $m = r [k_w : \mathbb{F}_p]$, following R. E. Kottwitz (1992), Section 19 (all results proved under standard Lean axioms):

1. **Right-twisted $\sigma$-conjugacy and Frobenius norms $N_m(\delta)$**: bridges Kottwitz's right-twisted action `(g, δ) ↦ g⁻¹ * δ * σ g` on $G(L_m)$ to `TauCeti.sigmaConj` and `TauCeti.KottwitzSet`, and proves the algebraic laws for $N_m(\delta) = \delta \sigma(\delta) \cdots \sigma^{m-1}(\delta)$ under base change, $\sigma$-conjugation, and tower composition $m = r [k_w : \mathbb{F}_p]$.
2. **Kottwitz homomorphism $\kappa_G$ and $\mu_h$-admissibility**: pairs the $\sigma$-invariant homomorphism $\kappa_G : G(L_m) \to \mathrm{Multiplicative}\, A$ (descending to `TauCeti.KottwitzSet G σ`) with Mazur's Newton-above-Hodge admissibility `PaperLib.KottwitzPolygon.IsMazurAdmissible μ_h ν_δ` ($\mu_h \le_{\mathrm{dom}} \nu_\delta$ in the ascending prefix-sum order) and the Kottwitz condition $\kappa_G([\delta]) = -\mu_h^\natural$.
3. **PEL Kottwitz triples $(\gamma_0; \gamma, \delta)$ and equivalence classes**: defines `KottwitzTriple`, the right conjugation action `KottwitzTriple.conjBy`, `KottwitzTripleEquiv`, `KottwitzTripleClass`, and the local admissibility predicate `IsAdmissibleKottwitzTriple` (encoding local/rational matching, $\kappa_G([\delta]) = -\mu_h^\natural$, and $\nu_\delta \in \mathcal{B}(\mu_h)$ before imposing Kottwitz's global cohomological obstruction condition $\alpha(\gamma_0; \gamma, \delta) = 1$). Unconditionally (given $\sigma^m = \mathrm{id}$ and $\sigma$-invariance of $\kappa_G$), equivalence preserves the conjugacy class of $N_m(\delta)$ and $\kappa_G([\delta])$; invariance of `IsAdmissibleKottwitzTriple` is proved conditionally on compatibility of the abstract predicates `IsEllipticR`, `MatchesAway`, `MatchesNorm`, and slope map $\nu$.
4. **KHT signature $(1, n - 1)$ Newton polygon classification**: completely characterizes `PaperLib.KottwitzPolygon.kottwitzSet (khtHodgeVec n)` and proves that the $n$ Dieudonné–Manin Newton polygons of height $n$ and dimension $1$ form a strict dominance chain from the ordinary polygon $(0,\dots,0,1)$ to the basic polygon $(1/n,\dots,1/n)$, while the all-zero boundary polygon is excluded by the sum condition.

**Main definitions**

- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.rightSigmaConj`
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.frobNorm`
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.kottwitzKappa`
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.KottwitzTriple`
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.KottwitzTriple.conjBy`
- `...KottwitzIsogenyFixedPointSum.IsAdmissibleKottwitzTriple` (see `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum`)
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.KottwitzTripleClass`
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.khtHodgeVec`
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.khtNewtonPolygon`

**Main results**

- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.frobNorm_rightSigmaConj`
- `PaperLib.AlgebraicGeometry.ShimuraVariety.KottwitzIsogenyFixedPointSum.frobNorm_mul_degree`
- `PaperLib...KottwitzIsogenyFixedPointSum.equivalence_kottwitzTripleEquiv`
- `PaperLib...KottwitzIsogenyFixedPointSum.isAdmissibleKottwitzTriple_respects_equiv`
- `PaperLib...KottwitzIsogenyFixedPointSum.mem_kottwitzSet_khtSignature_iff`
- `PaperLib...KottwitzIsogenyFixedPointSum.khtNewtonPolygon_mem_kottwitzSet`
- `PaperLib...KottwitzIsogenyFixedPointSum.khtNewtonPolygon_strictChain`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Kottwitz PEL $\mathbb{F}_{q^r}$-Isogeny-Class Triples, Frobenius Norms, and $\kappa_G$. (42 declarations; Kottwitz 1992; Harris & Taylor 2002)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Milne 2005](https://openalex.org/W190387743), *Introduction to Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*


### Hecke Correspondence Algebra Actions, Smooth Direct Limits, and Poincare Duality

`PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.HeckeCorrespondenceAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/LocalSystem/HeckeCorrespondenceAction.lean) · 61 public theorems · 25 definitions · 1,461 lines

This module formalizes the action of a double-coset Hecke algebra `𝕋 Δ U E` on the level-`U` invariants of a commuting `Gf × ΓF`-representation, modeling the finite etale Hecke correspondence `T(U g U) = (p₁)_* ∘ g^* ∘ p₂^*` on the etale cohomology `H^i(Sh_{U, F̄}, ℒ_ξ)` of a Shimura variety with commuting Galois action, together with smooth direct-limit reconstruction and equivariant Poincare duality.

**Main definitions**

- `PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.AdelicGaloisRep`: commuting `Gf`- and `ΓF`-representations on `V`, with `levelInvariants`, `galoisOnLevel`, and `GaloisEquivariantEnd`.
- `AdelicGaloisRep.levelPullback`, `AdelicGaloisRep.sheafTransition`, `AdelicGaloisRep.levelTrace`, `AdelicGaloisRep.heckeOp`, `AdelicGaloisRep.heckeAlgebraHom`, `AdelicGaloisRep.heckeAlgebraEndHom`: correspondence span maps, double-coset Hecke operator, and unital `E`-algebra homomorphisms from `𝕋 Δ U E`.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.IsLevelBasis`, `IsSmoothAdelicRep`, `IsAdmissibleAdelicRep`: level bases, smoothness, and admissibility.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.PoincareDualityPairing`, `PoincareDualityPairing.poincareDualityLinearEquiv`, `PoincareDualityPairing.poincareDualityRepEquiv`, `PoincareDualityPairing.poincareDualityAdelicRepEquiv`: equivariant Poincare duality pairing and induced contragredient dual equivalences.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.permFin3WitnessRep`, `permFin3WitnessPoincareDuality`: explicit `S₃ × Multiplicative (ZMod 2)` sanity witnesses.

**Main results**

- `PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.heckeInterLevel_eq_inf_conjAct`, `adelicHeckeDegree_eq_degree`, `AdelicGaloisRep.levelTrace_comp_levelPullback`: intermediate level identification, double-coset degree equality, and trace-pullback formula.
- `AdelicGaloisRep.heckeOp_eq_sum_rep`, `AdelicGaloisRep.heckeOp_comm_galois`, `AdelicGaloisRep.heckeOp_one`, `AdelicGaloisRep.heckeOp_comp_eq_sum`, `AdelicGaloisRep.heckeAlgebraEndHom_comm_galois`: representative independence, Galois equivariance, unit law, and Hecke convolution law.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.iSup_levelInvariants_eq_top_of_smooth`, `existsUnique_galois_colimit_of_smooth`: direct-limit colimit reconstruction for smooth towers.
- `PoincareDualityPairing.degree_mul_pairing_heckeOp_left`, `PoincareDualityPairing.pairing_heckeOp_adjoint_of_degree_eq`, `PoincareDualityPairing.pairing_heckeOp_adjoint_of_finite`, `PoincareDualityPairing.finrank_eq_poincareDual`: degree-weighted and exact Hecke adjointness and dimension symmetry.
- `PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.permFin3Witness_hecke_quadratic`, `permFin3Witness_heckeOp_quadratic`, `permFin3Witness_galois_nontrivial_comm`, `permFin3WitnessPoincareDuality_hecke_selfAdjoint_and_finrank`: explicit `S₃` witness identities.

**Literature-linked results**

- *theorem, close match* — Double-coset multiplication compatibility of Hecke correspondence operators, Galois equivariance, and equivariant Poincare duality dimension symmetry. (6 declarations; Kottwitz 1992; Shin 2011; Artin, Grothendieck & Verdier 1972)

**Sources**: [Borel & Wallach 2000](https://doi.org/10.1090/surv/067), *Continuous Cohomology, Discrete Subgroups, and Representations of Reductive Groups*; [Freitag & Kiehl 1988](https://doi.org/10.1007/978-3-662-02541-3), *Etale Cohomology and the Weil Conjecture*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*; [Matsushima & Murakami 1963](https://doi.org/10.2307/1970348), *On Vector Bundle Valued Harmonic Forms and Automorphic Forms on Symmetric Riemannian Manifolds*


### Highest Weights and Regular Algebraic Cohomological Parameters

`PaperLib.AlgebraicGeometry.ShimuraVariety.LocalSystem.HighestWeightParam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/LocalSystem/HighestWeightParam.lean) · 92 public theorems · 22 definitions · 1,152 lines

This module formalizes the combinatorial and representation-theoretic dictionary between dominant highest weights for the unitary similitude group `G_ℂ ≅ 𝔾_m × ∏_{τ ∈ ι} GL_n(ℂ)` and strictly monotone regular Hodge–Tate / Harish-Chandra parameters, building directly on the canonical `TauCeti` carriers `TauCeti.DominantWeight`, `TauCeti.DominantWeight.dual`, `TauCeti.weylDimension`, `TauCeti.detPowerRep`, `TauCeti.extPowerRep`, `TauCeti.weightChar`, and `Representation.ofLinearCharacter`.

**Main definitions**

- `UnitarySimilitudeWeight`: dominant highest weights `(a₀, (a_τ)_{τ ∈ ι})` with `UnitarySimilitudeWeight.archDominantWeight` into canonical `TauCeti.DominantWeight n`, `AddCommMonoid` structure, contragredient involution `UnitarySimilitudeWeight.dual` built from `TauCeti.DominantWeight.dual`, similitude and determinant twists `similitudeTwist` and `detTwist`, Weil purity weight `UnitarySimilitudeWeight.purityWeight`, conjugate self-duality predicate `IsConjugateSelfDualWeight`, and central diagonal character `centralDiagonalChar`.
- `hodgeTateShiftAsc`, `hodgeTateUnshiftAsc`, `hodgeTateShiftDesc`, `hodgeTateUnshiftDesc`, `dominantToStrictMonoEquiv`, `dominantToStrictAntiEquiv`, `unitaryWeightToHodgeTateEquiv`: exact shift bijections between canonical `TauCeti.DominantWeight n` and strictly monotone / strictly antitone Hodge–Tate weight tuples.
- `harishChandraParam`: half-integral `ρ`-shifted Harish-Chandra parameters.
- `fundamentalGap`: fundamental-weight multiplicities of `TauCeti.DominantWeight n`.
- `stdExtHighestWeightVec`, `unitarySimilitudeDetChar`, `unitarySimilitudeDetRep`, `torusWeightChar`: explicit highest-weight exterior vector, determinant character representations, and maximal-torus weight characters over any commutative ring.

**Main results**

- `antitone_iff_forall_succ`: adjacent-step characterization of dominant `GL_n` weights.
- `UnitarySimilitudeWeight.purityWeight_add`, `UnitarySimilitudeWeight.purityWeight_dual`, `UnitarySimilitudeWeight.purityWeight_similitudeTwist`, `UnitarySimilitudeWeight.purityWeight_detTwist`, `centralDiagonalChar_eq_zpow_neg_purityWeight`: functoriality of Weil purity weights.
- `strictMono_hodgeTateShiftAsc`, `antitone_hodgeTateUnshiftAsc`, `hodgeTateShiftAsc_dual`, `sum_hodgeTateShiftAsc`, `harishChandraParam_dual`, `sum_harishChandraParam`: regularity, duality, and trace identities for Hodge–Tate and Harish-Chandra parameters.
- `weight_eq_last_add_sum_fundamentalGap`: exact telescoping decomposition of `TauCeti.DominantWeight n` into fundamental-weight gaps.
- `stdExtHighestWeightVec_ne_zero`, `extPowerRep_diagGL_stdExtHighestWeightVec`, `torusWeightChar_diag_eq_zpow_neg_purityWeight`: nonvanishing and torus-action formulas on canonical `TauCeti.extPowerRep` and `TauCeti.weightChar`.
- `weylDimension_eq_hodgeTateDesc_ratio`, `weylDimension_archDominantWeight_dual`: bridge theorems on canonical `TauCeti.weylDimension`, together with instantiated `n = 3` witnesses.

**Literature-linked results**

- *theorem, close match* — Bijection between dominant GL_n highest weights and strictly increasing Hodge-Tate tuples, contragredient duality symmetry, and Weyl dimension invariance. (6 declarations; Fulton & Harris 1991; Knapp 1986; Kottwitz 1992)

**Sources**: [Fulton & Harris 1991](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Knapp 1986](https://doi.org/10.1515/9781400883974), *Representation Theory of Semisimple Groups*; [Borel & Wallach 2000](https://doi.org/10.1090/surv/067), *Continuous Cohomology, Discrete Subgroups, and Representations of Reductive Groups*; [Shin 2011](https://doi.org/10.4007/annals.2011.173.3.9), *Galois representations arising from some compact Shimura varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*


### Concrete Spectral-Matching Examples and Sharpness Counterexample

`PaperLib.AlgebraicGeometry.ShimuraVariety.StabilizedShimuraTraceVirtual.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/StabilizedShimuraTraceVirtual/Examples.lean) · 8 public theorems · 2 definitions · 588 lines

This module instantiates the abstract algebraic spectral-matching theorem `kht_middle_degree_complex_local_L_factor` on explicit diagonal cohomology models for $\mathrm{GL}_2$ and $\mathrm{GL}_3$ over $\mathbb{C}$ with $q_w = 4$, and records a two-degree opposite-parity cancellation counterexample demonstrating sharpness of the middle-degree concentration hypothesis. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `complexParamFour`: the complex unit $t = 4 \in \mathbb{C}^\times$.
- `diagHeckeAction`: diagonal algebra action of $\mathbb{C}^m$ on $\mathbb{C}^k$ induced by an ownership map `owner : Fin k → Fin m`.

**Main results**

- `poincarePolyUniv_complex_four_two_isUnit`, `poincarePolyUniv_complex_four_three_isUnit`: invertibility of the universal Poincaré polynomials at $t = 4$ in $\mathbb{C}$, lifted from the rational units in `KottwitzBaseChange`.
- `diagHeckeAction_apply`, `commute_diag_diagHeckeAction`: evaluation formula and commutation with diagonal Frobenius endomorphisms.
- `gl2_isotypic_matching_example`, `gl3_isotypic_matching_example`: concrete $\mathrm{GL}_2$ and $\mathrm{GL}_3$ instantiations of `kht_middle_degree_complex_local_L_factor` recovering the automorphic multiplicity, middle-degree dimension, Frobenius traces, and local Hecke/Euler factorization.
- `graded_cancellation_counterexample`: negative sharpness example with $H^0 = H^1 = \mathbb{C}$ showing that opposite-parity cancellation yields an identically vanishing graded virtual trace while $H^1$ remains one-dimensional.

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Clozel 1990](https://doi.org/10.1215/s0012-7094-90-06112-5), *The fundamental lemma for stable base change*; [Langlands 1979](https://doi.org/10.4153/cjm-1979-102-1), *On the Zeta-Functions of Some Simple Shimura Varieties*


### Spectral Uniqueness, Virtual Eigenvalue Spectra, and Isotypic Trace Isolation

`PaperLib.AlgebraicGeometry.ShimuraVariety.StabilizedShimuraTraceVirtual.IsotypicVirtualRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/StabilizedShimuraTraceVirtual/IsotypicVirtualRep.lean) · 55 public theorems · 8 definitions · 1,064 lines

This module develops the algebraic and linear-algebraic machinery underlying the recovery of characteristic polynomials, reversed local $L$-factors, virtual dimensions, and isotypic components of Frobenius endomorphisms from asymptotic power-sum trace identities ($r \ge r_0$). All results are proved unconditionally under standard Lean axioms.

**Main Results**

- Inside `PaperLib.AlgebraicGeometry.ShimuraVariety.StabilizedShimuraTraceVirtual`:
- `eq_zero_of_forall_ge_sum_mul_pow_eq_zero`: Vandermonde / Prony vanishing theorem over any integral domain for exponential sums agreeing with zero for all $r \ge r_0$.
- `finsupp_eq_of_virtualPowerSum_eq_ge`, `virtualPowerSum_eq_forall_int_of_ge`, and `virtualDim_eq_of_virtualPowerSum_eq_ge`: uniqueness of formal signed eigenvalue multisets `Kˣ →₀ ℤ` in characteristic zero from asymptotic power sums, with extension to all integer exponents (including $r = 0$ and $r = 1$).
- `virtualTraceSeries_eq_sum_geom` and `virtualTraceSeries_injective`: rational geometric-series expansion and injectivity of formal trace generating series.
- `exists_basis_upperTriangular`, `trace_pow_eq_sum_roots_charpoly`, `projectiveCharpolyRev_eq_prod_roots`, and `roots_charpoly_eq_of_trace_pow_eq_ge`: Schur triangularization over an algebraically closed field and exact recovery of eigenvalue multisets, dimension, all trace powers, and reversed characteristic polynomials from asymptotic traces.
- `gradedEigSpectrum_eq_of_trace_eq_ge`: virtual spectrum and Euler-characteristic recovery for alternating sums over graded spaces.
- `exists_separating_hecke_element`, `trace_pow_comp_hecke_eq_isotypic`, and `exists_hecke_element_isolating_isotypic_trace`: character separation for finite families of distinct algebra homomorphisms and isolation of the trace of a commuting operator on an isotypic summand.

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Arthur 2013](https://doi.org/10.1090/coll/061), *The Endoscopic Classification of Representations*; [Gelbart 1996](https://doi.org/10.1090/ulect/009), *Lectures on the Arthur-Selberg Trace Formula*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Langlands 1979](https://doi.org/10.4153/cjm-1979-102-1), *On the Zeta-Functions of Some Simple Shimura Varieties*


### Kottwitz Base-Change Transfer and Spherical Hecke Algebra Identities

`PaperLib.AlgebraicGeometry.ShimuraVariety.StabilizedShimuraTraceVirtual.KottwitzBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/StabilizedShimuraTraceVirtual/KottwitzBaseChange.lean) · 92 public theorems · 28 definitions · 1,201 lines

This module develops the algebraic core of Kottwitz's split-prime base-change transfer for the spherical Hecke algebra of $\mathrm{GL}_n$, building directly on the Satake isomorphism `HeckeAlgebra.AffineGL.satakeAlgEquiv` over an arbitrary commutative ring `R`, together with the twisted-conjugacy norm map $N_r(\delta) = \delta \sigma(\delta) \cdots \sigma^{r-1}(\delta)$ and finite-group twisted/ordinary orbital sum compatibility. All results are proved under standard Lean axioms.

**Main declarations**

- `newtonPowerSumLaurent`, `elemSymmLaurent`: Newton power sums and elementary symmetric functions in `HeckeAlgebra.symmetricLaurent R n`.
- `laurentEval`, `satakeEval`, `satakeEval_comp_perm`: Satake evaluation homomorphism at unramified Satake parameters $\alpha : \mathrm{Fin}\, n \to R^\times$ and its $S_n$-invariance.
- `laurentFrobHom`, `baseChangeSatakeHom`, `baseChangeHeckeHom`, `baseChangeSatakeHom_newtonPowerSum_one`, `kottwitzTransferHecke`, `kottwitzPhiHecke`, `baseChangeHeckeHom_kottwitzPhiHecke`, `satakeEval_kottwitzTransferHecke`, `satakeEval_kottwitzTransferHecke_complex`: split-prime base-change homomorphism $b_r$, Kottwitz transfer functions, and the Satake eigenvalue theorem.
- `shiftedElemSymmHecke`, `minusculeHecke`, `shiftedElemSymmHecke_eq_smul_minusculeHecke`, `mul_shiftedElemSymmHecke_eq_sum`, `kottwitzTransferHecke_eq_mul_shiftedElemSymm`, `heckeCharPoly`, `heckeCharPoly_eq_prod`: minuscule Hecke operators, lifted Hecke-algebra Newton identities (general and explicit $r = 1, 2, 3$), and local Hecke/Euler polynomial factorization.
- `twistedNorm`, `twistedNorm_sigmaConj`, `isConj_twistedNorm_of_isSigmaConj`, `twistedOrbitalSum`, `orbitalSum`, `twistedOrbitalSum_comp_twistedNorm`, `card_smul_sum_sigmaConjOrbit_eq_of_matching`, `card_smul_weighted_sum_eq_of_matching`: twisted-conjugacy norm map and finite-group twisted/ordinary orbital sum compatibility.
- Explicit instantiated sanity witnesses over $\mathbb{Q}$ for $n = 2$ and $n = 3$, together with a negative sharpness witness distinguishing non-Weyl-conjugate Satake parameters.

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Arthur 2013](https://doi.org/10.1090/coll/061), *The Endoscopic Classification of Representations*; [Flicker 1982](https://doi.org/10.1007/bfb0094272), *The Trace Formula and Base Change for GL(3)*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Kottwitz 1984](https://doi.org/10.1007/bf01450697), *Shimura varieties and twisted orbital integrals*; [Clozel 1990](https://doi.org/10.1215/s0012-7094-90-06112-5), *The fundamental lemma for stable base change*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*


### Algebraic Spectral-Matching Criterion and Isotypic Frobenius Recovery

`PaperLib.AlgebraicGeometry.ShimuraVariety.StabilizedShimuraTraceVirtual.TraceFormulaMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVariety/StabilizedShimuraTraceVirtual/TraceFormulaMatching.lean) · 17 public theorems · 5 definitions · 605 lines

This module formulates an abstract algebraic spectral-matching criterion combining the split-prime spherical Hecke base-change evaluation of `KottwitzBaseChange` with the Vandermonde–Prony and isotypic spectral recovery results of `IsotypicVirtualRep`. Taking the asymptotic large-`r` trace identity—equating the alternating graded cohomology Frobenius–Hecke trace to the discrete automorphic trace at the Kottwitz base-change test function for all `r ≥ r₀(f^p)`—as an explicit input hypothesis rather than proving the geometric Kottwitz point-counting formula or the Arthur–Selberg trace formula, the module isolates each `π_f`-isotypic graded component and recovers its virtual eigenvalue spectrum, middle-degree dimension, all-exponent trace identities, Eichler–Shimura characteristic polynomial, and shifted local $L$-factor. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `eulerPoincareTrace`, `automorphicMultiplicity`, `discreteAutomorphicTrace`: signed archimedean Euler–Poincaré trace $(-1)^{n-1}\chi_{\mathrm{EP}}(\pi_\infty \otimes \xi)$, total archimedean multiplicity $m(\pi_f, \xi) = \sum_{\pi_\infty} m_{\mathrm{disc}}(\pi_f \otimes \pi_\infty) (-1)^{n-1} \chi_{\mathrm{EP}}(\pi_\infty \otimes \xi)$, and discrete automorphic spectral trace against spherical and away-from-$p$ Hecke test functions.
- `gradedVirtualHeckeTrace`: alternating graded cohomology trace $\sum_i (-1)^{\mathrm{signShift} + i} \mathrm{Tr}((\Phi_i)^r \circ \rho_{H,i}(f^p))$.
- `shiftedSatakeParam`: shifted Satake parameter tuple $j \mapsto q_{\mathrm{half}}^{n-1} \alpha_j$.

**Main results**

- `automorphicMultiplicity_nonneg`, `automorphicMultiplicity_pos`, `discreteAutomorphicTrace_eq_sum_automorphicMultiplicity`, `discreteAutomorphicTrace_kottwitzTransfer`, `discreteAutomorphicTrace_baseChange_kottwitzPhi`, `discreteAutomorphicTrace_kottwitzTransfer_complex`, `discreteAutomorphicTrace_of_separating`: archimedean multiplicity factoring, evaluation at the Kottwitz base-change test function $f_w^{(r)} = b_r(\phi_r)$, and isolation of a single finite component via a separating Hecke element.
- `gradedVirtualHeckeTrace_one`, `gradedVirtualHeckeTrace_eq_isotypic`, `gradedVirtualTrace_of_concentrated`, `gradedVirtualTrace_of_middle_degree`: isotypic isolation of the graded Frobenius–Hecke trace and collapse under degree concentration.
- `sum_shiftedSatakeParam_pow`, `kht_graded_isotypic_matching_of_trace_ge`, `kht_middle_degree_isotypic_matching`, `complex_shifted_euler_factor_arg`, `kht_middle_degree_complex_local_L_factor`: algebraic recovery from an asymptotic large-`r` trace identity of the virtual and middle-degree Frobenius eigenvalue multisets, exact dimension $\dim R_\xi(\pi_f) = n \cdot a(\pi_f)$, all-exponent trace identities (extending from $r \ge r_0(f^p)$ to all $r \ge 0$, in particular $r = 1$), Eichler–Shimura characteristic polynomial factorization, and local $L$-factor matching $\det(1 - T \mathrm{Frob}_w \mid R_\xi(\pi_f)) = \prod_{j=1}^n (1 - q_w^{(n-1)/2} \alpha_{w,j} T)^{a(\pi_f)} = L_w(s - (n-1)/2, \pi_w)^{-a(\pi_f)}$.

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Arthur 2013](https://doi.org/10.1090/coll/061), *The Endoscopic Classification of Representations*; [Gelbart 1996](https://doi.org/10.1090/ulect/009), *Lectures on the Arthur-Selberg Trace Formula*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Langlands 1979](https://doi.org/10.4153/cjm-1979-102-1), *On the Zeta-Functions of Some Simple Shimura Varieties*; [Clozel 1990](https://doi.org/10.1215/s0012-7094-90-06112-5), *The fundamental lemma for stable base change*


