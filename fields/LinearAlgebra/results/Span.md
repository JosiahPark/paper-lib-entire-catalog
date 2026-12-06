# Span

Area `PaperLib.LinearAlgebra.Span` of DeepMind's PaperLib: 3 modules, 117 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChevalleyCoordWeightInterop/ChevalleyCoordinateWeightLatticeSpanBridge` | 56 | Coordinate Weights, Frobenius Sublattices, and Affine Weyl Span Bridges |
| `DynkinComponentSpanInterop/ComponentSpanBridge` | 24 | ADE Dynkin Component Rank Additivity, Weight-Lattice Bridges, and Euclidean Span Characterizations |
| `SteinitzGrassmann/GrassmannModularFlag` | 37 | Steinitz Exchange, Dedekind Modular Quotients, Codimension, Flags, and Linear Matroids |

### Coordinate Weights, Frobenius Sublattices, and Affine Weyl Span Bridges

`PaperLib.LinearAlgebra.Span.ChevalleyCoordWeightInterop.ChevalleyCoordinateWeightLatticeSpanBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Span/ChevalleyCoordWeightInterop/ChevalleyCoordinateWeightLatticeSpanBridge.lean) · 56 public theorems · 4 definitions · 1,251 lines

This module bridges the coordinate-weight span of a Chevalley datum `D` (`D.coordinateWeight`), its weight lattice `D.weightLattice` under `D.weightLatticeEmbedding`, the `p ^ k`-scaled Frobenius weight sublattices `frobeniusWeightSublattice D p k` (equal to pointwise `ℤ`-scaling `((p ^ k : ℕ) : ℤ) • D.weightLattice` rather than additive `nsmul`), the Weyl-group action on weight and Frobenius sublattices, and integral span invariance under the linear part `AffineWeyl.reflA n 0` of the affine Weyl action on `Fin (n + 1) → ℝ`.

**Main definitions**

- `RepresentationTheory.ChevalleyAffineWeylInterop.coordinateWeightLinearEquivWeightLattice`: the `ℤ`-linear equivalence `(Fin t.rank → ℤ) ≃ₗ[ℤ] D.weightLattice` sending `D.coordinateWeight j` to `⟨D.weight j, D.weight_mem_weightLattice j⟩`.
- `RepresentationTheory.ChevalleyAffineWeylInterop.frobeniusWeightSublattice`: the `p ^ k`-scaled integral sublattice spanned by `(p ^ k : ℕ) • D.weight j`.

**Main results**

- `coordinateWeight_span_eq_weightLattice_simp`, `rootSpan_le_weightLattice`, `coordinateRoot_span_le_coordinateWeight_span`, and weight-lattice inclusion transport along `D.weightLatticeInclusion E h`.
- `frobenius_weightLattice_pScaling_simp`, `frobeniusWeightSublattice_eq_map_coordinateWeight`, divisibility and exponent laws (`frobeniusWeightSublattice_le_of_dvd`, `frobeniusWeightSublattice_zero`, `frobeniusWeightSublattice_add`), torus-annihilator and character-map bridges for `D.frobenius`, `D.fullWeightTorusRestriction`, and iterated powers `(D.frobenius p k A) ^ m`.
- `weylGroup_smul_mem_weightLattice`, `map_weightHom_weightLattice_eq`, `map_weightHom_frobeniusWeightSublattice_eq`, `span_weylOrbit_weight_eq_weightLattice`, `affineWeyl_span_image_reflA_intSpan`, `affineWeyl_span_image_reflA_pScaling_intSpan`, `affineWeyl_span_applyWordA_mem_pScaling_intSpan`, and `affineWeyl_span_rationalDescent_reflA`.
- `typeA2AffineWeyl_frobenius_witness` and `typeA2AffineWeyl_geck_inclusion_witness`: concrete rank-2 witnesses for `DynkinType.A 2` over `Polynomial (ZMod 3)`, `ZMod 3`, `ZMod 7`, a non-reduced characteristic-3 quotient ring, `AffineWeyl.reflA 2` on `Fin 3 → ℝ`, and `geckChevalleyDatum`.

**Literature-linked results**

- *theorem, close match* — Establishes inclusion of the root lattice inside the weight lattice and affine Weyl span invariance on Frobenius-scaled lattices. (2 declarations; Bourbaki 2002; Jantzen 2007; Geck 2017)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Geck 2017](https://doi.org/10.1090/proc/13600), *On the construction of semisimple Lie algebras and Chevalley groups*


### ADE Dynkin Component Rank Additivity, Weight-Lattice Bridges, and Euclidean Span Characterizations

`PaperLib.LinearAlgebra.Span.DynkinComponentSpanInterop.ComponentSpanBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Span/DynkinComponentSpanInterop/ComponentSpanBridge.lean) · 24 public theorems · 10 definitions · 700 lines

This module connects list-indexed ADE component root lattices (`TauCeti.DynkinType.Component` and `TauCeti.DynkinType.componentSumLattice`) with crystallographic weight-lattice bases (`RootPairing.Base.weightLatticeBasis`) and the canonical Euclidean root-lattice embeddings (`Euclidean.rootLatticeA`, `typeARealEmbed`, `checkerboardRealEmbed`, and `checkerboardRealSubmodule`), all under standard Lean axioms.

**Main declarations**

- ### Section 1: ADE Component Rank and Weight-Lattice Basis Bridges
- `LinearAlgebra.ADERootWeightLatticeInterop.dynkinComponent_rank_eq_finrank`: `Module.finrank ℤ c.rootLattice = c.rank` for every ADE component `c`.
- `LinearAlgebra.ADERootWeightLatticeInterop.dynkinComponent_rank_eq_weightLattice_finrank`: equality between `c.rank`, `Module.finrank ℤ c.rootLattice`, and `Module.finrank ℤ (c.1.rationalRootSystem c.2.1).weightLattice`.
- `LinearAlgebra.ADERootWeightLatticeInterop.component_weightLatticeBasis_rank_bridge`: identifies both `Module.finrank ℤ c.rootLattice` and `Module.finrank ℤ (c.1.rationalRootSystem c.2.1).weightLattice` with the simple-coroot support cardinality `Fintype.card (c.1.rationalBase c.2.1).support` via `RootPairing.Base.weightLatticeBasis`.
- `LinearAlgebra.ADERootWeightLatticeInterop.componentList_weightLattice_finrank_sum`: sum of component rational-root-system weight-lattice ranks equals `Module.finrank ℤ (TauCeti.DynkinType.componentSumLattice l)`.
- ### Section 2: Orthogonal Direct-Sum Rank Additivity Across Finite Lists of ADE Components
- `LinearAlgebra.ADERootWeightLatticeInterop.componentListRank` and its `def`/`nil`/`cons`/`append` identities.
- `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumAmbient`, `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumLattice`: exact rank `componentListRank l` for both `componentSumAmbient l` and `componentSumLattice l`.
- `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumLattice_nil`, `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumLattice_cons`, `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumLattice_append`, `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumLattice_eq_of_componentIsometry`: additivity of integral lattice rank under list concatenation and invariance under componentwise isometries.
- `LinearAlgebra.ADERootWeightLatticeInterop.componentSumSingletonIsometry`, `LinearAlgebra.ADERootWeightLatticeInterop.componentSumAppendIsometry`, `LinearAlgebra.ADERootWeightLatticeInterop.componentSumReindexIsometry`, `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumLattice_of_equiv`, `LinearAlgebra.ADERootWeightLatticeInterop.finrank_componentSumLattice_reverse`: canonical orthogonal-sum and permutation-reindexing isometries for component lists (proved via an internal `TauCeti.IntegralLattice.pi` product-lattice bridge).
- ### Section 3: Euclidean Simple-Root `ℤ`-Span Bridges and Sharpness Witnesses
- `LinearAlgebra.ADERootWeightLatticeInterop.typeARealEmbed_simpleRootBasis_apply`, `LinearAlgebra.ADERootWeightLatticeInterop.typeASimpleRootBasis_zeroSumHyperplane_span`: transports `typeASimpleRootBasis n` along `typeARealEmbed n` onto `Euclidean.rootLatticeASimpleRoot n`, recovering the `ℝ`-span `⊤` and exact integer zero-sum `ℤ`-span characterization inside `EuclideanSpace.zeroSumHyperplane (n + 1)`.
- `LinearAlgebra.ADERootWeightLatticeInterop.inner_checkerboardRealEmbed_simpleRoot`, `LinearAlgebra.ADERootWeightLatticeInterop.checkerboardSimpleRootBasis_euclidean_span`: Cartan-matrix Gram identity, `ℝ`-span `⊤`, and exact even-sum integer `ℤ`-span characterization for `checkerboardSimpleRootBasis n hn` under `checkerboardRealEmbed n`.
- `LinearAlgebra.ADERootWeightLatticeInterop.adeComponentList_A2_D4_E8_rank_witness`, `LinearAlgebra.ADERootWeightLatticeInterop.zeroSumHalfWitness`, `LinearAlgebra.ADERootWeightLatticeInterop.coe_zeroSumHalfWitness_apply`, `LinearAlgebra.ADERootWeightLatticeInterop.zeroSumHyperplane_non_integral_witness`, `LinearAlgebra.ADERootWeightLatticeInterop.typeD_odd_sum_non_span_witness`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Identifies ADE Dynkin component ranks with weight-lattice Z-ranks and characterizes Euclidean root-lattice spans for types A_n (zero-sum hyperplane) and D_n (even-coordinate-sum lattice). (3 declarations; Bourbaki 2002; Humphreys 1972)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Carter 2005](https://doi.org/10.1017/cbo9780511614910), *Lie Algebras of Finite and Affine Type*


### Steinitz Exchange, Dedekind Modular Quotients, Codimension, Flags, and Linear Matroids

`PaperLib.LinearAlgebra.Span.SteinitzGrassmann.GrassmannModularFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Span/SteinitzGrassmann/GrassmannModularFlag.lean) · 37 public theorems · 6 definitions · 1,008 lines

This module develops foundational results on linear span, subspace lattices, quotient isomorphisms, subspace codimension, strict submodule flags, and finitary exchange matroids over modules and vector spaces, proved unconditionally under standard Lean axioms:

1. **Steinitz Exchange**: Span invariance under single-step exchange (`PaperLib.LinearAlgebra.Span.steinitzExchange_span_eq`, `PaperLib.LinearAlgebra.Span.steinitzExchange_finset_insert_eq`) and iterated finite Steinitz exchange (`PaperLib.LinearAlgebra.Span.steinitzExchange_finset_card_le`, `PaperLib.LinearAlgebra.Span.steinitzExchange_finset_replacement`, `PaperLib.LinearAlgebra.Span.steinitzExchange_finset_eq_of_card_eq`) for finite linearly independent subsets inside the span of finite generating subsets over a `DivisionRing`, together with a `ℤ`-module counterexample (`PaperLib.LinearAlgebra.Span.steinitzExchange_fails_int_module`) showing Steinitz exchange fails over non-division rings.
2. **Disjoint Grassmann Dimension & Dedekind Modular Quotients**: Disjoint subspace dimension additivity (`PaperLib.LinearAlgebra.Span.grassmann_finrank_sup_of_disjoint`) and the Second Isomorphism / Dedekind modular quotient linear equivalences over arbitrary rings (`PaperLib.LinearAlgebra.Span.submoduleSecondIsomorphismLinearEquiv`, `PaperLib.LinearAlgebra.Span.dedekindModularIso`, `PaperLib.LinearAlgebra.Span.dedekindModularChainIso`).
3. **Subspace Codimension & Subadditivity**: Codimension `PaperLib.LinearAlgebra.Span.submoduleCodim`, rank–codimension complementarity, antitonicity, Grassmann codimension identity, binary subadditivity (`PaperLib.LinearAlgebra.Span.submoduleCodim_inf_le_add`), and iterated finite intersection subadditivity (`PaperLib.LinearAlgebra.Span.submoduleCodim_finset_inf_le_sum`).
4. **Strict Subspace Flags**: Index lower bounds and length bounds on strictly increasing chains of subspaces (`PaperLib.LinearAlgebra.Span.strictMono_flag_finrank_ge`, `PaperLib.LinearAlgebra.Span.strictMono_flag_length_le_finrank`).
5. **Finitary Span Closure & Linear Matroids**: The algebraic closure operator `PaperLib.LinearAlgebra.Span.spanClosureOperator` over any `Semiring`, the canonical finitary linear matroid `PaperLib.LinearAlgebra.Span.spanMatroid` over any `DivisionRing` via `IndepMatroid.ofFinitaryCardAugment`, identification of matroid closure with `spanClosureOperator` and basis exchange (`PaperLib.LinearAlgebra.Span.spanClosure_finitaryExchangeMatroid`), and minimal spanning vs. maximal independent duality (`PaperLib.LinearAlgebra.Span.minimalSpanning_iff_isBase`, `PaperLib.LinearAlgebra.Span.maximalIndependent_iff_isBase`, `PaperLib.LinearAlgebra.Span.minimalSpanning_iff_maximalIndependent`).

**Main definitions**

- `PaperLib.LinearAlgebra.Span.submoduleSecondIsomorphismLinearEquiv`: canonical `R`-linear equivalence `(U ⊔ V) ⧸ comap (U ⊔ V).subtype U ≃ₗ[R] V ⧸ comap V.subtype (U ⊓ V)`.
- `PaperLib.LinearAlgebra.Span.dedekindModularIso`: Dedekind modular quotient equivalence `(U ⊔ V) ⧸ comap (U ⊔ V).subtype U ≃ₗ[R] V ⧸ comap V.subtype U`.
- `PaperLib.LinearAlgebra.Span.dedekindModularChainIso`: chain modular equivalence `((U ⊔ V) ⊓ W) ⧸ comap _ U ≃ₗ[R] (V ⊓ W) ⧸ comap _ (U ⊓ V)` when `U ≤ W`.
- `PaperLib.LinearAlgebra.Span.submoduleCodim`: codimension `Module.finrank K (V ⧸ U)` of a subspace `U ≤ V`.
- `PaperLib.LinearAlgebra.Span.spanClosureOperator`: linear span `ClosureOperator (Set M)` over any `Semiring R`.
- `PaperLib.LinearAlgebra.Span.spanMatroid`: canonical finitary linear `Matroid V` over any `DivisionRing K`.

**Main results**

- `PaperLib.LinearAlgebra.Span.steinitzExchange_span_eq`, `PaperLib.LinearAlgebra.Span.steinitzExchange_finset_insert_eq`: span invariance under single-step Steinitz exchange.
- `PaperLib.LinearAlgebra.Span.steinitzExchange_finset_card_le`, `PaperLib.LinearAlgebra.Span.steinitzExchange_finset_replacement`, `PaperLib.LinearAlgebra.Span.steinitzExchange_finset_eq_of_card_eq`: iterated finite Steinitz cardinality bound, basis-completion replacement, and equal-cardinality spanning criterion.
- `PaperLib.LinearAlgebra.Span.grassmann_finrank_sup_of_disjoint`, `PaperLib.LinearAlgebra.Span.submoduleSecondIsomorphismLinearEquiv_apply_inclusion`, `PaperLib.LinearAlgebra.Span.dedekindModularIso_apply_inclusion`: disjoint Grassmann additivity and inclusion evaluation formulas.
- `PaperLib.LinearAlgebra.Span.finrank_add_submoduleCodim`, `PaperLib.LinearAlgebra.Span.submoduleCodim_sup_add_inf`, `PaperLib.LinearAlgebra.Span.submoduleCodim_inf_le_add`, `PaperLib.LinearAlgebra.Span.submoduleCodim_finset_inf_le_sum`: codimension complementarity, Grassmann codimension identity, and binary and iterated subadditivity.
- `PaperLib.LinearAlgebra.Span.strictMono_flag_finrank_ge`, `PaperLib.LinearAlgebra.Span.strictMono_flag_length_le_finrank`: length bound `n ≤ finrank K V` on strictly increasing chains of `n + 1` subspaces.
- `PaperLib.LinearAlgebra.Span.spanClosureOperator_finitary`, `PaperLib.LinearAlgebra.Span.spanClosureOperator_exchange`, `PaperLib.LinearAlgebra.Span.spanMatroid_closure_eq`, `PaperLib.LinearAlgebra.Span.spanClosure_finitaryExchangeMatroid`, `PaperLib.LinearAlgebra.Span.minimalSpanning_iff_isBase`, `PaperLib.LinearAlgebra.Span.maximalIndependent_iff_isBase`, `PaperLib.LinearAlgebra.Span.minimalSpanning_iff_maximalIndependent`: finitary exchange closure operator and minimal-spanning / maximal-independent matroid duality.
- `PaperLib.LinearAlgebra.Span.steinitzExchange_fails_int_module`: failure of Steinitz exchange over the `ℤ`-module `ℤ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*


