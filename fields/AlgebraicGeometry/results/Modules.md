# Modules

Area `PaperLib.AlgebraicGeometry.Modules` of DeepMind's PaperLib: 30 modules, 875 public theorems, 385 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Coherent/Basic` | 18 | Coherent Sheaves of Modules: Foundations, Zariski Locality, and Affine Characterization |
| `Coherent/Oka` | 14 | Oka-Coherent Schemes, Locally Noetherian Collapse, Finite Pushforward, and Separation Witnesses |
| `Coherent/WeakSerre` | 14 | Weak Serre Structure, `Coh(X)`, `Dᵇ_Coh(X)`, and Monoidal Closure of Coherent Sheaves |
| `Connection/Basic` | 28 | Algebraic Module Connections, Katz's `p`-Curvature, and Cartier's Formula |
| `Connection/CechTotal` | 81 | Twisted de Rham Cartan Calculus, Čech Total Complexes, and Čech Gauss–Manin Connections |
| `Connection/Chart` | 18 | Open-Chart Connections, Chart Higgs Modules, and Geometric Witnesses on `𝔸¹` |
| `Connection/Higgs` | 39 | Higgs Fields, Bundled Higgs Modules, `p`-Curvature Higgs Modules, and Algebraic Witnesses |
| `Connection/HiggsTensor` | 90 | Tensor Products, Symmetric-Group Equivariance, and Exterior Powers of Higgs Modules |
| `DModules/BernsteinSato/BivariateOperator` | 28 | Normal-Ordered Two-Variable Differential Operators and Functional-Equation Reduction |
| `DModules/BernsteinSato/BrieskornTwo` | 1 | Yano's Two-Variable Brieskorn Bernstein–Sato Polynomial Formula |
| `DModules/BernsteinSato/DeformedFourFive` | 2 | Yano's Bernstein–Sato Polynomial for the Deformed `(4, 5)` Curve |
| `DModules/BernsteinSato/Roots` | 12 | Specialization at `s = -1`, Coordinate Base Cases, and Two-Variable Bernstein–Sato Roots |
| `Descent/QuasicoherentLocality` | 24 | Fpqc-Local Module and Vector-Bundle Properties on Quasi-Coherent Sheaves |
| `Descent/QuasicoherentPrestack` | 14 | The Fpqc Prestack of Quasi-Coherent Sheaves and Fpqc Conservativity |
| `Equivariant` | 62 | Abelian Structure, Invertible-Sheaf Embedding, and Translation Witness for Equivariant Modules |
| `ExteriorDifferential` | 16 | Exterior Powers of Kähler Differentials, Nonvanishing Loci, and Rational Determinant Maps |
| `GoodFiltration/FilteredResolution` | 32 | Strict Filtered Free Resolutions over the Weyl Algebra |
| `GoodFiltration/FilteredSpectralBound` | 28 | Filtered Cochain Complexes, Spectral Page Bounds, and Artin–Rees Stabilization |
| `GradedSection` | 83 | Graded Section Module Actions, Irrelevant Saturation, and Normal Section Rings |
| `JacobianEnd` | 8 | Jacobian Endomorphisms for Exterior Powers of Relative Differentials |
| `Linearization` | 65 | Group Linearizations on $\mathcal{O}_X$-Modules, Monoidal Structure, and Section Representations |
| `Nakayama/Fiber` | 34 | Pointwise Residue Fibers and Stalk Compatibility for `𝒪_X`-Modules |
| `Nakayama/LocallyFree` | 19 | Spreading Isomorphisms and Stalk Criteria for Finite Locally Free Modules |
| `Nakayama/Vanishing` | 16 | Stalk-Fiber Nakayama Vanishing, Open Zero Locus, and Local Epimorphism Lifting |
| `Oper/Basic` | 47 | Algebraic $\mathrm{SL}_n$-Opers, Companion Matrices, and Drinfeld–Sokolov Gauge |
| `Oper/Chart` | 4 | Scheme-Chart $\mathrm{SL}_n$-Opers and Global $\mathbb{A}^1_K$ Realization |
| `Oper/Fuchsian` | 29 | Apparent Fuchsian Singularities and the Duistermaat–Müller Eliminant |
| `TwistedSection` | 31 | Twisted Global Section Modules, Ample Torsion-Freeness, and Projective-Line Witnesses |
| `UniverseLift` | 14 | Universe Lifting of Sheaves of Modules |
| `UniverseLiftScheme` | 4 | Scheme-Level Bridges for Module-Sheaf Universe Lifting |

### Coherent Sheaves of Modules: Foundations, Zariski Locality, and Affine Characterization

`PaperLib.AlgebraicGeometry.Modules.Coherent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Coherent/Basic.lean) · 18 public theorems · 4 definitions · 605 lines

Following Serre and Grothendieck (Stacks Project, Tag 01BV), a sheaf of `𝒪_X`-modules `M` on an arbitrary scheme `X : Scheme.{u}` is *coherent* (`Scheme.Modules.IsCoherent M`) if `M` is of finite type and for every open immersion `j : U ⟶ X`, every finite index type `I : Type u`, and every morphism `φ : 𝒪_U^⊕I ⟶ M.restrict j` of `𝒪_U`-modules, `kernel φ` is of finite type on `U`. A scheme `X` is *Oka-coherent* (`Scheme.IsOkaCoherent X`) if `𝟙_ X.Modules` is coherent.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.IsCoherent`, `AlgebraicGeometry.Scheme.Modules.isCoherent`, `TauCeti.AlgebraicGeometry.CoherentSheaf`, `AlgebraicGeometry.Scheme.IsOkaCoherent`.
- `AlgebraicGeometry.Scheme.Modules.IsCoherent.toIsFinitePresentation`, `AlgebraicGeometry.Scheme.Modules.IsCoherent.toIsQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.isCoherent_iff_of_iSup_eq_top`, `AlgebraicGeometry.Scheme.Modules.isCoherent_iff_of_isOpenCover`.
- `AlgebraicGeometry.Scheme.Modules.isCoherent_sections_of_isAffineOpen`, `AlgebraicGeometry.Scheme.Modules.isCoherent_of_isCoherent_sections`, `AlgebraicGeometry.Scheme.Modules.isCoherent_iff_isQuasicoherent_and_forall_isAffineOpen`, `AlgebraicGeometry.Scheme.Modules.tilde_isCoherent_iff`, `AlgebraicGeometry.Scheme.spec_isOkaCoherent_iff`.

**Literature-linked results**

- *theorem, close match* — Proves isomorphism invariance and open-cover locality of coherent sheaves together with affine Spec/tilde equivalences for coherent modules and Oka-coherent rings. (18 declarations; Serre 1955)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Oka-Coherent Schemes, Locally Noetherian Collapse, Finite Pushforward, and Separation Witnesses

`PaperLib.AlgebraicGeometry.Modules.Coherent.Oka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Coherent/Oka.lean) · 14 public theorems · 0 definitions · 283 lines

Building on `PaperLib.AlgebraicGeometry.Modules.Coherent.Basic`, this module characterizes Oka-coherent schemes, specializes coherence to locally Noetherian schemes, establishes finite pushforward permanence, and constructs explicit non-vacuity and separation witnesses:

- **Oka-coherent schemes and pullback permanence**: four-way `List.TFAE` characterization (`IsOkaCoherent.tfae`), identification of coherence with finite presentation on Oka-coherent schemes (`isCoherent_iff_isFinitePresentation`), and stability under pullback along arbitrary morphisms into an Oka-coherent source (`instIsCoherentPullbackObj`).
- **Locally Noetherian collapse and finite pushforward**: every locally Noetherian scheme is Oka-coherent, where coherence agrees with quasi-coherence plus finite type, finite presentation, and pseudo-coherence; pushforward along finite morphisms into locally Noetherian targets preserves coherence (`instIsCoherentPushforwardObjOfIsFinite`, `isCoherent_pushforward_of_isFinite`).
- **Concrete separation witnesses**: `Spec (MvPolynomial ℕ ℤ)` is Oka-coherent and not locally Noetherian; `Spec (TrivSqZeroExt ℤ (ℕ →₀ ℤ))` is not Oka-coherent (its structure sheaf is finite locally free and finitely presented yet not coherent); and `tilde (ℕ →₀ R)` on `Spec R` is quasi-coherent yet not of finite type for any nontrivial commutative ring `R`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.instIsCoherentOfIsOkaCoherent`, `AlgebraicGeometry.Scheme.Modules.isCoherent_iff_isFinitePresentation`, `AlgebraicGeometry.Scheme.IsOkaCoherent.tfae`.
- `AlgebraicGeometry.Scheme.Modules.instIsCoherentPullbackObjOfIsFinitePresentation`, `AlgebraicGeometry.Scheme.Modules.instIsCoherentPullbackObj`.
- `AlgebraicGeometry.Scheme.instIsOkaCoherentOfIsLocallyNoetherian`, `AlgebraicGeometry.Scheme.Modules.isCoherent_iff_isQuasicoherent_and_isFiniteType`, `AlgebraicGeometry.Scheme.Modules.isCoherent_iff_isPseudoCoherent_of_isLocallyNoetherian`, `AlgebraicGeometry.Scheme.Modules.instIsCoherentPushforwardObjOfIsFinite`, `AlgebraicGeometry.Scheme.Modules.isCoherent_pushforward_of_isFinite`.
- `AlgebraicGeometry.Scheme.spec_mvPolynomial_nat_int_okaCoherent_not_locallyNoetherian`, `AlgebraicGeometry.Scheme.spec_trivSqZeroExt_int_finsupp_nat_not_isOkaCoherent_witness`, `AlgebraicGeometry.Scheme.Modules.tilde_finsupp_nat_quasicoherent_not_isFiniteType`.

**Literature-linked results**

- *theorem, close match* — Proves the equivalences characterizing Oka-coherent schemes, pullback and finite-pushforward stability of coherent sheaves, locally Noetherian equivalence with finite-type quasi-coherent modules, and infinite-polynomial Oka-coherent vs. non-coherent witnesses. (14 declarations; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Weak Serre Structure, `Coh(X)`, `Dᵇ_Coh(X)`, and Monoidal Closure of Coherent Sheaves

`PaperLib.AlgebraicGeometry.Modules.Coherent.WeakSerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Coherent/WeakSerre.lean) · 14 public theorems · 2 definitions · 482 lines

Building on `PaperLib.AlgebraicGeometry.Modules.Coherent.Basic`, this module establishes the abelian, derived, and monoidal-closed structure of coherent `𝒪_X`-modules on an arbitrary scheme `X : Scheme.{u}` (with no Noetherian, quasi-compactness, or separation hypotheses):

- **Weak Serre structure and abelianity of `Coh(X)`**: `isCoherent X` is closed under kernels, cokernels, and extensions (`instIsWeakSerreClassIsCoherent`), yielding `Abelian (CoherentSheaf X)` with exact inclusion (`preservesFiniteLimits_ι`, `preservesFiniteColimits_ι`) and closure under images and finite biproducts.
- **Coherent derived subcategories**: `derivedCoherent X` (`D_Coh(X)`) and `derivedCoherentBounded X` (`Dᵇ_Coh(X)`) are strictly full triangulated subcategories of `DerivedCategory X.Modules` inheriting the canonical `t`-structure.
- **Subobjects, quotients, tensor product, and internal Hom**: finite-type subobjects and finitely presented quotients of coherent modules are coherent, and both `F ⊗ M` and `(ihom F).obj M` are coherent whenever `F` is of finite presentation and `M` is coherent.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.instIsCoherentKernel`, `AlgebraicGeometry.Scheme.Modules.isCoherent_cokernel_of_isFiniteType`, `AlgebraicGeometry.Scheme.Modules.instIsWeakSerreClassIsCoherent`, `AlgebraicGeometry.Scheme.Modules.instIsCoherentImage`, `AlgebraicGeometry.Scheme.Modules.instIsCoherentBiprod`.
- `TauCeti.AlgebraicGeometry.CoherentSheaf.abelian`, `TauCeti.AlgebraicGeometry.CoherentSheaf.preservesFiniteLimits_ι`, `TauCeti.AlgebraicGeometry.CoherentSheaf.preservesFiniteColimits_ι`.
- `AlgebraicGeometry.Scheme.Modules.derivedCoherent`, `AlgebraicGeometry.Scheme.Modules.derivedCoherentBounded`.
- `AlgebraicGeometry.Scheme.Modules.isCoherent_iff_isFiniteType_of_mono`, `AlgebraicGeometry.Scheme.Modules.isCoherent_of_epi_of_isFinitePresentation`, `AlgebraicGeometry.Scheme.Modules.instIsCoherentTensorObj`, `AlgebraicGeometry.Scheme.Modules.instIsCoherentIhomObj`.

**Literature-linked results**

- *theorem, close match* — Proves two-out-of-three closure in short exact sequences, coherence of kernels, cokernels, images, and tensor products of coherent sheaves, and unfolded characterizations of D_coh and D^b_coh. (14 declarations; Serre 1955)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Algebraic Module Connections, Katz's `p`-Curvature, and Cartier's Formula

`PaperLib.AlgebraicGeometry.Modules.Connection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Connection/Basic.lean) · 28 public theorems · 10 definitions · 700 lines

Let `R` be a commutative ring, let `A` be a commutative `R`-algebra, and let `E` be an `A`-module forming a scalar tower over `R → A`. An algebraic `R`-connection on `E` over `A / R` is defined directly as a `LieRinehartAlgebra.Connection` over `(A, Derivation R A A)`, assigning an `R`-linear endomorphism `conn D : Module.End R E` to each derivation `D : Derivation R A A`, `A`-linearly in `D` and satisfying the Leibniz rule on `A`-scalar multiples. In prime characteristic `p`, Katz's `p`-curvature `(conn D) ^ p - conn (D.powExpChar p)` cancels all Leibniz and Hochschild scalar correction terms to become unconditionally `A`-linear on `E` and Frobenius-`p`-semilinear in `D`, pairwise commuting when `conn` is integrable and evaluating to `(D x₀) ^ p • LinearMap.id` on exact `1`-form connections `d + d x₀`.

**Main declarations**

- `AlgebraicGeometry.ModuleConnection`, `AlgebraicGeometry.ModuleConnection.IsIntegrable`, `AlgebraicGeometry.ModuleConnection.equivLieRinehartConnection`, `AlgebraicGeometry.ModuleConnection.isIntegrable_iff_isFlat`, `AlgebraicGeometry.ModuleConnection.ofLinearEquiv`, `AlgebraicGeometry.ModuleConnection.trivialConnection`, `AlgebraicGeometry.ModuleConnection.exactOneFormConnection`: algebraic `R`-connections, integrability, the Lie–Rinehart dictionary, transport along `A`-linear equivalences, and canonical rank-one models.
- `AlgebraicGeometry.ModuleConnection.rawPCurvature`, `AlgebraicGeometry.ModuleConnection.nabla_pow_prime_smul`, `AlgebraicGeometry.ModuleConnection.rawPCurvature_smul`, `AlgebraicGeometry.ModuleConnection.pCurvature`, `AlgebraicGeometry.ModuleConnection.pCurvature_smul`, `AlgebraicGeometry.ModuleConnection.pCurvature_add_of_lie_eq_zero`: Katz's `p`-curvature, iterated prime Leibniz rule, unconditional `A`-linearity, `p`-semilinearity, and additivity on commuting derivations.
- `AlgebraicGeometry.ModuleConnection.commute_rawPCurvature_nabla`, `AlgebraicGeometry.ModuleConnection.commute_pCurvature`, `AlgebraicGeometry.ModuleConnection.lie_pCurvature`, `AlgebraicGeometry.ModuleConnection.pCurvature_trivialConnection`, `AlgebraicGeometry.ModuleConnection.pCurvature_exactOneFormConnection`: integrable `p`-curvature commutativity and Cartier's exact-`1`-form `p`-curvature formula.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of integrability with Lie-Rinehart flatness, R-linearity and p-semilinearity of p-curvature in characteristic p, commutation of integrable connections with p-curvature, and Cartier's exact logarithmic p-curvature formula. (28 declarations; Katz 1970)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*


### Twisted de Rham Cartan Calculus, Čech Total Complexes, and Čech Gauss–Manin Connections

`PaperLib.AlgebraicGeometry.Modules.Connection.CechTotal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Connection/CechTotal.lean) · 81 public theorems · 28 definitions · 1,485 lines

This file develops the algebraic Cartan homotopy calculus for twisted de Rham differentials `D_F = u • d - dF ∧ ·` over a commutative ring `K` with an invertible parameter `u : Kˣ` (such as `R[T;T⁻¹]` or `ℂ((u))`), the finite ordered Čech total complex and its Gauss–Manin chain connection `∇^tot = N₀ + N₁`, lift-independence via chain homotopies, 1D flatness, and primitive extraction.

**Main declarations**

- **Cartan calculus & twisted de Rham**: `AlgebraicGeometry.IsDerivationLift`, `AlgebraicGeometry.verticalDiff`, `AlgebraicGeometry.verticalCommutator`, `AlgebraicGeometry.smulEnd`, `AlgebraicGeometry.extMul`, `AlgebraicGeometry.IsCartanCalculus`, `AlgebraicGeometry.twistedDiff`, `AlgebraicGeometry.isMixedPair_neg_extMul_d`, `AlgebraicGeometry.twistedDiff_sq_eq_zero`, `AlgebraicGeometry.liftConnection`, `AlgebraicGeometry.liftConnection_smul_base`, `AlgebraicGeometry.commute_liftConnection_twistedDiff`, `AlgebraicGeometry.cartan_homotopy_twistedDiff`, `AlgebraicGeometry.cartan_homotopy_scaled`, `AlgebraicGeometry.liftConnection_sub_eq_homotopy`, `AlgebraicGeometry.lie_liftConnection`, `AlgebraicGeometry.lie_liftConnection_of_commute`, `AlgebraicGeometry.curvature_liftConnection`, `AlgebraicGeometry.lie_liftConnection_eq_zero_of_lie_eq_zero`, `AlgebraicGeometry.polyRelExteriorD`, `AlgebraicGeometry.polyRelLieDeriv`, `AlgebraicGeometry.polyRelInterior`, `AlgebraicGeometry.instIsCartanCalculusPolyRel`, `AlgebraicGeometry.polyRel_twistedDiff_ne_zero`, `AlgebraicGeometry.not_isCartanCalculus_polyRel_id`.
- **Čech total complex & Gauss–Manin connection**: `AlgebraicGeometry.simplexSupport`, `AlgebraicGeometry.CechCochain`, `AlgebraicGeometry.CechTotal`, `AlgebraicGeometry.IsCechRestriction`, `AlgebraicGeometry.cechDiff`, `AlgebraicGeometry.cechDiff_comp_cechDiff`, `AlgebraicGeometry.IsCechDifferential`, `AlgebraicGeometry.cechTotalDiff`, `AlgebraicGeometry.cechTotalDiff_sq_eq_zero`, `AlgebraicGeometry.cechN0`, `AlgebraicGeometry.cechN1`, `AlgebraicGeometry.cechConnection`, `AlgebraicGeometry.IsCechLiftConnection`, `AlgebraicGeometry.cechConnection_smul_base`, `AlgebraicGeometry.commute_cechConnection_cechTotalDiff`, `AlgebraicGeometry.cechLiftHomotopy`, `AlgebraicGeometry.cechConnection_sub_eq_homotopy`, `AlgebraicGeometry.CechTotalCohomology`, `AlgebraicGeometry.cechCohomologyConnection`, `AlgebraicGeometry.cechCohomologyConnection_eq_of_homotopy`, `AlgebraicGeometry.lie_smul_leibniz_eq`, `AlgebraicGeometry.singleDerivConnection`, `AlgebraicGeometry.isIntegrable_singleDerivConnection`, `AlgebraicGeometry.isCechLiftConnection_of_cartanCalculus`, `AlgebraicGeometry.not_commute_cechConnection_of_noncocycle`.
- **Primitive extraction**: `AlgebraicGeometry.IsPrimitiveElement`, `AlgebraicGeometry.isPrimitiveElement_pi_iff`, `AlgebraicGeometry.eq_of_sub_smul_eq_zero_of_isPrimitive`, `AlgebraicGeometry.eq_of_sub_mul_eq_zero_of_exists_sum_mul_eq_one`, `AlgebraicGeometry.extraction_eq`, `AlgebraicGeometry.extraction_deriv_eq`, `AlgebraicGeometry.extraction_deriv_independent`, `AlgebraicGeometry.extractedConnection`, `AlgebraicGeometry.extractedConnection_eq_liftConnection`, `AlgebraicGeometry.extractedConnection_independent`, `AlgebraicGeometry.commute_extractedConnection_twistedDiff`, `AlgebraicGeometry.lie_extractedConnection_eq_zero`, `AlgebraicGeometry.isPrimitiveElement_pair_one`, `AlgebraicGeometry.not_isPrimitiveElement_zero`.

**Literature-linked results**

- *theorem, close match* — Proves Cartan homotopy relations, well-definedness and lift-independence of the Gauss-Manin connection on Cech-de Rham total cohomology, flatness up to cochain homotopy, and canonical primitive-element connection extraction. (81 declarations; Katz & Oda 1968)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Katz & Oda 1968](https://doi.org/10.1215/kjm/1250524135), *On the differentiation of De Rham cohomology classes with respect to parameters*


### Open-Chart Connections, Chart Higgs Modules, and Geometric Witnesses on `𝔸¹`

`PaperLib.AlgebraicGeometry.Modules.Connection.Chart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Connection/Chart.lean) · 18 public theorems · 23 definitions · 504 lines

Over a morphism of schemes `f : X ⟶ S` and open subsets `U ≤ f ⁻¹ᵁ V`, the pullback-restriction homomorphism makes `Γ(X, U)` a commutative `Γ(S, V)`-algebra and `Γ(M, U)` a `Γ(X, U)`-module in a scalar tower for every `M : X.Modules`. Under standard Lean axioms, this module develops:

1. **Open-chart derivations, connections, and Higgs modules**: relative derivations `ChartDerivation`, chart connections `ChartConnection`, integrability `IsIntegrable`, Katz's `p`-curvature `pCurvature` and single-derivation `p`-curvature Higgs modules `pCurvatureSingleHiggsModule`, and chart Higgs modules `ChartHiggsModule`.
2. **Section equivalences and affine spectra derivations**: canonical `Γ(X, U)`-linear section equivalences `unitSectionsLinearEquiv` on `𝟙_ X.Modules` and `biprodSectionsLinearEquiv` on binary biproducts `M ⊞ N`, together with `specGlobalChartDerivation` transporting derivations along `Spec.map`.
3. **Cartier's exact-`1`-form `p`-curvature formula**: integrability and the identity `pCurvature (d + d s₀) D = (D s₀) ^ p • LinearMap.id` for `chartUnitExactOneFormConnection`.
4. **Geometric witnesses on the relative affine line `𝔸¹`**: the rank-`2` nilpotent Jordan chart Higgs module `affineLineJordanChartHiggs` (of nilpotence level `1`, nonzero along `∂_T` over any nontrivial base ring) and the non-nilpotent characteristic-`p` exact-`1`-form `p`-curvature witnesses `affineLineExactOneFormConnection`, `affineLineExactOneFormSingleHiggs`, and `affineLineExactOneFormChartHiggs` of `d + d T` over `𝔸¹_{𝔽_p}`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.chartAlgebra`, `AlgebraicGeometry.Scheme.Modules.chartBaseModule`, `AlgebraicGeometry.Scheme.Modules.chartScalarTower`, `AlgebraicGeometry.Scheme.Modules.ChartDerivation`, `AlgebraicGeometry.Scheme.Modules.zero_apply_chartDerivation`, `AlgebraicGeometry.Scheme.Modules.chartDerivationApply`, `AlgebraicGeometry.Scheme.Modules.chartDerivationApply_add`, `AlgebraicGeometry.Scheme.Modules.chartDerivationApply_smul`: open-chart scalar tower and relative derivation modules over `U ≤ f ⁻¹ᵁ V`.
- `AlgebraicGeometry.Scheme.Modules.ChartConnection`, `AlgebraicGeometry.Scheme.Modules.ChartConnection.IsIntegrable`, `AlgebraicGeometry.Scheme.Modules.ChartConnection.pCurvature`, `AlgebraicGeometry.Scheme.Modules.ChartConnection.pCurvatureSingleHiggsModule`, `AlgebraicGeometry.Scheme.Modules.ChartHiggsModule`: open-chart connections, `p`-curvature, and chart Higgs modules on `X.Modules`.
- `AlgebraicGeometry.Scheme.Modules.unitSectionsLinearEquiv`, `AlgebraicGeometry.Scheme.Modules.biprodSectionsLinearEquiv`, `AlgebraicGeometry.Scheme.Modules.specGlobalChartDerivation`, `AlgebraicGeometry.Scheme.Modules.specGlobalChartDerivation_coord`: canonical section equivalences and transported derivations on affine spectra.
- `AlgebraicGeometry.Scheme.Modules.chartUnitExactOneFormConnection`, `AlgebraicGeometry.Scheme.Modules.isIntegrable_chartUnitExactOneFormConnection`, `AlgebraicGeometry.Scheme.Modules.pCurvature_chartUnitExactOneFormConnection`: integrability and Cartier's `p`-curvature formula on `𝟙_ X.Modules`.
- `AlgebraicGeometry.Scheme.Modules.affineLineScheme`, `AlgebraicGeometry.Scheme.Modules.affineLineJordanChartHiggs`, `AlgebraicGeometry.Scheme.Modules.isNilpotentHiggs_affineLineJordanChartHiggs`, `AlgebraicGeometry.Scheme.Modules.affineLineExactOneFormConnection`, `AlgebraicGeometry.Scheme.Modules.pCurvature_affineLineExactOneFormConnection`, `AlgebraicGeometry.Scheme.Modules.affineLineExactOneFormChartHiggs`, `AlgebraicGeometry.Scheme.Modules.not_isNilpotentHiggs_affineLineExactOneFormChartHiggs`: geometric nilpotent and characteristic-`p` non-nilpotent witnesses on `𝔸¹`.

**Literature-linked results**

- *theorem, close match* — Establishes integrability and nonvanishing characteristic-p p-curvature of exact-one-form connections on the affine line alongside nilpotent Jordan and non-nilpotent p-curvature chart Higgs witnesses. (18 declarations; Katz 1970)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*


### Higgs Fields, Bundled Higgs Modules, `p`-Curvature Higgs Modules, and Algebraic Witnesses

`PaperLib.AlgebraicGeometry.Modules.Connection.Higgs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Connection/Higgs.lean) · 39 public theorems · 12 definitions · 437 lines

Let `A` be a commutative ring, let `Ω` be an `A`-module of coefficients, and let `E` be an `A`-module. A Higgs field `θ : Ω →ₗ[A] Module.End A E` is an `A`-linear family of pairwise commuting endomorphisms (`θ ∧ θ = 0`). Bundled as `AlgebraicGeometry.HiggsModule A Ω E`, Higgs modules admit contravariant pullback `comap`, transport along `A`-linear equivalences `ofLinearEquiv`, nilpotence levels `HasNilpotenceLevel N`, nilpotence `IsNilpotentHiggs`, and canonical Jordan/identity models. For any integrable algebraic `R`-connection in prime characteristic `p`, Katz's `p`-curvature operators assemble into coordinate and single-derivation `HiggsModule`s. This module also provides `[Nontrivial]` algebraic separation witnesses for `IsHiggsField`, `IsNilpotentHiggs`, and `ModuleConnection.IsIntegrable`.

**Main declarations**

- `AlgebraicGeometry.IsHiggsField`, `AlgebraicGeometry.isHiggsField_iff_lie_eq_zero`, `AlgebraicGeometry.HiggsModule`, `AlgebraicGeometry.HiggsModule.equivSubtype`, `AlgebraicGeometry.HiggsModule.comap`, `AlgebraicGeometry.HiggsModule.ofLinearEquiv`, `AlgebraicGeometry.HiggsModule.HasNilpotenceLevel`, `AlgebraicGeometry.HiggsModule.IsNilpotentHiggs`: Higgs fields, bundled Higgs modules, functoriality, and nilpotence levels.
- `AlgebraicGeometry.HiggsModule.jordanHiggsModule`, `AlgebraicGeometry.HiggsModule.idHiggsModule`, `AlgebraicGeometry.ModuleConnection.pCurvatureCoordHiggsModule`, `AlgebraicGeometry.ModuleConnection.pCurvatureSingleHiggsModule`: canonical Jordan and identity Higgs models and integrable `p`-curvature Higgs modules.
- `AlgebraicGeometry.exists_isHiggsField`, `AlgebraicGeometry.exists_not_isHiggsField`, `AlgebraicGeometry.ModuleConnection.nonIntegrableMvPolyConnection`, `AlgebraicGeometry.ModuleConnection.not_isIntegrable_nonIntegrableMvPolyConnection`: algebraic separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Lie-commutator characterizations of Higgs fields, isomorphism invariance and pullback stability of nilpotence levels, and Jordan vs. identity nilpotence witnesses. (35 declarations; Simpson 1992)
- *theorem, close match* — Verifies evaluation formulas for p-curvature Higgs modules and constructs an explicit non-integrable connection on a bivariate polynomial algebra. (4 declarations; Katz 1970)

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Simpson 1992](https://doi.org/10.1007/bf02699491), *Higgs bundles and local systems*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*


### Tensor Products, Symmetric-Group Equivariance, and Exterior Powers of Higgs Modules

`PaperLib.AlgebraicGeometry.Modules.Connection.HiggsTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Connection/HiggsTensor.lean) · 90 public theorems · 30 definitions · 1,105 lines

Building on `PaperLib.AlgebraicGeometry.Modules.Connection.Higgs`, this module develops the representation theory and monoidal structure of `AlgebraicGeometry.HiggsModule A Ω E` over a commutative ring `A` and `A`-module `Ω`:

1. **Homomorphisms, isomorphisms, invariant submodules, and quotients**: `HiggsModule.IsHom`, bundled `HiggsModule.Hom` and `HiggsModule.Iso`, `HiggsModule.IsInvariantSubmodule`, `HiggsModule.restrict`, and `HiggsModule.quotient`.
2. **Binary tensor product and nilpotence subadditivity**: `HiggsModule.tensor`, `HiggsModule.tensorMap`, `HiggsModule.tensorComm`, `HiggsModule.tensorAssoc`, and `HasNilpotenceLevel.tensor`.
3. **Iterated `k`-fold tensor power and `𝔖_k`-equivariance**: `HiggsModule.tensorPower` on `⨂[A] _ : Fin k, E`, `HiggsModule.isHom_tensorPower_reindex`, and `HasNilpotenceLevel.tensorPower` (`k * N`).
4. **Antisymmetric tensor power and rational projector**: `HiggsModule.antisymmetricSubmodule`, `HiggsModule.antisymmetricTensorPower`, and over a `ℚ`-algebra, the Higgs-equivariant idempotent `HiggsModule.antisymmetrizer`.
5. **Algebraic separation witnesses over `ℚ`**: strict nilpotence jump `1 → 2` on `jordanFinTwoHiggsModule.tensor jordanFinTwoHiggsModule`, nonzero antisymmetric `2`-tensor, and a `ℚ`-linear map failing `IsHom`.

**Main definitions**

- `AlgebraicGeometry.HiggsModule.IsHom`, `AlgebraicGeometry.HiggsModule.Hom`, `AlgebraicGeometry.HiggsModule.Iso`, `AlgebraicGeometry.HiggsModule.IsInvariantSubmodule`, `AlgebraicGeometry.HiggsModule.restrict`, `AlgebraicGeometry.HiggsModule.quotient`: morphisms, isomorphisms, invariant submodules, restrictions, and quotients of Higgs modules.
- `AlgebraicGeometry.HiggsModule.tensor`, `AlgebraicGeometry.HiggsModule.tensorMap`, `AlgebraicGeometry.HiggsModule.tensorComm`, `AlgebraicGeometry.HiggsModule.tensorAssoc`: symmetric monoidal binary tensor product structure on Higgs modules.
- `AlgebraicGeometry.HiggsModule.tensorPowerFactor`, `AlgebraicGeometry.HiggsModule.tensorPower`, `AlgebraicGeometry.HiggsModule.tensorPowerReindexIso`: `k`-fold tensor power Higgs module and `𝔖_k`-reindexing automorphisms.
- `AlgebraicGeometry.HiggsModule.antisymmetricSubmodule`, `AlgebraicGeometry.HiggsModule.antisymmetricTensorPower`, `AlgebraicGeometry.HiggsModule.antisymmetrizer`: antisymmetric tensor powers and the rational antisymmetrization projector.
- `AlgebraicGeometry.HiggsModule.jordanFinTwoHiggsModule`, `AlgebraicGeometry.HiggsModule.jordanFinTwoAntisymWitness`, `AlgebraicGeometry.HiggsModule.swapFinTwoLinearMap`: concrete rank-`2` separation witnesses over `ℚ`.

**Main results**

- `AlgebraicGeometry.HiggsModule.IsHom.hasNilpotenceLevel_of_surjective`, `AlgebraicGeometry.HiggsModule.IsHom.hasNilpotenceLevel_of_injective`, `AlgebraicGeometry.HiggsModule.HasNilpotenceLevel.restrict`, `AlgebraicGeometry.HiggsModule.HasNilpotenceLevel.quotient`: transfer and reflection of nilpotence levels along morphisms, submodules, and quotients.
- `AlgebraicGeometry.HiggsModule.HasNilpotenceLevel.tensor`, `AlgebraicGeometry.HiggsModule.IsNilpotentHiggs.tensor`, `AlgebraicGeometry.HiggsModule.isHom_tensorPower_reindex`, `AlgebraicGeometry.HiggsModule.HasNilpotenceLevel.tensorPower`, `AlgebraicGeometry.HiggsModule.HasNilpotenceLevel.antisymmetricTensorPower`: nilpotence subadditivity and `𝔖_k`-equivariance on tensor and antisymmetric powers.
- `AlgebraicGeometry.HiggsModule.isHom_antisymmetrizer`, `AlgebraicGeometry.HiggsModule.reindex_antisymmetrizer`, `AlgebraicGeometry.HiggsModule.antisymmetrizer_comp_antisymmetrizer`, `AlgebraicGeometry.HiggsModule.range_antisymmetrizer`: Higgs equivariance, idempotence, and image identification of the rational antisymmetrization projector.
- `AlgebraicGeometry.HiggsModule.not_hasNilpotenceLevel_one_tensor_jordanFinTwoHiggsModule`, `AlgebraicGeometry.HiggsModule.jordanFinTwoAntisymWitness_ne_zero`, `AlgebraicGeometry.HiggsModule.not_isHom_swapFinTwoLinearMap`: sharpness and separation witnesses over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves categorical and symmetric monoidal properties of Higgs modules, nilpotence-level bounds on submodules, quotients, tensor products, tensor powers, and antisymmetric powers, and rank-2 Jordan sharpness witnesses. (90 declarations; Simpson 1992)

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Simpson 1992](https://doi.org/10.1007/bf02699491), *Higgs bundles and local systems*


### Normal-Ordered Two-Variable Differential Operators and Functional-Equation Reduction

`PaperLib.AlgebraicGeometry.Modules.DModules.BernsteinSato.BivariateOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/DModules/BernsteinSato/BivariateOperator.lean) · 28 public theorems · 5 definitions · 921 lines

This module builds reusable characteristic-zero differential-operator infrastructure on `MvPolynomial (Fin 2) K` for proving explicit Bernstein–Sato polynomial formulas under standard Lean axioms:

1. **Normal-ordered monomial differential operators**: every element of `DifferentialOperator.derivationMulSubalgebra K (MvPolynomial (Fin 2) K)` is a `K`-linear combination of normal-ordered operators `x^p y^q ∂_x^r ∂_y^t`, whose action on monomials `x^m y^n` is expressed unconditionally by falling factorials `Nat.descFactorial`.
2. **Two-variable polynomial vanishing and denominator clearing**: if `F : MvPolynomial (Fin 2) K` vanishes on `[N, ∞) × [N, ∞)` over a characteristic-zero field `K`, then `F = 0`. Together with falling-factorial polynomials `descFactorialPoly` and shifted-factorial denominator-clearing polynomials `shiftedFactorialPoly`, this yields a general lower-bound engine for Bernstein–Sato ideals of two-variable polynomials.
3. **Functional-equation membership (`InBS`)**: algebraic closure properties, Tjurina-ideal base cases, first-order logarithmic derivation reduction, and a general second-order divergence identity for constructing upper-bound witnesses in `bernsteinSatoIdeal`.

**Main definitions**

- `PaperLib.DifferentialOperator.pderivSubalg`: partial derivative as an element of `DifferentialOperator.derivationMulSubalgebra`.
- `PaperLib.DifferentialOperator.monomialDiffOp`: normal-ordered monomial differential operator `x^p y^q ∂_x^r ∂_y^t`.
- `PaperLib.DifferentialOperator.descFactorialPoly`: falling-factorial polynomial `∏ (L - m)`.
- `PaperLib.DifferentialOperator.shiftedFactorialPoly`: shifted-factorial denominator-clearing polynomial.
- `PaperLib.DifferentialOperator.InBS`: functional-equation membership predicate for `bernsteinSatoIdeal`.

**Main results**

- `PaperLib.DifferentialOperator.mem_span_monomialDiffOp`, `PaperLib.DifferentialOperator.exists_finset_monomialDiffOp_poly`, `PaperLib.DifferentialOperator.monomialDiffOp_apply_X_pow_mul_X_pow`, `PaperLib.DifferentialOperator.coeff_monomialDiffOp_X_pow_mul_X_pow`
- `PaperLib.DifferentialOperator.mvPolynomial_fin2_eq_zero_of_eval_ge`, `PaperLib.DifferentialOperator.factorial_mul_eval_shiftedFactorialPoly`, `PaperLib.DifferentialOperator.prod_X_add_C_dvd_of_eval_neg_eq_zero`
- `PaperLib.DifferentialOperator.inBS_one_iff`, `PaperLib.DifferentialOperator.inBS_self`, `PaperLib.DifferentialOperator.inBS_pderiv`, `PaperLib.DifferentialOperator.InBS.of_log_step`, `PaperLib.DifferentialOperator.second_order_divergence_pow`

**Literature-linked results**

- *theorem, close match* — Proves monomial differential-operator identities, polynomial vanishing criteria, left-ideal and Tjurina-ideal membership in InBS, and radial/logarithmic step rules for b-functions. (28 declarations; Kashiwara 2002)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Kashiwara 2002](https://openalex.org/W55417409), *D-Modules and Microlocal Calculus*


### Yano's Two-Variable Brieskorn Bernstein–Sato Polynomial Formula

`PaperLib.AlgebraicGeometry.Modules.DModules.BernsteinSato.BrieskornTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/DModules/BernsteinSato/BrieskornTwo.lean) · 1 public theorems · 5 definitions · 637 lines

This module proves Yano's explicit formula for the Bernstein–Sato polynomial of a coprime two-variable Brieskorn polynomial `x^a + y^b` over any characteristic-zero field `K`, unconditionally under standard Lean axioms:

**Main results**

- `PaperLib.DifferentialOperator.bernsteinSatoPolynomial_brieskorn_two`: Yano's two-variable coprime Brieskorn Bernstein–Sato polynomial formula.

**Literature-linked results**

- *theorem, exact match* — Proves the explicit Bernstein-Sato polynomial formula for two-variable Brieskorn-Pham polynomials x^p + y^q. (1 declaration; Yano 1978)

**Sources**: [Kashiwara 2002](https://openalex.org/W55417409), *D-Modules and Microlocal Calculus*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Yano 1978](https://doi.org/10.2977/prims/1195189282), *On the Theory of b-Functions*


### Yano's Bernstein–Sato Polynomial for the Deformed `(4, 5)` Curve

`PaperLib.AlgebraicGeometry.Modules.DModules.BernsteinSato.DeformedFourFive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/DModules/BernsteinSato/DeformedFourFive.lean) · 2 public theorems · 17 definitions · 1,062 lines

This module proves unconditionally under standard Lean axioms Yano's formula (1978, Section 18) for the Bernstein–Sato polynomial of the semi-quasihomogeneous plane curve singularity `g(x, y) = x^5 + x^3 y^2 + y^4` over any characteristic-zero field `K`: `b_g(s) = ∏ β ∈ deformedFourFiveExponents, (s + β)`.

**Main definitions**

- `PaperLib.DifferentialOperator.deformedFourFiveExponents`: the 13 negated roots of `b_g(s)`.

**Main results**

- `PaperLib.DifferentialOperator.deformedFourFiveExponents_def`: definitional unfolding lemma.
- `PaperLib.DifferentialOperator.bernsteinSatoPolynomial_deformed_four_five`: unconditional proof of Yano's deformed `(4, 5)` Bernstein–Sato polynomial formula under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves the exact 13-root Bernstein-Sato polynomial of the deformed curve x^4 + y^5 + x y^4, exhibiting the extra root -11/20 jumping relative to quasihomogeneous x^4 + y^5. (2 declarations; Yano 1978)

**Sources**: [Kashiwara 2002](https://openalex.org/W55417409), *D-Modules and Microlocal Calculus*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Yano 1978](https://doi.org/10.2977/prims/1195189282), *On the Theory of b-Functions*


### Specialization at `s = -1`, Coordinate Base Cases, and Two-Variable Bernstein–Sato Roots

`PaperLib.AlgebraicGeometry.Modules.DModules.BernsteinSato.Roots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/DModules/BernsteinSato/Roots.lean) · 12 public theorems · 2 definitions · 440 lines

This module establishes the coordinate-free specialization identity at `s = -1`, the exact Bernstein–Sato polynomial of a smooth coordinate, and Yano's two-variable Brieskorn and semi-quasihomogeneous Bernstein–Sato formulas unconditionally under standard Lean axioms:

1. `PaperLib.DifferentialOperator.eval_neg_one_eq_zero_of_mem_bernsteinSatoIdeal` and `PaperLib.DifferentialOperator.bernsteinSatoIdeal_eq_top_iff_isUnit`: specialization at `s = -1` on any integral domain `R` over a characteristic-zero field `K`, showing `-1` is a root of every `b ∈ bernsteinSatoIdeal K R f` whenever `f ≠ 0` and `¬ IsUnit f`.
2. `PaperLib.DifferentialOperator.bernsteinSatoPolynomial_X` and `PaperLib.AlgebraicGeometry.Scheme.bernsteinSatoPolynomial_spec_X`: constructive computation `b_X(s) = s + 1` on `K[X]` and `Spec (.of K[X])`.
3. `PaperLib.AlgebraicGeometry.Scheme.exists_smooth_dim_one_bernsteinSato_root_eq_neg_dim` and `PaperLib.AlgebraicGeometry.Scheme.bernsteinSatoPolynomial_zero_eval_zero`: smooth one-dimensional coordinate root `-1 = -dim X` on `Spec (.of ℚ[X])` and vanishing of `b_0(s) = s` at `0`.
4. **Yano's Brieskorn and semi-quasihomogeneous two-variable formulas** (Yano 1978, §§11 & 18; Kashiwara 2003, Example 6.19): `PaperLib.DifferentialOperator.yano_bernsteinSatoPolynomial_brieskorn_two`, `PaperLib.DifferentialOperator.bernsteinSatoPolynomial_cusp`, and `PaperLib.DifferentialOperator.yano_bernsteinSatoPolynomial_deformed_four_five` for `x^a + y^b` (`gcd(a, b) = 1`) and `x^5 + x^3 y^2 + y^4` in `MvPolynomial (Fin 2) K`.

**Main definitions**

- `PaperLib.DifferentialOperator.yanoDeformedExponents`: the 13 negated roots of `b_{x^5 + x^3 y^2 + y^4}`.

**Main results**

- `PaperLib.DifferentialOperator.mul_evalBaseScalar_neg_one_eq_eval`, `PaperLib.DifferentialOperator.eval_neg_one_eq_zero_of_mem_bernsteinSatoIdeal`, `PaperLib.DifferentialOperator.bernsteinSatoIdeal_eq_top_iff_isUnit`, `PaperLib.DifferentialOperator.bernsteinSatoIdeal_X`, `PaperLib.DifferentialOperator.bernsteinSatoPolynomial_X`
- `PaperLib.AlgebraicGeometry.Scheme.bernsteinSatoPolynomial_spec_X`, `PaperLib.AlgebraicGeometry.Scheme.exists_smooth_dim_one_bernsteinSato_root_eq_neg_dim`, `PaperLib.AlgebraicGeometry.Scheme.bernsteinSatoPolynomial_zero_eval_zero`
- `PaperLib.DifferentialOperator.yano_bernsteinSatoPolynomial_brieskorn_two`, `PaperLib.DifferentialOperator.bernsteinSatoPolynomial_cusp`, `PaperLib.DifferentialOperator.yanoDeformedExponents_def`, `PaperLib.DifferentialOperator.yano_bernsteinSatoPolynomial_deformed_four_five`

**Literature-linked results**

- *theorem, exact match* — Proves the s = -1 root criterion, coordinate base cases, and Yano's exact b-function formulas for Brieskorn x^a + y^b (including the cusp x^2 + y^3) and deformed x^5 + x^3 y^2 + y^4. (12 declarations; Kashiwara 2002; Yano 1978)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Kashiwara 2002](https://openalex.org/W55417409), *D-Modules and Microlocal Calculus*; [Yano 1978](https://doi.org/10.2977/prims/1195189282), *On the Theory of b-Functions*


### Fpqc-Local Module and Vector-Bundle Properties on Quasi-Coherent Sheaves

`PaperLib.AlgebraicGeometry.Modules.Descent.QuasicoherentLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Descent/QuasicoherentLocality.lean) · 24 public theorems · 6 definitions · 950 lines

Let `qcohPseudofunctor : SchPseudofunctor.{u}` be the contravariant pseudofunctor sending each scheme `S` to `QuasicoherentSheaf S` and each morphism `f : T ⟶ S` to `QuasicoherentSheaf.pullback f`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Modules.Descent.isFiniteType`, `PaperLib.AlgebraicGeometry.Modules.Descent.isFinitePresentation`, `PaperLib.AlgebraicGeometry.Modules.Descent.isFiniteLocallyFree`, `PaperLib.AlgebraicGeometry.Modules.Descent.isFiniteLocallyFreeOfRank`, `PaperLib.AlgebraicGeometry.Modules.Descent.isInvertible`: fpqc-local fiberwise object properties on `qcohPseudofunctor`.

**Main results**

- `PaperLib.CategoryTheory.Pseudofunctor.ObjectProperty.IsLocal.of_le`: monotonicity of `IsLocal` under refinement of Grothendieck topologies.
- `PaperLib.AlgebraicGeometry.Modules.Descent.instIsLocalIsFiniteTypeFpqcTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsLocalIsFinitePresentationFpqcTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsLocalIsFiniteLocallyFreeFpqcTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsLocalIsFiniteLocallyFreeOfRankFpqcTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsLocalIsInvertibleFpqcTopology`: fpqc-locality instances on `qcohPseudofunctor` and monotonicity to coarser topologies.
- `PaperLib.AlgebraicGeometry.Scheme.Modules.isFiniteType_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.isFinitePresentation_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.isFiniteLocallyFree_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.isFiniteLocallyFree_rank_eq_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.isInvertible_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.isConstantRank_iff_of_fpqc`: covering-family fpqc descent criteria on `Scheme.Modules` and `FiniteLocallyFreeSheaf`.
- `PaperLib.AlgebraicGeometry.Modules.Descent.exists_quasicoherent_property_separations`: nontriviality and strict separation witnesses on `Spec ℤ`.

**Literature-linked results**

- *theorem, close match* — Proves fpqc locality and descent of finite type, finite presentation, finite local freeness, constant rank, and invertibility for quasi-coherent O_X-modules, together with strict separations among these properties. (24 declarations; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### The Fpqc Prestack of Quasi-Coherent Sheaves and Fpqc Conservativity

`PaperLib.AlgebraicGeometry.Modules.Descent.QuasicoherentPrestack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Descent/QuasicoherentPrestack.lean) · 14 public theorems · 8 definitions · 724 lines

Let `qcohPseudofunctor : SchPseudofunctor.{u}` be the contravariant pseudofunctor sending each scheme `S` to `QuasicoherentSheaf S` and each morphism `f : T ⟶ S` to `QuasicoherentSheaf.pullback f` (defined as the full sub-pseudofunctor of `modulesPseudofunctor` cut out by `isQuasicoherent`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Modules.Descent.qcohPseudofunctorFullyFaithfulToDescentData`: full faithfulness of the comparison functor `qcohPseudofunctor.toDescentData f` along an fpqc covering family.

**Main results**

- `PaperLib.AlgebraicGeometry.Modules.Descent.modulesPseudofunctor_isPrestackFor_ofArrows_iota`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackModulesPseudofunctorZariskiTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackQcohPseudofunctorZariskiTopology`: Zariski prestack property of `modulesPseudofunctor` and `qcohPseudofunctor`.
- `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackQcohPseudofunctorFpqcTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.qcohPseudofunctor_isPrestack_of_le`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackQcohPseudofunctorFppfTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackQcohPseudofunctorProetaleTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackQcohPseudofunctorEtaleTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.qcohPseudofunctorFullyFaithfulToDescentData_def`: fpqc prestack property of `qcohPseudofunctor`, monotonicity to coarser topologies, and descent comparison.
- `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackInGroupoidsQcohCoreFpqcTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.qcohCorePseudofunctor_isPrestackInGroupoids_of_le`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackInGroupoidsQcohCoreFppfTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackInGroupoidsQcohCoreProetaleTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackInGroupoidsQcohCoreEtaleTopology`, `PaperLib.AlgebraicGeometry.Modules.Descent.instIsPrestackInGroupoidsQcohCoreZariskiTopology`: prestack-in-groupoids instances for `qcohPseudofunctor.corePseudofunctor`.
- `PaperLib.AlgebraicGeometry.Scheme.Modules.isZero_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.epi_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.isIso_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.mono_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.mono_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.shortComplex_exact_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.shortComplex_shortExact_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.shortComplex_exact_iff_of_fpqc`, `PaperLib.AlgebraicGeometry.Scheme.Modules.shortComplex_shortExact_iff_of_fpqc`: fpqc conservativity and exactness reflection for `Scheme.Modules`.
- `PaperLib.AlgebraicGeometry.Scheme.Modules.exists_fpqc_cover_mono_not_forall_mono_pullback`: sharpness counterexample on `Spec ℤ` showing non-flat fpqc covers need not preserve monomorphisms.

**Sources**: [Görtz & Wedhorn 2023](https://doi.org/10.1007/978-3-658-43031-3), *Algebraic geometry II: cohomology of schemes*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*


### Abelian Structure, Invertible-Sheaf Embedding, and Translation Witness for Equivariant Modules

`PaperLib.AlgebraicGeometry.Modules.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Equivariant.lean) · 62 public theorems · 21 definitions · 990 lines

Building on the foundational $G$-linearizations, monoidal tensor products, equivariant pullbacks, and semilinear section representations in `PaperLib.AlgebraicGeometry.Modules.Linearization`, this module develops the abelian category structure of `Scheme.Modules.EquivariantModule σ`, its fully faithful embedding of `LinearizedInvertibleSheaf σ`, and the concrete additive translation witness on $\mathbb{A}^1_K = \mathrm{Spec}\,K[X]$ over any nontrivial or additively torsion-free commutative ring $K$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Scheme.Modules.Linearization.zero`, `PaperLib.AlgebraicGeometry.Scheme.Modules.Linearization.biprod`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.zeroObj`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.biprodBicone`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.kernelLinearization`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.kernelFork`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.cokernelLinearization`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.cokernelCofork`: explicit zero, biproduct, kernel, and cokernel $G$-linearizations and (co)cones.
- `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.instAbelian`: abelian category instance on `Scheme.Modules.EquivariantModule σ`.
- In `PaperLib.AlgebraicGeometry.Scheme.Modules`: `Linearization.equivInvertibleSheafLinearization`, `EquivariantModule.fromLinearizedInvertibleSheaf`, and `EquivariantModule.fromLinearizedInvertibleSheafFullyFaithful`: canonical identification with `InvertibleSheaf.Linearization` and fully faithful embedding of `LinearizedInvertibleSheaf σ` into `Scheme.Modules.EquivariantModule σ`.
- `PaperLib.AlgebraicGeometry.Scheme.Modules.polynomialTranslationMulSemiringAction`, `PaperLib.AlgebraicGeometry.Scheme.Modules.affineLineTranslationAction`, `PaperLib.AlgebraicGeometry.Scheme.Modules.affineLineEquivariantStructureSheaf`: additive translation action on $K[X]$ and $\mathbb{A}^1_K = \mathrm{Spec}\,K[X]$ and the resulting equivariant structure sheaf.

**Main results**

- `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.isZero_zeroObj`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.isLimitKernelFork`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.isColimitCokernelCofork`: universal properties of the explicit zero, kernel, and cokernel constructions.
- `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.mono_iff_mono_hom`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.epi_iff_epi_hom`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.exact_map_forget_iff`, `PaperLib.AlgebraicGeometry.Scheme.Modules.EquivariantModule.shortExact_map_forget_iff`: preservation and reflection of monomorphisms, epimorphisms, homology, finite (co)limits, and exactness by `Scheme.Modules.EquivariantModule.forget σ`.
- In `PaperLib.AlgebraicGeometry.Scheme.Modules`: `affineLineTranslation_globalSections_smul`, `affineLineTranslation_smul_X_ne_X`, `affineLineEquivariantStructureSheaf_globalSections_nontrivial`, `fixedPoints_polynomialTranslation_eq_range_C`, `fixedPoints_polynomialTranslation_lt_top`, and `fixedPoints_affineLineGlobalSections_lt_top`: nontriviality of the $\mathbb{A}^1_K$ additive translation action and invariant-subring characterization over additively torsion-free rings.

**Literature-linked results**

- *theorem, close match* — Proves that forgetful functors on G-equivariant O_X-modules preserve and reflect monomorphisms, epimorphisms, and exactness, establishes equivalence with linearized invertible sheaves, and computes invariant global sections under affine-line translation. (62 declarations; Mumford, Fogarty & Kirwan 1994)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*


### Exterior Powers of Kähler Differentials, Nonvanishing Loci, and Rational Determinant Maps

`PaperLib.AlgebraicGeometry.Modules.ExteriorDifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/ExteriorDifferential.lean) · 16 public theorems · 6 definitions · 937 lines

For an arbitrary scheme `X : Scheme.{u}` and an `𝒪_X`-module `M : X.Modules`, this module develops general tools for sheafified exterior powers `(SheafOfModules.exteriorPower X.sheaf n).obj M`, nonvanishing loci of wedge sections of relative Kähler differentials on affine open charts, global trivializations of invertible sheaves, and rational determinant maps into the sheaf of rational functions on integral smooth schemes. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.extPower`: `n`-th sheafified exterior power `⋀^n M` in `X.Modules`.
- `PaperLib.AlgebraicGeometry.ext2`: second sheafified exterior power `⋀² M` in `X.Modules`.
- `PaperLib.AlgebraicGeometry.sheafWedge`: the sheafified wedge section `m 0 ∧ ... ∧ m (n - 1)` in `Γ(extPower n M, U)`.
- `PaperLib.AlgebraicGeometry.isoUnitOfLeNonvanishingLocus`: isomorphism `𝟙_ X.Modules ≅ M` from a global section of an invertible sheaf `M` whose nonvanishing locus is `⊤`.
- `PaperLib.AlgebraicGeometry.rationalDetHom`: morphism `⋀^n Ω¹_{S/k} ⟶ Scheme.rationalFunctions S` induced by an alternating `n`-form on `Ω[k(S)⁄k]`.

**Main results**

- `PaperLib.AlgebraicGeometry.exteriorPower_map_sheafWedge`, `PaperLib.AlgebraicGeometry.restrictExteriorPowerIso_hom_sheafWedge`, `PaperLib.AlgebraicGeometry.sheafWedge_map`: functoriality and restriction laws for `sheafWedge`.
- `PaperLib.AlgebraicGeometry.span_D_of_isLocalization` and `PaperLib.AlgebraicGeometry.kaehler_mvPolynomial_aeval`: Kähler differential spanning under localization and polynomial chain rule.
- `PaperLib.AlgebraicGeometry.le_nonvanishingLocus_of_openImmersion_chart` and `PaperLib.AlgebraicGeometry.le_nonvanishingLocus_of_openImmersion_chart_pair`: local nonvanishing criteria on open immersions from affine charts.
- `PaperLib.AlgebraicGeometry.exists_detForm`, `PaperLib.AlgebraicGeometry.rationalDetHom_app_sheafWedge`, and `PaperLib.AlgebraicGeometry.rationalDetHom_app_injective`: existence of nonzero alternating `n`-forms on integral smooth schemes of relative dimension `n` and injectivity of `rationalDetHom`.
- `PaperLib.AlgebraicGeometry.alt2_add_left`, `PaperLib.AlgebraicGeometry.alt2_add_right`, `PaperLib.AlgebraicGeometry.alt2_smul_left`, `PaperLib.AlgebraicGeometry.alt2_smul_right`, `PaperLib.AlgebraicGeometry.alt2_self`, `PaperLib.AlgebraicGeometry.alt2_swap`: multilinearity and alternating identities for alternating `2`-forms.

**Literature-linked results**

- *theorem, close match* — Proves functoriality and restriction identities for sheafified wedges, Kähler differential generation and chain-rule formulas, affine-chart nonvanishing criteria, and existence and injectivity of rational determinant morphisms on smooth integral schemes. (16 declarations; Hartshorne 1977; Liu 2002)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Strict Filtered Free Resolutions over the Weyl Algebra

`PaperLib.AlgebraicGeometry.Modules.GoodFiltration.FilteredResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/GoodFiltration/FilteredResolution.lean) · 32 public theorems · 14 definitions · 1,242 lines

Develops shifted good filtrations `shiftedFreeFiltration` on finite free `WeylAlgebra K σ` modules, the `ℤ`-graded `MvPolynomial (σ ⊕ σ) K`-module `GradedAssocMod K σ Γ`, strict filtered lifting, length-`2 * Fintype.card σ` strictly filtered free resolutions, and the global projective dimension bound `2 * Fintype.card σ` over characteristic-zero fields using standard Lean axioms.

**Main definitions**

- `PaperLib.WeylAlgebra.shiftedFreeFiltration`: shifted Bernstein filtration on `Fin r → WeylAlgebra K σ`.
- `PaperLib.WeylAlgebra.GradedAssocMod`: wrapper equipping `AssociatedGradedModule Γ` with its `MvPolynomial (σ ⊕ σ) K`-module structure and `ℤ`-grading `gradedAssocZPiece`.
- `PaperLib.WeylAlgebra.mapGradedAssocMod`: induced `MvPolynomial (σ ⊕ σ) K`-linear map between `GradedAssocMod` wrappers of filtered modules.
- `PaperLib.WeylAlgebra.gradedAssocShiftedFreeEquiv`: `MvPolynomial (σ ⊕ σ) K`-linear equivalence identifying `Fin r → MvPolynomial (σ ⊕ σ) K` with `GradedAssocMod` of a shifted free filtration.
- `PaperLib.WeylAlgebra.StrictBernsteinFreeResolution`: strictly filtered free resolution of length at most `2 * Fintype.card σ` for a Bernstein-filtered `WeylAlgebra K σ`-module.

**Main results**

- `PaperLib.WeylAlgebra.isGoodModuleFiltration_shiftedFreeFiltration`: `shiftedFreeFiltration` is a good `bernsteinFiltration K σ`-module filtration.
- `PaperLib.WeylAlgebra.instModuleFiniteGradedAssocMod`: `GradedAssocMod K σ Γ` is finitely generated over `MvPolynomial (σ ⊕ σ) K` whenever `Γ` is good.
- `PaperLib.WeylAlgebra.gradedAssocShiftedFreeEquiv_mem_iff`: degree-preservation criterion for `gradedAssocShiftedFreeEquiv`, yielding projectivity of `GradedAssocMod` on shifted free modules.
- `PaperLib.WeylAlgebra.exists_strict_filtered_free_surjection`: strict filtered free surjection theorem with good kernel filtration and exact associated graded sequence.
- `PaperLib.WeylAlgebra.exists_strictBernsteinFreeResolution`: existence of a strictly filtered free resolution of length at most `2 * Fintype.card σ` over a characteristic-zero field.
- `PaperLib.WeylAlgebra.hasProjectiveDimensionLE_two_mul_card`: every finitely generated left `WeylAlgebra K σ`-module over a characteristic-zero field has projective dimension at most `2 * Fintype.card σ`.

**Literature-linked results**

- *theorem, close match* — Proves exactness reflection from associated graded maps, existence of strict Bernstein filtered free resolutions via Hilbert's syzygy theorem, and projective dimension &lt;= 2n for finitely generated modules over the n-th Weyl algebra. (32 declarations; Björk 1979)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*


### Filtered Cochain Complexes, Spectral Page Bounds, and Artin–Rees Stabilization

`PaperLib.AlgebraicGeometry.Modules.GoodFiltration.FilteredSpectralBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/GoodFiltration/FilteredSpectralBound.lean) · 28 public theorems · 14 definitions · 746 lines

For an `ℕ`-indexed cochain complex `(C, d)` of left `A`-modules equipped with filtrations `Ψ j : ℕ → Submodule R (C j)` compatible with a ring filtration `F : ℕ → Submodule R A`, this module constructs the induced cohomology filtration `cochainHFiltration`, the graded differentials `gradedDiff` and graded cohomology `gradedCochainH`, and the finite-step spectral page pieces `cochainSpectralPage`. Over a ring with Noetherian associated graded `AssociatedGraded F` and good filtrations `Ψ j`, Artin–Rees bounded equivalence yields finite-step stabilization `E_r^{j,p} ≃ gr_p H^j` and a graded-to-filtered vanishing criterion; over a field, cumulative graded dimension bounds transfer to `cochainHFiltration`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Algebra.Filtration.cochainCoboundary`, `PaperLib.Algebra.Filtration.cochainH`, and `PaperLib.Algebra.Filtration.cochainHFiltration`: cochain coboundaries, cohomology modules, and the induced filtration on cohomology.
- `PaperLib.Algebra.Filtration.gradedDiff`, `PaperLib.Algebra.Filtration.gradedCoboundary`, and `PaperLib.Algebra.Filtration.gradedCochainH`: induced differentials and cohomology on graded pieces.
- `PaperLib.Algebra.Filtration.cochainApproxCycle`, `PaperLib.Algebra.Filtration.cochainApproxBoundary`, and `PaperLib.Algebra.Filtration.cochainSpectralPage`: `r`-step approximate cocycles, approximate coboundaries, and spectral page pieces `E_r^{j,p}`.

**Main results**

- `PaperLib.Algebra.Filtration.cochainSpectralPageOneEquiv`: canonical `R`-linear isomorphism `E_1^{j,p} ≃ₗ[R] gradedCochainH Ψ d hd_filt j p`.
- `PaperLib.Algebra.Filtration.cochainSpectralPageEquivOfShift` and `PaperLib.Algebra.Filtration.cochainSpectralPage_equiv_gradedCohomology_of_artinRees`: Artin–Rees stabilization of `GradedModulePiece (cochainHFiltration Ψ d j) p` to `E_r`.
- `PaperLib.Algebra.Filtration.subsingleton_cochainH_of_gradedCochainH_subsingleton`: vanishing of filtered cohomology from vanishing of graded cohomology.
- `PaperLib.Algebra.Filtration.finrank_cochainSpectralPage_antitone`, `PaperLib.Algebra.Filtration.finrank_cochainSpectralPage_le_gradedCochainH`, `PaperLib.Algebra.Filtration.finrank_gradedPiece_cochainHFiltration_le`, `PaperLib.Algebra.Filtration.finrank_cochainHFiltration_le_sum`, and `PaperLib.Algebra.Filtration.finrank_cochainHFiltration_le_of_bound`: field-dimension antitonicity and cumulative growth bounds on `cochainHFiltration`.
- `PaperLib.Algebra.Filtration.isNoetherianRing_associatedGraded_trivialFiltration` and `PaperLib.Algebra.Filtration.exists_nontrivial_cochainSpectralPage_degeneration`: Noetherianity of the trivial associated graded ring and a strict `E_1 → E_2` degeneration witness.

**Literature-linked results**

- *theorem, close match* — Proves E_1 identification with associated graded cohomology under Artin-Rees hypotheses, antitonicity of dim E_r, dimension bounds dim H^n(C) &lt;= dim H^n(gr C), vanishing transport from gr C to C, and spectral degeneration witnesses. (28 declarations; McCleary 2000)

**Sources**: [McCleary 2000](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*


### Graded Section Module Actions, Irrelevant Saturation, and Normal Section Rings

`PaperLib.AlgebraicGeometry.Modules.GradedSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/GradedSection.lean) · 83 public theorems · 38 definitions · 1,229 lines

Over a commutative ring `k` and an `ℕ`-indexed family `H : ℕ → Type*` of `k`-modules, this module develops the algebraic backbone of `ℤ`-graded section module families `M : ℤ → Type*` (Stacks Project, Tags 01PZ and 0B8F):

1. **Graded section actions, homomorphisms, equivalences, and saturation predicates**: `DirectSum.GradedSectionAction`, `DirectSum.GradedSectionHom`, `DirectSum.GradedSectionEquiv`, `DirectSum.IsHighDegreeTorsionFree`, `DirectSum.IsIrrelevantTorsionFree`, `DirectSum.GradedSectionHom.IsIrrelevantClosed`, `DirectSum.GradedSectionHom.IsAsymptoticIso`, and `DirectSum.GradedSectionHom.IsSaturatedHom`, proving that saturation promotes asymptotic isomorphisms to global graded equivalences uniquely (`IsSaturatedHom.toEquiv`, `IsSaturatedHom.existsUnique_equiv`).
2. **Root-closed asymptotically full section subrings**: `DirectSum.IsAsymptoticallyFull` and `DirectSum.IsRootClosed`, proving `A n = ⊤` in every degree (`DirectSum.eq_top_of_isRootClosed_of_isAsymptoticallyFull`) and the unique homogeneous `k`-algebra isomorphism `DirectSum.algEquivOfRootClosedAsymptoticallyFull`.
3. **Shifted evaluation, finite coproducts, truncations, and skyscraper separation witnesses**: `DirectSum.IsUnitalGradedSectionAction`, `DirectSum.GradedNatExt`, `DirectSum.GradedShift`, `DirectSum.shiftedNatExtHomEquiv`, `DirectSum.GradedSectionHom.directSumLeftEquiv`, `DirectSum.shiftedDirectSumNatExtHomEquiv`, `DirectSum.GradedTruncGe`, `DirectSum.truncGeInclusion`, `DirectSum.ConstGrade`, `DirectSum.SkyscraperZero`, and `DirectSum.not_isIrrelevantTorsionFree_skyscraperZero`.

**Main declarations**

- `DirectSum.GradedSectionAction`, `DirectSum.GradedSectionHom`, `DirectSum.GradedSectionEquiv`, `DirectSum.IsHighDegreeTorsionFree`, `DirectSum.IsIrrelevantTorsionFree`, `DirectSum.GradedSectionHom.IsIrrelevantClosed`, `DirectSum.GradedSectionHom.IsAsymptoticIso`, `DirectSum.GradedSectionHom.IsSaturatedHom`, `DirectSum.GradedSectionHom.IsSaturatedHom.toEquiv`, `DirectSum.GradedSectionHom.IsSaturatedHom.existsUnique_equiv`
- `DirectSum.IsAsymptoticallyFull`, `DirectSum.IsRootClosed`, `DirectSum.eq_top_of_isRootClosed_of_isAsymptoticallyFull`, `DirectSum.algEquivOfRootClosedAsymptoticallyFull`
- `DirectSum.IsUnitalGradedSectionAction`, `DirectSum.GradedNatExt`, `DirectSum.GradedShift`, `DirectSum.shiftedNatExtHomEquiv`, `DirectSum.shiftedDirectSumNatExtHomEquiv`, `DirectSum.GradedTruncGe`, `DirectSum.truncGeInclusion`, `DirectSum.SkyscraperZero`, `DirectSum.not_isIrrelevantTorsionFree_skyscraperZero`

**Literature-linked results**

- *theorem, close match* — Proves bijectivity and universal intertwining extension for Serre saturation homomorphisms, uniqueness of root-closed asymptotically full graded subrings, shifted Hom adjunctions, and truncation witnesses. (83 declarations; Serre 1955)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Jacobian Endomorphisms for Exterior Powers of Relative Differentials

`PaperLib.AlgebraicGeometry.Modules.JacobianEnd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/JacobianEnd.lean) · 8 public theorems · 2 definitions · 908 lines

For schemes `A, B` over `S` equipped with global trivializations of the `n`-th sheafified exterior powers `⋀^n Ω_{A/S}` and `⋀^n Ω_{B/S}` (`n : ℕ`), this module defines the Jacobian endomorphism `jacobianEnd` of `𝟙_ U.Modules` induced by a relative morphism `φ : U ⟶ B` together with an étale morphism `hU : U ⟶ A` over `S`, and establishes invertibility propagation, étale pullback functoriality, symmetry, a non-étale pullback chain rule, and global-section scalar identities for unit-sheaf endomorphisms and open immersions. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.jacobianEnd`: Jacobian endomorphism `𝟙_ U.Modules ⟶ 𝟙_ U.Modules` for a relative morphism `φ : U ⟶ B` over `S` with étale reference `hU : U ⟶ A` and global trivializations of `⋀^n Ω_{A/S}` and `⋀^n Ω_{B/S}`.

**Main results**

- `PaperLib.AlgebraicGeometry.jacobianEnd_def`: definitional eight-step unfolding of `jacobianEnd`.
- `PaperLib.AlgebraicGeometry.isIso_exteriorPower_of_isIso_jacobianEnd`: invertibility of `jacobianEnd` implies invertibility of `⋀^n(dφ)`.
- `PaperLib.AlgebraicGeometry.jacobianEnd_pullback`: étale pullback functoriality of `jacobianEnd`.
- `PaperLib.AlgebraicGeometry.jacobianEnd_comp_symm`: symmetry (`J_{B,A} ∘ J_{A,B} = id`) when both morphisms are étale.
- `PaperLib.AlgebraicGeometry.jacobianEnd_pullback_comp_chain`: non-étale pullback chain rule for `jacobianEnd`.
- `PaperLib.AlgebraicGeometry.pullback_unit_scalar`, `PaperLib.AlgebraicGeometry.comp_unit_app_top_one`, `PaperLib.AlgebraicGeometry.injective_appTop_of_isOpenImmersion`: unit-sheaf scalar evaluation on global sections and injectivity of `k.appTop` for open immersions from nonempty schemes into integral schemes.

**Literature-linked results**

- *theorem, close match* — Proves the eight-step unfolding of jacobianEnd, invertibility propagation to the n-th exterior power of relative differential pullback, étale pullback functoriality, symmetry, the non-étale pullback chain rule, unit-sheaf scalar identities, and injectivity of global sections for nonempty open immersions into integral schemes. (8 declarations; Hartshorne 1977; Liu 2002; Matsusaka & Mumford 1964)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Matsusaka & Mumford 1964](https://doi.org/10.2307/2373030), *Two Fundamental Theorems on Deformations of Polarized Varieties*


### Group Linearizations on $\mathcal{O}_X$-Modules, Monoidal Structure, and Section Representations

`PaperLib.AlgebraicGeometry.Modules.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Linearization.lean) · 65 public theorems · 26 definitions · 1,007 lines

Let $X$ be a scheme equipped with a left group action $\sigma \colon G \to \mathrm{Aut}(X)$ (satisfying $\sigma(g h) = \sigma(h) \gg \sigma(g)$ in `Scheme`). Extending Mumford's $G$-linearizations from invertible sheaves to arbitrary objects of `X.Modules` defines the preadditive category `AlgebraicGeometry.Scheme.Modules.EquivariantModule σ` of $G$-equivariant $\mathcal{O}_X$-modules $(\mathcal{M}, \Phi)$, where $\Phi_g \colon \sigma(g)^* \mathcal{M} \xrightarrow{\sim} \mathcal{M}$ ($g \in G$) satisfies $\Phi_1 = \mathrm{can}_1$ and $\Phi_{g h} = \Phi_h \circ \sigma(h)^*(\Phi_g) \circ \mathrm{can}_{h, g}$.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.Linearization`, `Linearization.ofIso`, `Linearization.unit`, `Linearization.tensorProduct`, `Linearization.pullback`: $G$-linearizations on $\mathcal{O}_X$-modules and their transport, monoidal, and equivariant pullback operations.
- `AlgebraicGeometry.Scheme.Modules.EquivariantModule`, `EquivariantModule.Hom`, `EquivariantModule.instCategory`, `EquivariantModule.instPreadditive`, `EquivariantModule.forget`, `EquivariantModule.isIso_iff_isIso_hom`: the preadditive category of $G$-equivariant $\mathcal{O}_X$-modules and its faithful, additive, isomorphism-reflecting forgetful functor.
- `EquivariantModule.unit`, `EquivariantModule.tensorProduct`, `EquivariantModule.tensorHom`, `EquivariantModule.tensorProductBifunctor`, `EquivariantModule.tensorProductComm`, `EquivariantModule.tensorProductAssoc`, `EquivariantModule.tensorUnitLeftIso`, `EquivariantModule.tensorUnitRightIso`, `EquivariantModule.pullback`, `EquivariantModule.pullbackFunctor`, `EquivariantModule.pullbackFunctorCompForgetIso`: monoidal operations and additive equivariant pullback functor.
- `EquivariantModule.sectionsDistribMulAction`, `EquivariantModule.smul_section_smul`, `EquivariantModule.hom_app_smul_section`, `EquivariantModule.unitSectionsLinearEquiv`, `EquivariantModule.unit_sectionsDistribMulAction_smul`, `EquivariantModule.fixedSectionsAddSubgroup`, `EquivariantModule.fixedSectionsModule`, `EquivariantModule.fixedSectionsLinearMap`, `EquivariantModule.fixedSectionsFunctor`: semilinear section representations and invariant section modules over $G$-invariant opens.

**Literature-linked results**

- *theorem, close match* — Establishes cocycle coherence, symmetric monoidal associativity/commutativity/unit laws for equivariant O_X-modules, compatibility of equivariant pullback with forgetting linearizations, and functoriality of G-fixed global sections. (65 declarations; Mumford, Fogarty & Kirwan 1994)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*


### Pointwise Residue Fibers and Stalk Compatibility for `𝒪_X`-Modules

`PaperLib.AlgebraicGeometry.Modules.Nakayama.Fiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Nakayama/Fiber.lean) · 34 public theorems · 10 definitions · 443 lines

For a point $x$ of a scheme $X$ with local stalk ring $\mathcal{O}_{X, x}$ and residue field $\kappa(x)$, this module develops the induced stalk homomorphism $\varphi_x$, the pointwise residue fiber $\mathcal{M}(x) = \kappa(x) \otimes_{\mathcal{O}_{X, x}} \mathcal{M}_x$, the induced fiber map $\varphi(x)$, compatibility with pullback along $\mathrm{Spec}\,\kappa(x) \to X$, finiteness and finite presentation of stalks, and exactness and open-immersion restriction compatibilities on stalks and fibers.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.stalkMap`, `AlgebraicGeometry.Scheme.Modules.fiber`, `AlgebraicGeometry.Scheme.Modules.fiberMap`, `AlgebraicGeometry.Scheme.Modules.stalkLinearEquivOfIso`, `AlgebraicGeometry.Scheme.Modules.fiberLinearEquivOfIso`, `AlgebraicGeometry.Scheme.Modules.residueFieldPullbackSectionsEquiv_fiberMap`: stalk and residue fiber maps, isomorphism equivalences, and compatibility with pullback sections along $\mathrm{Spec}\,\kappa(x) \to X$.
- `AlgebraicGeometry.Scheme.Modules.finite_stalk`, `AlgebraicGeometry.Scheme.Modules.instFiniteStalk`, `AlgebraicGeometry.Scheme.Modules.finitePresentation_stalk`, `AlgebraicGeometry.Scheme.Modules.instFinitePresentationStalk`: stalk finiteness and finite presentation for quasi-coherent finite-type and finitely presented modules.
- `AlgebraicGeometry.Scheme.Modules.subsingleton_stalk_of_isZero`, `AlgebraicGeometry.Scheme.Modules.surjective_stalkMap_iff_subsingleton_cokernel_stalk`, `AlgebraicGeometry.Scheme.Modules.injective_stalkMap_iff_subsingleton_kernel_stalk`, `AlgebraicGeometry.Scheme.Modules.surjective_fiberMap_iff_subsingleton_cokernel_fiber`, `AlgebraicGeometry.Scheme.Modules.openImmersionStalkRingEquiv`, `AlgebraicGeometry.Scheme.Modules.restrictStalkAddEquiv`, `AlgebraicGeometry.Scheme.Modules.restrictStalkAddEquiv_stalkMap`, `AlgebraicGeometry.Scheme.Modules.restrictStalkAddEquiv_smul`, `AlgebraicGeometry.Scheme.Modules.restrictStalkAddEquiv_germ_top`: exactness and open-immersion stalk restriction compatibilities.

**Literature-linked results**

- *theorem, close match* — Proves functoriality and additivity of stalk and fiber maps, inheritance of finite generation and finite presentation on stalks, and equivalence of stalk/fiber surjectivity with vanishing of cokernel stalks/fibers. (34 declarations; Görtz & Wedhorn 2020)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Spreading Isomorphisms and Stalk Criteria for Finite Locally Free Modules

`PaperLib.AlgebraicGeometry.Modules.Nakayama.LocallyFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Nakayama/LocallyFree.lean) · 19 public theorems · 6 definitions · 655 lines

Building on the Nakayama vanishing and local epimorphism lifting of `PaperLib.AlgebraicGeometry.Modules.Nakayama.Vanishing`, this module proves spreading of stalk and fiber isomorphisms for finitely presented `𝒪_X`-modules, pointwise stalk-basis spreading, the global stalk-freeness and stalk-flatness characterizations of finite locally free sheaves, and the skyscraper separation witness $\widetilde{\mathbb{Z} / 2\mathbb{Z}}$ on $\mathrm{Spec}(\mathbb{Z})$.

**Main declarations**

- All declarations below lie in namespace `AlgebraicGeometry.Scheme.Modules`:
- `AlgebraicGeometry.Scheme.Modules.bijective_stalkMap_iff_exists_isIso_restrict`, `AlgebraicGeometry.Scheme.Modules.stalkBasisOfFiniteLocallyFree`, `AlgebraicGeometry.Scheme.Modules.fiberBasisOfFiniteLocallyFree`, `AlgebraicGeometry.Scheme.Modules.bijective_fiberMap_iff_exists_isIso_restrict`, `Scheme.Modules.bijective_fiberMap_iff_exists_isIso_restrict_of_isFiniteLocallyFree`, `AlgebraicGeometry.Scheme.Modules.surjective_fiberMap_iff_exists_isIso_restrict_of_rank_eq`, `AlgebraicGeometry.Scheme.Modules.nonempty_stalk_basis_iff_exists_restrict_iso_free`: spreading stalk/fiber isomorphisms and pointwise stalk bases to open neighborhoods.
- `Scheme.Modules.isFiniteLocallyFree_iff_isFinitePresentation_and_forall_free_stalk`, `Scheme.Modules.isFiniteLocallyFree_iff_isFinitePresentation_and_forall_flat_stalk`, `AlgebraicGeometry.Scheme.Modules.isFiniteLocallyFree_stalk_tfae`: global stalk freeness and stalk flatness characterizations of finite locally free `𝒪_X`-modules.
- `AlgebraicGeometry.Scheme.Modules.zmod2Sheaf`, `AlgebraicGeometry.Scheme.Modules.genericPointSpecZ`, `AlgebraicGeometry.Scheme.Modules.primeTwoSpecZ`, `AlgebraicGeometry.Scheme.Modules.not_isFiniteLocallyFree_zmod2Sheaf`, `AlgebraicGeometry.Scheme.Modules.exists_isFinitePresentation_not_isFiniteLocallyFree_specZ`: skyscraper separation witness on $\mathrm{Spec}(\mathbb{Z})$.

**Literature-linked results**

- *theorem, close match* — Proves local-isomorphism lifting from stalk/fiber bijectivity, equivalence of finite local freeness with finite presentation plus free or flat stalks, and the Spec Z skyscraper counterexample showing finitely generated torsion sheaves are not locally free. (19 declarations; Görtz & Wedhorn 2020)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Stalk-Fiber Nakayama Vanishing, Open Zero Locus, and Local Epimorphism Lifting

`PaperLib.AlgebraicGeometry.Modules.Nakayama.Vanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Nakayama/Vanishing.lean) · 16 public theorems · 1 definitions · 478 lines

Building on the pointwise residue fibers and stalk maps of `PaperLib.AlgebraicGeometry.Modules.Nakayama.Fiber`, this module establishes Nakayama stalk-fiber vanishing and open-neighborhood vanishing for quasi-coherent finite-type `𝒪_X`-modules, openness of the zero locus and closedness of the support, Nakayama local epimorphism lifting, the pointwise stalk-surjectivity criterion for epimorphisms, the canonical stalk basis of a finite free sheaf, and local generation from fiber-spanning sections.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.subsingleton_fiber_iff_subsingleton_stalk`, `AlgebraicGeometry.Scheme.Modules.subsingleton_stalk_iff_exists_isZero_restrict`, `AlgebraicGeometry.Scheme.Modules.subsingleton_fiber_iff_exists_isZero_restrict`, `AlgebraicGeometry.Scheme.Modules.subsingleton_fiber_tfae`: three-way Nakayama equivalence between fiber vanishing, stalk vanishing, and open-neighborhood vanishing.
- `AlgebraicGeometry.Scheme.Modules.isOpen_setOf_subsingleton_stalk`, `AlgebraicGeometry.Scheme.Modules.isOpen_setOf_subsingleton_fiber`, `AlgebraicGeometry.Scheme.Modules.isClosed_setOf_nontrivial_stalk_of_isFiniteType`, `AlgebraicGeometry.Scheme.Modules.isClosed_setOf_nontrivial_fiber`: openness of the vanishing locus and closedness of the support.
- `AlgebraicGeometry.Scheme.Modules.surjective_fiberMap_iff_surjective_stalkMap`, `AlgebraicGeometry.Scheme.Modules.surjective_stalkMap_iff_exists_epi_restrict`, `AlgebraicGeometry.Scheme.Modules.surjective_fiberMap_iff_exists_epi_restrict`, `AlgebraicGeometry.Scheme.Modules.surjective_fiberMap_tfae`, `AlgebraicGeometry.Scheme.Modules.epi_iff_forall_surjective_stalkMap`: Nakayama local epimorphism lifting and pointwise stalk criterion for epimorphisms.
- `AlgebraicGeometry.Scheme.Modules.freeStalkBasis`, `AlgebraicGeometry.Scheme.Modules.freeStalkBasis_apply`, `AlgebraicGeometry.Scheme.Modules.stalkMap_freeHomEquiv_symm_freeStalkBasis`, `AlgebraicGeometry.Scheme.Modules.exists_epi_free_restrict_of_span_fiber_eq_top`: canonical stalk basis of a finite free sheaf and local generation from fiber-spanning sections.

**Literature-linked results**

- *theorem, close match* — Proves geometric Nakayama equivalences (vanishing of M(x), M_x, and M|_U for finite-type modules), closedness of support, and open-neighborhood epimorphism lifting from fiber surjectivity. (16 declarations; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Algebraic $\mathrm{SL}_n$-Opers, Companion Matrices, and Drinfeld–Sokolov Gauge

`PaperLib.AlgebraicGeometry.Modules.Oper.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Oper/Basic.lean) · 47 public theorems · 18 definitions · 962 lines

Let $k$ be a commutative ring, let $R$ be a commutative $k$-algebra with a tangent derivation $d \in \mathrm{Der}_k(R, R)$, and let $E$ be an $R$-module in a $(k, R, E)$-scalar tower. All results in this module are proved under standard Lean axioms. This module formalizes:

1. **Principal nilpotent subdiagonal matrices and local oper perturbations**: `PaperLib.Matrix.principalNilpotentSubdiag`, `PaperLib.Matrix.trace_principalNilpotentSubdiag`, `PaperLib.Matrix.IsLocalOperMatrix`, and `PaperLib.Matrix.isLocalOperMatrix_add_iff_blockTriangular`.
2. **Filtered Leibniz connections, Kodaira–Spencer maps, and bundled $\mathrm{SL}_n$-opers**: `PaperLib.AlgebraicGeometry.IsGriffithsTransverse`, `PaperLib.AlgebraicGeometry.IsLeibnizConnection`, `PaperLib.AlgebraicGeometry.localGaugeConnection`, `PaperLib.AlgebraicGeometry.gradedKodairaSpencer`, `PaperLib.AlgebraicGeometry.standardFlagSubmodule`, `PaperLib.AlgebraicGeometry.SLOper`, `PaperLib.AlgebraicGeometry.SLOper.gradedQuotientEquiv`, `PaperLib.AlgebraicGeometry.SLOper.kodairaSpencerEquiv`, `PaperLib.AlgebraicGeometry.SLOper.ofLinearEquiv`, and `PaperLib.AlgebraicGeometry.standardSLOper`.
3. **Drinfeld–Sokolov superdiagonal linear isomorphism**: `PaperLib.AlgebraicGeometry.topRowFunctional`, `PaperLib.AlgebraicGeometry.unipotentGaugeFunctional`, `PaperLib.AlgebraicGeometry.superdiagAdDiff`, `PaperLib.AlgebraicGeometry.sum_superdiagAdDiff_eq_zero`, and `PaperLib.AlgebraicGeometry.drinfeldSokolovSuperdiagEquiv`.

**Main declarations**

- `PaperLib.Matrix.principalNilpotentSubdiag`, `PaperLib.Matrix.trace_principalNilpotentSubdiag`, `PaperLib.Matrix.mulVec_principalNilpotentSubdiag`, `PaperLib.Matrix.IsLocalOperMatrix`, `PaperLib.Matrix.isLocalOperMatrix_add_iff_blockTriangular`.
- `PaperLib.AlgebraicGeometry.IsGriffithsTransverse`, `PaperLib.AlgebraicGeometry.IsLeibnizConnection`, `PaperLib.AlgebraicGeometry.localGaugeConnection`, `PaperLib.AlgebraicGeometry.isLeibnizConnection_localGaugeConnection`, `PaperLib.AlgebraicGeometry.connectionToSuccQuotient`, `PaperLib.AlgebraicGeometry.gradedKodairaSpencer`, `PaperLib.AlgebraicGeometry.standardFlagSubmodule`.
- `PaperLib.AlgebraicGeometry.SLOper`, `PaperLib.AlgebraicGeometry.SLOper.gradedQuotientEquiv`, `PaperLib.AlgebraicGeometry.SLOper.kodairaSpencerMap`, `PaperLib.AlgebraicGeometry.SLOper.kodairaSpencerEquiv`, `PaperLib.AlgebraicGeometry.SLOper.ofLinearEquiv`, `PaperLib.AlgebraicGeometry.standardSLOper`.
- `PaperLib.AlgebraicGeometry.topRowFunctional`, `PaperLib.AlgebraicGeometry.unipotentGaugeFunctional`, `PaperLib.AlgebraicGeometry.superdiagAdDiff`, `PaperLib.AlgebraicGeometry.sum_superdiagAdDiff_eq_zero`, `PaperLib.AlgebraicGeometry.drinfeldSokolov_superdiag_decomposition`, `PaperLib.AlgebraicGeometry.drinfeldSokolovSuperdiagEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves Leibniz, Griffiths-transversality, rank-one graded quotient, and Kodaira-Spencer bijectivity properties of SL_n-opers, and existence and uniqueness of the canonical Drinfeld-Sokolov top-row gauge representative. (47 declarations; Drinfeld & Sokolov 1985)

**Sources**: [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Drinfeld & Sokolov 1985](https://doi.org/10.1007/bf02105860), *Lie algebras and equations of Korteweg-de Vries type*


### Scheme-Chart $\mathrm{SL}_n$-Opers and Global $\mathbb{A}^1_K$ Realization

`PaperLib.AlgebraicGeometry.Modules.Oper.Chart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Oper/Chart.lean) · 4 public theorems · 5 definitions · 214 lines

Building on the algebraic $\mathrm{SL}_n$-opers of `PaperLib.AlgebraicGeometry.Modules.Oper.Basic` and the open-chart derivation framework of `PaperLib.AlgebraicGeometry.Modules.Connection.Chart`, this module defines scheme-chart Beilinson–Drinfeld $\mathrm{SL}_n$-opers `ChartSLOper` on `M : X.Modules` over open charts $U \subseteq f^{-1}(V)$ of a scheme morphism $f : X \to S$, frame transport `ChartSLOper.ofFrameEquiv`, the global section trivialization `freeSpecTopEquiv` of `SheafOfModules.free` on affine schemes, the relative tangent derivation `affineLinePartialD`, and the global rank-$n$ $\mathrm{SL}_n$-oper `affineLineChartSLOper` on $\mathbb{A}^1_K \to \mathrm{Spec}\,K$ along $\partial_T$.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.ChartSLOper`, `AlgebraicGeometry.Scheme.Modules.ChartSLOper.ofFrameEquiv`.
- `AlgebraicGeometry.Scheme.Modules.freeSpecTopEquiv`, `AlgebraicGeometry.Scheme.Modules.affineLine_top_le`, `AlgebraicGeometry.Scheme.Modules.affineLinePartialD`, `AlgebraicGeometry.Scheme.Modules.affineLinePartialD_coord`, `AlgebraicGeometry.Scheme.Modules.affineLinePartialD_ne_zero`, `AlgebraicGeometry.Scheme.Modules.affineLineChartSLOper`, `AlgebraicGeometry.Scheme.Modules.exists_section_affineLineChartSLOper_connection_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Verifies coordinate differentiation on the affine line and proves nontriviality of the connection of the standard chart SL_n-oper. (4 declarations; Frenkel & Ben-Zvi 2004)

**Sources**: [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*


### Apparent Fuchsian Singularities and the Duistermaat–Müller Eliminant

`PaperLib.AlgebraicGeometry.Modules.Oper.Fuchsian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/Oper/Fuchsian.lean) · 29 public theorems · 11 definitions · 568 lines

Let $R$ be a commutative ring. This module formalizes local scalar Fuchsian differential expansions $F = (n, c_\bullet, \delta_\bullet)$ of order $n \ge 2$ over $R$, their polar and constant-term Taylor jet relations, resonant jet completion (`completePolarJet`), the simple apparent singularity condition (`IsSimpleApparentFuchsian`), the Duistermaat–Müller recursion (`SatisfiesDuistermaatMuller`), the closed-form polar residue polynomial (`closedFormResidue`), the degree-$n$ top-row eliminant (`fuchsianEliminant`), and the sharp equivalences `isSimpleApparentFuchsian_iff`, `satisfiesDuistermaatMuller_iff`, and `isSimpleApparentFuchsian_iff_closedForm`, verified non-vacuously at order $3$ and separated at order $2$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.FuchsianExpansion`: local Fuchsian differential expansion $(n, c_\bullet, \delta_\bullet)$ of order $n \ge 2$ over $R$.
- `PaperLib.AlgebraicGeometry.FuchsianExpansion.shiftedParam`: shifted residue parameter $v = c_2 + \delta_1$.
- `PaperLib.AlgebraicGeometry.FuchsianExpansion.IsPolarJet`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.IsConstantTermJet`: polar and constant-term Taylor jet relations.
- `PaperLib.AlgebraicGeometry.FuchsianExpansion.IsSimpleApparentFuchsian`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.SatisfiesDuistermaatMuller`: simple apparent Fuchsian condition and the Duistermaat–Müller recursion.
- `PaperLib.AlgebraicGeometry.FuchsianExpansion.completePolarJet`: resonant jet completion at index $n - 1$.
- `PaperLib.AlgebraicGeometry.FuchsianExpansion.closedFormResidue`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.fuchsianEliminant`: closed-form polar residue polynomial $C_k(F)$ and degree-$n$ top-row eliminant $E_n(F)$.

**Main results**

- `PaperLib.AlgebraicGeometry.FuchsianExpansion.isPolarJet_completePolarJet`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.completePolarJet_eq_self_of_isPolarJet`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.completePolarJet_completePolarJet`: polar jet realization, fixed-point characterization, and idempotence of `completePolarJet`.
- `PaperLib.AlgebraicGeometry.FuchsianExpansion.isConstantTermJet_iff_of_isPolarJet`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.isSimpleApparentFuchsian_iff`: residual identity for polar jets and the Duistermaat–Müller criterion for simple apparent Fuchsian expansions.
- `PaperLib.AlgebraicGeometry.FuchsianExpansion.closedFormResidue_two`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.closedFormResidue_succ`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.shiftedParam_mul_closedFormResidue_add_constCoeff`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.satisfiesDuistermaatMuller_iff`, `PaperLib.AlgebraicGeometry.FuchsianExpansion.isSimpleApparentFuchsian_iff_closedForm`: recurrence relations, top-step elimination identity, and closed-form eliminant criteria.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Twisted Global Section Modules, Ample Torsion-Freeness, and Projective-Line Witnesses

`PaperLib.AlgebraicGeometry.Modules.TwistedSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/TwistedSection.lean) · 31 public theorems · 15 definitions · 717 lines

For an arbitrary scheme `X : Scheme.{u}` and an invertible `𝒪_X`-module `L : InvertibleSheaf X`, twisting `M : X.Modules` defines the `ℤ`-indexed twisted global section family `Scheme.Modules.twistedSections L M m = Γ(M ⊗ (L.zpow m).obj, ⊤)` and direct-sum module `Scheme.Modules.gradedTwistedSections L M`, acted on homogeneously over `Γ(X, ⊤)` by `n ↦ Γ((L.npow n).obj, ⊤)` via `InvertibleSheaf.npowTensorZpowIso` (Stacks Project, Tags 01PZ and 0B8F).

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.npowTensorZpowIso`, `AlgebraicGeometry.Scheme.Modules.twistedSections`, `AlgebraicGeometry.Scheme.Modules.gradedTwistedSections`, `AlgebraicGeometry.Scheme.Modules.twistedSectionsHom`, `AlgebraicGeometry.Scheme.Modules.twistedSectionsZeroEquiv`, `AlgebraicGeometry.Scheme.Modules.twistedSectionsUnitEquiv`, `DirectSum.GradedSectionHom.IsSaturatedHom.twistedSectionsZeroLinearEquiv`
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsAsymptoticallyBasePointFree`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsAmple.isAsymptoticallyBasePointFree`, `AlgebraicGeometry.Scheme.Modules.isIrrelevantTorsionFree_of_isAsymptoticallyBasePointFree`, `AlgebraicGeometry.Scheme.Modules.isIrrelevantTorsionFree_twistedSections_of_isAmple`
- `TauCeti.AlgebraicGeometry.projectiveLine.twistingSheaf`, `TauCeti.AlgebraicGeometry.projectiveLine.isIrrelevantTorsionFree_twistedSections_one`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isIrrelevantClosed_truncGeInclusion_one`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isSaturatedHom_truncGeInclusion_one`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isIrrelevantTorsionFree_neg_one`

**Literature-linked results**

- *theorem, close match* — Proves irrelevant-torsion-freeness of twisted section modules for asymptotically basepoint-free and ample invertible sheaves together with saturation and truncation witnesses on P^1. (31 declarations; Serre 1955)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Universe Lifting of Sheaves of Modules

`PaperLib.AlgebraicGeometry.Modules.UniverseLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/UniverseLift.lean) · 14 public theorems · 38 definitions · 1,399 lines

This module constructs the universe-lifting functor `uliftMod.{u, v} S₀ : SheafOfModules.{v} S₀ ⥤ SheafOfModules.{max v u} (uliftRingSheaf.{u, v} S₀)` for any `X₀ : TopCat.{v}` and `S₀ : TopCat.Sheaf RingCat.{v} X₀` (together with the commutative-ring specialization `uliftCommMod`), proves that `uliftMod` is fully faithful, provides the shrinking descent `shrinkMod` for sheaves with `Small.{v}` sections, and establishes compatibility with sheafification, tensor products, right unitors, and exterior powers.

**Main declarations**

- `PaperLib.AlgebraicGeometry.Modules.uliftMod`: lifting functor on sheaves of modules.
- `PaperLib.AlgebraicGeometry.Modules.uliftCommMod`: specialization to sheaves of commutative rings.
- `PaperLib.AlgebraicGeometry.Modules.uliftModFullyFaithful`: full faithfulness of `uliftMod`.
- `PaperLib.AlgebraicGeometry.Modules.shrinkMod`: descent of sheaves with `Small.{v}` sections.
- `PaperLib.AlgebraicGeometry.Modules.uliftModSheafificationIso`: compatibility with sheafification.
- `PaperLib.AlgebraicGeometry.Modules.uliftModTensorIso`: compatibility with tensor products.
- `PaperLib.AlgebraicGeometry.Modules.uliftModExteriorPowerIso`: compatibility with `exteriorPower`.

**Literature-linked results**

- *theorem, close match* — Sheaf property and naturality of sheafification, tensor product, and right unitor comparisons under universe lifting. (4 declarations; Artin, Grothendieck & Verdier 1972)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Scheme-Level Bridges for Module-Sheaf Universe Lifting

`PaperLib.AlgebraicGeometry.Modules.UniverseLiftScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Modules/UniverseLiftScheme.lean) · 4 public theorems · 8 definitions · 447 lines

This module specializes `PaperLib.AlgebraicGeometry.Modules.uliftMod` to schemes `X₀ : Scheme.{0}` via `uliftSchemeMod.{u} X₀ : X₀.Modules ⥤ (uliftScheme.{u, 0} X₀).Modules` and establishes compatibility with `downIdealSheaf`, `IdealSheafData.effectiveCartierTensorComplex`, `Scheme.relativeDifferentials`, and `canonicalSheaf`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.Modules.uliftSchemeMod`: functor `X₀.Modules ⥤ (uliftScheme.{u, 0} X₀).Modules`.
- `PaperLib.AlgebraicGeometry.Modules.uliftModIdealIso`: compatibility with `downIdealSheaf`.
- `PaperLib.AlgebraicGeometry.Modules.uliftMod_effectiveCartierTensorComplex_sq`: compatibility with `IdealSheafData.effectiveCartierTensorComplex`.
- `PaperLib.AlgebraicGeometry.Modules.uliftModRelativeDifferentialsIso`: compatibility with `Scheme.relativeDifferentials`.
- `PaperLib.AlgebraicGeometry.Modules.uliftModCanonicalSheafIso`: compatibility with `canonicalSheaf`.

**Literature-linked results**

- *theorem, close match* — Compatibility of ideal-sheaf inclusions and effective Cartier tensor complexes with scheme module-sheaf universe lifting. (2 declarations; Artin, Grothendieck & Verdier 1972)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


