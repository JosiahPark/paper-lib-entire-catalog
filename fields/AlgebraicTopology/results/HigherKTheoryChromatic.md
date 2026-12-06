# Higher K Theory Chromatic

Area `PaperLib.AlgebraicTopology.HigherKTheoryChromatic` of DeepMind's PaperLib: 24 modules, 881 public theorems, 263 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrownPeterson/Basic` | 34 | Brown–Peterson, Morava $K(n)_*$, and Johnson–Wilson $E(n)_*$ Algebras and Formal Group Laws |
| `BrownPeterson/HopfAlgebroid` | 60 | The Brown–Peterson Cooperation Algebra, Right Unit, and Linearized Congruence |
| `ChromaticDecomposition` | 120 | Chromatic Localization, Prime-Wise Decomposition, and Chebolu's Classification |
| `ChromaticPeriodicity/Completion` | 37 | Mapping-Object Locality, $\mathbb{Z}_{(p)}$-Locality, $p$-Completion, and Split Triangles |
| `ChromaticPeriodicity/Spectrum` | 26 | Chromatic-Type Calculus on Symmetric Spectra |
| `CyclicSymbolAlgebra` | 63 | Degree-$m$ Cyclic Symbol Central Simple Algebras and Brauer $m$-Torsion Classes |
| `HorrocksLinear` | 11 | Linearized Affine Horrocks Reduction |
| `HorrocksTheorem` | 2 | Affine Horrocks Theorem |
| `LubinTateElliptic/Deformation` | 38 | Lubin–Tate Deformation Coefficient Rings and Zhu's Height-2 Level-4 Elliptic Quartic |
| `MilnorKMod/Operations` | 26 | Mod-$m$ Milnor $K$-Theory Operations, Bockstein Exactness, and Real/Separably Closed Fields |
| `MilnorKMod/Steinberg` | 12 | Degree-$n$ Multilinear Steinberg Universal Property for Milnor $K$-Theory |
| `MilnorKTheory` | 82 | Milnor Symbolic $K$-Rings, Steinberg Relations, and Bass–Tate Tame Symbols |
| `MonicLocalization` | 9 | Monic Localization of Polynomials over a PID |
| `NygaardWitt` | 63 | Bökstedt, Nygaard--Witt, and Periodic Graded Algebras and Circle Quotients |
| `PlusConstruction` | 99 | Perfect Radicals, Hypoabelian Quotients, and Quillen's Plus-Construction Algebra |
| `QuillenPatching/Basic` | 16 | Matrix Quillen Patching: Basic Homomorphisms and Matrix Homotopy Lifting |
| `QuillenPatching/LocalPatching` | 2 | Matrix Quillen Patching Theorem (Prime-Local to Global) |
| `QuillenPatching/ZariskiGluing` | 1 | Matrix Quillen Patching: Zariski Gluing on Two Principal Opens |
| `QuillenSuslin/Theorem` | 13 | The Quillen–Suslin Theorem (Serre's Problem) |
| `ThickSubcategory/Balmer` | 20 | Balmer Prime Tensor Ideals, Chromatic Support Towers, and Homotopy-Category Witnesses |
| `ThickSubcategory/Basic` | 57 | Thick Triangulated Subcategories, Lattice Structure, Verdier Kernels, and $K_0$ Subgroups |
| `WaldhausenCategory/ChainComplex` | 41 | Bounded Projective Chain Complexes, Nilpotent-Kernel Ring Homomorphisms, and Truncated Polynomials |
| `WaldhausenCategory/Defs` | 15 | Categories with Cofibrations, Waldhausen Categories, Cofibers, Exact Functors, and Products |
| `WaldhausenCategory/Extension` | 34 | Exact-Sequence Waldhausen Category $E(\mathcal{C})$ and Grothendieck Group $K_0(\mathcal{C})$ |

### Brown–Peterson, Morava $K(n)_*$, and Johnson–Wilson $E(n)_*$ Algebras and Formal Group Laws

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.BrownPeterson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/BrownPeterson/Basic.lean) · 34 public theorems · 17 definitions · 596 lines

Flags: 1 formalization caveat

Over $\mathbb{Z}_{(p)}$, this module establishes weighted homogeneity of `TauCeti.universalHazewinkelIntegralFormalGroup` and its $[k]$-series coefficients, constructs the Brown–Peterson coefficient ring $BP_* = \mathbb{Z}_{(p)}[v_1, v_2, \dots]$ with Hazewinkel's universal $p$-typical formal group law $F_{BP}$ and chromatic generator ideals $I_{p, n}^{\mathrm{gen}}$, and defines the Morava $K$-theory Laurent algebras $K(n)_* = \mathbb{F}_p[v_n, v_n^{-1}]$ (with their embedding into $\mathbb{F}_p(v_n)$) and the Johnson–Wilson localized algebras $E(n)_* = \mathbb{Z}_{(p)}[v_1, \dots, v_n][v_n^{-1}]$ together with their base-changed $p$-typical formal group laws.

**Main declarations**

- `TauCeti.hazewinkelGenWeight`, `TauCeti.hazewinkelGenWeight_pos`, `TauCeti.isWeightedHomogeneous_coeff_universalHazewinkelIntegralFormalGroup`, `TauCeti.isWeightedHomogeneous_coeff_nsmulSeries_universalHazewinkel`: reduced weights and weighted homogeneity of Hazewinkel's universal integral $p$-typical formal group law.
- `BrownPeterson.IntLocalAtPrime`, `BrownPeterson.intLocalAtPrimeToZMod`, `BrownPeterson.intLocalAtPrimeQuotientSpanEquivZMod`, `BrownPeterson.isUnit_sub_pow_in_intLocalAtPrime`, `BrownPeterson.isUnit_natCast_intLocalAtPrime_of_ne`: $\mathbb{Z}_{(p)}$, residue isomorphism $\mathbb{Z}_{(p)} / (p) \cong \mathbb{F}_p$, and local unit criteria.
- `BrownPeterson.BrownPetersonRing`, `BrownPeterson.brownPetersonFormalGroup`, `BrownPeterson.brownPetersonGenIdeal`, `BrownPeterson.brownPetersonGenIdeal_zero`, `BrownPeterson.brownPetersonGenIdeal_one`, `BrownPeterson.brownPetersonGenIdeal_succ`: $BP_*$, $F_{BP}$, and chromatic generator ideals $I_{p, n}^{\mathrm{gen}}$.
- `BrownPeterson.MoravaKRing`, `BrownPeterson.brownPetersonToMoravaK`, `BrownPeterson.moravaKFormalGroup`, `BrownPeterson.moravaKToRatFunc`, `BrownPeterson.moravaKRatFuncFormalGroup`, `BrownPeterson.JohnsonWilsonPolyRing`, `BrownPeterson.JohnsonWilsonRing`, `BrownPeterson.nontrivial_johnsonWilsonRing`, `BrownPeterson.brownPetersonToJohnsonWilsonPoly`, `BrownPeterson.brownPetersonToJohnsonWilson`, `BrownPeterson.johnsonWilsonFormalGroup`, `BrownPeterson.coeff_nsmulSeries_single_hazewinkel`, `BrownPeterson.coeff_pow_nsmulSeries_single_hazewinkel`: $K(n)_*$ and $E(n)_*$ algebras, formal group laws, and single-variable Hazewinkel $[p]$-series evaluations.

**Literature-linked results**

- *theorem, close match* — Weighted homogeneity of Hazewinkel `[p]`-series coefficients, commutativity and ring-map functoriality of the `BP`, `K(n)`, and `E(n)` formal group laws, and leading `X^{p^n}` coefficient identities. (39 declarations; Brown & Peterson 1966; Hazewinkel 1978; Ravenel 2003; Johnson & Wilson 1975)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; Hazewinkel 1978, *Formal Groups and Applications*; [Brown & Peterson 1966](https://doi.org/10.1016/0040-9383(66)90015-2), *A spectrum whose Zp cohomology is the algebra of reduced pth powers*; [Johnson & Wilson 1975](https://doi.org/10.1007/bf01214408), *BP operations and Morava's extraordinaryK-theories*


### The Brown–Peterson Cooperation Algebra, Right Unit, and Linearized Congruence

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.BrownPeterson.HopfAlgebroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/BrownPeterson/HopfAlgebroid.lean) · 60 public theorems · 22 definitions · 1,031 lines

Flags: 1 formalization caveat

Constructs $BP_* BP = BP_*[t_1, t_2, \dots]$, Ravenel's rational and integral right units $\eta_{R, \mathbb{Q}}^{BP}$ and $\eta_R^{BP} \colon BP_* \to BP_* BP$ (formalized as `RingHom`s fixing the base scalars, with `bpRightUnitAlgHom` giving the $\mathbb{Z}_{(p)}$-algebra homomorphism), and the linearized congruence $\eta_R^{BP}(v_n) \equiv \eta_L^{BP}(v_n) + p t_n \pmod{I^2}$ for $I = \ker(BP_* BP \to \mathbb{Z}_{(p)})$. Integrality of the right unit is proved via Hazewinkel's functional equation lemma together with strong induction on the degree-$p^{n+1}$ coefficient of the one-variable $p$-series `nsmulSeries p`.

**Main declarations**

- `BrownPetersonCoopRing`, `BrownPetersonRatRing`, `BrownPetersonRatCoopRing`, `bpLeftUnit`, `bpCounit`, `bpAugmentation`, `bpAugIdeal`, `bpLogCoeff`, `bpRightLogCoeff`.
- `bpRatRightUnit`, `map_bpRatRightUnit_bpLogCoeff`, `bpRatRightUnit_unique`, `bpRatRightUnit_X_mem_range`, `bpRightUnit`, `bpRightUnitAlgHom`, `bpCounit_comp_bpRightUnit`, `bpRightUnit_X_one`.
- `bpRightUnit_X_sub_mem_sq`, `bpRightUnitCotangent`, `bpRightUnitCotangent_toCotangent_X`, `bpRightUnit_X_two_ne_linear`.

**Literature-linked results**

- *theorem, close match* — Integrality and uniqueness of `η_R : BP_* → BP_* BP` via Hazewinkel's functional equation, Hopf-algebroid counit identities, explicit formula `η_R(v_1) = v_1 + p t_1`, and linear cotangent congruence `η_R(v_n) ≡ v_n + p t_n`. (60 declarations; Ravenel 2003; Adams 1974; Landweber 1976)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; Hazewinkel 1978, *Formal Groups and Applications*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*


### Chromatic Localization, Prime-Wise Decomposition, and Chebolu's Classification

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.ChromaticDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/ChromaticDecomposition.lean) · 120 public theorems · 17 definitions · 1,117 lines

Flags: 64 results depend on megatheorems

Under standard Lean axioms, localization and thick-subcategory infrastructure together with `@[megatheorem_corollary]` consequences of `hopkins_smith_thick_subcategory` on `TauCeti.SymmetricSpectrum`: (1) $p$-local/rational/torsion abelian groups and categorical `IsZLocalizedAtPrime`, (2) `stableThickClosure`, `principalStableThick`, `IsPrincipalStableThick`, `IsStableTensorIdeal`, and Morava $K$-theory bridges (`moravaKZero`, `moravaKInfty`, `maximalTorsionIdeal`), (3) the `ℕ∞`-indexed tower `chromaticTowerENat`, $p$-local principality, prime separations below `maximalTorsionIdeal`, and Chebolu intersection ideals `cheboluIdeal` / `globalTorsionSubcat`, (4) (under standard Lean axioms) `IsCheboluSystem` and `@[megatheorem_corollary]` `HasCheboluGlobalClassification`.

**Main declarations**

- `AddCommGroup.{IsPLocalAddGroup, IsRationalAddGroup, IsTorsionAddGroup, isPLocalAddGroup_intLocalAtPrime, isPLocalAddGroup_rat, not_isPLocalAddGroup_int, not_isRationalAddGroup_int, isRationalAddGroup_of_isPLocalAddGroup_of_ne, subsingleton_of_isPLocalAddGroup_of_ne_of_isTorsionAddGroup}`; `CategoryTheory.{isIso_nsmul_id_of_isZLocalizedAtPrime_of_ne, isZero_of_isZLocalizedAtPrime_of_ne_of_torsion}`.
- `TauCeti.SymmetricSpectrum.{stableThickClosure, principalStableThick, IsPrincipalStableThick, not_isPrincipalStableThick_bot, IsStableTensorIdeal, not_isStableTensorIdeal_singleton_unit, moravaKZero, moravaKInfty, maximalTorsionIdeal, moravaK_generator_degree, chromaticTowerENat, chromaticTowerENat_exhaust, pLocalThickClosure, pLocalPrincipalThick, isPrimeThickSmashIdeal_chromaticTowerENat_two_two, cheboluIdeal, globalTorsionSubcat, IsCheboluSystem, not_isCheboluSystem_const_top, HasCheboluGlobalClassification}`.

**Literature-linked results**

- *theorem, close match* — Strict antitonicity, primality, and exhaustion of the `ℕ∞`-indexed Hopkins–Smith chromatic filtration, principal generator classification of `p`-local thick subcategories, and global multi-prime thick-subcategory consequences. (120 declarations; Hopkins & Smith 1998; Devinatz, Hopkins & Smith 1988; Hovey, Shipley & Smith 1999; Ravenel 1992)

**Sources**: [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Hopkins & Smith 1998](https://doi.org/10.2307/120991), *Nilpotence and Stable Homotopy Theory II*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*; [Devinatz, Hopkins & Smith 1988](https://doi.org/10.2307/1971440), *Nilpotence and Stable Homotopy Theory I*


### Mapping-Object Locality, $\mathbb{Z}_{(p)}$-Locality, $p$-Completion, and Split Triangles

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.ChromaticPeriodicity.Completion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/ChromaticPeriodicity/Completion.lean) · 37 public theorems · 5 definitions · 560 lines

Under standard Lean axioms, triangulated locality, completion, and split-triangle foundations in `CategoryTheory` and `CategoryTheory.Triangulated`:

1. **Mapping-object locality in closed monoidal categories**: internal mapping-object locality `IsMappingObjectLocal` and its equivalence with Hom-vanishing out of `tensorAcyclic E` and right orthogonality `(tensorAcyclic E).rightOrthogonal`, plus limit closure and `[Nontrivial]` witnesses on `ModuleCat ℤ`.
2. **Bézout prime invertibility, $\mathbb{Z}_{(p)}$-locality, and $p$-completeness**: `IsZLocalizedAtPrime`, inverse-limit $p$-completeness `IsPComplete`, Bézout prime-invertibility on mod-$m$ cofibers (`isIso_nsmul_cofiber_of_coprime`), $p$-complete $\Rightarrow$ $\mathbb{Z}_{(p)}$-local, vanishing under invertible $\ell$-multiplication, and $p$-completeness of $p$-torsion objects, with `[Nontrivial]` witnesses on `PeriodicVectorCat (ZMod p)` and `PeriodicVectorCat ℚ`.
3. **Split distinguished triangles**: `Triangulated.distTriangSectionRetraction` and the canonical fiber–kernel additive equivalence `Triangulated.distTriangFiberKerAddEquiv`.

**Main declarations**

- `CategoryTheory.IsMappingObjectLocal`, `CategoryTheory.isMappingObjectLocal_iff_subsingleton_hom`, `CategoryTheory.isMappingObjectLocal_iff_rightOrthogonal`, `CategoryTheory.isMappingObjectLocal_of_isLimit`.
- `CategoryTheory.IsZLocalizedAtPrime`, `CategoryTheory.IsPComplete`, `CategoryTheory.isIso_nsmul_cofiber_of_coprime`, `CategoryTheory.isZLocalizedAtPrime_of_isPComplete`, `CategoryTheory.isZero_of_isIso_nsmul_of_isPComplete`, `CategoryTheory.isPComplete_of_nsmul_id_eq_zero`.
- `CategoryTheory.Triangulated.exists_retraction_of_distTriang_of_section`, `CategoryTheory.Triangulated.distTriangSectionRetraction`, `CategoryTheory.Triangulated.distTriangSectionRetraction_comp_mor₁_add`, `CategoryTheory.Triangulated.distTriangFiberKerAddEquiv`.

**Literature-linked results**

- *theorem, close match* — Right-orthogonality and limit closure of `E`-local and `ℤ_{(p)}`-local objects, implication `IsPComplete ⟹ IsZLocalizedAtPrime`, prime-power nilpotence vanishing, and splitting of distinguished triangles admitting a section. (37 declarations; Bousfield 1979; Neeman 2001; Ravenel 1992)

**Sources**: [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*


### Chromatic-Type Calculus on Symmetric Spectra

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.ChromaticPeriodicity.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/ChromaticPeriodicity/Spectrum.lean) · 26 public theorems · 1 definitions · 353 lines

Flags: 24 results depend on megatheorems

`@[megatheorem_corollary]` consequences of `hopkins_smith_thick_subcategory` in `TauCeti.SymmetricSpectrum`, together with helper lemmas in Lean with standard axioms on `IsSmashNilpotent` and `IsFiniteSpectrum`:

- Order-theoretic and lattice properties of `chromaticTower p` (`chromaticTower_strictAnti`, `chromaticTower_antitone`, `chromaticTower_le_iff`, `chromaticTower_lt_iff`, `chromaticTower_injective`, `exists_finite_of_chromaticType`).
- Canonical `chromaticType` invariant and its algebraic calculus (stably equivalent spectra, circle suspension, retracts, derived smash products, and ultrametric mapping-cone formulas).

**Main declarations**

- `TauCeti.SymmetricSpectrum.{IsSmashNilpotent.comp_left, IsSmashNilpotent.comp_right, isFiniteSpectrum_mappingCone}`.
- `TauCeti.SymmetricSpectrum.{chromaticTower_strictAnti, chromaticTower_antitone, chromaticTower_le_iff, chromaticTower_lt_iff, chromaticTower_injective, chromaticTower_eq_iff, modP_acyclic_lt_chromaticTower, exists_finite_of_chromaticType}`.
- `TauCeti.SymmetricSpectrum.{chromaticType, chromaticType_spec, chromaticType_eq_iff, le_chromaticType_iff, chromaticType_le_iff, chromaticType_unit, chromaticType_of_stablyEquivalent, chromaticType_suspension, chromaticType_le_of_retract, isFiniteSpectrum_smash_of_chromaticTower_one, not_isHomologyAcyclic_modP_smash, chromaticType_smash_eq_max, chromaticType_smash_eq_max_of_pos, min_chromaticType_le_mappingCone, not_isHomologyAcyclic_modP_mappingCone_of_ne, chromaticType_mappingCone_eq_min_of_ne}`.

**Literature-linked results**

- *theorem, exact match* — Strict antitonicity of the chromatic tower, suspension and stable-equivalence invariance of `chromaticType`, smash-product formula `type_p(X ∧ Y) = max(type_p X, type_p Y)`, and mapping-cone formula `type_p(C_f) = min(type_p X, type_p Y)` when `type_p X ≠ type_p Y`. (26 declarations; Hopkins & Smith 1998; Ravenel 1992; Hovey, Shipley & Smith 1999)

**Sources**: [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hopkins & Smith 1998](https://doi.org/10.2307/120991), *Nilpotence and Stable Homotopy Theory II*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Degree-$m$ Cyclic Symbol Central Simple Algebras and Brauer $m$-Torsion Classes

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.CyclicSymbolAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/CyclicSymbolAlgebra.lean) · 63 public theorems · 27 definitions · 1,252 lines

Flags: 1 formalization caveat

For a field $F$, an integer $m \ge 1$ invertible in $F$, a primitive $m$-th root of unity $\zeta \in \mu_m(F)$, and units $a, b \in F^\times$, this module constructs the degree-$m$ **cyclic symbol algebra** $$ (a, b)_\zeta \;=\; F\langle X, Y \rangle \big/ (X^m - a,\; Y^m - b,\; Y X - \zeta X Y) $$ on canonical `FreeAlgebra`, `RingQuot`, `CSA`, `BrauerGroup`, `TauCeti.BrauerGroup.torsion`, and `QuaternionAlgebra` carriers:

1. **Presentation and universal property**: `Algebra.CyclicSymbolRel`, `Algebra.CyclicSymbolAlgebra`, `genX`, `genY`, `cyclicLift`, `algHom_ext`, `unitX`, `unitY`.
2. **Monomial basis and dimension**: spanning of $\{X^i Y^j : 0 \le i, j < m\}$, clock-and-shift representation `cyclicEndoLift` over a stem factor of $T^m - a$, linear independence, `cyclicBasis`, and $\dim_F (a, b)_\zeta = m^2$ (`finrank_eq`).
3. **Central simplicity**: discrete Fourier projections `fourierProj` isolating monomial coordinates, proving `isCentral` and `isSimpleRing`.
4. **Brauer classes and $m$-torsion**: `cyclicSymbolCSA`, `cyclicSymbolBrauer`, matrix splitting $(1, b)_\zeta \simeq_F M_m(F)$ (`cyclicOneLeftAlgEquivMatrix`), right-slot tensor isomorphism and multiplicativity (`cyclicMulRightTensorAlgEquiv`, `cyclicSymbolBrauer_mul_right`), and $m$-torsion membership in `TauCeti.BrauerGroup.torsion F m` (`cyclicSymbolBrauerTorsion`).
5. **Quaternion bridge and real witnesses**: $(a, b)_{-1} \simeq_F \mathbb{H}[F, a, b]$ (`cyclicTwoAlgEquivQuaternion`), identification with `TauCeti.BrauerGroup.quaternionClass`, and nontrivial separation witnesses over $\mathbb{R}$.

**Main declarations**

- `Algebra.CyclicSymbolRel`, `Algebra.CyclicSymbolAlgebra`, `Algebra.CyclicSymbolAlgebra.genX`, `Algebra.CyclicSymbolAlgebra.genY`, `Algebra.CyclicSymbolAlgebra.cyclicLift`, `Algebra.CyclicSymbolAlgebra.algHom_ext`, `Algebra.CyclicSymbolAlgebra.unitX`, `Algebra.CyclicSymbolAlgebra.unitY`.
- `Algebra.CyclicSymbolAlgebra.cyclicMonomial`, `Algebra.CyclicSymbolAlgebra.cyclicDiagEndo`, `Algebra.CyclicSymbolAlgebra.cyclicShiftEndo`, `Algebra.CyclicSymbolAlgebra.cyclicEndoLift`, `Algebra.CyclicSymbolAlgebra.span_cyclicMonomials_eq_top`, `Algebra.CyclicSymbolAlgebra.linearIndependent_cyclicMonomial`, `Algebra.CyclicSymbolAlgebra.cyclicBasis`, `Algebra.CyclicSymbolAlgebra.finrank_eq`.
- `Algebra.CyclicSymbolAlgebra.fourierProj`, `Algebra.CyclicSymbolAlgebra.isCentral`, `Algebra.CyclicSymbolAlgebra.isSimpleRing`.
- `Algebra.cyclicSymbolCSA`, `Algebra.cyclicSymbolBrauer`, `Algebra.cyclicOneLeftAlgEquivMatrix`, `Algebra.cyclicSymbolBrauer_one_left`, `Algebra.cyclicMulRightTensorAlgEquiv`, `Algebra.cyclicSymbolBrauer_mul_right`, `Algebra.cyclicSymbolBrauer_one_right`, `Algebra.pow_cyclicSymbolBrauer_eq_one`, `Algebra.cyclicSymbolBrauer_mem_torsion`, `Algebra.cyclicSymbolBrauerTorsion`.
- `Algebra.cyclicTwoAlgEquivQuaternion`, `Algebra.cyclicSymbolBrauer_two_eq_quaternionClass`, `Algebra.cyclicSymbolBrauer_real_neg_one_ne_one`, `Algebra.cyclicSymbolBrauer_real_one_neg_one`, `Algebra.brauerGroupMulEquiv_cyclicSymbolBrauer_real`, `Algebra.cyclicSymbolBrauer_real_separates`.

**Literature-linked results**

- *theorem, exact match* — Dimension `m²`, centrality and simplicity for primitive `m`-th roots of unity `ζ`, matrix splitness `(1, b)_ζ ≅ M_m(F)`, right multiplicativity in `Br(F)[m]`, isomorphism `(a, b)_{-1} ≅ QuaternionAlgebra F a b`, and classification of `Br(ℝ) ≅ ℤ/2ℤ`. (65 declarations; Gille & Szamuely 2006; Milnor 1971; Pierce 1982)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Milnor 1971](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory. (AM-72)*


### Linearized Affine Horrocks Reduction

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.HorrocksLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/HorrocksLinear.lean) · 11 public theorems · 11 definitions · 791 lines

Pure matrix-algebraic core of the linearized Affine Horrocks theorem over local commutative rings, used in the proof of the Affine Horrocks theorem and the Quillen–Suslin theorem.

**Main declarations**

- `Matrix.linMat`: the `(r + d) × d` linear polynomial matrix `[-C B; X I - C T]`, with `Matrix.linMat_def`, `Matrix.linMat_inl`, and `Matrix.linMat_inr`.
- `Matrix.stdCol`: the standard `(r + d) × d` column block `[0; 1]`, with `Matrix.stdCol_def`, `Matrix.stdCol_inl`, and `Matrix.stdCol_inr`.
- `Matrix.exists_gl_mul_linMat_eq_stdCol`: over a local commutative ring `A`, if `linMat B T` has a left inverse over `A[X]`, then `U * linMat B T = stdCol A r d` for some `U ∈ GL_{r+d}(A[X])`.
- `Matrix.exists_gl_conj_eq_const_of_idempotent_factors`: over a nontrivial commutative ring `B`, if both `E` and `1 - E` factor as `U * V` with `V * U = 1` over `B[X]`, then `E` is conjugate in `GL_m(B[X])` to `(constAtZero B).mapMatrix E`.
- `Matrix.linMat_one_zero_ne_stdCol`, `Matrix.exists_left_inv_linMat_one_zero`, and `Matrix.exists_gl_mul_linMat_one_zero_eq_stdCol`: non-vacuity witnesses for `linMat`, `stdCol`, and `exists_gl_mul_linMat_eq_stdCol` on a nontrivial `2 × 1` linear matrix.

**Literature-linked results**

- *theorem, close match* — Elementary `GL_{r+d}(A[X])` reduction of left-invertible linear pencils to `stdCol` over local rings and constant-idempotent conjugation criterion. (11 declarations; Lam 2006; Horrocks 1964; Quillen 1976)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Horrocks 1964](https://doi.org/10.1112/plms/s3-14.4.714), *Projective Modules Over an Extension of a Local Ring*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*


### Affine Horrocks Theorem

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.HorrocksTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/HorrocksTheorem.lean) · 2 public theorems · 1 definitions · 1,054 lines

Idempotent-matrix proof of the Affine Horrocks Theorem via linearization, used in the proof of the Quillen–Suslin theorem.

**Main declarations**

- `Matrix.exists_idempotent_factor_of_monic_factor`: over a local commutative ring `A`, if an idempotent matrix `E ∈ M_m(A[X])` factors over `A[X]_g` for a monic polynomial `g ∈ A[X]` (witnessed by `U₀ * V₀ = g • E` and `V₀ * U₀ = g • 1`), then `E` factors over `A[X]` as `U * V = E` and `V * U = 1`.
- `Matrix.exists_idempotent_factor_diagOneZero`: proved under standard Lean axioms, active-hypothesis witness instantiating `exists_idempotent_factor_of_monic_factor` on the nontrivial rank-`1` idempotent `diag(1, 0)` with monic polynomial `Polynomial.X` over any local commutative ring.

**Literature-linked results**

- *theorem, close match* — Horrocks's theorem in idempotent-matrix form: over a local ring `R`, an idempotent matrix in `M_n(R[X])` that becomes `GL_n`-conjugate to a constant idempotent after monic localization is already `GL_n(R[X])`-conjugate to a constant idempotent. (2 declarations; Horrocks 1964; Lam 2006; Quillen 1976)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Horrocks 1964](https://doi.org/10.1112/plms/s3-14.4.714), *Projective Modules Over an Extension of a Local Ring*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*


### Lubin–Tate Deformation Coefficient Rings and Zhu's Height-2 Level-4 Elliptic Quartic

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.LubinTateElliptic.Deformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/LubinTateElliptic/Deformation.lean) · 38 public theorems · 12 definitions · 510 lines

Under standard Lean axioms, algebraic foundations for Lubin–Tate deformation theory and height-$2$ elliptic presentations:

1. **Lubin–Tate deformation coefficient rings $E_0, E_*$ and commutative algebra**: the complete local base $E_0 = W(k)\llbracket u_1, \dots, u_{h-1}\rrbracket$ (`ChromaticHomotopy.lubinTatePowerBase`), deformation coordinates, augmentation and residue reduction $E_0 \to+* k$, $2$-periodic Laurent ring $E_* = E_0[u^{\pm 1}]$ (`ChromaticHomotopy.lubinTateCoeffRing`), Morava $K(h)_*$ reduction, monic reduction to $X^d$, double-monomial quotient dimension $\dim_k(k[X]/(X^d, X^m)) = \min(d, m)$, and torsion-cokernel exponent bounds (`ChromaticHomotopy.HasTorsionCokernelOfExponent`).
2. **Zhu's height-$2$ level-$4$ elliptic quartic presentation**: the monic quartic $P_{\mathrm{Zhu}}(X) = X^4 - 6X^2 + (h_0 - 9)X - 3$ over any commutative ring $R$ (`ChromaticHomotopy.zhuEllipticQuarticPoly`), its rank-$4$ power basis, and the canonical $R$-algebra isomorphism $R[X]/(P_{\mathrm{Zhu}}(X), X) \simeq_R R/(3)$ (`ChromaticHomotopy.zhuEllipticModRootAlgEquiv`).

**Main declarations**

- `ChromaticHomotopy.lubinTatePowerBase`, `ChromaticHomotopy.lubinTateDeformationVar`, `ChromaticHomotopy.lubinTatePowerBaseAugmentation`, `ChromaticHomotopy.lubinTateResidueHom`, `ChromaticHomotopy.mulLeft_injective_lubinTateDeformationVar`, `ChromaticHomotopy.lubinTateCoeffRing`, `ChromaticHomotopy.lubinTatePowerBaseToCoeff`, `ChromaticHomotopy.lubinTateCoeffUnit`, `ChromaticHomotopy.lubinTateToMoravaKCoeffHom`.
- `ChromaticHomotopy.map_eq_X_pow_of_monic_coeff_zero`, `ChromaticHomotopy.finrank_quot_X_pow_pair`, `ChromaticHomotopy.HasTorsionCokernelOfExponent`, `ChromaticHomotopy.HasTorsionCokernelOfExponent.of_dvd`, `ChromaticHomotopy.HasTorsionCokernelOfExponent.comp`, `ChromaticHomotopy.hasTorsionCokernelOfExponent_natIterate`.
- `ChromaticHomotopy.zhuEllipticQuarticPoly`, `ChromaticHomotopy.monic_zhuEllipticQuarticPoly`, `ChromaticHomotopy.natDegree_zhuEllipticQuarticPoly`, `ChromaticHomotopy.eval_zero_zhuEllipticQuarticPoly`, `ChromaticHomotopy.zhuEllipticPowerBasis`, `ChromaticHomotopy.finrank_adjoinRoot_zhuEllipticQuarticPoly`, `ChromaticHomotopy.zhuEllipticModRootAlgEquiv`.

**Literature-linked results**

- *theorem, close match* — Regularity and non-zero-divisor properties of Lubin–Tate deformation parameters, compatibility of `E_* → K(h)_*`, and bounded-exponent torsion cokernel properties. (31 declarations; Lubin & Tate 1966; Rezk 1998; Ravenel 2003)
- *theorem, narrower than source* — Monicity, degree-4 rank, and mod-`(2, T)` isomorphism `AdjoinRoot(f) / (2, T) ≃ₐ[𝔽₂] 𝔽₂` witnessing a height-2 formal-group deformation extension. (11 declarations; Lubin & Tate 1966; Ravenel 2003)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; Hazewinkel 1978, *Formal Groups and Applications*; [Lubin & Tate 1966](https://doi.org/10.24033/bsmf.1633), *Formal moduli for one-parameter formal Lie groups*; [Rezk 1998](https://doi.org/10.1090/conm/220/03107), *Notes on the Hopkins-Miller theorem*


### Mod-$m$ Milnor $K$-Theory Operations, Bockstein Exactness, and Real/Separably Closed Fields

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.MilnorKMod.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/MilnorKMod/Operations.lean) · 26 public theorems · 11 definitions · 543 lines

Flags: 1 formalization caveat

Under standard Lean axioms, algebraic operations and explicit computations on `PaperLib.MilnorKTheory.MilnorKGroupMod`:

1. **Mod-$m$ functoriality, graded multiplication, and Bockstein exactness**: pushforward `MilnorKGroupMod.map`, graded products `MilnorKGroup.mul` and `MilnorKGroupMod.mul`, degree-raising vanishing `subsingleton_milnorKGroupMod_of_le`, and exactness of the prime-power Bockstein sequence `exact_bocksteinIn_bocksteinOut`.
2. **Real and separably closed computations**: real sign map `realSignZMod2`, degree-$n$ sign product `realSignProd`, odd-modulus vanishing $K_n^{\mathrm{M}}(\mathbb{R})/m = 0$, even-modulus isomorphism $K_n^{\mathrm{M}}(\mathbb{R})/m \simeq_+ \mathbb{Z}/2\mathbb{Z}$ (`milnorKGroupModRealEvenAddEquivZMod2`), and separably closed vanishing `subsingleton_milnorKGroupMod_of_isSepClosed`.

**Main declarations**

- `MilnorKTheory.MilnorKGroupMod.map`, `MilnorKTheory.MilnorKGroupMod.map_mk`, `MilnorKTheory.MilnorKGroupMod.map_id`, `MilnorKTheory.MilnorKGroupMod.map_comp`, `MilnorKTheory.MilnorKGroup.mul`, `MilnorKTheory.MilnorKGroup.coe_mul`, `MilnorKTheory.MilnorKGroup.mul_symbol`, `MilnorKTheory.MilnorKGroupMod.mul`, `MilnorKTheory.MilnorKGroupMod.mul_mk`, `MilnorKTheory.subsingleton_milnorKGroupMod_of_le`, `MilnorKTheory.bocksteinIn`, `MilnorKTheory.bocksteinIn_def`, `MilnorKTheory.bocksteinIn_mk`, `MilnorKTheory.bocksteinOut`, `MilnorKTheory.bocksteinOut_def`, `MilnorKTheory.bocksteinOut_mk`, `MilnorKTheory.ker_bocksteinOut_eq_range`, `MilnorKTheory.exact_bocksteinIn_bocksteinOut`.
- `MilnorKTheory.realSignZMod2`, `MilnorKTheory.realSignZMod2_of_pos`, `MilnorKTheory.realSignZMod2_of_neg`, `MilnorKTheory.realSignZMod2_one`, `MilnorKTheory.realSignZMod2_neg_one`, `MilnorKTheory.realSignZMod2_mul`, `MilnorKTheory.realSignProd`, `MilnorKTheory.realSignProd_def`, `MilnorKTheory.realSignProd_neg_one`, `MilnorKTheory.isMultilinearSteinbergMap_realSignProd`, `MilnorKTheory.subsingleton_milnorKGroupMod_real_of_odd`, `MilnorKTheory.milnorKGroupModRealEvenAddEquivZMod2`, `MilnorKTheory.milnorKGroupModRealEvenAddEquivZMod2_mk_symbol`, `MilnorKTheory.milnorKGroupModRealEvenAddEquivZMod2_mk_neg_one`, `MilnorKTheory.milnorKGroupModRealEvenAddEquivZMod2_symm_one`, `MilnorKTheory.subsingleton_milnorKGroupMod_of_isSepClosed`.

**Literature-linked results**

- *theorem, exact match* — Exactness of the mod-`ℓ^r` Bockstein sequence, vanishing of `K_n^M(F)/m` (`n ≥ 1`) for separably closed fields when `char(F) ∤ m`, vanishing of `K_{2k+1}^M(ℝ)/2`, and `K_{2k}^M(ℝ)/2 ≃+ ℤ/2ℤ` generated by `{-1, …, -1}`. (26 declarations; Milnor 1970; Bass & Tate 1973; Gille & Szamuely 2006)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Bass & Tate 1973](https://doi.org/10.1007/bfb0073733), *The Milnor ring of a global field*


### Degree-$n$ Multilinear Steinberg Universal Property for Milnor $K$-Theory

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.MilnorKMod.Steinberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/MilnorKMod/Steinberg.lean) · 12 public theorems · 6 definitions · 461 lines

Under standard Lean axioms, universal property of the degree-$n$ Milnor $K$-group $K_n^{\mathrm{M}}(R)$ (`MilnorKTheory.MilnorKGroup R n`):

1. **Symbol generation and extensionality**: $K_n^{\mathrm{M}}(R)$ is generated as an additive group by degree-$n$ symbols $\{u_0, \dots, u_{n-1}\}$ (`span_symbol_eq_top`), yielding the extensionality principle `hom_ext_symbol`.
2. **Coordinatewise multilinearity and adjacent Steinberg vanishing**: `symbol_update_mul`, `symbol_update_one`, `symbol_update_pow`, and `symbol_eq_zero_of_add_eq_one`.
3. **Multilinear Steinberg universal property**: every degree-$n$ multilinear Steinberg map $\Phi : (R^\times)^n \to G$ (`IsMultilinearSteinbergMap`) descends uniquely to an additive homomorphism $K_n^{\mathrm{M}}(R) \to_+ G$ (`IsMultilinearSteinbergMap.liftMilnorK`, `liftMilnorK_symbol`, `liftMilnorK_unique`), witnessed on nontrivial targets over $\mathbb{Q}$.

**Main declarations**

- `MilnorKTheory.span_symbol_eq_top`, `MilnorKTheory.hom_ext_symbol`.
- `MilnorKTheory.symbol_update_mul`, `MilnorKTheory.symbol_update_one`, `MilnorKTheory.symbol_update_pow`, `MilnorKTheory.symbol_eq_zero_of_add_eq_one`.
- `MilnorKTheory.IsMultilinearSteinbergMap`, `MilnorKTheory.isMultilinearSteinbergMap_iff`, `MilnorKTheory.isMultilinearSteinbergMap_symbol`, `MilnorKTheory.IsMultilinearSteinbergMap.liftMilnorK`, `MilnorKTheory.IsMultilinearSteinbergMap.liftMilnorK_symbol`, `MilnorKTheory.IsMultilinearSteinbergMap.liftMilnorK_unique`, `MilnorKTheory.exists_nontrivial_isMultilinearSteinbergMap`, `MilnorKTheory.exists_nontrivial_not_isMultilinearSteinbergMap`.

**Literature-linked results**

- *theorem, exact match* — Spanning of `K_n^M(F)` by pure symbols `{u₁, …, u_n}`, coordinatewise multiplicativity and Steinberg vanishing, and universal property identifying homomorphisms out of `K_n^M(F)` with multilinear Steinberg maps. (12 declarations; Milnor 1970; Bass & Tate 1973; Gille & Szamuely 2006)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Milnor 1971](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory. (AM-72)*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Bass & Tate 1973](https://doi.org/10.1007/bfb0073733), *The Milnor ring of a global field*


### Milnor Symbolic $K$-Rings, Steinberg Relations, and Bass–Tate Tame Symbols

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.MilnorKTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/MilnorKTheory.lean) · 82 public theorems · 30 definitions · 1,082 lines

For a commutative ring $R$ with additive unit module $U(R) = \mathrm{Additive}(R^\times)$, the **Steinberg relation ideal** $I_{\mathrm{St}}(R) \trianglelefteq T_{\mathbb{Z}}(U(R))$ is the two-sided ideal generated by $\iota(\log u) \cdot \iota(\log v)$ for units $u, v \in R^\times$ with $(u : R) + (v : R) = 1$. Because every generator has degree $2$, the quotient $\mathbb{Z}$-algebra $K_*^{\mathrm{M}}(R) = T_{\mathbb{Z}}(U(R)) / I_{\mathrm{St}}(R)$ (`MilnorKTheory.MilnorKAlgebra`) inherits an internal $\mathbb{N}$-grading (`MilnorKTheory.MilnorKAlgebra.homogeneous`) via `TauCeti.GradedAlgebra.quotientPiece`, whose $n$-th piece is the $n$-th **Milnor $K$-group** $K_n^{\mathrm{M}}(R)$ (`MilnorKTheory.MilnorKGroup`). We prove low-degree identifications in degrees $0$ and $1$, the Steinberg universal property of $K_2^{\mathrm{M}}(F)$ over fields, symbol identities and Koszul graded skew-commutativity, vanishing $K_n^{\mathrm{M}}(F) = 0$ for finite fields ($n \ge 2$), the surjective Bass–Tate tame residue homomorphism $\partial_R$, and `Nontrivial (MilnorKGroup ℚ 2)`.

**Main declarations**

- `MilnorKTheory.steinbergIdeal`, `MilnorKTheory.MilnorKAlgebra`, `MilnorKTheory.MilnorKAlgebra.homogeneous`, `MilnorKTheory.MilnorKGroup`, `MilnorKTheory.ofUnit`, `MilnorKTheory.symbol₁`, `MilnorKTheory.symbol₂`, `MilnorKTheory.symbol`, `MilnorKTheory.MilnorKAlgebra.map`, `MilnorKTheory.MilnorKGroup.map`.
- `MilnorKTheory.degreeZeroAddEquiv`, `MilnorKTheory.degreeOneAddEquiv`, `MilnorKTheory.degreeOneMulEquiv`, `MilnorKTheory.steinbergSymbolEquiv`, `MilnorKTheory.steinbergSymbolAddEquiv`, `MilnorKTheory.MilnorKAlgebra.mul_comm_of_homogeneous`.
- `MilnorKTheory.instSubsingletonMilnorKGroupOfFinite`, `MilnorKTheory.tameHom`, `MilnorKTheory.tameHom_surjective`, `MilnorKTheory.instNontrivialMilnorKGroupRatTwo`.

**Literature-linked results**

- *theorem, exact match* — Identities `{u, -u} = 0`, `{u, u} = {u, -1}`, skew-symmetry `{u, v} = -{v, u}`, graded anticommutativity of `K_*^M(F)`, vanishing of `K_n^M(𝔽_q)` for `n ≥ 2`, surjectivity of the tame symbol, and `{-1, -1} ≠ 0` in `K₂^M(ℚ)`. (86 declarations; Milnor 1970; Bass & Tate 1973; Gille & Szamuely 2006)

**Sources**: [Milnor 1971](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory. (AM-72)*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Bass & Tate 1973](https://doi.org/10.1007/bfb0073733), *The Milnor ring of a global field*


### Monic Localization of Polynomials over a PID

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.MonicLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/MonicLocalization.lean) · 9 public theorems · 1 definitions · 654 lines

Let `R` be a principal ideal domain and let `Polynomial.monicSubmonoid R` be the submonoid of monic polynomials in `Polynomial R`. This file proves that `Localization (Polynomial.monicSubmonoid R)` is again a principal ideal domain (Quillen 1976; Lam, *Serre's Problem on Projective Modules*, Ch. IV), used in the inductive step of the Quillen–Suslin theorem.

**Main declarations**

- `Polynomial.monicSubmonoid`: the submonoid of monic polynomials in `Polynomial R`, with membership characterization `Polynomial.mem_monicSubmonoid`.
- `Polynomial.monicSubmonoid_le_nonZeroDivisors`: every monic polynomial is a non-zero-divisor.
- `Polynomial.isDomain_localization_monicSubmonoid`: `Localization (monicSubmonoid R)` is an integral domain when `R` is an integral domain.
- `Polynomial.isPrincipalIdealRing_localization_monicSubmonoid`: `Localization (monicSubmonoid R)` is a principal ideal ring when `R` is a principal ideal domain.
- `Polynomial.X_mem_monicSubmonoid`, `Polynomial.zero_notMem_monicSubmonoid`, `Polynomial.C_two_mul_X_notMem_monicSubmonoid_int`, `Polynomial.nontrivial_localization_monicSubmonoid`, and `Polynomial.isPrincipalIdealRing_localization_monicSubmonoid_int`: positive and negative membership and nontrivial-PID witnesses.

**Literature-linked results**

- *theorem, exact match* — Non-zero-divisor property of monic polynomials and the theorem that `S⁻¹ R[X]` is a principal ideal domain whenever `R` is a principal ideal domain (such as `ℤ`). (9 declarations; Lam 2006; Quillen 1976; Suslin 1976)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Atiyah & Macdonald 1969](https://www.worldcat.org/oclc/26959), *Introduction to commutative algebra*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*; [Suslin 1976](https://openalex.org/W171488552), *Projective modules over polynomial rings are free*


### Bökstedt, Nygaard--Witt, and Periodic Graded Algebras and Circle Quotients

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.NygaardWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/NygaardWitt.lean) · 63 public theorems · 22 definitions · 1,128 lines

Flags: 2 formalization caveats

Under standard Lean axioms, graded algebra underlying Bökstedt periodicity, the Nygaard--Witt algebra $W(k)[u, v]/(uv - p)$, the periodic Laurent ring $W(k)[\sigma^{\pm 1}]$, the exact $\mathbb{F}_p$-computation of $\varphi - \mathrm{can}$ driving $\mathrm{TC}_*(\mathbb{F}_p)$, and the cyclic circle-group quotient $\mathbb{T} / C_n \simeq_{\mathrm{top}} \mathbb{T}$ on canonical `Mathlib` and `PaperLib` carriers.

**Main declarations**

- In `namespace NygaardWitt`:
- **Bökstedt graded ring $k[\mu]$ ($|\mu| = 2$)**: `NygaardWitt.bokstedtGradedSubmodule`, `NygaardWitt.bokstedtEvenLinearEquiv`, `NygaardWitt.instGradedMonoidBokstedtGradedSubmodule`, `NygaardWitt.isInternal_bokstedtGradedSubmodule`, `NygaardWitt.instNontrivialBokstedtEvenZMod`.
- **Nygaard--Witt algebra $W(k)[u, v]/(uv - p)$ ($|u| = 2$, $|v| = -2$)**: `NygaardWitt.nygaardRelIdeal`, `NygaardWitt.NygaardWittAlg`, `NygaardWitt.nygaardGenU`, `NygaardWitt.nygaardGenV`, `NygaardWitt.nygaardGenU_mul_nygaardGenV`, `NygaardWitt.nygaardCanonicalAlgHom`, `NygaardWitt.nygaardFrobeniusRingHom`, `NygaardWitt.nygaardGradedSubmodule`, `NygaardWitt.nygaardEvenGen`, `NygaardWitt.instGradedMonoidNygaardGradedSubmodule`, `NygaardWitt.nygaardEvenLinearEquiv`, `NygaardWitt.isInternal_nygaardGradedSubmodule`, `NygaardWitt.instNontrivialNygaardEvenZMod`, `NygaardWitt.nontrivial_nygaardWittAlg_zmod`.
- **Periodic Laurent ring $W(k)[\sigma^{\pm 1}]$ ($|\sigma| = 2$)**: `NygaardWitt.periodicGradedSubmodule`, `NygaardWitt.periodicEvenLinearEquiv`, `NygaardWitt.instGradedMonoidPeriodicGradedSubmodule`, `NygaardWitt.isInternal_periodicGradedSubmodule`, `NygaardWitt.instNontrivialPeriodicEvenZMod`.
- **Exact $\mathbb{F}_p$-computation of $\varphi - \mathrm{can}$**: `NygaardWitt.isUnit_one_sub_pow_padicInt`, `NygaardWitt.isUnit_pow_sub_one_padicInt`, `NygaardWitt.frobenius_sub_canonical_nygaardEvenGen_zmod`, `NygaardWitt.isUnit_wittVector_factor_zmod`, `NygaardWitt.nygaardDiffHomZMod`, `NygaardWitt.nygaardDiffHomZMod_zero`, `NygaardWitt.nygaardDiffHomZMod_odd`, `NygaardWitt.bijective_nygaardDiffHomZMod_two_mul`, `NygaardWitt.bijective_nygaardDiffHomZMod_of_ne_zero`, `NygaardWitt.bijective_nygaardDiffHomZMod_iff`, `NygaardWitt.nygaardDiffLinearEquivZMod`, `NygaardWitt.ker_nygaardDiffHomZMod_zero`, `NygaardWitt.range_nygaardDiffHomZMod_zero`, `NygaardWitt.ker_nygaardDiffHomZMod_of_ne_zero`, `NygaardWitt.range_nygaardDiffHomZMod_of_ne_zero`.
- **Circle-group cyclic quotient $\mathbb{T} / C_n \simeq_+ \mathbb{T}$**: `AddCircle.quotientTorsionContinuousAddEquiv`, `AddCircle.quotientTorsionAddEquiv`, `AddCircle.instNontrivialTorsionAddSubgroup`, `AddCircle.instNontrivialQuotientTorsion`, `AddCircle.torsionAddSubgroup_one`, `AddCircle.torsionAddSubgroup_zero_period`, `AddCircle.not_injective_mk_torsionAddSubgroup`.

**Literature-linked results**

- *theorem, close match* — Internal `ℤ`-gradings of `THH_*(k)`, `TC⁻_*(k)`, and `TP_*(k)`, computation of `TC_0(𝔽_p) ≅ ℤ_p` and `TC_{-1}(𝔽_p) ≅ ℤ_p` with vanishing in all nonzero even degrees via bijectivity of `φ - can` for `m ≠ 0`, and topological group isomorphism `(ℝ/Tℤ)/C_n ≃ₜ+ ℝ/Tℤ`. (71 declarations; Bhatt, Morrow & Scholze 2019; Nikolaus & Scholze 2018; Hesselholt & Madsen 1997)

**Sources**: [Dundas, Goodwillie & McCarthy 2012](https://doi.org/10.1007/978-1-4471-4393-2), *The Local Structure of Algebraic K-Theory*; Hazewinkel 1978, *Formal Groups and Applications*; [Bhatt, Morrow & Scholze 2019](https://doi.org/10.1007/s10240-019-00106-9), *Topological Hochschild homology and integral p -adic Hodge theory*; [Nikolaus & Scholze 2018](https://doi.org/10.4310/acta.2018.v221.n2.a1), *On topological cyclic homology*; [Hesselholt & Madsen 1997](https://doi.org/10.1016/0040-9383(96)00003-1), *On the K-theory of finite algebras over witt vectors of perfect fields*


### Perfect Radicals, Hypoabelian Quotients, and Quillen's Plus-Construction Algebra

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.PlusConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/PlusConstruction.lean) · 99 public theorems · 20 definitions · 956 lines

Quillen's plus construction on a group `G` relative to a perfect normal subgroup `N ◁ G` kills `N` on `π₁` (`π₁(BG⁺_N) ≅ G / N`) while preserving `H₁(BG; ℤ) ≅ Gᵃᵇ`. Every group `G` has a unique maximal perfect subgroup — its **perfect radical** `Group.perfectRadical G` (`𝒫(G)`) — defined as the complete join of all perfect subgroups of `G`.

**Main declarations**

- `Group.perfectRadical`, `Group.instIsPerfectPerfectRadical`, `Group.instCharacteristicPerfectRadical`, `Group.instNormalPerfectRadical`, `MulEquiv.perfectRadicalCongr`
- `Group.IsHypoabelian`, `Group.isHypoabelian_iff_forall_isPerfect_eq_bot`, `Group.instIsHypoabelianOfIsSolvable`, `Group.IsHypoabelian.of_isNilpotent`, `Group.instIsHypoabelianOfIsMulCommutative`
- `Group.Hypoabelianization`, `Group.toHypoabelianization`, `Group.instIsHypoabelianHypoabelianization`, `Group.Hypoabelianization.lift`, `Group.Hypoabelianization.liftEquiv`, `Group.Hypoabelianization.map`, `MulEquiv.hypoabelianizationCongr`
- `Subgroup.le_commutator_of_isPerfect`, `Subgroup.perfectRadical_quotient_of_isPerfect`, `Subgroup.quotientHypoabelianizationMulEquiv`, `Subgroup.quotientAbelianizationMulEquiv`
- `MonoidHom.IsCentralExtension.eq_of_comp_eq`, `TauCeti.StableGeneralLinearGroup.perfectRadical_eq_elementarySubgroup`, `TauCeti.StableGeneralLinearGroup.hypoabelianizationMulEquivK1`
- `PaperLib.Algebra.KTheory.SteinbergGroup.toElementarySubgroup`, `PaperLib.Algebra.KTheory.SteinbergGroup.isCentralExtension_toElementarySubgroup`, `PaperLib.Algebra.KTheory.SteinbergGroup.kerToElementarySubgroupMulEquivK2`, `PaperLib.Algebra.KTheory.SteinbergGroup.eq_of_isCentralExtension_comp_eq`
- `Equiv.Perm.perfectRadical_fin_five`, `Equiv.Perm.not_isPerfect_fin_five`, `Equiv.Perm.not_isHypoabelian_fin_five`, `alternatingGroup.instIsPerfectFinFive`, `Group.isPerfect_alternatingGroup_five`, `Group.perfectRadical_multiplicative_int`, `Group.isHypoabelian_multiplicative_int`, `Group.not_isPerfect_multiplicative_int`, `TauCeti.StableGeneralLinearGroup.instNontrivialPerfectRadical`, `TauCeti.AlgebraicK1.isHypoabelian`

**Literature-linked results**

- *theorem, exact match* — Idempotence and normality of the perfect radical, universal property of `Hypoabelianization` (realizing `π₁(BG⁺)`), equality `𝒫(GL_∞(R)) = E_∞(R)`, universal central-extension characterization of `St(R) → E_∞(R)` with kernel `K₂(R)`, and `𝒫(S₅) = A₅`. (113 declarations; Milnor 1971; Rosenberg 1994; Weibel 2013; Quillen 1973)

**Sources**: [Milnor 1971](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory. (AM-72)*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


### Matrix Quillen Patching: Basic Homomorphisms and Matrix Homotopy Lifting

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.QuillenPatching.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/QuillenPatching/Basic.lean) · 16 public theorems · 2 definitions · 633 lines

Basic polynomial endomorphisms (`constAtZero`, `scaleXHom`), their functoriality with respect to matrix conjugation in `GeneralLinearGroup`, localization-clearing lemmas for polynomial matrices, and Quillen's matrix homotopy lifting lemma used in the proof of Quillen's patching theorem.

**Main declarations**

- `Matrix.constAtZero`: the ring endomorphism `p(X) ↦ C (p.eval 0)` of `Polynomial A`.
- `Matrix.constAtZero_def`, `Matrix.constAtZero_C`, `Matrix.constAtZero_X`, `Matrix.constAtZero_comp_constAtZero`, `Matrix.mapRingHom_comp_constAtZero`, `Matrix.conj_constAtZero_map`: basic properties and base change for `Matrix.constAtZero`.
- `Matrix.scaleXHom`: the ring endomorphism `p(X) ↦ p(a * X)` of `Polynomial A`, with `Matrix.scaleXHom_def` and `@[simp]` laws `Matrix.scaleXHom_C`, `Matrix.scaleXHom_X`, `Matrix.scaleXHom_zero`, `Matrix.scaleXHom_one`, and `Matrix.scaleXHom_comp`.
- `Matrix.constAtZero_X_ne_X`, `Matrix.constAtZero_X_ne_X_int`, `Matrix.scaleXHom_two_X_ne_X_int`: non-degeneracy witnesses.
- `Matrix.quillen_lemma1`: Quillen's matrix homotopy lifting lemma along a localization-like ring homomorphism.

**Literature-linked results**

- *theorem, exact match* — Quillen's Lemma 1 producing a `GL_n(R_s[X])` gauge transformation normalizing to `1` at `X = 0` that relates `T`-scaled polynomial matrices over a localization `R_s`. (16 declarations; Quillen 1976; Lam 2006)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*


### Matrix Quillen Patching Theorem (Prime-Local to Global)

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.QuillenPatching.LocalPatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/QuillenPatching/LocalPatching.lean) · 2 public theorems · 0 definitions · 484 lines

Denominator clearing from `Localization.AtPrime 𝔪` to a principal open `Localization.Away t` (`t ∉ 𝔪`) and the main **Matrix Quillen Patching Theorem** (Quillen 1976, *Invent. Math.* 36): if `E ∈ M_m(A[X])` is locally (at every maximal ideal `𝔪` of `A`) conjugate in `GL_m(A_𝔪[X])` to `(constAtZero A_𝔪).mapMatrix E_𝔪`, then `E` is globally conjugate in `GL_m(A[X])` to `(constAtZero A).mapMatrix E`.

**Main declarations**

- `Matrix.exists_gl_conj_eq_const_of_local`: Matrix Quillen Patching Theorem.
- `Matrix.exists_nonconstant_gl_conj_constAtZero_int`: concrete `2 × 2` non-constant polynomial matrix conjugation example over `Polynomial ℤ`.

**Literature-linked results**

- *theorem, exact match* — Spreading of `GL_n(R_𝔭[X])`-conjugacy of `P(X)` and `P(0)` from a prime localization `R_𝔭` to a principal open localization `R_s[X]` (`s ∉ 𝔭`). (2 declarations; Quillen 1976; Lam 2006)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*


### Matrix Quillen Patching: Zariski Gluing on Two Principal Opens

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.QuillenPatching.ZariskiGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/QuillenPatching/ZariskiGluing.lean) · 1 public theorems · 0 definitions · 632 lines

Zariski sheaf gluing for elements, polynomials, and `GeneralLinearGroup` matrices across a principal open cover `D(t₁) ∪ D(t₂) = Spec A` with `IsUnit (t₁ + t₂)`, combining `Matrix.quillen_lemma1` with normalization at `X = 0` to prove the two-open patching step `Matrix.patch_two_away`.

**Main declarations**

- `Matrix.patch_two_away`: two-open Zariski patching theorem for conjugating a polynomial matrix `E ∈ M_m(A[X])` to `(constAtZero A).mapMatrix E` from local conjugations over `Localization.Away t₁` and `Localization.Away t₂` when `IsUnit (t₁ + t₂)`.

**Literature-linked results**

- *theorem, exact match* — Quillen's two-open Zariski gluing lemma (`Matrix.patch_two_away`): if `Ideal.span {s₁, s₂} = ⊤` and `P(X)` is `GL_n`-conjugate to `P(0)` over both `R_{s₁}[X]` and `R_{s₂}[X]`, then `P(X)` is `GL_n(R[X])`-conjugate to `P(0)`. (1 declaration; Quillen 1976; Lam 2006)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*


### The Quillen–Suslin Theorem (Serre's Problem)

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.QuillenSuslin.Theorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/QuillenSuslin/Theorem.lean) · 13 public theorems · 3 definitions · 784 lines

Complete proof under standard Lean axioms of the **Quillen–Suslin theorem** (Quillen 1976; Suslin 1976): every finitely generated projective module over `MvPolynomial σ R` (with `R` a PID and `σ` finite) is free, assembled from the PID monic localization theorem (`MonicLocalization`), the matrix Quillen patching theorem (`QuillenPatching`), and the affine Horrocks theorem (`HorrocksLinear`, `HorrocksTheorem`), together with direct base cases (`n = 0` over PIDs, `n = 1` over fields) and algebraic corollaries (Serre's problem over fields, over `ℤ`, univariate PIDs, finite-rank freeness, stably free cancellation, and Suslin's unimodular row completion).

**Main declarations**

- `MvPolynomial.free_of_projective_of_isPrincipalIdealRing`, `MvPolynomial.free_of_projective_mvPolynomial_isEmpty`, `MvPolynomial.free_of_projective_mvPolynomial_fin_zero`, `MvPolynomial.free_of_projective_polynomial_field`, `MvPolynomial.free_of_projective_mvPolynomial_fin_one_field`: base cases in Lean with standard axioms.
- `MvPolynomial.quillen_suslin`: the Quillen–Suslin theorem (Quillen 1976; Suslin 1976).
- `MvPolynomial.free_of_projective_mvPolynomial_field`, `MvPolynomial.free_of_projective_mvPolynomial_int`, `MvPolynomial.free_of_projective_polynomial_pid`, `MvPolynomial.exists_linearEquiv_fin_of_projective_mvPolynomial`, `MvPolynomial.stably_free_mvPolynomial_rank_and_equiv`, `MvPolynomial.free_of_stably_free_mvPolynomial`, `MvPolynomial.exists_gl_first_row_eq_of_unimodular`: consequences of Quillen–Suslin.

**Literature-linked results**

- *theorem, exact match* — Quillen–Suslin theorem (`MvPolynomial.quillen_suslin`): every finitely generated projective module over `R[X_i : i ∈ σ]` (`σ` finite, `R` a PID or field, e.g. `k[X₁, …, X_n]` or `ℤ[X₁, …, X_n]`) is free, plus unimodular row completion. (13 declarations; Quillen 1976; Suslin 1976; Lam 2006)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*; [Suslin 1976](https://openalex.org/W171488552), *Projective modules over polynomial rings are free*


### Balmer Prime Tensor Ideals, Chromatic Support Towers, and Homotopy-Category Witnesses

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.ThickSubcategory.Balmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/ThickSubcategory/Balmer.lean) · 20 public theorems · 4 definitions · 502 lines

Building on `PaperLib.AlgebraicTopology.HigherKTheoryChromatic.ThickSubcategory.Basic` and `PaperLib.AlgebraicTopology.ChromaticHomotopy.ThickIdeal`, this module bridges `ObjectProperty.IsThick` and `Triangulated.ThickSubcategory` to the canonical tensor-ideal, radical-ideal, Balmer-spectrum, and chromatic-type API, proves sharp chromatic non-membership criteria (`CategoryTheory.not_isChromaticType_of_isZero` and `CategoryTheory.not_isChromaticType_obj₂_of_distTriang`), establishes product separation of Balmer primes and chromatic types `0` and `1`, and provides an unconditional Künneth instantiation on the homotopy category of cochain complexes of vector spaces over any field $k$ (specialized to $\mathbb{Q}$).

**Main declarations**

- `CategoryTheory.ObjectProperty.instIsTensorIdealIsZero`, `CategoryTheory.ObjectProperty.IsThickTensorIdeal.toIsThick`, `CategoryTheory.ObjectProperty.isPrimeThickIdeal_iff_not_mem_unit`, `CategoryTheory.BalmerSpectrum.toThickSubcategory`: bridges between thick subcategories and the canonical `ThickIdeal` API.
- `CategoryTheory.not_isChromaticType_of_isZero`, `CategoryTheory.not_isChromaticType_obj₂_of_distTriang`: sharp chromatic non-membership criteria.
- `CategoryTheory.BalmerSpectrum.prodFst`, `CategoryTheory.BalmerSpectrum.prodSnd`, `CategoryTheory.BalmerSpectrum.prodFst_ne_prodSnd`, `CategoryTheory.BalmerSpectrum.carrier_prodFst_inf_prodSnd`, `CategoryTheory.Triangulated.instIsRadicalTensorIdealIsZeroProd`, `CategoryTheory.Triangulated.not_isPrimeThickIdeal_isZero_prod`, `CategoryTheory.Triangulated.prodChromaticTower`, `CategoryTheory.Triangulated.isChromaticType_zero_prodChromaticTower`, `CategoryTheory.Triangulated.isChromaticType_one_prodChromaticTower`: product Balmer primes, radical-vs-prime separation, and 3-stage chromatic towers.
- `HomotopyCategory.isZero_quotient_obj_iff_acyclic`, `HomotopyCategory.instIsPrimeThickIdealIsZeroModuleCat`, `HomotopyCategory.ratProdFstBalmerSpectrum_ne_snd`, `HomotopyCategory.not_isPrimeThickIdeal_isZero_ratProd`, `HomotopyCategory.isChromaticType_zero_ratProd`, `HomotopyCategory.isChromaticType_one_ratProd`: unconditional $k$-linear / $\mathbb{Q}$-linear homotopy-category Künneth witnesses.

**Literature-linked results**

- *theorem, close match* — Primality criteria for thick tensor ideals, non-primality of the radical zero ideal in `C × D`, Monoidal structure on `K^b(R)` and `D^b(R)` with primality of `(0)` over a field `k`, and separation of the two Balmer primes of `D^b(ℚ) × D^b(ℚ)`. (29 declarations; Balmer 2005; Neeman 2001)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*


### Thick Triangulated Subcategories, Lattice Structure, Verdier Kernels, and $K_0$ Subgroups

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.ThickSubcategory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/ThickSubcategory/Basic.lean) · 57 public theorems · 9 definitions · 559 lines

This module develops the lattice, functorial, Verdier-localization, and $K$-theoretic theory of thick subcategories in pretriangulated and triangulated categories, building on `CategoryTheory.ObjectProperty`, `TauCeti.TriangulatedK0`, and `TauCeti.CategoryTheory.Triangulated.VerdierLocalization`.

**Main declarations**

- `CategoryTheory.ObjectProperty.IsThick`, `CategoryTheory.ObjectProperty.isThick_iff`, `CategoryTheory.ObjectProperty.thickClosure`, `CategoryTheory.ObjectProperty.thickClosure_le_iff`, `CategoryTheory.ObjectProperty.thickClosure_eq_triangEnvelope`, `CategoryTheory.ObjectProperty.thickClosure_eq_isZero_of_not_nonempty`: thick object properties, thick closure, and identification with `triangEnvelope`.
- `CategoryTheory.ObjectProperty.instIsThickInverseImage`, `CategoryTheory.ObjectProperty.instIsThickKernel`, `CategoryTheory.ObjectProperty.isZero_obj_iff_of_isThick`, `CategoryTheory.ObjectProperty.inverseImage_isZero_eq_self`: triangulated pullbacks and Verdier localization kernel equality.
- `CategoryTheory.Triangulated.ThickSubcategory`, `CategoryTheory.Triangulated.ThickSubcategory.instCompleteLattice`, `CategoryTheory.Triangulated.ThickSubcategory.comap`, `CategoryTheory.Triangulated.ThickSubcategory.ker`, `CategoryTheory.Triangulated.ThickSubcategory.ker_eq_of_isLocalization`: complete lattice of bundled thick subcategories and functorial pullback.
- `TauCeti.TriangulatedK0.thickAddSubgroup`, `TauCeti.TriangulatedK0.mem_thickAddSubgroup_iff`, `TauCeti.TriangulatedK0.thickAddSubgroup_mono`, `TauCeti.TriangulatedK0.map_thickAddSubgroup_le`: decategorified additive subgroups in triangulated $K_0$.

**Literature-linked results**

- *theorem, exact match* — Complete-lattice structure on `ThickSubcategory C`, equality of `thickClosure` with the retract-closed triangulated envelope, thickness of Verdier localization kernels, and monotonicity of the `K₀` subgroup assignment. (69 declarations; Neeman 2001; Balmer 2005; Weibel 2013)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*


### Bounded Projective Chain Complexes, Nilpotent-Kernel Ring Homomorphisms, and Truncated Polynomials

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.WaldhausenCategory.ChainComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/WaldhausenCategory/ChainComplex.lean) · 41 public theorems · 19 definitions · 784 lines

Building on `PaperLib.AlgebraicTopology.HigherKTheoryChromatic.WaldhausenCategory.Extension`, this module constructs the principal algebraic examples of Waldhausen categories and nilpotent extensions:

1. **Bounded projective chain complexes $\mathcal{P}^{\mathrm{ch}}(R)$**: the full subcategory `CategoryTheory.BoundedProjectiveChainCat R` of bounded chain complexes of finitely generated projective right $R$-modules (`IsBoundedProjectiveComplex`), endowed with the Waldhausen category structure `BoundedProjectiveChainCat.instWaldhausenCategory` (degreewise split monomorphisms as cofibrations, quasi-isomorphisms as weak equivalences) and `[Nontrivial]` witnesses over $\mathbb{Z}$ via `twoTermIntComplex`.
2. **Nilpotent-kernel ring homomorphisms**: `RingHom.HasNilpotentKernel`, equivalence with `IsNilpotent (RingHom.ker f)` over commutative rings, and positive/negative witnesses.
3. **Truncated polynomial rings $R[X]/(X^m)$**: `Polynomial.TruncatedPoly`, canonical quotient `mk`, constant inclusion `constIncl`, augmentation `augmentation` with nilpotent kernel of exponent $m$ (`hasNilpotentKernel_augmentation`), commutative ideal-quotient identification `quotientSpanXPowRingEquiv`, and nontriviality witness `mk_X_ne_zero_int_two`.

**Main declarations**

- `CategoryTheory.IsBoundedProjectiveComplex`, `CategoryTheory.BoundedProjectiveChainCat`, `CategoryTheory.BoundedProjectiveChainCat.IsDegreewiseSplitMono`, `CategoryTheory.BoundedProjectiveChainCat.instCategoryWithCofibrations`, `CategoryTheory.BoundedProjectiveChainCat.instWaldhausenCategory`, `CategoryTheory.BoundedProjectiveChainCat.isCofiberSequence_id_zero`, `CategoryTheory.BoundedProjectiveChainCat.not_isCofiberSequence_zero_of_not_isZero`, `CategoryTheory.BoundedProjectiveChainCat.instNontrivialInt`, `CategoryTheory.twoTermIntComplex`, `CategoryTheory.exists_nontrivial_isDegreewiseSplitMono`, `CategoryTheory.exists_nontrivial_not_isDegreewiseSplitMono`, `CategoryTheory.exists_nontrivial_isCofiberSequence_and_not`, `CategoryTheory.exists_not_isBoundedProjectiveComplex`, `CategoryTheory.exists_nontrivial_isLatchingCofibration_and_not`.
- `RingHom.HasNilpotentKernel`, `RingHom.hasNilpotentKernel_iff`, `RingHom.hasNilpotentKernel_iff_isNilpotent_ker`, `RingHom.hasNilpotentKernel_zmod_four_to_two`, `RingHom.not_hasNilpotentKernel_fst_int`.
- `Polynomial.TruncatedPoly`, `Polynomial.TruncatedPoly.instRing`, `Polynomial.TruncatedPoly.mk`, `Polynomial.TruncatedPoly.constIncl`, `Polynomial.TruncatedPoly.constIncl_def`, `Polynomial.TruncatedPoly.instAlgebra`, `Polynomial.TruncatedPoly.augmentation`, `Polynomial.TruncatedPoly.augmentation_constIncl`, `Polynomial.TruncatedPoly.augmentation_comp_constIncl`, `Polynomial.TruncatedPoly.hasNilpotentKernel_augmentation`, `Polynomial.TruncatedPoly.quotientSpanXPowRingEquiv`, `Polynomial.TruncatedPoly.mk_X_ne_zero_int_two`.

**Literature-linked results**

- *theorem, close match* — Waldhausen category instance on `𝒫^ch(R)` with degreewise split monomorphisms as cofibrations and quasi-isomorphisms as weak equivalences (gluing axiom via the 5-lemma), plus nilpotence of `ker(R[X]/(X^m) → R)`. (49 declarations; Waldhausen 1985; Weibel 2013)

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Waldhausen 1985](https://doi.org/10.1007/bfb0074449), *Algebraic K-theory of spaces*


### Categories with Cofibrations, Waldhausen Categories, Cofibers, Exact Functors, and Products

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.WaldhausenCategory.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/WaldhausenCategory/Defs.lean) · 15 public theorems · 7 definitions · 368 lines

Under standard Lean axioms, foundational definitions for Waldhausen algebraic $K$-theory:

- `CategoryTheory.CategoryWithCofibrations`: pointed categories equipped with a multiplicative class of cofibrations containing all isomorphisms and morphisms out of zero objects, admitting pushouts along cofibrations, and stable under cobase change.
- `CategoryTheory.WaldhausenCategory`: categories with cofibrations equipped with a multiplicative class of weak equivalences containing all isomorphisms and satisfying the gluing lemma.
- Cofiber sequences (`IsCofiberSequence`), chosen cofibers (`cofiberObj`, `cofiberProj`), exact functors (`IsExactFunctor`) with cofiber preservation (`IsExactFunctor.mapCofiberIso`), and componentwise binary product Waldhausen categories (`instWaldhausenCategoryProd`).

**Main declarations**

- `CategoryTheory.CategoryWithCofibrations`, `CategoryTheory.WaldhausenCategory`, `CategoryTheory.CategoryWithCofibrations.cofibration_of_isIso`, `CategoryTheory.CategoryWithCofibrations.cofibration_id`, `CategoryTheory.CategoryWithCofibrations.cofibration_comp`, `CategoryTheory.CategoryWithCofibrations.cofibration_of_isPushout`.
- `CategoryTheory.WaldhausenCategory.IsCofiberSequence`, `CategoryTheory.WaldhausenCategory.isCofiberSequence_iff`, `CategoryTheory.WaldhausenCategory.IsCofiberSequence.epi`, `CategoryTheory.WaldhausenCategory.cofiberObj`, `CategoryTheory.WaldhausenCategory.cofiberProj`, `CategoryTheory.WaldhausenCategory.isPushout_cofiberProj`, `CategoryTheory.WaldhausenCategory.isCofiberSequence_cofiberProj`.
- `CategoryTheory.WaldhausenCategory.IsExactFunctor`, `CategoryTheory.WaldhausenCategory.instIsExactFunctorId`, `CategoryTheory.WaldhausenCategory.instIsExactFunctorComp`, `CategoryTheory.WaldhausenCategory.IsExactFunctor.map_isCofiberSequence`, `CategoryTheory.WaldhausenCategory.IsExactFunctor.mapCofiberIso`, `CategoryTheory.WaldhausenCategory.IsExactFunctor.cofiberProj_mapCofiberIso_hom`.
- `CategoryTheory.isZero_prod_iff`, `CategoryTheory.isPushout_prod_iff`, `CategoryTheory.instCategoryWithCofibrationsProd`, `CategoryTheory.instWaldhausenCategoryProd`, `CategoryTheory.instIsExactFunctorProdFst`, `CategoryTheory.instIsExactFunctorProdSnd`.

**Literature-linked results**

- *theorem, exact match* — Epimorphism and pushout properties of cofiber sequences, preservation of cofiber sequences by exact functors, and product Waldhausen structures with exact projections. (21 declarations; Waldhausen 1985; Weibel 2013)

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Dundas, Goodwillie & McCarthy 2012](https://doi.org/10.1007/978-1-4471-4393-2), *The Local Structure of Algebraic K-Theory*; [Waldhausen 1985](https://doi.org/10.1007/bfb0074449), *Algebraic K-theory of spaces*


### Exact-Sequence Waldhausen Category $E(\mathcal{C})$ and Grothendieck Group $K_0(\mathcal{C})$

`PaperLib.AlgebraicTopology.HigherKTheoryChromatic.WaldhausenCategory.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/HigherKTheoryChromatic/WaldhausenCategory/Extension.lean) · 34 public theorems · 16 definitions · 671 lines

Building on `PaperLib.AlgebraicTopology.HigherKTheoryChromatic.WaldhausenCategory.Defs`, this module develops:

1. **Exact-sequence Waldhausen category $E(\mathcal{C})$**: pushout-corner cofibrations (`IsPushoutCornerCofibration`), cofiber-sequence objects and morphisms (`ExtensionObj`, `ExtensionHom`), latching cofibrations (`IsLatchingCofibration`, `latchingMap`), componentwise pushouts (`extensionPushoutObj`), the Waldhausen category structure `instWaldhausenCategoryExtensionObj`, and exactness of the subobject, total-object, and quotient projection functors `ExtensionObj.subFunctor`, `ExtensionObj.totalFunctor`, and `ExtensionObj.quotFunctor`.
2. **Waldhausen Grothendieck group $K_0(\mathcal{C})$**: the universal abelian group `GrothendieckGroup` modulo weak equivalences and cofiber sequences, class constructor `classOf`, universal lift `lift`, exact-functor functoriality `map`, and finite filtration telescoping (`grothendieckGroup_classOf_last_eq_sum`, `grothendieckGroup_classOf_last_eq_sum_cofiberObj`).

**Main declarations**

- `CategoryTheory.WaldhausenCategory.IsPushoutCornerCofibration`, `CategoryTheory.WaldhausenCategory.ExtensionObj`, `CategoryTheory.WaldhausenCategory.ExtensionHom`, `CategoryTheory.WaldhausenCategory.instCategoryExtensionObj`, `CategoryTheory.WaldhausenCategory.ExtensionObj.subFunctor`, `CategoryTheory.WaldhausenCategory.ExtensionObj.totalFunctor`, `CategoryTheory.WaldhausenCategory.ExtensionObj.quotFunctor`, `CategoryTheory.WaldhausenCategory.ExtensionObj.zeroObj`, `CategoryTheory.WaldhausenCategory.IsLatchingCofibration`, `CategoryTheory.WaldhausenCategory.latchingMap`, `CategoryTheory.WaldhausenCategory.extensionPushoutObj`, `CategoryTheory.WaldhausenCategory.instCategoryWithCofibrationsExtensionObj`, `CategoryTheory.WaldhausenCategory.instWaldhausenCategoryExtensionObj`, `CategoryTheory.WaldhausenCategory.ExtensionObj.instIsExactFunctorSubFunctor`, `CategoryTheory.WaldhausenCategory.ExtensionObj.instIsExactFunctorTotalFunctor`, `CategoryTheory.WaldhausenCategory.ExtensionObj.instIsExactFunctorQuotFunctor`.
- `CategoryTheory.WaldhausenCategory.grothendieckRelations`, `CategoryTheory.WaldhausenCategory.GrothendieckGroup`, `CategoryTheory.WaldhausenCategory.GrothendieckGroup.instAddCommGroup`, `CategoryTheory.WaldhausenCategory.GrothendieckGroup.classOf`, `CategoryTheory.WaldhausenCategory.GrothendieckGroup.lift`, `CategoryTheory.WaldhausenCategory.GrothendieckGroup.map`, `CategoryTheory.WaldhausenCategory.grothendieckGroup_classOf_last_eq_sum`, `CategoryTheory.WaldhausenCategory.grothendieckGroup_classOf_last_eq_sum_cofiberObj`.

**Literature-linked results**

- *theorem, exact match* — Waldhausen category structure on `E(𝒞)` with exactness of the source, total, and quotient projections, universal additivity of `K₀(𝒞)` on cofiber sequences and weak equivalences, and finite cofibration filtration identity `[X_n] = [X_0] + ∑ [X_{k+1}/X_k]`. (41 declarations; Waldhausen 1985; Weibel 2013)

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Dundas, Goodwillie & McCarthy 2012](https://doi.org/10.1007/978-1-4471-4393-2), *The Local Structure of Algebraic K-Theory*; [Waldhausen 1985](https://doi.org/10.1007/bfb0074449), *Algebraic K-theory of spaces*


