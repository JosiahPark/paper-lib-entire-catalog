# Motivic Homotopy

Area `PaperLib.AlgebraicGeometry.MotivicHomotopy` of DeepMind's PaperLib: 14 modules, 505 public theorems, 281 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineSpaceContractibility` | 62 | $\mathbb{A}^1$-Contractibility, Sheaf Obstructions, Ruledness, and Surface Descent |
| `BezoutDegree` | 64 | The Bezout $\mathbb{A}^1$-Brouwer Degree and Local Derivative Sum Formula |
| `BirationalHomotopy` | 27 | Unstable Birational Homotopy, \v{C}ech Nerves, and Connected Components |
| `BirationalPresheaf` | 22 | Birational Presheaves, Elementary $\mathbb{A}^1$-Invariance, and Nisnevich Sheaf Property |
| `ChainComponents` | 71 | $\mathbb{A}^1$-Invariance, $\mathbb{A}^1$-Rigidity, and $\mathbb{A}^1$-Chain Connected Components |
| `ChainFunctions` | 44 | $\mathbb{A}^1$-Chain-Invariant Regular Functions and Homotopy Invariance |
| `ChainLineGeometry` | 18 | Geometry of Affine Lines, Isolated Lines, and $\mathbb{A}^1$-Chain Connected Components |
| `FiniteCorrespondences` | 18 | Smooth Étale Sites, Finite Correspondences, and Effective Motivic Categories |
| `NisnevichExcision/DistinguishedSquare` | 14 | Reduced Closed Complements and Elementary Distinguished Squares |
| `NisnevichExcision/SheafExcision` | 22 | Mayer--Vietoris Sheaf Excision on Nisnevich Sites and Witnesses |
| `NisnevichExcision/SmoothSite` | 24 | Field-Point Lifting and the Smooth Nisnevich Site $\mathrm{Sm}_S$ |
| `NisnevichGluing` | 16 | Nisnevich Gluing, Codimension-One Extension, and Morel's Conjecture |
| `OneVariableHomotopy` | 45 | One-Variable Homotopy Invariance and Chain-Sheaf Stabilization |
| `SmoothMorphismFactorization` | 58 | Smooth-Closed Graph Factorizations, Split Tori, and Affine Parameter Operators |

### $\mathbb{A}^1$-Contractibility, Sheaf Obstructions, Ruledness, and Surface Descent

`PaperLib.AlgebraicGeometry.MotivicHomotopy.AffineSpaceContractibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/AffineSpaceContractibility.lean) · 62 public theorems · 39 definitions · 1,457 lines

Unstable $\mathbb{A}^1$-contractibility in `AlgebraicGeometry.SmoothOver S`, $\mathbb{A}^1$-invariant Nisnevich sheaf obstructions and unit rigidity, affine-line domination and the $\mathbb{A}^1$-ruledness / $\mathbb{A}^1$-uniruledness hierarchy, surface characterization interfaces, descent over uncountable algebraically closed extensions, and locally nilpotent derivation slice bridges.

**Public declarations** (extracted from source; the module docstring lists none)

`toBase`, `toBase_def`, `eq_toBase`, `toBase_base`, `comp_toBase`, `IsA1Contractible`, `isA1Contractible_def`, `isA1Contractible_base`, `IsA1Contractible.of_iso`, `isA1Contractible_congr`, `IsA1Contractible.prod_affineLine`, `isA1Contractible_affineLine`, `IsA1Contractible.of_retract`, `IsA1Contractible.of_prod_left_of_section`, `IsA1Contractible.of_prod_right_of_section`, `isA1Contractible_affineSpace_uliftFin`, `isA1Contractible_affineSpace`, `IsA1Contractible.bijective_of_isSheaf_of_isA1Invariant`, `IsA1Contractible.bijective_of_isBirationalPresheaf`, `IsA1Contractible.bijective_units_toBase`, `not_isA1Contractible_multiplicativeGroup_rat`, `IsNonConstantAffineLine`, `isNonConstantAffineLine_iff`, `IsDominatedByAffineLine`, `isDominatedByAffineLine_iff`, `IsDominatedByAffineLine.of_iso`, `IsDominant`, `isDominant_iff`, `IsGenericallyFinite`, `isGenericallyFinite_iff`, `IsA1Uniruled`, `isA1Uniruled_iff`, `IsA1Uniruled.of_iso`, `IsA1Ruled`, `isA1Ruled_iff`, `IsA1Ruled.of_iso`, `IsA1Ruled.isA1Uniruled`, `IsA1Ruled.isDominatedByAffineLine`, `IsA1Uniruled.isDominatedByAffineLine`, `isA1Ruled_affineSpace_succ` …

**Literature-linked results**

- *theorem, close match* — Proves A1-invariant sheaf and unit obstructions to A1-contractibility, non-A1-contractibility of G_m, the A1-ruledness hierarchy, Keel–McKernan equivalences, and locally nilpotent derivation slice bridges. (62 declarations; Morel & Voevodsky 1999; Asok & Morel 2011; Keel & McKernan 1999; Freudenburg 2017)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Asok & Morel 2011](https://doi.org/10.1016/j.aim.2011.04.009), *Smooth varieties up to A1-homotopy and algebraic h-cobordisms*; [Keel & McKernan 1999](https://doi.org/10.1090/memo/0669), *Rational curves on quasi-projective surfaces*


### The Bezout $\mathbb{A}^1$-Brouwer Degree and Local Derivative Sum Formula

`PaperLib.AlgebraicGeometry.MotivicHomotopy.BezoutDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/BezoutDegree.lean) · 64 public theorems · 6 definitions · 945 lines

For a pointed rational morphism $\varphi = f / g : \mathbb{P}^1_K \to \mathbb{P}^1_K$ ($\infty \mapsto \infty$) attached to coprime $f, g \in K[t]$ with $\deg f = n \ge 1 > \deg g$ over a field $K$ of characteristic $\neq 2$, Cazanave classified the pointed $\mathbb{A}^1$-homotopy class of $\varphi$ via the Grothendieck--Witt class of the order-$n$ symmetric Bezout matrix.

**Main declarations**

- `TauCeti.lineFormClass`, `Polynomial.diffQuotPoly`, `Polynomial.bezoutPoly`, `Polynomial.bezoutMatrix`, `Polynomial.bezoutRegularFormClass`, `Polynomial.bezoutA1Degree`.
- `Polynomial.bezoutMatrix_isSymm`, `Polynomial.isUnit_det_bezoutMatrix`, `Polynomial.bezoutA1Degree_smul`, `Polynomial.vandermonde_mul_bezoutMatrix_mul_transpose_of_split`, `Polynomial.bezoutA1Degree_eq_sum_derivative`, `Polynomial.bezoutA1Degree_linear`, `Polynomial.bezoutA1Degree_rat_hyperbolic_ne_anisotropic`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetry and coprime determinant invertibility of Bézout matrices, scaling invariance of the A1-Brouwer degree, and the Vandermonde congruence local derivative sum formula at simple roots. (64 declarations; Cazanave 2012; Kass & Wickelgren 2019)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Cazanave 2012](https://doi.org/10.24033/asens.2172), *Algebraic homotopy classes of rational functions*; [Kass & Wickelgren 2019](https://doi.org/10.1215/00127094-2018-0046), *The class of Eisenbud–Khimshiashvili–Levine is the local A1-Brouwer degree*


### Unstable Birational Homotopy, \v{C}ech Nerves, and Connected Components

`PaperLib.AlgebraicGeometry.MotivicHomotopy.BirationalHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/BirationalHomotopy.lean) · 27 public theorems · 22 definitions · 822 lines

This module develops unstable birational homotopy theory on the smooth Nisnevich site $\mathrm{Sm}_S$ (`AlgebraicGeometry.SmoothOver S`), proving Voevodsky's section-contraction lemma for \v{C}ech nerves, the comparison theorems showing that Nisnevich and $\mathbb{A}^1$-weak equivalences are inverted by birational localization, and the birational connected-components isomorphism $\pi_0^b(\mathcal{Y}(X)) \cong \pi_0^{b\mathbb{A}^1}(X)$.

**Main declarations**

- `AlgebraicGeometry.SmoothOver.SimplicialPresheaf`, `AlgebraicGeometry.SmoothOver.simplicialPresheafFlip`, `AlgebraicGeometry.SmoothOver.simplicialObjectFlip`, `AlgebraicGeometry.SmoothOver.constSimplicial`, `AlgebraicGeometry.SmoothOver.yonedaSimplicial`, `AlgebraicGeometry.SmoothOver.simplicialSchemeToPresheaf`, `AlgebraicGeometry.SmoothOver.cechNerve`, `AlgebraicGeometry.SmoothOver.cechAugmentation`, `AlgebraicGeometry.SmoothOver.cechNervePresheaf`, `AlgebraicGeometry.SmoothOver.cechAugmentationPresheaf`, `AlgebraicGeometry.SmoothOver.IsSimplicialHomotopyEquiv`, `AlgebraicGeometry.SmoothOver.isSimplicialHomotopyEquiv_cechAugmentation_of_section`: simplicial presheaves, \v{C}ech nerves of smooth morphisms, and contraction in the presence of a section.
- `AlgebraicGeometry.SmoothOver.IsUnstableBirationalEquivClass`, `AlgebraicGeometry.SmoothOver.birationalWeakEquiv`, `AlgebraicGeometry.SmoothOver.cechAugmentation_mem_birationalWeakEquiv`, `AlgebraicGeometry.SmoothOver.nisnevichCechAugmentations`, `AlgebraicGeometry.SmoothOver.nisnevichWeakEquiv`, `AlgebraicGeometry.SmoothOver.nisnevichWeakEquiv_le_birationalWeakEquiv`, `AlgebraicGeometry.SmoothOver.a1Proj_isIso_in_birationalLocalization`, `AlgebraicGeometry.SmoothOver.a1WeakEquiv`, `AlgebraicGeometry.SmoothOver.a1WeakEquiv_isInvertedBy_birationalLocalization`, `AlgebraicGeometry.SmoothOver.a1WeakEquiv_le_birationalWeakEquiv`, `AlgebraicGeometry.SmoothOver.birationalLocalizationFunctor`, `AlgebraicGeometry.SmoothOver.pi0b`, `AlgebraicGeometry.SmoothOver.pi0bMap`, `AlgebraicGeometry.SmoothOver.pi0bUnit`, `AlgebraicGeometry.SmoothOver.birationalConnectedComponentsIso`: unstable birational weak equivalences, localization comparisons, and the birational connected-components isomorphism.

**Literature-linked results**

- *theorem, exact match* — Proves Voevodsky's section-contraction lemma for Cech nerves, inversion of Nisnevich and A1-weak equivalences under birational localization, and the Asok–Morel birational connected-components comparison. (27 declarations; Asok & Morel 2011; Morel & Voevodsky 1999)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Asok & Morel 2011](https://doi.org/10.1016/j.aim.2011.04.009), *Smooth varieties up to A1-homotopy and algebraic h-cobordisms*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*


### Birational Presheaves, Elementary $\mathbb{A}^1$-Invariance, and Nisnevich Sheaf Property

`PaperLib.AlgebraicGeometry.MotivicHomotopy.BirationalPresheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/BirationalPresheaf.lean) · 22 public theorems · 5 definitions · 927 lines

This module develops dense open immersions and birational presheaves on the smooth Nisnevich site $\mathrm{Sm}_S$ (`AlgebraicGeometry.SmoothOver S`), proving Asok--Morel's elementary $\mathbb{A}^1$-invariance theorem (inverting dense open immersions forces $\mathbb{A}^1$-homotopy invariance), generic-point sections of Nisnevich coverings over a field, and the Nisnevich sheaf criterion for birational presheaves.

**Main declarations**

- `AlgebraicGeometry.SmoothOver.IsDenseOpenImmersion`, `AlgebraicGeometry.SmoothOver.denseOpenImmersions`: dense open immersions in $\mathrm{Sm}_S$ and their closure under identities, composition, isomorphisms, base change along universally open (in particular \'etale and smooth) morphisms, binary products, and $\mathbb{G}_{m,S} \hookrightarrow \mathbb{A}^1_S$.
- `AlgebraicGeometry.SmoothOver.IsBirationalPresheaf`, `AlgebraicGeometry.SmoothOver.isA1Invariant_of_denseOpen_bijective`, `AlgebraicGeometry.SmoothOver.IsBirationalPresheaf.isA1Invariant`: birational presheaves on $\mathrm{Sm}_S$ and the elementary proof that inverting dense open immersions forces $\mathbb{A}^1$-homotopy invariance.
- `AlgebraicGeometry.SmoothOver.exists_denseOpenImmersion_section_of_isNisnevichCovering`, `AlgebraicGeometry.SmoothOver.isSheaf_of_isBirationalPresheaf`: generic-point sections of Nisnevich coverings over a field and the Nisnevich sheaf property of birational presheaves.
- `AlgebraicGeometry.SmoothOver.isBirationalPresheaf_constPUnit`, `AlgebraicGeometry.SmoothOver.not_isBirationalPresheaf_yoneda_affineLine_rat`: positive and negative witnesses over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Proves pullback and product stability of dense open immersions, Asok–Morel's elementary A1-invariance theorem for birational presheaves, generic-point Nisnevich sections over fields, and the Nisnevich sheaf property. (22 declarations; Asok & Morel 2011; Morel & Voevodsky 1999)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Asok & Morel 2011](https://doi.org/10.1016/j.aim.2011.04.009), *Smooth varieties up to A1-homotopy and algebraic h-cobordisms*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*


### $\mathbb{A}^1$-Invariance, $\mathbb{A}^1$-Rigidity, and $\mathbb{A}^1$-Chain Connected Components

`PaperLib.AlgebraicGeometry.MotivicHomotopy.ChainComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/ChainComponents.lean) · 71 public theorems · 28 definitions · 1,464 lines

This module develops $\mathbb{A}^1$-invariance for presheaves and $\mathbb{A}^1$-rigidity for schemes over a base $S$, proves the local $\mathbb{A}^1$-rigidity theorem for locally finite-type $k$-schemes, constructs the $\mathbb{A}^1$-chain connected component functors $\mathcal{S}^{\mathrm{pre}}$, $\mathcal{S}$, $\mathcal{S}^n$, and $\mathcal{L}$, and establishes nontrivial positive and negative witnesses over fields and $\mathbb{Q}$.

**Main declarations**

- `AlgebraicGeometry.SmoothOver.a1SectionZero`, `AlgebraicGeometry.SmoothOver.a1SectionOne`, `AlgebraicGeometry.SmoothOver.a1ZeroSection`, `AlgebraicGeometry.SmoothOver.a1OneSection`, `AlgebraicGeometry.SmoothOver.a1MulHomotopy`: the $0$- and $1$-sections and multiplicative contraction homotopy on $U \times_S \mathbb{A}^1_S$.
- `AlgebraicGeometry.SmoothOver.IsA1Invariant`, `AlgebraicGeometry.SmoothOver.IsA1Rigid`, `AlgebraicGeometry.Scheme.IsA1RigidOver`: $\mathbb{A}^1$-invariance and $\mathbb{A}^1$-rigidity for presheaves on $\mathrm{Sm}_S$ and $S$-schemes, permanence under monomorphisms and fiber products, $\mathbb{A}^1$-rigidity of $\mathbb{G}_{m, k}$, and local $\mathbb{A}^1$-rigidity (`AlgebraicGeometry.Scheme.exists_isA1RigidOver_open_mem_of_locallyOfFiniteType`).
- `AlgebraicGeometry.SmoothOver.a1ChainStep`, `AlgebraicGeometry.SmoothOver.a1ChainRel`, `AlgebraicGeometry.SmoothOver.chainPresheaf`, `AlgebraicGeometry.SmoothOver.toChainPresheaf`, `AlgebraicGeometry.SmoothOver.chainPresheaf_desc`, `AlgebraicGeometry.SmoothOver.yonedaSheaf`, `AlgebraicGeometry.SmoothOver.chainSheaf`, `AlgebraicGeometry.SmoothOver.toChainSheaf`, `AlgebraicGeometry.SmoothOver.chainSheaf_desc`, `AlgebraicGeometry.SmoothOver.chainSheafIter`, `AlgebraicGeometry.SmoothOver.chainSheafDiagram`, `AlgebraicGeometry.SmoothOver.a1LimitSheaf`, `AlgebraicGeometry.SmoothOver.toA1LimitSheaf`, `AlgebraicGeometry.SmoothOver.IsA1ChainConnected`: the chain presheaf $\mathcal{S}^{\mathrm{pre}}$, chain sheaf $\mathcal{S}$, iterates $\mathcal{S}^n$, limit sheaf $\mathcal{L}$, and $\mathbb{A}^1$-chain connectedness.
- `AlgebraicGeometry.SmoothOver.isA1Rigid_multiplicativeGroup_rat`, `AlgebraicGeometry.SmoothOver.not_isA1Rigid_affineLine_field`, `AlgebraicGeometry.SmoothOver.not_isA1Rigid_affineLine_rat`, `AlgebraicGeometry.SmoothOver.isA1ChainConnected_affineLine`, `AlgebraicGeometry.SmoothOver.not_isA1ChainConnected_multiplicativeGroup_rat`: domain-authentic nontrivial positive and negative witnesses over fields and $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Proves permanence of A1-rigidity under monomorphisms and fiber products, A1-rigidity of G_m, local A1-rigidity of locally finite-type k-schemes, and universal properties of chain-connected component functors. (71 declarations; Balwe, Hogadi & Sawant 2015; Morel & Voevodsky 1999; Asok & Morel 2011)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Balwe, Hogadi & Sawant 2015](https://doi.org/10.1016/j.aim.2015.07.003), *A1-connected components of schemes*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Asok & Morel 2011](https://doi.org/10.1016/j.aim.2011.04.009), *Smooth varieties up to A1-homotopy and algebraic h-cobordisms*


### $\mathbb{A}^1$-Chain-Invariant Regular Functions and Homotopy Invariance

`PaperLib.AlgebraicGeometry.MotivicHomotopy.ChainFunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/ChainFunctions.lean) · 44 public theorems · 8 definitions · 876 lines

For a field $k$ and a commutative $k$-algebra $A$, affine lines $g \colon \mathbb{A}^1_k \to \mathrm{Spec}(A)$ over $k$ correspond canonically to $k$-algebra homomorphisms $g \colon A \to_k k[T]$. This module develops the subalgebras $\mathcal{O}_{\mathrm{ch}, g}(A)$ (`Algebra.chainConstAlongSubalgebra`) and $\mathcal{O}_{\mathrm{ch}}(A) = \bigcap_g \mathcal{O}_{\mathrm{ch}, g}(A)$ (`Algebra.chainRegularSubalgebra`) of $\mathbb{A}^1$-chain invariant regular functions, their basic algebraic and birational properties, functoriality, inclusion into the Makar–Limanov subalgebra and LND kernels, and $\mathbb{A}^1$-homotopy invariance. Geometric properties of parallel and isolated lines and $\mathbb{A}^1$-chain connected components are developed in `PaperLib.AlgebraicGeometry.MotivicHomotopy.ChainLineGeometry`.

**Main declarations**

- `Polynomial.isConstant_algHom_iff`, `Algebra.IsNonConstantLine`, `Algebra.isNonConstantLine_def`, `Algebra.isNonConstantLine_iff`, `Algebra.isNonConstantLine_iff_not_range_le_C`: non-constant affine lines $g \colon A \to_k k[T]$ and constancy characterization for polynomial endomorphisms.
- `Algebra.chainConstAlongSubalgebra`, `Algebra.chainConstAlongSubalgebra_def`, `Algebra.mem_chainConstAlongSubalgebra_iff`, `Algebra.mem_chainConstAlongSubalgebra_iff_exists_sub_mem_ker`, `Algebra.aeval_apply_eq_of_mem_chainConstAlongSubalgebra`, `Algebra.chainRegularSubalgebra`, `Algebra.chainRegularSubalgebra_def`, `Algebra.chainRegularSubalgebra_eq_iInf`, `Algebra.mem_chainRegularSubalgebra_iff`, `Algebra.IsChainRegularTrivial`, `Algebra.isChainRegularTrivial_def`, `Algebra.isChainRegularTrivial_iff`: $\mathcal{O}_{\mathrm{ch}, g}(A)$, $\mathcal{O}_{\mathrm{ch}}(A)$, and $\mathbb{A}^1$-chain regularity triviality.
- `Algebra.mul_mem_chainConstAlongSubalgebra_imp_or`, `Algebra.mul_mem_chainConstAlongSubalgebra_and_of_map_ne_zero`, `Algebra.exists_mul_mem_chainConstAlongSubalgebra_ne_zero_and_not_mem`, `Algebra.mem_chainConstAlongSubalgebra_of_isUnit`, `Algebra.mem_chainRegularSubalgebra_of_isUnit`, `Algebra.units_eq_algebraMap_of_isChainRegularTrivial`, `Algebra.ringHom_ker_ne_bot_of_trdeg_ge_two`, `Algebra.localizationAwayChainConstEquiv`, `Algebra.chainConstAlongSubalgebra_id`, `Algebra.not_isNoetherianRing_chainConstAlongSubalgebra_yAxis`, `Algebra.mem_inf_chainConstAlongSubalgebra_iff_of_exists_aeval_eq`: multiplicative factorization (with sharp Erratum 1 repairs and counterexample), unit rigidity, kernel non-triviality in transcendence degree $\ge 2$, principal-open birationality, dimension sharpness, non-Noetherianity along the $y$-axis in $k[X_0, X_1]$, and intersecting-line kernel description.
- `Algebra.chainRegularSubalgebra_map_le`, `Algebra.chainRegularSubalgebraMap`, `Algebra.chainRegularSubalgebraEquiv`, `Algebra.isChainRegularTrivial_congr`, `Algebra.chainRegularSubalgebra_le_makarLimanovSubalgebra`, `Algebra.chainRegularSubalgebra_le_kerSubalgebra_lnd`, `Algebra.isChainRegularTrivial_of_isMakarLimanovTrivial`, `Algebra.chainRegularSubalgebraPolynomialEquiv`, `Algebra.isChainRegularTrivial_polynomial`, `Algebra.not_isChainRegularTrivial_laurent`: functoriality, inclusion in the Makar–Limanov subalgebra and LND kernels, $\mathbb{A}^1$-homotopy invariance $\mathcal{O}_{\mathrm{ch}}(A) \simeq_k \mathcal{O}_{\mathrm{ch}}(A[T])$, and separating witnesses on $k[T]$ and $k[T, T^{-1}]$.

**Literature-linked results**

- *theorem, close match* — Proves factorizability and unit containment in chain-invariant subalgebras, localization equivalences, non-Noetherianity witnesses, functoriality, inclusion into Makar–Limanov/LND kernels, and A1-homotopy invariance. (44 declarations; Freudenburg 2017; Iitaka 1977; Balwe, Hogadi & Sawant 2015)

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Iitaka 1977](https://doi.org/10.1017/cbo9780511569197.014), *On Logarithmic Kodaira Dimension of Algebraic Varieties*; [Balwe, Hogadi & Sawant 2015](https://doi.org/10.1016/j.aim.2015.07.003), *A1-connected components of schemes*


### Geometry of Affine Lines, Isolated Lines, and $\mathbb{A}^1$-Chain Connected Components

`PaperLib.AlgebraicGeometry.MotivicHomotopy.ChainLineGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/ChainLineGeometry.lean) · 18 public theorems · 5 definitions · 846 lines

Building on `PaperLib.AlgebraicGeometry.MotivicHomotopy.ChainFunctions`, this module develops the geometric theory of affine lines $g \colon \mathbb{A}^1_k \to \mathrm{Spec}(A)$ over a field $k$: integrality of $k[T]$ over the image of any non-constant line, closedness of non-constant line images on $k$-points, parallel and isolated lines, Chinese remainder interpolation along pairwise parallel lines, non-triviality of $\mathcal{O}_{\mathrm{ch}}(A)$ in the presence of an isolated line on a 2D affine UFD, and the characterization of $\mathcal{O}_{\mathrm{ch}}(A) = \bot$ via Zariski-dense $\mathbb{A}^1$-chain connected components of $k$-points.

**Main declarations**

- `Algebra.isIntegral_polynomial_over_range_of_isNonConstantLine`, `Algebra.exists_aeval_eq_of_ker_le`: integrality of $k[T]$ over non-constant line images and closedness of line images on $k$-points over an algebraically closed field.
- `Algebra.AreParallelLines`, `Algebra.areParallelLines_def`, `Algebra.areParallelLines_iff`, `Algebra.AreParallelLines.symm`, `Algebra.areParallelLines_iff_ker_sup_eq_top`, `Algebra.exists_mem_map_eq_C_of_pairwise_parallel`: parallel affine lines, comaximality characterization, and Chinese remainder interpolation along pairwise parallel lines.
- `Algebra.IsIsolatedLine`, `Algebra.isIsolatedLine_def`, `Algebra.isIsolatedLine_iff`, `Algebra.not_isChainRegularTrivial_of_exists_isIsolatedLine`: isolated affine lines and non-triviality of $\mathcal{O}_{\mathrm{ch}}(A)$ on a 2D affine UFD admitting an isolated line.
- `Algebra.a1PointChainRel`, `Algebra.a1PointChainRel_def`, `Algebra.a1PointChainRel_iff`, `Algebra.a1PointChainRel_refl`, `Algebra.a1PointChainRel_symm`, `Algebra.chainConnectedComponent`, `Algebra.chainConnectedComponent_def`, `Algebra.mem_chainConnectedComponent_iff`, `Algebra.self_mem_chainConnectedComponent`, `Algebra.apply_eq_of_mem_chainConnectedComponent`, `Algebra.IsZariskiDensePoints`, `Algebra.isZariskiDensePoints_def`, `Algebra.isZariskiDensePoints_iff`, `Algebra.isZariskiDensePoints_iff_dense_image_toPrimeSpectrum`, `Algebra.isChainRegularTrivial_iff_exists_dense_chainConnectedComponent`: $\mathbb{A}^1$-chain connected components of $k$-points and characterization of $\mathcal{O}_{\mathrm{ch}}(A) = \bot$ via Zariski-dense chain components on 2D affine UFDs.
- `Algebra.exists_isNonConstantLine_and_not_isNonConstantLine`, `Algebra.exists_areParallelLines_and_not_areParallelLines`, `Algebra.isIsolatedLine_id_and_exists_not_isIsolatedLine`: separating nontriviality examples.

**Literature-linked results**

- *theorem, close match* — Proves integrality of k[T] over non-constant line images, Chinese remainder interpolation along pairwise parallel lines, non-triviality of chain-invariant functions in the presence of an isolated line on a 2D UFD, and dense chain-component characterizations. (25 declarations; Freudenburg 2017; Iitaka 1977; Balwe, Hogadi & Sawant 2015)

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Iitaka 1977](https://doi.org/10.1017/cbo9780511569197.014), *On Logarithmic Kodaira Dimension of Algebraic Varieties*; [Balwe, Hogadi & Sawant 2015](https://doi.org/10.1016/j.aim.2015.07.003), *A1-connected components of schemes*


### Smooth Étale Sites, Finite Correspondences, and Effective Motivic Categories

`PaperLib.AlgebraicGeometry.MotivicHomotopy.FiniteCorrespondences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/FiniteCorrespondences.lean) · 18 public theorems · 79 definitions · 1,468 lines

Flags: 2 formalization caveats

This module develops reusable categorical and algebro-geometric infrastructure for Voevodsky's finite correspondences and effective triangulated categories of motives over a field, proved under standard Lean axioms:

1. **Abelian categories of additive functors, large-site module sheafification, and additive congruences**: closure of `additiveFunctor C D` under limits and colimits in `C ⥤ D` giving `Abelian (C ⥤+ D)` with exact `AdditiveFunctor.forget C D`, `HasSheafify` / `Abelian` for `Sheaf J (ModuleCat.{max (u + 1) w} Λ)` on sites `C : Type (u + 1)` with `[Category.{u} C]`, and smallest additive congruences `AddCongruence R` on preadditive categories.
2. **Smooth and small étale sites**: `(SmoothOver S, smoothEtaleTopology S)` refining `smoothNisnevichTopology S`, `(SmallEtaleOver S, smallEtaleOverTopology S)`, and the continuous fully faithful inclusion `smallEtaleInclusion S : SmallEtaleOver S ⥤ SmoothOver S`.
3. **Elementary and finite correspondences**: Voevodsky's `ElementaryCorrespondence k X Y`, `FiniteCorrespondenceGroup k X Y = FreeAbelianGroup (ElementaryCorrespondence k X Y)`, explicit graph cycles `graphCorrespondence`, Serre `Tor`-multiplicity cycle composition `serreCycleComp`, the preadditive correspondence category `FiniteCor k` with `graphFunctor k`, and the presentation isomorphism `finiteCorHomEquivOfLaws`.
4. **Effective motivic categories and small-to-big étale pullback**: `PresheafWithTransfers`, `SheafWithTransfers`, `EffectiveMotives k Λ J`, unconditional `𝔸¹`-invariance `motiveProdAffineLineIso`, the small-étale pullback functor `etaleRigidityPullback k Λ`, the degenerate-ring equivalence `isEquivalence_etaleRigidityPullback_of_subsingleton`, and the characteristic-obstruction witness `not_coprime_self_ringExpChar`.

**Public declarations** (extracted from source; the module docstring lists none)

`AddCongruence`, `AddCongruence.congr`, `instPreadditiveQuotientAddCongruence`, `map_eq_of_addCongruence`, `smoothEtalePrecoverage`, `smoothEtalePrecoverage_def`, `smoothEtaleTopology`, `smoothEtaleTopology_def`, `smoothNisnevichTopology_le_smoothEtaleTopology`, `isEtaleSepFiniteType`, `isEtaleSepFiniteType_def`, `isEtaleSepFiniteType_iff`, `SmallEtaleOver`, `SmallEtaleOver.forget`, `SmallEtaleOver.forgetToScheme`, `SmallEtaleOver.base`, `smallEtaleInclusion`, `smallEtaleInclusion_forget`, `smallEtaleInclusion_forgetToScheme`, `SmallEtaleOver.createsPullback`, `smallEtaleOverPrecoverage`, `smallEtaleOverTopology`, `smallEtaleOverTopology_def`, `smoothScheme`, `smoothHom`, `fiberProd`, `fiberProdFst`, `fiberProdSnd`, `IsElementaryCorrespondenceIdeal`, `isElementaryCorrespondenceIdeal_def`, `ElementaryCorrespondence`, `FiniteCorrespondenceGroup`, `idElementaryCorrespondence`, `nontrivial_finiteCorrespondenceGroup_base`, `graphMorphism`, `graphCorrespondence`, `serreElementaryComp`, `serreCycleComp`, `serreCycleComp_of_of`, `CorQuiverObj` …

**Literature-linked results**

- *theorem, close match* — Proves abelian category structures on additive functors and étale sheaves, refinement of smooth Nisnevich by smooth étale topology, correspondence presentation equivalences, and small-to-big étale pullback functoriality. (18 declarations; Mazza, Voevodsky & Weibel 2006; Voevodsky 2011)

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mazza, Voevodsky & Weibel 2006](https://openalex.org/W645781624), *Lecture Notes on Motivic Cohomology*; [Voevodsky 2011](https://doi.org/10.1515/9781400837120.188), *Triangulated Categories of Motives Over a Field*


### Reduced Closed Complements and Elementary Distinguished Squares

`PaperLib.AlgebraicGeometry.MotivicHomotopy.NisnevichExcision.DistinguishedSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/NisnevichExcision/DistinguishedSquare.lean) · 14 public theorems · 6 definitions · 393 lines

This module defines the reduced closed complement $(X \setminus j(U))_{\mathrm{red}}$ of an open immersion `j : U ⟶ X`, constructs the induced map on reduced complements for any Cartesian square with an open immersion leg, characterizes when that map is an isomorphism via complement bijection and residue-field isomorphisms, and develops elementary distinguished (Nisnevich) squares on `Scheme.{u}` and `SmoothOver S`.

**Main declarations**

- `AlgebraicGeometry.closedComplementIdeal`, `AlgebraicGeometry.reducedClosedComplement`, `AlgebraicGeometry.reducedClosedComplementι`, `AlgebraicGeometry.range_reducedClosedComplementι`: vanishing ideal sheaf and reduced closed complement of an open immersion.
- `AlgebraicGeometry.isOpenImmersion_snd_of_isPullback`, `AlgebraicGeometry.range_snd_of_isPullback`, `AlgebraicGeometry.reducedComplementMap`, `AlgebraicGeometry.reducedComplementMap_ι`, `AlgebraicGeometry.isPullback_reducedComplementMap`, `AlgebraicGeometry.isIso_reducedComplementMap_iff`: functoriality, pullback stability, and point-set / residue-field isomorphism criterion on reduced complements.
- `AlgebraicGeometry.IsElementaryDistinguishedSquare`, `AlgebraicGeometry.isElementaryDistinguishedSquare_iff_bijOn`, `AlgebraicGeometry.isNisnevichCovering_of_isElementaryDistinguishedSquare`, `AlgebraicGeometry.isElementaryDistinguishedSquare_of_isOpenImmersion`, `AlgebraicGeometry.SmoothOver.IsElementaryDistinguishedSquare`, `AlgebraicGeometry.SmoothOver.isNisnevichCovering_of_distinguishedSquare`: elementary distinguished squares in `Scheme.{u}` and `SmoothOver S`.

**Literature-linked results**

- *theorem, exact match* — Proves pullback stability of reduced-complement maps, the point-bijection and residue-field isomorphism criterion, and that every elementary distinguished square forms a Nisnevich covering. (14 declarations; Morel & Voevodsky 1999; Nisnevich 1989)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Nisnevich 1989](https://doi.org/10.1007/978-94-009-2399-7_11), *The Completely Decomposed Topology on Schemes and Associated Descent Spectral Sequences in Algebraic K-Theory*


### Mayer--Vietoris Sheaf Excision on Nisnevich Sites and Witnesses

`PaperLib.AlgebraicGeometry.MotivicHomotopy.NisnevichExcision.SheafExcision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/NisnevichExcision/SheafExcision.lean) · 22 public theorems · 7 definitions · 610 lines

This module proves Morel--Voevodsky Mayer--Vietoris pullback excision $\mathcal{F}(X) \xrightarrow{\sim} \mathcal{F}(U) \times_{\mathcal{F}(W)} \mathcal{F}(V)$ for Nisnevich sheaves of types on the big Nisnevich site `Scheme.{u}`, the smooth Nisnevich site `SmoothOver S`, and the small Nisnevich site `B.Etale`, together with explicit excision equivalences and domain-authentic positive and negative witnesses over `ℚ` and `ℙ¹_R`.

**Main declarations**

- `AlgebraicGeometry.isPullback_sheaf_of_isElementaryDistinguishedSquare`, `AlgebraicGeometry.sheafExcisionEquiv`: Mayer--Vietoris excision on the big Nisnevich site.
- `AlgebraicGeometry.SmoothOver.isPullback_sheaf_of_isElementaryDistinguishedSquare`, `AlgebraicGeometry.SmoothOver.sheafExcisionEquiv`: Mayer--Vietoris excision on the smooth Nisnevich site $(\mathrm{Sm}_S)_{\mathrm{Nis}}$.
- `AlgebraicGeometry.Scheme.isPullback_smallNisnevich_sheaf_of_distinguishedSquare`, `AlgebraicGeometry.Scheme.smallNisnevichSheafExcisionEquiv`: Mayer--Vietoris excision on the small Nisnevich site $B_{\mathrm{Nis}}$.
- `AlgebraicGeometry.isElementaryDistinguishedSquare_projectiveLineCharts`, `AlgebraicGeometry.RatQuadraticEtaleRing`, `AlgebraicGeometry.ratQuadraticEtaleHom`, `AlgebraicGeometry.not_exists_field_lift_ratQuadraticEtaleHom`, `AlgebraicGeometry.not_isNisnevichCovering_ratQuadraticEtaleHom`, `AlgebraicGeometry.SmoothOver.not_isNisnevichCovering_ratQuadraticEtale`, `AlgebraicGeometry.not_isElementaryDistinguishedSquare_ratQuadraticEtaleHom`: positive and negative witnesses over $\mathbb{P}^1_R$ and $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Proves Morel–Voevodsky Mayer–Vietoris pullback excision for Nisnevich sheaves across elementary distinguished squares, the standard P1 chart distinguished square, and quadratic étale non-covering witnesses over Q. (22 declarations; Morel & Voevodsky 1999; Nisnevich 1989)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Nisnevich 1989](https://doi.org/10.1007/978-94-009-2399-7_11), *The Completely Decomposed Topology on Schemes and Associated Descent Spectral Sequences in Algebraic K-Theory*


### Field-Point Lifting and the Smooth Nisnevich Site $\mathrm{Sm}_S$

`PaperLib.AlgebraicGeometry.MotivicHomotopy.NisnevichExcision.SmoothSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/NisnevichExcision/SmoothSite.lean) · 24 public theorems · 22 definitions · 567 lines

This module establishes the field-point lifting criterion for Nisnevich coverings of schemes, develops the category $\mathrm{Sm}_S$ of smooth separated schemes of finite type over a base scheme $S$ together with standard smooth objects and smooth-base-change pullbacks, and constructs the subcanonical smooth Nisnevich Grothendieck topology $\tau_{\mathrm{Nis}}$ on $\mathrm{Sm}_S$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.Scheme.isNisnevichCovering_iff_forall_field_lift`: field-point lifting characterization of Nisnevich coverings on `Scheme.{u}`.
- `AlgebraicGeometry.isSmoothSepFiniteType`, `AlgebraicGeometry.SmoothOver`, `AlgebraicGeometry.SmoothOver.forget`, `AlgebraicGeometry.SmoothOver.forgetToScheme`, `AlgebraicGeometry.SmoothOver.base`, `AlgebraicGeometry.SmoothOver.affineSpace`, `AlgebraicGeometry.SmoothOver.affineLine`, `AlgebraicGeometry.SmoothOver.multiplicativeGroup`, `AlgebraicGeometry.SmoothOver.openSubscheme`, `AlgebraicGeometry.SmoothOver.projectiveLineOverRing`, `AlgebraicGeometry.SmoothOver.projectiveLine`: the category $\mathrm{Sm}_S$ and standard objects.
- `AlgebraicGeometry.SmoothOver.IsNisnevichCovering`, `AlgebraicGeometry.SmoothOver.isNisnevichCovering_iff_forall_field_lift`, `AlgebraicGeometry.SmoothOver.smoothNisnevichPrecoverage`, `AlgebraicGeometry.SmoothOver.smoothNisnevichTopology`, `AlgebraicGeometry.SmoothOver.ofArrows_mem_smoothNisnevichTopology_iff`, `AlgebraicGeometry.SmoothOver.mem_smoothNisnevichTopology_iff`: smooth Nisnevich coverings and Grothendieck topology on $\mathrm{Sm}_S$.

**Literature-linked results**

- *theorem, exact match* — Proves the field-point lifting criterion for Nisnevich coverings, pullback stability of smooth Nisnevich coverings, and subcanonicity of the smooth Nisnevich site. (24 declarations; Morel & Voevodsky 1999; Nisnevich 1989)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Nisnevich 1989](https://doi.org/10.1007/978-94-009-2399-7_11), *The Completely Decomposed Topology on Schemes and Associated Descent Spectral Sequences in Algebraic K-Theory*


### Nisnevich Gluing, Codimension-One Extension, and Morel's Conjecture

`PaperLib.AlgebraicGeometry.MotivicHomotopy.NisnevichGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/NisnevichGluing.lean) · 16 public theorems · 2 definitions · 1,236 lines

Flags: states conjecture(s)

This module defines the Nisnevich gluing property `HasNisnevichGluing` on `SmoothOver S`, proves the codimension-one extension and stabilization theorems for Nisnevich sheaves that are homotopy invariant in one variable (including Choudhury's gluing theorem and the comparison with $\mathcal{L}(F)$), and states Morel's $\mathbb{A}^1$-invariance conjecture together with positive and negative examples over $\mathbb{Q}$.

**Main declarations**

- `AlgebraicGeometry.SmoothOver.HasNisnevichGluing`: Nisnevich excision surjectivity for presheaves on `SmoothOver S`.
- `AlgebraicGeometry.SmoothOver.surjective_toChainSheaf_stalkSections_of_dim_one`, `surjective_toChainSheaf_of_dim_le_one`: codimension-one and dimension-$\le 1$ surjectivity of $G \to \mathcal{S}(G)$.
- `AlgebraicGeometry.SmoothOver.isHomotopyInvariantInOneVariable_chainSheaf`, `bijective_toA1LimitSheaf_genericSections`, `bijective_toA1LimitSheaf_genericA1Sections`: preservation of one-variable homotopy invariance under $\mathcal{S}$ and generic comparison for $\mathcal{L}(G)$.
- `AlgebraicGeometry.SmoothOver.isHomotopyInvariantInOneVariable_sheafify_of_hasNisnevichGluing`, `bijective_toA1LimitSheaf_sheafify_genericSections`, `bijective_toA1LimitSheaf_sheafify_genericA1Sections`: Choudhury's Nisnevich gluing theorem and comparison for $\mathbb{A}^1$-invariant presheaves.
- `AlgebraicGeometry.SmoothOver.MorelA1InvarianceConjecture`, `isIso_toChainSheaf_sheafify_of_morelA1InvarianceConjecture`: `Prop`-valued statement of Morel's $\mathbb{A}^1$-invariance conjecture and its chain-sheaf consequence, together with positive and negative examples over $\mathbb{Q}$.

**Literature-linked results**

- *conjecture, exact match* — Formulates Morel's A1-invariance conjecture over a base scheme S, asserting that Nisnevich sheafification preserves A1-invariance for presheaves on SmoothOver S satisfying Nisnevich gluing. (1 declaration; Morel 2012; Balwe, Hogadi & Sawant 2015; Morel & Voevodsky 1999)
- *theorem, close match* — Proves codimension-one extension and dimension-at-most-one surjectivity of chain sheaves, preservation of one-variable homotopy invariance under Nisnevich sheafification with gluing, and conditional/unconditional witnesses over Q. (16 declarations; Balwe, Hogadi & Sawant 2015; Morel 2012; Morel & Voevodsky 1999)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Balwe, Hogadi & Sawant 2015](https://doi.org/10.1016/j.aim.2015.07.003), *A1-connected components of schemes*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*


### One-Variable Homotopy Invariance and Chain-Sheaf Stabilization

`PaperLib.AlgebraicGeometry.MotivicHomotopy.OneVariableHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/OneVariableHomotopy.lean) · 45 public theorems · 24 definitions · 1,143 lines

This module develops filtered colimit sections over function fields and stalks, one-variable homotopy invariance for presheaves on `SmoothOver S`, the generic splitting and sheafification comparison lemmas, finite Nisnevich subcoverings over Noetherian bases, and Balwe–Hogadi–Sawant's theorem that the $\mathbb{A}^1$-chain limit sheaf $\mathcal{L}(F)$ is $\mathbb{A}^1$-invariant.

**Main declarations**

- `AlgebraicGeometry.SmoothOver.openObj`, `openι`, `openHom`, `openA1Hom`, `NonemptyOpen`, `OpenNhds`, `genericSections`, `genericA1Sections`, `stalkSections`: open-subscheme helpers and filtered colimit sections over $k(X)$, $\mathbb{A}^1_{k(X)}$, and $\mathrm{Spec}\,\mathcal{O}_{X, x}$.
- `AlgebraicGeometry.SmoothOver.IsHomotopyInvariantInOneVariable`: a presheaf `G` on `Sm_S` is homotopy invariant in one variable if $G(k(X)) \to G(\mathbb{A}^1_{k(X)})$ is bijective for every smooth integral $X \in \mathrm{Sm}_S$.
- `AlgebraicGeometry.SmoothOver.exists_open_section_of_residueFieldIso`, `bijective_genericSectionsMap_toSheafify`, `bijective_toChainSheaf_genericSections`: generic splitting and bijectivity of $G(k(X)) \to \mathcal{S}(G)(k(X))$ for one-variable homotopy invariant Nisnevich sheaves.
- `AlgebraicGeometry.SmoothOver.exists_finset_isNisnevichCovering`, `isSheaf_colimit_presheaf_of_isFiltered`, `createsColimitChainSheafDiagram`, `exists_chainSheafIter_of_a1LimitSheaf`, `chainSheafIterToA1Limit_eq_iff`: finite Nisnevich subcoverings and sequential colimits of Nisnevich sheaves over Noetherian bases.
- `AlgebraicGeometry.SmoothOver.isA1Invariant_a1LimitSheaf`: Balwe–Hogadi–Sawant Theorem 2.13, showing $\mathcal{L}(F)$ is $\mathbb{A}^1$-invariant for every Nisnevich sheaf `F` over a Noetherian base.

**Literature-linked results**

- *theorem, exact match* — Proves generic splitting for residue-field isomorphisms, finite Nisnevich subcoverings over Noetherian bases, filtered colimit preservation of Nisnevich sheaves, and Balwe–Hogadi–Sawant's theorem that L(F) is A1-invariant. (45 declarations; Balwe, Hogadi & Sawant 2015; Morel & Voevodsky 1999)

**Sources**: [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Balwe, Hogadi & Sawant 2015](https://doi.org/10.1016/j.aim.2015.07.003), *A1-connected components of schemes*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*


### Smooth-Closed Graph Factorizations, Split Tori, and Affine Parameter Operators

`PaperLib.AlgebraicGeometry.MotivicHomotopy.SmoothMorphismFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicHomotopy/SmoothMorphismFactorization.lean) · 58 public theorems · 28 definitions · 992 lines

This module develops reusable categorical and geometric infrastructure on the category `AlgebraicGeometry.SmoothOver S` of smooth, separated, finite-type (hence finitely presented) schemes over an arbitrary base scheme `S : Scheme.{u}`, together with coordinate hyperplane inclusions and monomial confluences on relative affine spaces `𝔸(ULift.{u} (Fin n); S)`.

**Main declarations**

- `AlgebraicGeometry.SmoothOver.isSmoothMorphism`, `AlgebraicGeometry.SmoothOver.SmoothSubcat`, `AlgebraicGeometry.SmoothOver.isClosedImmersionMorphism`, `AlgebraicGeometry.SmoothOver.ClosedImmersionSubcat`: wide subcategories of smooth morphisms and closed immersions on `SmoothOver S`.
- `AlgebraicGeometry.SmoothOver.isPullback_prod`, `AlgebraicGeometry.SmoothOver.isSmoothMorphism_prod_fst`, `AlgebraicGeometry.SmoothOver.isSmoothMorphism_prod_snd`: fiber-product realization and smoothness of binary projections in `SmoothOver S`.
- `AlgebraicGeometry.SmoothOver.graphImmersion`, `AlgebraicGeometry.SmoothOver.graphProjection`, `AlgebraicGeometry.SmoothOver.isClosedImmersionMorphism_graphImmersion`, `AlgebraicGeometry.SmoothOver.exists_closedImmersion_smooth_factorization`: canonical graph factorization in `SmoothOver S`.
- `AlgebraicGeometry.AffineSpace.finCoord`, `AlgebraicGeometry.AffineSpace.torusProductSection`, `AlgebraicGeometry.AffineSpace.panelInclusion`, `AlgebraicGeometry.AffineSpace.panelRetraction`, `AlgebraicGeometry.AffineSpace.isClosedImmersion_panelInclusion`, `AlgebraicGeometry.AffineSpace.confluenceMap`, `AlgebraicGeometry.AffineSpace.preimage_basicOpen_finCoord_confluenceMap`, `AlgebraicGeometry.AffineSpace.preimage_torusBasicOpen_confluenceMap`: affine coordinate panels, split closed-immersion proof, and confluence pullback formulas.
- `AlgebraicGeometry.SmoothOver.affineFinSpace`, `AlgebraicGeometry.SmoothOver.torus`, `AlgebraicGeometry.SmoothOver.torusPerm`, `AlgebraicGeometry.SmoothOver.torusTwist`, `AlgebraicGeometry.SmoothOver.torusTwistProj`, `AlgebraicGeometry.SmoothOver.torusTwistMap`, `AlgebraicGeometry.SmoothOver.torusTwistPerm`: split tori and equivariant twists in `SmoothOver S`.

**Literature-linked results**

- *theorem, close match* — Proves closed-immersion/retraction laws for affine panels, torus preimage identities under monomial confluences, canonical closed-immersion-followed-by-smooth graph factorization in SmoothOver S, and torus permutation functoriality. (58 declarations; Hoyois 2016; Morel & Voevodsky 1999; Fulton 1998)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Morel 2012](https://doi.org/10.1007/978-3-642-29514-0), *A1-Algebraic Topology over a Field*; [Hoyois 2016](https://doi.org/10.1016/j.aim.2016.09.031), *The six operations in equivariant motivic homotopy theory*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*


