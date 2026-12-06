# Singularity Theory

Area `PaperLib.AlgebraicGeometry.SingularityTheory` of DeepMind's PaperLib: 26 modules, 1,250 public theorems, 400 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArcAlgebra` | 62 | Infinite Hasse–Schmidt Derivations and Universal Formal Arc Algebras |
| `ArcGroup` | 87 | Arc Quotients, Canonical Higher Derivations, and Formal Arc Group Actions |
| `BrieskornLattice` | 38 | Brieskorn Modules and Milnor Quotient Comparison |
| `ContactModuli` | 60 | Contact Equivalence, Contact Moduli Ideals, and Contact Moduli Algebras |
| `DeRham` | 51 | Algebraic de Rham Complex and Koszul Division |
| `Family` | 54 | Families of Singularities, Tangent-Cone Milnor Fibers, Borel–Moore Homology, and Thom–$a_f$ |
| `FiniteDeterminacy` | 35 | Finite Determinacy, Jet Truncation Stability, and Tangent-Cone Initial Forms |
| `GaffneyHauser` | 18 | Mather–Yau and Gaffney–Hauser Contact Classification |
| `GaussManin` | 39 | Algebraic Gauss–Manin Connection and Brieskorn–Steenbrink Spectrum |
| `GrothendieckResidue` | 72 | Analytic Hypersurface Germs, Relative Differentials, and Grothendieck Residue Traces |
| `HasseSchmidt` | 107 | Hasse–Schmidt Derivations and Universal Jet Algebras |
| `HolomorphicFlow` | 12 | Holomorphic Contact Flows and Thom–Mather Local Trivialization |
| `HolomorphicGerm` | 50 | Holomorphic Function Germs, Coordinate Derivations, Jet Quotients, and Automorphism Lifting |
| `JacobianEquiv` | 19 | Right Equivalence of Weighted Homogeneous Polynomials with Equal Jacobian Ideals |
| `JetScheme` | 43 | Global Jet Schemes, Formal Arc Schemes, Kolchin Irreducibility, and Mustață's Criterion |
| `MilnorAlgebra` | 75 | Jacobian Ideals, Milnor Algebras, and Tjurina Algebras |
| `MilnorFibration` | 43 | Regular Milnor Radii, Milnor Tubes, and Spherical Milnor Fiber Bundles |
| `MorseSphere` | 9 | Morse Vanishing Spheres and Strong Deformation Retraction of the Milnor Fiber |
| `RealMilnorFibration` | 51 | Real Milnor Fibrations, Angular Gradients, and the Strong Milnor Criterion |
| `ScherkCompactification` | 7 | Scherk Compactification Prolongation and Jacobian Stabilization |
| `SebastianiThom` | 20 | Algebraic Sebastiani--Thom Tensor Decompositions |
| `SimpleCurveSingularity` | 131 | Simple Plane Curve Singularities ($A_k$), Cotangent Spaces, and Singularity Profiles |
| `WeightedHilbert` | 34 | Weighted Hilbert Series, Milnor--Orlik Formula, Gorenstein Symmetry, and Steenbrink Parity |
| `WeightedJacobian` | 55 | Weighted Graded Pieces of Polynomial Milnor Algebras, Steenbrink Kernels, and Diagonal Symmetries |
| `WeightedNullstellensatz` | 7 | Finite-Field Nullstellensatz Isolated-Singularity Lifting and Calabi--Yau Witnesses |
| `ZariskiMultiplicity` | 71 | Embedded Topological Equivalence and the Zariski Multiplicity Conjecture |

### Infinite Hasse–Schmidt Derivations and Universal Formal Arc Algebras

`PaperLib.AlgebraicGeometry.SingularityTheory.ArcAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/ArcAlgebra.lean) · 62 public theorems · 31 definitions · 939 lines

Over any commutative ring $k$ and commutative $k$-algebra $A$, this module constructs infinite Hasse–Schmidt derivations $\mathrm{HS}^\infty_k(A, R)$ and the universal formal arc algebra $\mathrm{HS}^\infty_{A/k}$, proves its universal bijection with formal power series homomorphisms $\mathrm{Hom}_{\mathsf{Alg}_k}(A, R\llbracket t \rrbracket)$ and compatibility with localization away from an element, constructs the canonical transition maps $\iota_m : \mathrm{HS}^m_{A/k} \to \mathrm{HS}^\infty_{A/k}$, and identifies the formal arc algebra of a polynomial ring.

**Main declarations**

- `Algebra.InfiniteHasseSchmidtDeriv`, `Algebra.InfiniteHasseSchmidtDeriv.toPowerSeriesAlgHom`, `Algebra.InfiniteHasseSchmidtDeriv.ofPowerSeriesAlgHom`
- `Algebra.ArcAlgebra`, `Algebra.ArcAlgebra.arcGen`, `Algebra.ArcAlgebra.map`
- `Algebra.ArcAlgebra.algHomEquivDeriv`, `Algebra.ArcAlgebra.derivEquivAlgHomPowerSeries`, `Algebra.ArcAlgebra.algHomEquivPowerSeries`
- `Algebra.ArcAlgebra.isLocalization_away`, `Algebra.ArcAlgebra.localizationAwayEquiv`, `Algebra.ArcAlgebra.mvPolynomialEquiv`, `Algebra.ArcAlgebra.instIsDomainMvPolynomial`
- `Algebra.HasseSchmidtAlgebra.toArcAlgebra`, `Algebra.HasseSchmidtAlgebra.truncComp_surjective`, `Algebra.HasseSchmidtAlgebra.truncComp_bijective`, `Algebra.HasseSchmidtAlgebra.derivationEquivTruncFiber`, `Algebra.HasseSchmidtAlgebra.mvPolynomialEquiv`, `Algebra.HasseSchmidtAlgebra.quotientSpanRangeEquiv`, `Algebra.HasseSchmidtAlgebra.mvPolynomialQuotientEquiv`, `Algebra.HasseSchmidtAlgebra.jetPoly_last_eq`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Ishii 2018](https://doi.org/10.1007/978-4-431-56837-7), *Introduction to Singularities*; [Ein & Mustață 2009](https://doi.org/10.1090/pspum/080.2/2483946), *Jet schemes and singularities*; [Mustață 2001](https://doi.org/10.1007/s002220100152), *Jet schemes of locally complete intersection canonical singularities*


### Arc Quotients, Canonical Higher Derivations, and Formal Arc Group Actions

`PaperLib.AlgebraicGeometry.SingularityTheory.ArcGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/ArcGroup.lean) · 87 public theorems · 22 definitions · 1,404 lines

Over any commutative ring $k$, this module constructs the canonical normalized and iterative Hasse–Schmidt higher derivation $\bar\partial^\bullet$ on universal formal arc algebras $\mathrm{HS}^\infty_{A/k}$ and infinite-jet polynomial algebras $k[y_{j, n}]$, proves universal and polynomial quotient presentations of $\mathrm{HS}^\infty_{(B/I)/k}$, establishes strong symmetric monoidal compatibility of $\mathrm{HS}^\infty_{\bullet/k}$ with tensor products, upgrades commutative bialgebras, Hopf algebras, and right comodule algebras to formal arc bialgebras, Hopf algebras, and comodule algebras with convolution-point and coinvariant compatibilities, and identifies $\mathcal{L}_\infty(\mathrm{Spec}(A)) \cong \mathrm{Spec}(\mathrm{HS}^\infty_{A/k})$.

**Main declarations**

- `MvPolynomial.arcShiftPowerSeriesHom`, `MvPolynomial.arcHigherDerivation`, `MvPolynomial.isNormalized_arcHigherDerivation`, `MvPolynomial.isIterative_arcHigherDerivation`
- `Algebra.ArcAlgebra.powerSeriesTaylorShift`, `Algebra.ArcAlgebra.shiftPowerSeriesHom`, `Algebra.ArcAlgebra.canonicalHigherDerivation`, `Algebra.ArcAlgebra.isNormalized_canonicalHigherDerivation`, `Algebra.ArcAlgebra.isIterative_canonicalHigherDerivation`, `Algebra.ArcAlgebra.map_canonicalHigherDerivation`, `Algebra.ArcAlgebra.mvPolynomialEquiv_canonicalHigherDerivation`
- `Algebra.ArcAlgebra.quotientSpanRangeEquiv`, `Algebra.ArcAlgebra.map_surjective`, `Algebra.ArcAlgebra.mvPolynomialQuotientEquiv`
- `Algebra.ArcAlgebra.baseEquiv`, `Algebra.ArcAlgebra.tensorProductEquiv`, `Algebra.ArcAlgebra.instCoalgebra`, `Algebra.ArcAlgebra.instBialgebra`, `Algebra.ArcAlgebra.instIsCocomm`, `Algebra.ArcAlgebra.instHopfAlgebra`, `Algebra.ArcAlgebra.pointsMulEquiv`
- `Algebra.ArcAlgebra.instComodule`, `Algebra.ArcAlgebra.instComoduleAlgebra`, `Algebra.ArcAlgebra.coinvariantsComparison`, `Algebra.ArcAlgebra.coactPoint`, `Algebra.ArcAlgebra.algHomEquivPowerSeries_coactPoint`
- `AlgebraicGeometry.Scheme.gammaSpecAlgEquiv`, `AlgebraicGeometry.Scheme.arcSchemeSpecIso`, `AlgebraicGeometry.Scheme.arcSchemeSpecMap`, `AlgebraicGeometry.Scheme.isClosedImmersion_arcSchemeSpecMap`
- `Algebra.ArcAlgebra.fatPoint_arcAlgebra_witness`, `Algebra.ArcAlgebra.not_isLocallyFinite_canonicalHigherDerivation_mvPolynomial`, `Algebra.ArcAlgebra.hyperbolicScaling_coinvariants_witness`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Ishii 2018](https://doi.org/10.1007/978-4-431-56837-7), *Introduction to Singularities*; [Ein & Mustață 2009](https://doi.org/10.1090/pspum/080.2/2483946), *Jet schemes and singularities*


### Brieskorn Modules and Milnor Quotient Comparison

`PaperLib.AlgebraicGeometry.SingularityTheory.BrieskornLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/BrieskornLattice.lean) · 38 public theorems · 20 definitions · 775 lines

Building on the algebraic de Rham complex and Koszul division lemma from `DeRham`, we define the Brieskorn submodules `B(f) ⊆ Z'(f) ⊆ Ω^{n + 1}` and Brieskorn modules `H'(f) ⊆ H''(f)` equipped with compatible `Polynomial k`- and `PowerSeries k`-module structures, prove injectivity of the canonical inclusion `H'(f) →ₗ[k[X]] H''(f)`, identify `H'(f)` with `Ωⁿ ⧸ (df ∧ Ω^{n - 1} + dΩ^{n - 1})` under weak regularity, and establish the `k[X]`-linear isomorphism `(H''(f) ⧸ H'(f)) ≃ₗ[k[X]] (O ⧸ J_δ(f))` together with equality of `k`-module lengths.

**Main declarations**

- `Brieskorn.brieskornB`, `Brieskorn.brieskornZPrime`, `Brieskorn.BrieskornHPrime`, `Brieskorn.BrieskornHDoublePrime`, `Brieskorn.brieskornIncl`, `Brieskorn.brieskornIncl_injective`
- `Brieskorn.brieskornHPrimeEquivQuotKernel`, `Brieskorn.brieskornQuotEquivTopQuot`, `Brieskorn.topQuotEquivMilnor`, `Brieskorn.brieskornQuotEquivMilnor`, `Brieskorn.length_brieskornQuot_eq`, `Brieskorn.cubicWitness_brieskornQuot_nontrivial`

**Sources**: [Arnold, Gusein-Zade & Varchenko 1988](https://doi.org/10.1007/978-1-4612-3940-6), *Singularities of Differentiable Maps*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*; [Brieskorn 1970](https://doi.org/10.1007/bf01155695), *Die Monodromie der isolierten Singularitäten von Hyperflächen*; [Saito 1989](https://doi.org/10.5802/aif.1157), *On the structure of Brieskorn lattice*; [Hertling 2002](https://doi.org/10.1017/cbo9780511543104), *Frobenius Manifolds and Moduli Spaces for Singularities*


### Contact Equivalence, Contact Moduli Ideals, and Contact Moduli Algebras

`PaperLib.AlgebraicGeometry.SingularityTheory.ContactModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/ContactModuli.lean) · 60 public theorems · 12 definitions · 978 lines

For holomorphic function germs $f, g \in \mathcal{O}_{\mathbb{C}^n, 0} = \mathrm{analyticGerms}\;\mathbb{C}\;0$ at the origin in $\mathbb{C}^n$, this module develops Mather's contact equivalence (`SingularityTheory.IsContactEquivalent`), the analytic Jacobian and Tjurina invariants (`analyticJacobianIdeal`, `analyticTjurinaIdeal`, `AnalyticTjurinaAlgebra`, `analyticTjurinaNumber`), the Gaffney--Hauser contact moduli ideal $T_{\mathcal{K}}(f) = (f) + \mathfrak{m}\, j(f)$ (`contactModuliIdeal`) and contact moduli algebra $B(f) = \mathcal{O}_{\mathbb{C}^n, 0} / T_{\mathcal{K}}(f)$ (`ContactModuliAlgebra`), and the non-reduced point-set sharpness witness $z_0^2 \not\sim_{\mathcal{K}} z_0^3$ (`not_isContactEquivalent_sq_cube`).

**Main declarations**

- `SingularityTheory.IsContactEquivalent`, `SingularityTheory.isContactEquivalent_equivalence`, `SingularityTheory.isContactEquivalent_iff_exists_algEquiv_units_mul`, `SingularityTheory.isContactEquivalent_iff_exists_algEquiv_map_span`, `SingularityTheory.IsContactEquivalent.germMultiplicity_eq`: contact equivalence of holomorphic germs, algebraic characterizations via ambient automorphisms, and multiplicity invariance.
- `SingularityTheory.analyticJacobianIdeal`, `SingularityTheory.analyticJacobianIdeal_eq_top_iff_mem_notMem_sq`, `SingularityTheory.map_analyticJacobianIdeal_algEquiv`, `SingularityTheory.analyticTjurinaIdeal`, `SingularityTheory.AnalyticTjurinaAlgebra`, `SingularityTheory.analyticTjurinaNumber`, `SingularityTheory.IsContactEquivalent.nonempty_analyticTjurinaAlgebra_algEquiv`, `SingularityTheory.IsContactEquivalent.analyticTjurinaNumber_eq`: analytic Jacobian and Tjurina ideals, algebras, numbers, and their automorphism/contact invariance.
- `SingularityTheory.contactModuliIdeal`, `SingularityTheory.contactModuliIdeal_eq_span_insert`, `SingularityTheory.contactModuliIdeal_le_iff`, `SingularityTheory.contactModuliIdeal_mul_le`, `SingularityTheory.contactModuliIdeal_units_mul`, `SingularityTheory.map_contactModuliIdeal_algEquiv`, `SingularityTheory.exists_fin_span_eq_contactModuliIdeal`: Gaffney--Hauser contact moduli ideal, explicit coordinate generators, subadditivity/submultiplicativity, unit and automorphism invariance, and finite `Fin (n ^ 2 + 1)` generation.
- `SingularityTheory.ContactModuliAlgebra`, `SingularityTheory.mkContactModuli`, `SingularityTheory.contactModuliAlgebraEquivOfMapEq`, `SingularityTheory.IsContactEquivalent.nonempty_contactModuliAlgebra_algEquiv`, `SingularityTheory.not_isContactEquivalent_sq_cube`: contact moduli algebra, contact-equivalence isomorphism invariance, and non-reduced nilpotency-index separation between $z_0^2$ and $z_0^3$.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Mather & Yau 1982](https://doi.org/10.1007/bf01399504), *Classification of isolated hypersurface singularities by their moduli algebras*


### Algebraic de Rham Complex and Koszul Division

`PaperLib.AlgebraicGeometry.SingularityTheory.DeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/DeRham.lean) · 51 public theorems · 12 definitions · 776 lines

For a commutative `k`-algebra `O` equipped with a tuple `δ = (δ₀, …, δ_{m - 1})` of `k`-derivations (not assumed pairwise commuting), we construct the algebraic exterior differential `deRhamDiff δ` on `ExteriorAlgebra O (Fin m → O)` and prove its graded Leibniz rule and polynomial/power-series chain rules; when the derivations `δ_i` pairwise commute, we establish the square-zero identity `d ∘ d = 0`. In `m = n + 1` variables, we establish the Cohen–Macaulay regular-sequence bridge for isolated formal power-series singularities and prove de Rham's Koszul division lemma via the `O`-linear Hodge star equivalence.

**Main declarations**

- `Brieskorn.dz`, `Brieskorn.extBasis`, `Brieskorn.deRhamDiff`, `Brieskorn.df`
- `RingTheory.Sequence.isRegular_ofFn_of_maximalIdeal_pow_le`, `IsLocalRing.exists_maximalIdeal_pow_le_of_length_lt_top`, `MvPowerSeries.isRegular_pderiv_of_length_lt_top`
- `Brieskorn.hodgeStar`, `Brieskorn.eq_zero_of_df_mul_eq_zero`, `Brieskorn.exists_df_mul_eq_of_df_mul_eq_zero`, `Brieskorn.cubicWitness`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Brieskorn 1970](https://doi.org/10.1007/bf01155695), *Die Monodromie der isolierten Singularitäten von Hyperflächen*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


### Families of Singularities, Tangent-Cone Milnor Fibers, Borel–Moore Homology, and Thom–$a_f$

`PaperLib.AlgebraicGeometry.SingularityTheory.Family` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/Family.lean) · 54 public theorems · 21 definitions · 1,310 lines

Flags: 1 formalization caveat

This module provides reusable Layer 3 infrastructure for continuous families of formal power-series singularities, tangent-cone Milnor fibers, constant-coefficient and one-point compactification Borel–Moore homology interfaces extending `TauCeti.LocalCoefficientSystem.borelMooreHomology`, and geometric Thom–$a_f$ regularity and stratifications for real and complex maps:

1. **Continuous families of complex formal power series** (`ContinuousPowerSeriesFamily`): families $t \mapsto f_t \in \mathbb{C}\llbracket z_1, \dots, z_n \rrbracket$ indexed by $t \in [0, 1]$ with the product (coefficientwise) topology `MvPowerSeries.WithPiTopology`, natural-number multiplicity `natMultiplicity`, `IsMuConstant`, `IsEquimultiple`, and jet-truncation invariance of $\mu$-constancy and equimultiplicity at degree $\mu + 1$.
2. **Tangent-cone Milnor fiber** (`SingularityTheory.tangentConeMilnorFiber`): the affine Milnor fiber $\{z \in \mathbb{C}^n : \mathrm{in}(f)(z) = 1\}$ of the homogeneous initial form `MvPowerSeries.homogeneousPart (MvPowerSeries.order f).toNat f`, together with closedness, scaling monodromy invariance at roots of unity, and invariance under higher-order perturbations and $(\mu + 1)$-jet truncation.
3. **Borel–Moore homology interface** (`constBorelMooreHomology`, `onePointBorelMooreHomology`): constant-coefficient specialization of `TauCeti.LocalCoefficientSystem.borelMooreHomology` with proper-map functoriality, compact comparison, and discrete/noncompact vanishing inherited from `TauCeti`, together with the one-point compactification topological-pair formulation `onePointPair X = (OnePoint X, {\infty})` and its excision isomorphism with singular homology on compact spaces.
4. **Geometric Thom–$a_f$ regularity and stratifications** (`IsThomAFAt`, `IsThomAFPair`, `IsThomAFStratification`): limiting fiber-tangent containment $\lim_{y \to x,\, y \in S} \mathrm{dist}(v, T_y S \cap \ker Df_y) = 0$ for $v \in T_x T \cap \ker Df_x$, sequential and filter characterizations, complexification kernel compatibility, and locally finite frontier-closed Thom–$a_f$ stratifications.

**Main declarations**

- `SingularityTheory.ContinuousPowerSeriesFamily`, `SingularityTheory.ContinuousPowerSeriesFamily.ofCoeffContinuous`, `SingularityTheory.ContinuousPowerSeriesFamily.jetTruncFamily`, `SingularityTheory.natMultiplicity`, `SingularityTheory.IsMuConstant`, `SingularityTheory.IsEquimultiple`, `SingularityTheory.isMuConstant_jetTruncFamily_iff`, `SingularityTheory.isEquimultiple_jetTruncFamily_iff`.
- `SingularityTheory.tangentConeMilnorFiber`, `SingularityTheory.tangentConeMilnorFiber_add_of_milnorNumber_le`, `SingularityTheory.tangentConeMilnorFiber_jetTrunc`, `SingularityTheory.smul_mem_tangentConeMilnorFiber_iff`.
- `SingularityTheory.constBorelMooreHomology`, `SingularityTheory.constBorelMooreHomologyMap`, `SingularityTheory.singularHomologyIsoConstBorelMooreHomology`, `SingularityTheory.onePointPair`, `SingularityTheory.onePointBorelMooreHomology`, `SingularityTheory.onePointBorelMooreHomologyMap`, `SingularityTheory.singularHomologyIsoOnePointBorelMooreHomology`, `SingularityTheory.constBorelMooreHomologyIsoOnePoint`.
- `SingularityTheory.fiberTangentSpace`, `SingularityTheory.IsThomAFAt`, `SingularityTheory.IsThomAFPair`, `SingularityTheory.IsThomAFStratification`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Lê & Ramanujam 1976](https://doi.org/10.2307/2373614), *The Invariance of Milnor's Number Implies the Invariance of the Topological Type*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


### Finite Determinacy, Jet Truncation Stability, and Tangent-Cone Initial Forms

`PaperLib.AlgebraicGeometry.SingularityTheory.FiniteDeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/FiniteDeterminacy.lean) · 35 public theorems · 5 definitions · 851 lines

This module develops the commutative-algebraic finite determinacy, jet truncation invariance, and homogeneous initial-form (tangent cone) theory for formal power series singularities.

**Main declarations**

- `RingTheory.maximalIdeal_pow_smul_top_eq_bot_of_length_le`, `RingTheory.maximalIdeal_pow_le_of_length_quotient_le`, `RingTheory.maximalIdeal_pow_le_jacobianIdeal_of_milnorNumber_le`, `MvPowerSeries.maximalIdeal_pow_le_jacobianIdeal_of_milnorNumber_le`: explicit Nakayama exponent bound $\mathfrak{m}^\mu \subseteq J(f)$ when the Milnor algebra has length at most $\mu$.
- `MvPowerSeries.maximalIdeal_eq_span_X`, `MvPowerSeries.mem_maximalIdeal_pow_iff_le_order`: explicit variable-span description of $\mathfrak{m}$ and order characterization $g \in \mathfrak{m}^m \iff m \le \mathrm{ord}(g)$ for finitely many variables over a field.
- `MvPowerSeries.jacobianIdeal_add_of_order_ge`, `MvPowerSeries.milnorAlgebraAddEquiv`, `MvPowerSeries.milnorNumber_add_of_order_ge`, `MvPowerSeries.hasFiniteMilnorNumber_add_iff`, `MvPowerSeries.ne_zero_of_maximalIdeal_pow_le_jacobianIdeal`, `MvPowerSeries.order_le_of_maximalIdeal_pow_le_jacobianIdeal`, `MvPowerSeries.order_add_of_maximalIdeal_pow_le_jacobianIdeal`: higher-order perturbation stability for $g \in \mathfrak{m}^{\mu + 2}$ under $\mathfrak{m}^\mu \subseteq J(f)$.
- `MvPowerSeries.jetTrunc`, `MvPowerSeries.le_order_sub_jetTrunc`, `MvPowerSeries.jacobianIdeal_jetTrunc`, `MvPowerSeries.milnorAlgebraJetTruncEquiv`, `MvPowerSeries.milnorNumber_jetTrunc`, `MvPowerSeries.order_jetTrunc`: inclusive total-degree jet truncation $j^d f \in k[X_i]$ and exact invariance of the Jacobian ideal, Milnor algebra, Milnor number, and multiplicity at degree $d = \mu + 1$.
- `MvPowerSeries.homogeneousPart`, `MvPowerSeries.isHomogeneous_homogeneousPart`, `MvPowerSeries.homogeneousPart_ne_zero_of_order_eq`, `MvPowerSeries.homogeneousPart_eq_zero_of_lt_order`, `MvPowerSeries.le_order_sub_homogeneousPart`: polynomial degree-$m$ homogeneous part and tangent-cone initial form properties.
- `MvPowerSeries.exists_cusp_perturbation_stability_witness`, `MvPowerSeries.exists_cusp_perturbation_sharpness_witness`: concrete `[Nontrivial]` Brieskorn--Pham cusp witnesses over $\mathbb{Q}$.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Mather 1968](https://doi.org/10.1007/bf02698926), *Stability of C∞ mappings, III. Finitely determined map-germs*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


### Mather–Yau and Gaffney–Hauser Contact Classification

`PaperLib.AlgebraicGeometry.SingularityTheory.GaffneyHauser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/GaffneyHauser.lean) · 18 public theorems · 5 definitions · 1,417 lines

For holomorphic function germs $f, g \in \mathcal{O}_{\mathbb{C}^n, 0} = \mathrm{analyticGerms}\;\mathbb{C}\;0$ at the origin in $\mathbb{C}^n$, this module proves the Mather–Yau and Gaffney–Hauser Contact Classification Theorem under standard Lean axioms, together with local-algebra contact determination via $\mathcal{O}_{\mathbb{C}^n, 0} \mathbin{/} (f)$ and the non-isolated Gaffney–Hauser witness on $\mathbb{C}^2$.

**Main declarations**

- `SingularityTheory.contactModuliQuotientAlgEquiv`, `SingularityTheory.subsingleton_contactModuliAlgebra_iff`, `SingularityTheory.subsingleton_quotient_span_iff`, `SingularityTheory.IsContactEquivalent.of_notMem_maximalIdeal`, `SingularityTheory.isContactEquivalent_holomorphicCoord_of_mem_notMem_sq`, `SingularityTheory.isContactEquivalent_of_mem_notMem_sq`, `SingularityTheory.bijective_algebraMap_contactModuliAlgebra_iff`, `SingularityTheory.finrank_contactModuliAlgebra_eq_one_iff`, `SingularityTheory.le_maximalIdeal_sq_of_quotient_algEquiv`, `SingularityTheory.mem_maximalIdeal_sq_iff_of_quotient_span_algEquiv`: complete regime separation across unit ($f \notin \mathfrak{m}$), smooth ($f \in \mathfrak{m} \setminus \mathfrak{m}^2$), and singular ($f \in \mathfrak{m}^2$) holomorphic germs.
- `SingularityTheory.isContactEquivalent_of_contactModuliIdeal_eq`, `SingularityTheory.isContactEquivalent_iff_exists_algEquiv_map_contactModuliIdeal`: core Mather–Yau / Gaffney–Hauser linear-homotopy theorem showing that equal contact moduli ideals $T_{\mathcal{K}}(f) = T_{\mathcal{K}}(g)$ imply contact equivalence $f \sim_{\mathcal{K}} g$ via Nakayama's lemma, Zariski-open determinant nonvanishing on $\mathbb{C}$, Cramer's rule, and Thom–Mather local holomorphic flow trivialization.
- `SingularityTheory.isContactEquivalent_iff_nonempty_contactModuliAlgebra_algEquiv`, `SingularityTheory.isContactEquivalent_iff_nonempty_quotient_span_algEquiv`, `SingularityTheory.nonempty_contactModuliAlgebra_algEquiv_iff_nonempty_quotient_span_algEquiv`: headline Gaffney–Hauser and local-algebra contact classification theorems.
- `SingularityTheory.tjurinaNumber_holomorphicCoord_sq_dim_two`, `SingularityTheory.length_contactModuliAlgebra_holomorphicCoord_sq_dim_two`, `SingularityTheory.nonisolated_gaffney_hauser_witness`: non-isolated witness $f = z_0^2$ and $g = (z_0 + z_1)^2$ in $\mathcal{O}_{\mathbb{C}^2, 0}$ with infinite Tjurina number $\tau(f) = \infty$, infinite-length contact moduli algebra, $f \ne g$, $B(f) \simeq_{\mathbb{C}} B(g)$, and $f \sim_{\mathcal{K}} g$.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*; [Mather & Yau 1982](https://doi.org/10.1007/bf01399504), *Classification of isolated hypersurface singularities by their moduli algebras*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


### Algebraic Gauss–Manin Connection and Brieskorn–Steenbrink Spectrum

`PaperLib.AlgebraicGeometry.SingularityTheory.GaussManin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/GaussManin.lean) · 39 public theorems · 12 definitions · 974 lines

On top of the algebraic de Rham complex and Brieskorn modules `H'(f) ⊆ H''(f)` from `BrieskornLattice`, we construct the `k`-linear algebraic Gauss–Manin differential operator `∇_{∂_t} : H'(f) → H''(f)` (`[df ∧ η] ↦ [dη]`), prove its uniqueness and connection Leibniz rules over `Polynomial k` and `PowerSeries k`, establish the meromorphic localization isomorphism `H'(f)[t⁻¹] ≃ H''(f)[t⁻¹]` and unique Laurent connection $\widetilde{\nabla}_{\partial_t}$ when `f^N ∈ J_δ(f)`, and prove the regular-singularity inclusion `t H''(f) ⊆ H'(f)`, logarithmic Gauss–Manin operator, and Brieskorn–Steenbrink spectral eigenvalue formula in the quasi-homogeneous case.

**Main declarations**

- `Brieskorn.laurentDeriv`
- `Brieskorn.gaussManin`, `Brieskorn.gaussManin_unique`, `Brieskorn.existsUnique_gaussManin`
- `Brieskorn.gaussManin_smul_polynomial`, `Brieskorn.gaussManin_smul_powerSeries`, `Brieskorn.gaussManin_smul_powerSeries_of_constantCoeff_eq_zero`
- `Brieskorn.pow_X_smul_mem_range_brieskornIncl`, `Brieskorn.brieskornInclLoc`, `Brieskorn.meromorphicGaussManin`, `Brieskorn.meromorphicGaussManin_smul`, `Brieskorn.existsUnique_meromorphicGaussManin`
- `Brieskorn.eulerContractPow`, `Brieskorn.smul_eq_dfWedge_eulerContractPow`, `Brieskorn.X_smul_mem_range_brieskornIncl`, `Brieskorn.logGaussManin`, `Brieskorn.mkLinearMap_logGaussManin`
- `Brieskorn.monomialTopForm`, `Brieskorn.spectralWeight`, `Brieskorn.logGaussManin_monomialTopForm`, `Brieskorn.logGaussManin_mvPolynomial_monomialTopForm`, `Brieskorn.logGaussManin_mvPowerSeries_monomialTopForm`

**Sources**: [Arnold, Gusein-Zade & Varchenko 1988](https://doi.org/10.1007/978-1-4612-3940-6), *Singularities of Differentiable Maps*; [Kulikov 1998](https://doi.org/10.1017/cbo9780511758928), *Mixed Hodge Structures and Singularities*; [Brieskorn 1970](https://doi.org/10.1007/bf01155695), *Die Monodromie der isolierten Singularitäten von Hyperflächen*; [Scherk & Steenbrink 1985](https://doi.org/10.1007/bf01456138), *On the mixed Hodge structure on the cohomology of the Milnor fibre*; [Saito 1989](https://doi.org/10.5802/aif.1157), *On the structure of Brieskorn lattice*


### Analytic Hypersurface Germs, Relative Differentials, and Grothendieck Residue Traces

`PaperLib.AlgebraicGeometry.SingularityTheory.GrothendieckResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/GrothendieckResidue.lean) · 72 public theorems · 24 definitions · 1,454 lines

Flags: 1 formalization caveat

Building on `TauCeti.analyticGerms`, `TauCeti.hessian`, `RingTheory.MilnorAlgebra`, `Brieskorn.BrieskornHDoublePrime`, `IsLocalRing.IsGorensteinArtin`, and `Algebra.IsGorensteinTrace`, this module develops the local analytic and Gorenstein-trace foundations of isolated complex hypersurface singularities:

1. **Directional and coordinate partial derivations on analytic germ rings**: `TauCeti.analyticGerms.directionalDeriv`, `TauCeti.analyticGerms.partialDeriv`, and `TauCeti.analyticGerms.euclideanCoord` over any `[RCLike 𝕜]` field, proving commutativity of partial derivations (`partialDeriv_comm`) via symmetry of the second Fréchet derivative, coordinate generation of the maximal ideal, and the partial-derivative jet criterion for `𝔪²`.
2. **Socle non-vanishing characterization and existence of Gorenstein traces**: over any field `k`, a linear functional on a finite-dimensional Artinian Gorenstein local `k`-algebra with residue degree `1` is a `GorensteinTrace` if and only if it does not vanish identically on the socle (`IsLocalRing.isGorensteinTrace_iff_exists_socle_ne_zero`), yielding existence of Gorenstein traces (`IsLocalRing.IsGorensteinArtin.exists_isGorensteinTrace`).
3. **Isolated hypersurface singularity germs (`SingularityTheory.IsIsolatedHypersurfaceGerm`)**: regular-sequence property of `(∂₀f, …, ∂ₙf)` in `analyticGerms ℂ 0`, finite-dimensionality, positive `ℂ`-dimension, local Artinian Gorenstein structure, and Gorenstein-trace existence for the analytic Milnor algebra, alongside smooth-germ and non-isolated (`z₀²`) witnesses.
4. **Module of relative differentials (`Brieskorn.RelativeDifferentials`) and explicit Brieskorn–Pham and Morse Grothendieck residue traces**: `Ω_f = Ω^{n + 1} ⧸ (df ∧ Ωⁿ)` with `O`-linear isomorphism to `O ⧸ J(f)`, `k`-linear isomorphism to `MilnorAlgebra`, and `k[X]`-linear identification with `H''(f) ⧸ H'(f)`, plus explicit `GorensteinTrace` constructions for Brieskorn–Pham polynomials, formal power series, and analytic germs, and for nondegenerate Morse singularities.

**Main declarations**

- `TauCeti.analyticGerms.directionalDeriv`, `TauCeti.analyticGerms.partialDeriv`, `TauCeti.analyticGerms.euclideanCoord`, `TauCeti.analyticGerms.partialDeriv_comm`, `TauCeti.analyticGerms.mem_maximalIdeal_sq_iff_eval_partialDeriv`.
- `IsLocalRing.isGorensteinTrace_iff_exists_socle_ne_zero`, `IsLocalRing.IsGorensteinArtin.exists_isGorensteinTrace`.
- `SingularityTheory.IsFiniteMilnorGerm`, `SingularityTheory.IsIsolatedHypersurfaceGerm`, `SingularityTheory.IsIsolatedHypersurfaceGerm.isRegular_partialDeriv`, `SingularityTheory.IsIsolatedHypersurfaceGerm.isGorensteinArtin_milnorAlgebra`, `SingularityTheory.IsIsolatedHypersurfaceGerm.exists_isGorensteinTrace`.
- `Brieskorn.RelativeDifferentials`, `Brieskorn.mkRelativeDifferentials`, `Brieskorn.relativeDifferentialsEquivQuot`, `Brieskorn.relativeDifferentialsEquivMilnor`, `Brieskorn.brieskornQuotEquivRelativeDifferentials`.
- `MvPolynomial.brieskornPhamResidueTrace`, `MvPowerSeries.brieskornPhamResidueTrace`, `SingularityTheory.brieskornPhamGerm`, `SingularityTheory.brieskornPhamGermMilnorAlgEquiv`, `SingularityTheory.brieskornPhamGermMilnorBasis`, `SingularityTheory.brieskornPhamGermResidueTrace`, `SingularityTheory.morseMilnorAlgEquiv`, `SingularityTheory.morseResidueTrace`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Scheja & Storch 1975](https://doi.org/10.1515/crll.1975.278-279.174), *Über Spurfunktionen bei vollständigen Durchschnitten*; [Hertling 2002](https://doi.org/10.1017/cbo9780511543104), *Frobenius Manifolds and Moduli Spaces for Singularities*


### Hasse–Schmidt Derivations and Universal Jet Algebras

`PaperLib.AlgebraicGeometry.SingularityTheory.HasseSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/HasseSchmidt.lean) · 107 public theorems · 31 definitions · 1,022 lines

Over any commutative ring $k$, this module develops truncated polynomial units and square-zero extensions, order-$m$ Hasse–Schmidt derivations, universal $m$-th Hasse–Schmidt algebras $\mathrm{HS}^m_{A/k}$, universal adjunctions, and localization compatibility.

**Main declarations**

- `AdjoinRoot.truncCoeff`, `AdjoinRoot.truncEquivPi`, `AdjoinRoot.isUnit_iff_truncCoeff_zero`, `AdjoinRoot.truncQuot`, `AdjoinRoot.truncStep`, `AdjoinRoot.kerTruncStepEquiv`
- `Algebra.HasseSchmidtDeriv`, `Algebra.HasseSchmidtAlgebra`, `Algebra.HasseSchmidtAlgebra.jetGen`
- `Algebra.HasseSchmidtAlgebra.algHomEquivDeriv`, `Algebra.HasseSchmidtAlgebra.derivEquivAlgHomTrunc`, `Algebra.HasseSchmidtAlgebra.algHomEquivTrunc`, `Algebra.HasseSchmidtAlgebra.hasseSchmidtZeroEquiv`
- `Algebra.HasseSchmidtAlgebra.isLocalization_away`, `Algebra.HasseSchmidtAlgebra.localizationAwayEquiv`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Ishii 2018](https://doi.org/10.1007/978-4-431-56837-7), *Introduction to Singularities*; [Ein & Mustață 2009](https://doi.org/10.1090/pspum/080.2/2483946), *Jet schemes and singularities*


### Holomorphic Contact Flows and Thom–Mather Local Trivialization

`PaperLib.AlgebraicGeometry.SingularityTheory.HolomorphicFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/HolomorphicFlow.lean) · 12 public theorems · 10 definitions · 1,011 lines

This module develops the complex-analytic Thom–Mather unfolding trivialization engine for 1-parameter holomorphic families of hypersurface germs in $(\mathbb{C}^n, 0)$, together with finite-complement connectedness in $\mathbb{C}$ for propagating local equivalence relations:

1. **Local origin-fixing holomorphic ODE flow** (`SingularityTheory.exists_holomorphic_flow_fixing_zero`): integrates $\frac{d}{dt}\Phi_t(x) = -(s - s_0)\, V(\Phi_t(x), s_0 + t(s - s_0))$ on $t \in [0, 1]$ via a Banach contraction on bounded holomorphic displacements over $[-1/2, 3/2]$.
2. **Thom–Mather local contact trivialization** (`SingularityTheory.exists_contact_trivialization_nhds`, `SingularityTheory.exists_contact_trivialization_nhds_of_deriv`): integrates $\partial_s F = a F + D_x F(V)$ along $\Phi_t$ to construct an origin-fixing local biholomorphism $\Theta$ and nonvanishing analytic unit $u$ with $F(\Theta(x), s) = u(x)\, F(x, s_0)$ near $0$.
3. **Finite-complement connectedness in $\mathbb{C}$** (`SingularityTheory.isPathConnected_compl_finite_complex`, `SingularityTheory.isConnected_compl_finite_complex`, `SingularityTheory.isPreconnected_compl_finite_complex`, `SingularityTheory.rel_of_locally_rel_on_compl_finite`, `SingularityTheory.rel_of_locally_rel_on_compl_finite_of_equivalence`).
4. **Sharpness and non-vacuity witnesses** (`SingularityTheory.not_isPreconnected_compl_singleton_real`, `SingularityTheory.exists_locally_rel_not_rel_compl_singleton_real`, `SingularityTheory.not_exists_origin_fixing_flow_of_drift`, `SingularityTheory.exists_contact_trivialization_quadric_family`).

**Main declarations**

- `SingularityTheory.exists_holomorphic_flow_fixing_zero`.
- `SingularityTheory.exists_contact_trivialization_nhds`, `SingularityTheory.exists_contact_trivialization_nhds_of_deriv`.
- `SingularityTheory.isPathConnected_compl_finite_complex`, `SingularityTheory.isConnected_compl_finite_complex`, `SingularityTheory.isPreconnected_compl_finite_complex`, `SingularityTheory.rel_of_locally_rel_on_compl_finite`, `SingularityTheory.rel_of_locally_rel_on_compl_finite_of_equivalence`.
- `SingularityTheory.not_isPreconnected_compl_singleton_real`, `SingularityTheory.exists_locally_rel_not_rel_compl_singleton_real`, `SingularityTheory.not_exists_origin_fixing_flow_of_drift`, `SingularityTheory.exists_contact_trivialization_quadric_family`.

**Sources**: [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Mather 1968](https://doi.org/10.1007/bf02698926), *Stability of C∞ mappings, III. Finitely determined map-germs*


### Holomorphic Function Germs, Coordinate Derivations, Jet Quotients, and Automorphism Lifting

`PaperLib.AlgebraicGeometry.SingularityTheory.HolomorphicGerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/HolomorphicGerm.lean) · 50 public theorems · 7 definitions · 1,045 lines

For the regular local UFD $\mathcal{O}_{\mathbb{C}^n, 0} = \mathrm{analyticGerms}\;\mathbb{C}\;0$ of convergent holomorphic function germs at $0 \in \mathbb{C}^n$, this module develops centered holomorphic coordinates (`holomorphicCoord`), commuting partial derivations (`analyticCoordDeriv`) with chain rule, polynomial-to-germ jet and co-Artinian quotient algebra isomorphisms (`quotientMaximalIdealPowAlgEquiv`, `quotientIdealMapMvPolynomialToGermAlgEquiv`), the universal coordinate basis of $\mathbb{C}$-derivations (`derivation_eq_sum_analyticCoordDeriv`), Saito--Yau logarithmic-derivative vanishing, automatic locality of scalar germ algebra maps (`instIsLocalHomAlgHom`), biholomorphic realization of automorphisms (`exists_openPartialHomeomorph_of_algEquiv`), and ambient lifting of singular quotient isomorphisms (`exists_algEquiv_of_quotient_algEquiv`).

**Main declarations**

- `SingularityTheory.holomorphicCoord`, `SingularityTheory.maximalIdeal_eq_span_holomorphicCoord`, `SingularityTheory.irreducible_holomorphicCoord`, `SingularityTheory.analyticCoordDeriv`, `SingularityTheory.analyticCoordDeriv_pullbackAlgHom`
- `SingularityTheory.mvPolynomialToGerm_mem_maximalIdeal_pow_iff`, `SingularityTheory.exists_mvPolynomial_sub_mem_maximalIdeal_pow`, `SingularityTheory.quotientMaximalIdealPowAlgEquiv`, `SingularityTheory.quotientIdealMapMvPolynomialToGermAlgEquiv`
- `SingularityTheory.derivation_eq_sum_analyticCoordDeriv`, `SingularityTheory.eq_zero_of_mem_maximalIdeal_of_forall_analyticCoordDeriv_mem_span`
- `SingularityTheory.eval_algHom_apply`, `SingularityTheory.instIsLocalHomAlgHom`, `SingularityTheory.existsUnique_algHom_holomorphicCoord`, `SingularityTheory.liftHolomorphicCoord`, `SingularityTheory.exists_openPartialHomeomorph_of_algEquiv`, `SingularityTheory.exists_algEquiv_of_quotient_algEquiv`

**Sources**: [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*


### Right Equivalence of Weighted Homogeneous Polynomials with Equal Jacobian Ideals

`PaperLib.AlgebraicGeometry.SingularityTheory.JacobianEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/JacobianEquiv.lean) · 19 public theorems · 11 definitions · 1,481 lines

This module develops right equivalence (`R`-equivalence) for multivariate polynomials over $\mathbb{C}$ and proves Ahmed's theorem that two weighted-homogeneous polynomials of positive degree and positive integer weights with identical Jacobian ideals are right equivalent.

**Main declarations**

- `MvPolynomial.IsRightEquivalent`, `MvPolynomial.isRightEquivalent_def`, `MvPolynomial.isRightEquivalent_refl`, `MvPolynomial.IsRightEquivalent.symm`, `MvPolynomial.IsRightEquivalent.trans`, `MvPolynomial.isRightEquivalent_equivalence`.
- `MvPolynomial.withLpDiffeomorph`, `MvPolynomial.withLpDiffeomorph_def`, `MvPolynomial.isRightEquivalent_iff_euclideanSpace`.
- `MvPolynomial.higherWeightJacobianIdeal`, `MvPolynomial.higherWeightJacobianIdeal_def`, `MvPolynomial.higherWeightJacobianIdeal_eq_of_jacobianIdeal_eq`, `MvPolynomial.exists_linearEquiv_jacobian_block`.
- `MvPolynomial.isRightEquivalent_of_jacobianIdeal_eq`, `MvPolynomial.isRightEquivalent_of_jacobianIdeal_eq_euclideanSpace`.
- `MvPolynomial.cusp_jacobianIdeal_rightEquivalent_witness`, `MvPolynomial.degree_zero_not_isRightEquivalent_witness`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Saito 1971](https://doi.org/10.1007/bf01405360), *Quasihomogene isolierte Singularitäten von Hyperflächen*; [Mather & Yau 1982](https://doi.org/10.1007/bf01399504), *Classification of isolated hypersurface singularities by their moduli algebras*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*


### Global Jet Schemes, Formal Arc Schemes, Kolchin Irreducibility, and Mustață's Criterion

`PaperLib.AlgebraicGeometry.SingularityTheory.JetScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/JetScheme.lean) · 43 public theorems · 28 definitions · 993 lines

For any scheme $X$ over $\mathrm{Spec}(k)$, the presheaves of universal Hasse–Schmidt algebras $U \mapsto \mathrm{HS}^m_{\Gamma(X, U)/k}$ and universal formal arc algebras $U \mapsto \mathrm{HS}^\infty_{\Gamma(X, U)/k}$ on affine opens are coequifibered over $\mathcal{O}_X$ and glue to the global $m$-jet scheme $\mathcal{L}_m(X)$ and formal arc scheme $\mathcal{L}_\infty(X)$, affine over $X$ with affine truncation morphisms $\pi_{m', m} : \mathcal{L}_{m'}(X) \to \mathcal{L}_m(X)$. Over an integral domain $k$, polynomial jet and arc schemes are irreducible, and we prove the general projective-limit Kolchin irreducibility criterion together with complete-intersection jet ideal height bounds and Mustață's open-complement dimensional criteria for pure-dimensionality and irreducibility.

**Main declarations**

- `AlgebraicGeometry.Scheme.JetPts`, `AlgebraicGeometry.Scheme.jetFunctor`, `AlgebraicGeometry.Scheme.jetFunctorTrunc`: the $m$-jet functor $\mathcal{L}_m(X)$ and its truncation transformations.
- `AlgebraicGeometry.Scheme.specOverEquivAlgHom`, `AlgebraicGeometry.Scheme.affineJetPtsEquiv`, `AlgebraicGeometry.Scheme.affineArcPtsEquiv`: affine representability of $m$-jets and formal arcs.
- `AlgebraicGeometry.Scheme.jetScheme`, `AlgebraicGeometry.Scheme.jetSchemeToBase`, `AlgebraicGeometry.Scheme.jetSchemeTrunc`: global $m$-jet scheme $\mathcal{L}_m(X)$ with affine structure and transition morphisms and affine chart pullbacks.
- `AlgebraicGeometry.Scheme.arcScheme`, `AlgebraicGeometry.Scheme.arcSchemeToBase`, `AlgebraicGeometry.Scheme.arcSchemeToJet`: global formal arc scheme $\mathcal{L}_\infty(X)$ and affine projections to $\mathcal{L}_m(X)$ and $X$.
- `AlgebraicGeometry.Scheme.exists_factor_affineOpen_of_isLocalRing`, `AlgebraicGeometry.Scheme.exists_factor_affineOpen_of_powerSeries`: affine-open factorization of morphisms from $\mathrm{Spec}(S)$ of a local ring $S$ and formal arcs $\mathrm{Spec}(R\llbracket t \rrbracket)$.
- `AlgebraicGeometry.Scheme.irreducibleSpace_spec_hasseSchmidt_mvPolynomial`, `AlgebraicGeometry.Scheme.irreducibleSpace_spec_arcAlgebra_mvPolynomial`, `TopologicalSpace.irreducibleSpace_of_projectiveLimit`: Kolchin irreducibility for polynomial jet and arc schemes and for general topological projective limits.
- `Algebra.HasseSchmidtAlgebra.mvPolynomialQuotientPresentation`, `Algebra.HasseSchmidtAlgebra.height_ge_of_isMaximal_quotient`, `Algebra.HasseSchmidtAlgebra.isPureDimensional_primeSpectrum_quotient`: complete-intersection maximal-ideal height lower bound and pure-dimensionality of $\mathrm{Spec}(\mathrm{HS}^m_{A/k})$.
- `TauCeti.isPureDimensional_iff_topologicalKrullDim_compl_le`, `TauCeti.irreducibleSpace_iff_topologicalKrullDim_compl_lt`: open-complement Krull-dimensional characterizations of pure-dimensionality and irreducibility.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Mustață 2001](https://doi.org/10.1007/s002220100152), *Jet schemes of locally complete intersection canonical singularities*; [Ein & Mustață 2009](https://doi.org/10.1090/pspum/080.2/2483946), *Jet schemes and singularities*; [Ishii 2018](https://doi.org/10.1007/978-4-431-56837-7), *Introduction to Singularities*


### Jacobian Ideals, Milnor Algebras, and Tjurina Algebras

`PaperLib.AlgebraicGeometry.SingularityTheory.MilnorAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/MilnorAlgebra.lean) · 75 public theorems · 42 definitions · 1,136 lines

This module develops the commutative-algebraic theory of hypersurface singularities attached to a derivation frame $\partial = (\partial_i)_{i \in \sigma}$ on a commutative $k$-algebra $A$, with specializations to $k[z_i]$ and $k\llbracket z_i \rrbracket$, Nakayama finiteness criteria, Euler / weighted-homogeneous Tjurina--Milnor isomorphisms, and Brieskorn--Pham monomial bases.

**Main declarations**

- `RingTheory.jacobianIdeal`, `RingTheory.MilnorAlgebra`, `RingTheory.mkMilnor`, `RingTheory.milnorNumber`, `RingTheory.HasFiniteMilnorNumber`, `RingTheory.tjurinaIdeal`, `RingTheory.TjurinaAlgebra`, `RingTheory.milnorToTjurina`, `RingTheory.tjurinaNumber`.
- `RingTheory.milnorNumber_lt_top_iff_exists_maximalIdeal_pow_le`, `RingTheory.milnorNumber_lt_top_iff_maximalIdeal_le_radical`, `RingTheory.milnorNumber_lt_top_iff_radical_eq_maximalIdeal`: Nakayama finiteness criteria.
- `RingTheory.tjurinaNumber_le_milnorNumber`, `RingTheory.milnorEquivTjurinaOfEuler`, `MvPolynomial.milnorEquivTjurinaOfWeightedHomogeneous`: Tjurina--Milnor inequality & Euler iso.
- `MvPolynomial.brieskornPham`, `MvPolynomial.brieskornPhamMilnorBasis`, `MvPolynomial.milnorNumber_brieskornPham`, `MvPowerSeries.brieskornPham`, `MvPowerSeries.brieskornPhamMilnorBasis`, `MvPowerSeries.milnorNumber_brieskornPham`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*


### Regular Milnor Radii, Milnor Tubes, and Spherical Milnor Fiber Bundles

`PaperLib.AlgebraicGeometry.SingularityTheory.MilnorFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/MilnorFibration.lean) · 43 public theorems · 21 definitions · 874 lines

Flags: 1 formalization caveat

This module develops the topological foundation of complex hypersurface singularities on canonical Hermitian Euclidean space $\mathbb{C}^{n+1}$ (`EuclideanSpace ℂ (Fin (n + 1))`): Hermitian sphere transversality, properness of the restricted Milnor tube projection, and the locally trivial spherical Milnor `FiberBundle` over $S^1$ with its finite-order geometric monodromy under weighted circle-action homogeneity.

**Main declarations**

- `MilnorFibration.complexGradient`, `MilnorFibration.criticalLocus`, `MilnorFibration.conjVec`, `MilnorFibration.IsRegularMilnorRadius`, `MilnorFibration.singularityLink`, `MilnorFibration.puncturedDisc`, `MilnorFibration.milnorTube`, `MilnorFibration.milnorTubeMap`, `MilnorFibration.milnorFiber`.
- `MilnorFibration.isRegularMilnorRadius_of_weighted_euler`, `MilnorFibration.isRegularMilnorRadius_weightedHomogeneous_mvPolynomial`, `MilnorFibration.isProperMap_milnorTubeMap`.
- `MilnorFibration.weightedCircleFlow`, `MilnorFibration.weightedCircleFlowComplement`, `MilnorFibration.sphericalComplement`, `MilnorFibration.sphericalMilnorMap`, `MilnorFibration.sphericalMilnorFiber`, `MilnorFibration.SphericalFiberFamily`, `MilnorFibration.sphericalTotalSpaceHomeomorph`, `MilnorFibration.sphericalMilnorTrivSlit`, `MilnorFibration.sphericalMilnorTrivComplOne`, `MilnorFibration.sphericalMilnorFiberBundle`, `MilnorFibration.geometricMonodromyHomeomorph`, `MilnorFibration.geometricMonodromyHomeomorph_iterate_eq_id`, `MilnorFibration.geometricMonodromyHomeomorph_iterate_eq_refl`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1988](https://doi.org/10.1007/978-1-4612-3940-6), *Singularities of Differentiable Maps*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*


### Morse Vanishing Spheres and Strong Deformation Retraction of the Milnor Fiber

`PaperLib.AlgebraicGeometry.SingularityTheory.MorseSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/MorseSphere.lean) · 9 public theorems · 6 definitions · 398 lines

This module proves that for the standard nondegenerate holomorphic Morse quadric $f(z) = \sum_{j=0}^n z_j^2$ on $\mathbb{C}^{n+1}$ (`EuclideanSpace ℂ (Fin (n + 1))`), the real slice $\Sigma_t = \{x + \sqrt{-1}\cdot 0 : \|x\|^2 = t\}$ ($0 < t < \varepsilon^2$) is embedded in the Milnor fiber $F_{f,\varepsilon,t}$, homeomorphic to the Euclidean $n$-sphere $S^n_{\sqrt{t}} \subseteq \mathbb{R}^{n+1}$, and is an explicit strong deformation retract of $F_{f,\varepsilon,t}$ (hence homotopy equivalent to $F_{f,\varepsilon,t}$).

**Main declarations**

- `MilnorFibration.morseQuadric`, `MilnorFibration.vanishingSphere`, `MilnorFibration.vanishingSphere_subset_milnorFiber`: holomorphic Morse quadric, embedded real vanishing sphere $\Sigma_t$, and inclusion $\Sigma_t \subseteq F_{f,\varepsilon,t}$.
- `MilnorFibration.euclideanSphereHomeomorphVanishingSphere`: explicit homeomorphism $S^n_{\sqrt{t}} \simeq_t \Sigma_t$.
- `MilnorFibration.morseDeformationHomotopy`, `MilnorFibration.exists_strong_deformation_retraction_morse_milnorFiber`, `MilnorFibration.vanishingSphereHomotopyEquivMilnorFiber`: explicit deformation homotopy, strong deformation retraction of $F_{f,\varepsilon,t}$ onto $\Sigma_t$, and homotopy equivalence $\Sigma_t \simeq_h F_{f,\varepsilon,t}$.

**Sources**: [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Arnold, Gusein-Zade & Varchenko 1988](https://doi.org/10.1007/978-1-4612-3940-6), *Singularities of Differentiable Maps*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*


### Real Milnor Fibrations, Angular Gradients, and the Strong Milnor Criterion

`PaperLib.AlgebraicGeometry.SingularityTheory.RealMilnorFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/RealMilnorFibration.lean) · 51 public theorems · 19 definitions · 1,479 lines

Differential-topological and semialgebraic theory of spherical Milnor fibrations for smooth and real-semialgebraic maps $f : \mathbb{C}^{n+1} \to \mathbb{C}$ on `EuclideanSpace ℂ (Fin (n + 1))`, following J. Milnor, *Singular Points of Complex Hypersurfaces* (1968), and R. N. Araújo dos Santos and M. Tibăr, *Real map germs and higher open books*, Geometriae Dedicata 147 (2010), 177--185.

**Public declarations** (extracted from source; the module docstring lists none)

`realSingularSet`, `realSingularSet_def`, `mem_realSingularSet_iff`, `wirtingerGradient`, `wirtingerGradient_def`, `wirtingerGradient_apply`, `antiComplexGradient`, `antiComplexGradient_def`, `antiComplexGradient_apply`, `fderiv_real_apply_eq_sum_wirtinger`, `wirtingerGradient_eq_complexGradient`, `antiComplexGradient_eq_zero_of_differentiableAt`, `milnorArgVector`, `milnorArgVector_def`, `milnorArgVector_apply`, `inner_milnorArgVector_eq`, `hasFDerivAt_div_norm_of_differentiableAt`, `milnorSetArg`, `milnorSetArg_def`, `mem_milnorSetArg_iff`, `mem_milnorSetArg_of_milnorArgVector_eq_zero`, `mem_realSingularSet_of_milnorArgVector_eq_zero`, `milnorSetArg_eq_empty_of_holomorphic_euler`, `IsPuncturedWeaklyIsolatedRealSingularity`, `isPuncturedWeaklyIsolatedRealSingularity_def`, `HasWeaklyIsolatedRealSingularity`, `hasWeaklyIsolatedRealSingularity_def`, `HasWeaklyIsolatedRealSingularity.apply_zero`, `HasWeaklyIsolatedRealSingularity.isPuncturedWeaklyIsolatedRealSingularity`, `hasWeaklyIsolatedRealSingularity_iff`, `IsPuncturedIsolatedRealSingularity`, `isPuncturedIsolatedRealSingularity_def`, `IsPuncturedIsolatedRealSingularity.isPuncturedWeaklyIsolatedRealSingularity`, `HasIsolatedRealSingularity`, `hasIsolatedRealSingularity_def`, `HasIsolatedRealSingularity.isPuncturedIsolatedRealSingularity`, `HasIsolatedRealSingularity.hasWeaklyIsolatedRealSingularity`, `IsSmoothSphericalMilnorBundle`, `isSmoothSphericalMilnorBundle_def`, `SatisfiesStrongMilnorCondition` …

**Sources**: [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Ruas & dos Santos 2005](https://doi.org/10.1007/s00229-005-0555-4), *Real Milnor Fibrations and (C)-Regularity*


### Scherk Compactification Prolongation and Jacobian Stabilization

`PaperLib.AlgebraicGeometry.SingularityTheory.ScherkCompactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/ScherkCompactification.lean) · 7 public theorems · 3 definitions · 578 lines

Given an isolated complex hypersurface singularity germ `f` at `0 ∈ ℂ^{n + 1}`, Scherk's high-degree diagonal prolongation adds `∑_{i=0}^n z_i^d` to `f`. For sufficiently large `d ≥ d₀`, the Jacobian ideal stabilizes (`J(f + ∑_{i=0}^n z_i^d) = J(f)`), the prolonged germ remains an isolated hypersurface singularity germ, and the module of top relative differentials `Ω_f` is canonically `ℂ`-linearly isomorphic to `Ω_{f + ∑_{i=0}^n z_i^d}`.

**Main declarations**

- `SingularityTheory.scherkProlongationGerm`, `SingularityTheory.scherkProlongationGerm_def`, `SingularityTheory.partialDeriv_scherkProlongationGerm`.
- `SingularityTheory.exists_jacobianIdeal_scherkProlongationGerm_eq`, `SingularityTheory.scherkProlongationRelDiffEquiv`, `SingularityTheory.scherkProlongationRelDiffEquiv_mk`, `SingularityTheory.scherkProlongationRelDiffEquiv_mk_volForm`.
- `SingularityTheory.exists_scherkProlongation_trace_eq`.
- `SingularityTheory.scherkProlongationGerm_quadric_sharpness`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1988](https://doi.org/10.1007/978-1-4612-3940-6), *Singularities of Differentiable Maps*; [Kulikov 1998](https://doi.org/10.1017/cbo9780511758928), *Mixed Hodge Structures and Singularities*; [Scherk 1980](https://doi.org/10.1007/bf01390256), *On the monodromy theorem for isolated hypersurface singularities*; [Scherk & Steenbrink 1985](https://doi.org/10.1007/bf01456138), *On the mixed Hodge structure on the cohomology of the Milnor fibre*; [Brieskorn 1970](https://doi.org/10.1007/bf01155695), *Die Monodromie der isolierten Singularitäten von Hyperflächen*


### Algebraic Sebastiani--Thom Tensor Decompositions

`PaperLib.AlgebraicGeometry.SingularityTheory.SebastianiThom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/SebastianiThom.lean) · 20 public theorems · 7 definitions · 572 lines

This module proves the algebraic Sebastiani--Thom isomorphism $M(f) \otimes_k M(g) \simeq_k M(f \boxplus g)$ and Milnor number multiplicativity $\mu(f \boxplus g) = \mu(f) \cdot \mu(g)$ for disjoint-variable joins $f(x) + g(y)$ in both multivariate polynomial algebras $k[x_i, y_j]$ (over any commutative ring $k$) and multivariate formal power series algebras $k\llbracket x_i, y_j \rrbracket$ (over any field $k$ with finite variable sets and finite Milnor numbers, using the coefficient-slice operator).

**Main declarations**

- `MvPolynomial.sebastianiThomJoin`, `MvPolynomial.sebastianiThomAlgEquiv`, `MvPolynomial.milnorNumber_sebastianiThomJoin`, `MvPolynomial.hasFiniteMilnorNumber_sebastianiThomJoin`: polynomial Sebastiani--Thom join, canonical $k$-algebra isomorphism, and Milnor number multiplicativity.
- `MvPowerSeries.sebastianiThomJoin`, `MvPowerSeries.sebastianiThomAlgHom`, `MvPowerSeries.sebastianiThomAlgHom_injective`, `MvPowerSeries.sebastianiThomAlgEquiv`, `MvPowerSeries.milnorNumber_sebastianiThomJoin`, `MvPowerSeries.hasFiniteMilnorNumber_sebastianiThomJoin`: formal power series Sebastiani--Thom join, unconditional injectivity via dual coefficient slicing, $k$-algebra isomorphism, and Milnor number multiplicativity.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1988](https://doi.org/10.1007/978-1-4612-3940-6), *Singularities of Differentiable Maps*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Sebastiani & Thom 1971](https://doi.org/10.1007/bf01390095), *Un résultat sur la monodromie*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


### Simple Plane Curve Singularities ($A_k$), Cotangent Spaces, and Singularity Profiles

`PaperLib.AlgebraicGeometry.SingularityTheory.SimpleCurveSingularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/SimpleCurveSingularity.lean) · 131 public theorems · 21 definitions · 1,105 lines

Commutative-algebraic and numerical theory of standard plane curve singularities of type $A_k$ ($y^2 - x^{k+1} = 0$, $k \ge 0$) in $R[x, y]$ and $R\llbracket x, y \rrbracket$: weighted homogeneity, regularity, Jacobian/Tjurina ideals $(x^k, y)$, explicit `Fin k` monomial bases, $\mu(A_k) = \tau(A_k) = \dim_K T^1 = k$, unobstructedness $T^2 = 0$, the Milnor--Jung identity $\mu + r = 2\delta + 1$, finite $A_k$-singularity profiles `d : ℕ →₀ ℕ`, and concrete `[Nontrivial]` witnesses over $\mathbb{Q}$.

**Main declarations**

- `MvPolynomial.aSingularity`, `isWeightedHomogeneous_aSingularity`, `isRegular_aSingularity`, `jacobianIdeal_aSingularity`, `tjurinaIdeal_aSingularity_eq_jacobianIdeal`, `aSingularityMilnorEquivTjurina`, `aSingularityMilnorBasis`, `aSingularityTjurinaBasis`, `milnorNumber_aSingularity`, `tjurinaNumber_aSingularity`, `finrank_tjurinaAlgebra_aSingularity`, `aSingularityCotangentT1EquivTjurina`, `length_intrinsicCotangentT1_aSingularity`, `finrank_intrinsicCotangentT1_aSingularity`, `subsingleton_presentationT2_aSingularity`.
- `MvPowerSeries.aSingularity`, `coe_aSingularity`, `jacobianIdeal_aSingularity`, `tjurinaIdeal_aSingularity_eq_jacobianIdeal`, `aSingularityMilnorEquivTjurina`, `aSingularityMilnorBasis`, `aSingularityTjurinaBasis`, `milnorNumber_aSingularity`, `tjurinaNumber_aSingularity`.
- `RingTheory.aSingularityDelta`, `aSingularityBranches`, `aSingularityEquisingularExcess`, `milnor_jung_aSingularity`, `aSingularityDelta_add_equisingularExcess`, `aSingularityDelta_eq_self_iff`.
- `RingTheory.IsASingularityProfile`, `aProfileTjurina`, `aProfileDelta`, `aProfileEquisingularExcess`, `aProfileCount`, `aProfileOddCount`, `aProfileEvenCount`, `aProfileDelta_add_equisingularExcess`, `aProfileDelta_le_aProfileTjurina`, `aProfileDelta_eq_aProfileTjurina_iff`, `two_mul_aProfileDelta_eq`, `aSingularity_node_witness`, `aSingularity_cusp_witness`, `aSingularity_tacnode_witness`, `aSingularity_smooth_witness`, `exists_aSingularityProfile_witnesses`.

**Sources**: [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Arnold, Gusein-Zade & Varchenko 1985](https://doi.org/10.1007/978-1-4612-5154-5), *Singularities of Differentiable Maps*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*


### Weighted Hilbert Series, Milnor--Orlik Formula, Gorenstein Symmetry, and Steenbrink Parity

`PaperLib.AlgebraicGeometry.SingularityTheory.WeightedHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/WeightedHilbert.lean) · 34 public theorems · 9 definitions · 1,199 lines

Flags: 2 formalization caveats

This module develops the weighted Hilbert series theory of polynomial Milnor algebras $M_{\mathrm{poly}}(f) = k[X_i : i \in \sigma] / J_f$ for weighted-homogeneous polynomials $f$ of degree $d$ with positive weights $w : \sigma \to \mathbb{N}$ and finite Milnor number:

1. **Weighted Hilbert series and regular-sequence product formula**: `MvPolynomial.milnorHilbertSeries`, `MvPolynomial.mvPolynomial_hilbertSeries_mul_prod`, `MvPolynomial.weight_lt_degree_of_hasFiniteMilnorNumber_nontrivial`, weak regularity of $(\partial_{X_i} f)$ via formal power series lifting and weighted-homogeneous reflection, `MvPolynomial.milnorHilbertSeries_mul_prod`, and the truncated Hilbert polynomial `MvPolynomial.milnorHilbertPoly` with degree cutoff at $D = |\sigma| d - 2 \sum_i w_i$.
2. **Milnor--Orlik dimension formula and Gorenstein palindromic symmetry**: internal direct-sum finiteness (`MvPolynomial.finrank_milnorAlgebra_eq_sum_weightedJacobianPiece`), the Milnor--Orlik formula `MvPolynomial.finrank_milnorAlgebra_eq_prod_div_sub_one`, palindromic symmetry `MvPolynomial.finrank_weightedJacobianPiece_sub`, and the Calabi--Yau five-variable top piece `MvPolynomial.finrank_weightedJacobianPiece_calabiYau_top`.
3. **Steenbrink spectral parity in five variables**: `MvPolynomial.steenbrinkSpectralDeg`, `MvPolynomial.steenbrinkMuPlus`, `MvPolynomial.steenbrinkMuMinus`, `MvPolynomial.steenbrinkMuZero`, `MvPolynomial.algebraicCNFormula`, `MvPolynomial.even_steenbrinkMuZero`, and `MvPolynomial.odd_algebraicCNFormula`.

**Main declarations**

- `MvPolynomial.milnorHilbertSeries`, `MvPolynomial.mvPolynomial_hilbertSeries_mul_prod`, `MvPolynomial.weight_lt_degree_of_hasFiniteMilnorNumber_nontrivial`, `MvPolynomial.isWeaklyRegular_pderiv_of_equiv`, `MvPolynomial.isWeaklyRegular_pderiv`, `MvPolynomial.milnorHilbertSeries_mul_prod`, `MvPolynomial.finrank_weightedJacobianPiece_eq_zero_of_gt`, `MvPolynomial.milnorHilbertPoly`, `MvPolynomial.milnorHilbertPoly_mul_prod`.
- `MvPolynomial.isInternal_weightedJacobianPiece`, `MvPolynomial.finrank_milnorAlgebra_eq_sum_weightedJacobianPiece`, `MvPolynomial.finrank_milnorAlgebra_eq_prod_div_sub_one`, `MvPolynomial.finrank_weightedJacobianPiece_sub`, `MvPolynomial.finrank_weightedJacobianPiece_calabiYau_top`.
- `MvPolynomial.steenbrinkSpectralDeg`, `MvPolynomial.steenbrinkMuPlus`, `MvPolynomial.steenbrinkMuMinus`, `MvPolynomial.steenbrinkMuZero`, `MvPolynomial.algebraicCNFormula`, `MvPolynomial.even_steenbrinkMuZero`, `MvPolynomial.odd_algebraicCNFormula`.

**Sources**: [Arnold, Gusein-Zade & Varchenko 1988](https://doi.org/10.1007/978-1-4612-3940-6), *Singularities of Differentiable Maps*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*; [Milnor & Orlik 1970](https://doi.org/10.1016/0040-9383(70)90061-3), *Isolated singularities defined by weighted homogeneous polynomials*; [Saito 1971](https://doi.org/10.1007/bf01405360), *Quasihomogene isolierte Singularitäten von Hyperflächen*; [Steenbrink 1977](https://doi.org/10.1007/978-94-010-1289-8_15), *Mixed Hodge Structure on the Vanishing Cohomology*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*


### Weighted Graded Pieces of Polynomial Milnor Algebras, Steenbrink Kernels, and Diagonal Symmetries

`PaperLib.AlgebraicGeometry.SingularityTheory.WeightedJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/WeightedJacobian.lean) · 55 public theorems · 9 definitions · 1,194 lines

This module develops reusable algebraic infrastructure for weighted-graded pieces of polynomial Jacobian (Milnor) algebras $M_{\mathrm{poly}}(f) = k[X_i : i \in \sigma] / J_f$:

1. **Graded pieces $R(f)_m$**: `MvPolynomial.weightedJacobianPiece w f m`, monomial-spanning characterizations, finite-dimensionality for positive weights, vanishing criteria, and upper/exact `Module.finrank` bounds.
2. **Power-cutoff and modular divisibility vanishing criteria**: vanishing of $R(f)_m$ when coordinate powers outside $T \subseteq \sigma$ lie in $J_f$ and modular weight congruences obstruct bounded exponent vectors, including a four-variable Weierstrass congruence corollary.
3. **Weighted-homogeneous Jacobian ideals and Brieskorn--Pham graded pieces**: weighted homogeneity of partial derivatives and Jacobian ideals, explicit monomial basis and exact dimension formula for `weightedJacobianPiece w (brieskornPham a) d`.
4. **Variable-vanishing evaluation and Steenbrink restriction kernels**: `MvPolynomial.evalZeroOn`, `MvPolynomial.steenbrinkRestrictionMap`, `MvPolynomial.steenbrinkKernel`, restricted graded maps, and exact rank--nullity dimension formulas.
5. **Diagonal rescaling automorphisms and eigenspace decompositions**: commutation of `pderiv` with `MvPolynomial.rescale`, `MvPolynomial.milnorDiagAut`, `MvPolynomial.weightedJacobianPieceDiagEquiv`, monomial-character spanning of eigenspaces, internal direct-sum decompositions, and `Module.finrank` additivity across eigenspaces.
6. **Concrete witnesses over $\mathbb{Q}$**: non-vacuity and vanishing witnesses for Brieskorn--Pham cusps, four-variable Weierstrass congruences, Steenbrink restriction kernels, and diagonal involution eigenspaces.

**Main declarations**

- `MvPolynomial.weightedJacobianPiece`, `MvPolynomial.weightedJacobianPiece_eq_span_monomials`, `MvPolynomial.weightedJacobianPiece_eq_bot_of_forall_mem_jacobianIdeal`, `MvPolynomial.finite_weightedJacobianPiece`, `MvPolynomial.finrank_weightedJacobianPiece_le_card`, `MvPolynomial.finrank_weightedJacobianPiece_eq_card`.
- `MvPolynomial.weightedJacobianPiece_eq_bot_of_not_exists_bounded`, `MvPolynomial.weightedJacobianPiece_eq_bot_of_mod_weights`, `MvPolynomial.weightedJacobianPiece_eq_bot_of_two_var_mod`, `MvPolynomial.weightedJacobianPiece_eq_bot_weierstrass`.
- `MvPolynomial.IsWeightedHomogeneous.pderiv_nat`, `MvPolynomial.mem_jacobianIdeal_iff_weightedHomogeneousComponent_mem`, `MvPolynomial.brieskornPhamWeightedBasis`, `MvPolynomial.finrank_weightedJacobianPiece_brieskornPham`.
- `MvPolynomial.evalZeroOn`, `MvPolynomial.steenbrinkRestrictionMap`, `MvPolynomial.steenbrinkKernel`, `MvPolynomial.steenbrinkRestrictionLinear`, `MvPolynomial.kerSteenbrinkRestrictionLinearEquiv`, `MvPolynomial.finrank_range_add_finrank_steenbrinkKernel`, `MvPolynomial.finrank_target_add_finrank_steenbrinkKernel_of_surjective`.
- `MvPolynomial.pderiv_rescale`, `MvPolynomial.milnorDiagAut`, `MvPolynomial.weightedJacobianPieceDiagEquiv`, `MvPolynomial.eigenspace_weightedJacobianPieceDiagEquiv_eq_span`, `MvPolynomial.isInternal_eigenspace_weightedJacobianPieceDiagEquiv`, `MvPolynomial.finrank_weightedJacobianPiece_eq_sum_eigenspace`.
- `MvPolynomial.brieskornPham_cusp_weighted_witness`, `MvPolynomial.weierstrass_three_weights_witness`, `MvPolynomial.steenbrinkKernel_and_diagAut_witness`.

**Sources**: [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Looijenga 1984](https://doi.org/10.1017/cbo9780511662720), *Isolated Singular Points on Complete Intersections*; [Milnor & Orlik 1970](https://doi.org/10.1016/0040-9383(70)90061-3), *Isolated singularities defined by weighted homogeneous polynomials*; [Saito 1971](https://doi.org/10.1007/bf01405360), *Quasihomogene isolierte Singularitäten von Hyperflächen*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*


### Finite-Field Nullstellensatz Isolated-Singularity Lifting and Calabi--Yau Witnesses

`PaperLib.AlgebraicGeometry.SingularityTheory.WeightedNullstellensatz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/WeightedNullstellensatz.lean) · 7 public theorems · 0 definitions · 536 lines

This module proves finite-field Nullstellensatz and coordinate-power lifting theorems for weighted-homogeneous hypersurface singularities, showing that an isolated singularity over $\overline{\mathbb{F}_p}$ (or coordinate-power membership $X_i^{N_i} \in J(f_p)$ over $\mathbb{Z}/p\mathbb{Z}$) lifts to finite Milnor number over every characteristic-zero field, and provides concrete five-variable Calabi--Yau and four-variable sharpness witnesses.

**Main declarations**

- `MvPolynomial.hasFiniteMilnorNumber_of_forall_exists_X_pow_mem`, `MvPolynomial.exists_X_pow_mem_of_zeroLocus_subset_zero`, `MvPolynomial.hasFiniteMilnorNumber_of_zeroLocus_subset_zero`.
- `MvPolynomial.hasFiniteMilnorNumber_map_charZero_of_forall_exists_X_pow_mem`, `MvPolynomial.hasFiniteMilnorNumber_map_charZero_of_zeroLocus_subset_zero`.
- `MvPolynomial.calabiYau_five_var_chain_witness`, `MvPolynomial.steenbrink_four_var_sharpness_witness`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Milnor & Orlik 1970](https://doi.org/10.1016/0040-9383(70)90061-3), *Isolated singularities defined by weighted homogeneous polynomials*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


### Embedded Topological Equivalence and the Zariski Multiplicity Conjecture

`PaperLib.AlgebraicGeometry.SingularityTheory.ZariskiMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SingularityTheory/ZariskiMultiplicity.lean) · 71 public theorems · 12 definitions · 1,354 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops local embedded topological equivalence (`SingularityTheory.HasSameTopologicalType`) of complex hypersurface germs in $(\mathbb{C}^n, 0)$, local multiplicity at the origin for multivariate polynomials (`mvPolynomialMultiplicity`), holomorphic germs (`germMultiplicity`), and analytic functions (`analyticMultiplicity`), and the open **Zariski multiplicity conjecture** (`SingularityTheory.ZariskiMultiplicityConjectureAt`, `SingularityTheory.ZariskiMultiplicityConjecture`), together with unconditional low-dimensional, `C^1` smooth-germ, and reducedness-sharpness theorems.

**Main declarations**

- `SingularityTheory.HasSameTopologicalType`, `SingularityTheory.hasSameTopologicalType_def`, `SingularityTheory.hasSameTopologicalType_iff`, `SingularityTheory.hasSameTopologicalType_iff_source_mem_nhds`, `SingularityTheory.hasSameTopologicalType_iff_openPartialHomeomorph`, `SingularityTheory.hasSameTopologicalType_iff_eventually`, `SingularityTheory.HasSameTopologicalType.refl`, `symm`, `trans`, `mul_unit`: local embedded topological equivalence of hypersurface germs via `PartialHomeomorph (Fin n → ℂ) (Fin n → ℂ)`.
- `SingularityTheory.mvPolynomialMultiplicity`, `SingularityTheory.mvPolynomialToGerm`, `SingularityTheory.germMultiplicity`, `SingularityTheory.analyticMultiplicity`, `SingularityTheory.germMultiplicity_mvPolynomialToGerm`, `SingularityTheory.analyticMultiplicity_eval_mvPolynomial`, `SingularityTheory.germMultiplicity_mul`, `SingularityTheory.HasFPowerSeriesAt.natCast_le_analyticMultiplicity_iff`: canonical polynomial, formal power series, and analytic germ multiplicities and their exact comparison and additivity.
- `SingularityTheory.ZariskiMultiplicityConjectureAt`, `SingularityTheory.ZariskiMultiplicityConjecture`, `SingularityTheory.mvPolynomialMultiplicity_eq_of_zariskiMultiplicityConjectureAt`, `SingularityTheory.equimultiplicity_family_of_zariskiMultiplicityConjectureAt`: proved under standard Lean axioms, `Prop` predicates for Zariski's multiplicity conjecture and conditional equimultiplicity corollaries.
- `SingularityTheory.hasSameTopologicalType_sq_cube_and_multiplicity_ne`, `SingularityTheory.hasSameTopologicalType_sq_cube_dim_one`, `SingularityTheory.analyticMultiplicity_eq_one_iff_of_c1_contact`, `SingularityTheory.analyticMultiplicity_eq_one_iff_of_c1_diffeomorph`, `SingularityTheory.univariate_squarefree_coeff_one_ne_zero_and_eq`, `SingularityTheory.zariskiMultiplicityConjectureAt_zero`, `SingularityTheory.zariskiMultiplicityConjectureAt_one`, `SingularityTheory.smoothGermPoly_multiplicity_and_squarefree`, `SingularityTheory.ordinaryNodePoly_multiplicity_and_squarefree`, `SingularityTheory.ordinaryCuspPoly_multiplicity_and_squarefree`: unconditional theorems under standard Lean axioms, sharpness counterexamples, and `[Nontrivial]` singularity witnesses.

**Literature-linked results**

- *conjecture, exact match* — Open dimension-indexed Zariski Multiplicity Conjecture (Zariski, 1971; open in general for n >= 2, proved unconditionally here for n = 0 and n = 1) asserting that reduced holomorphic hypersurface germs at 0 in C^n with the same embedded topological type have equal multiplicity at the origin. (1 declaration; Zariski 1971; Lê & Ramanujam 1976)
- *conjecture, exact match* — Open global Zariski Multiplicity Conjecture (Zariski, 1971) asserting across all complex dimensions n that any two reduced holomorphic hypersurface germs at 0 in C^n with the same embedded topological type have equal multiplicity at the origin; formalized as an unproved Prop predicate alongside unconditional n &lt;= 1 and C^1 cases. (1 declaration; Zariski 1971; Lê & Ramanujam 1976)

**Sources**: [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Dimca 1992](https://doi.org/10.1007/978-1-4612-4404-2), *Singularities and Topology of Hypersurfaces*; [Zariski 1971](https://doi.org/10.1090/s0002-9904-1971-12729-5), *Some open questions in the theory of singularities*; [Lê & Ramanujam 1976](https://doi.org/10.2307/2373614), *The Invariance of Milnor's Number Implies the Invariance of the Topological Type*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


