# Complement Polyhedral Product

Area `PaperLib.Topology.ComplementPolyhedralProduct` of DeepMind's PaperLib: 6 modules, 364 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexanderDual` | 82 | Combinatorial Alexander Duality on Set Ideals and Simplicial Complexes |
| `Asphericity` | 25 | Asphericity of Polyhedral Products and Aspherical CW Pairs |
| `Basic` | 92 | Polyhedral Products, Complement Polyhedral Products, and Point-Set Topology |
| `Duality` | 54 | Complement--Alexander Duality and Coordinate Subspace Complements |
| `Functoriality` | 53 | Functoriality and Pair Homotopy Invariance of Polyhedral and Complement Polyhedral Products |
| `JoinProduct` | 58 | Join, Cojoin, and Cone Product Decompositions |

### Combinatorial Alexander Duality on Set Ideals and Simplicial Complexes

`PaperLib.Topology.ComplementPolyhedralProduct.AlexanderDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplementPolyhedralProduct/AlexanderDual.lean) · 82 public theorems · 8 definitions · 788 lines

This module develops combinatorial Alexander duality on downward-closed subset families `LowerSet (Set ι)` over arbitrary index types `ι` and on simplicial complexes (`PreAbstractSimplicialComplex ι` and `AbstractSimplicialComplex ι`).

**Main declarations**

- `LowerSet.alexanderDual`, `LowerSet.alexanderDualOrderIso`: combinatorial Alexander dual on `LowerSet (Set ι)` and bundled order isomorphism `LowerSet (Set ι) ≃o (LowerSet (Set ι))ᵒᵈ`.
- `LowerSet.sumJoin`, `LowerSet.sumCojoin`, `LowerSet.alexanderDual_sumJoin`, `LowerSet.alexanderDual_sumCojoin`, `LowerSet.alexanderDual_sumJoin_top_right`, `LowerSet.alexanderDual_sumJoin_top_left`: join and cojoin on `Set (α ⊕ β)`, De Morgan Alexander duality, and cone stability.
- `PreAbstractSimplicialComplex.faceIdeal`, `AbstractSimplicialComplex.faceIdeal`, `PreAbstractSimplicialComplex.faceIdeal_join`, `AbstractSimplicialComplex.faceIdeal_join`: the face ideal of a simplicial complex and compatibility with simplicial joins.
- `PreAbstractSimplicialComplex.alexanderDual`, `PreAbstractSimplicialComplex.mem_alexanderDual_compl_iff`, `PreAbstractSimplicialComplex.faceIdeal_alexanderDual`, `PreAbstractSimplicialComplex.alexanderDual_alexanderDual_eq_self_iff`, `PreAbstractSimplicialComplex.mem_faceIdeal_simplexBoundary_univ_iff`, `PreAbstractSimplicialComplex.coe_faceIdeal_simplexBoundary_univ`, `PreAbstractSimplicialComplex.alexanderDual_simplexBoundary_univ`, `AbstractSimplicialComplex.simplexBoundaryUniv`: Alexander dual of a pre-abstract simplicial complex, finite complement criterion, biduality, and full-simplex boundary complex and dual.
- `AbstractSimplicialComplex.mem_faceIdeal_bot_fin_three_iff`, `AbstractSimplicialComplex.alexanderDual_faceIdeal_bot_fin_three`, `AbstractSimplicialComplex.alexanderDual_bot_fin_three`, `AbstractSimplicialComplex.alexanderDual_simplexBoundary_univ_fin_three_ne_self`, `AbstractSimplicialComplex.alexanderDual_faceIdeal_simplexBoundary_univ_fin_three_ne_self`, `AbstractSimplicialComplex.exists_alexanderDual_eq_self_fin_three`, `AbstractSimplicialComplex.exists_alexanderDual_ne_self_fin_three`: self-dual `0`-skeleton and non-self-dual simplex boundary witnesses on `Fin 3`.

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*


### Asphericity of Polyhedral Products and Aspherical CW Pairs

`PaperLib.Topology.ComplementPolyhedralProduct.Asphericity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplementPolyhedralProduct/Asphericity.lean) · 25 public theorems · 6 definitions · 754 lines

For a family of topological pairs $(X_i, B_i)_{i \in \iota}$ and an abstract simplicial complex $K$ on $\iota$, this module formalizes aspherical pairs (`TopologicalSpace.IsAsphericalPair`), coordinate-retraction necessity of factor asphericity, concrete positive and negative pair witnesses on $([-1, 1], \{-1, 1\})$, $([-1, 1], [-1, 1])$, and $(\mathbb{D}^2, \mathbb{S}^1)$, and Davis's flag-asphericity characterization for polyhedral products over finite families of CW pairs (M. W. Davis, *Right-angularity, flag complexes, asphericity*, Geom. Dedicata 159 (2012), 239--262; V. M. Buchstaber and T. E. Panov, *Toric Topology*, Math. Surveys Monogr. 204, Amer. Math. Soc., 2015), completely under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.IsAsphericalPair`: predicate that $X$ is path-connected and aspherical, every path component of $B \subseteq X$ has trivial $\pi_{n+2}(B, b)$, and $B \hookrightarrow X$ injects on $\pi_1$ at all basepoints $b \in B$.
- `TopologicalSpace.isAspherical_factor_of_isAspherical_polyhedralProduct`: coordinate-retract necessity of factor asphericity under standard Lean axioms.
- `TopologicalSpace.isAsphericalPair_unitIntervalBoundary`, `TopologicalSpace.cwComplexUnitIntervalBoundary`, `TopologicalSpace.relCWComplexUnitIntervalBoundary`, `TopologicalSpace.not_exists_homotopyEquiv_unitIntervalBoundary`: $([-1, 1], \{-1, 1\})$ is a nontrivial aspherical CW pair under standard Lean axioms.
- `TopologicalSpace.isAsphericalPair_univ_of_isAspherical`, `TopologicalSpace.exists_not_isFlag_isAspherical_polyhedralProduct_of_homotopyEquiv`: sharpness of non-homotopy-equivalence on $\partial \Delta^2$ over $\mathrm{Fin}\,3$ under standard Lean axioms.
- `TopologicalSpace.not_isAsphericalPair_unitComplexCircle`, `TopologicalSpace.isAspherical_polyhedralProduct_unitComplexCircle_top_fin_one`: $(\mathbb{D}^2, \mathbb{S}^1)$ is not an aspherical pair, yet over the cone $\top$ on $\mathrm{Fin}\,1$ its polyhedral product is aspherical under standard Lean axioms.
- `TopologicalSpace.davis_isAspherical_polyhedralProduct`, `TopologicalSpace.davis_isFlag_of_isAspherical_polyhedralProduct`, `TopologicalSpace.davis_isAspherical_polyhedralProduct_iff_isFlag`, `TopologicalSpace.davis_forall_isAspherical_polyhedralProduct_iff_isFlag`, `TopologicalSpace.isAspherical_realMomentAngleComplex_iff_isFlag`: Davis's sufficiency, necessity, and flag-asphericity equivalence theorems proved under standard Lean axioms.

**Sources**: [Davis 2011](https://doi.org/10.1007/s10711-011-9654-4), *Right-angularity, flag complexes, asphericity*; [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Polyhedral Products, Complement Polyhedral Products, and Point-Set Topology

`PaperLib.Topology.ComplementPolyhedralProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplementPolyhedralProduct/Basic.lean) · 92 public theorems · 7 definitions · 815 lines

Given an index type $\iota$, a family of types $(X_i)_{i \in \iota}$, subsets $A_i \subseteq X_i$, and a lower set $F \in \mathrm{LowerSet}(\mathcal{P}(\iota))$, this module develops the set-theoretic, order-theoretic, and point-set topological API for polyhedral products and complement polyhedral products inside $\prod_{i \in \iota} X_i$:

- Outside-$A$ support `TopologicalSpace.polyhedralSupport` ($\{i \in \iota \mid x_i \notin A_i\}$), elementary face blocks `TopologicalSpace.polyhedralFace` ($\mathrm{Set.pi}\,S^c\,A$), polyhedral products `TopologicalSpace.polyhedralProduct` ($\bigcup_{S \in F} \mathrm{polyhedralFace}\,A\,S$), and complement polyhedral products `TopologicalSpace.complementPolyhedralProduct`.
- Support membership criteria, boundary evaluations, monotonicity/antitonicity in $F$ and $A$, and complete-lattice homomorphism and De Morgan identities for $\sqcup$, $\sqcap$, $\bigsqcup$, and $\bigsqcap$.
- Point-set topology in Tychonoff products $\prod_{i \in \iota} X_i$: closedness, openness, compactness, closure commutation, and density criteria.
- Concrete nontrivial witnesses over $\mathrm{Fin}\,2$: $(\mathbb{R}, \{0\})^{\partial \Delta^1}$ in $\mathbb{R}^2$ and the compact real moment-angle square $([-1, 1], \{-1, 1\})^{\partial \Delta^1}$ in $[-1, 1]^2$.

**Main declarations**

- `TopologicalSpace.polyhedralSupport`, `TopologicalSpace.polyhedralFace`, `TopologicalSpace.polyhedralProduct`, `TopologicalSpace.complementPolyhedralProduct`: core set-theoretic constructions and pointwise support characterizations `TopologicalSpace.mem_polyhedralProduct_iff` and `TopologicalSpace.mem_complementPolyhedralProduct_iff`.
- `TopologicalSpace.polyhedralProduct_iSup`, `TopologicalSpace.polyhedralProduct_iInf`, `TopologicalSpace.complementPolyhedralProduct_iSup`, `TopologicalSpace.complementPolyhedralProduct_iInf`: complete-lattice homomorphism and De Morgan laws in the indexing lower set.
- `TopologicalSpace.isClosed_polyhedralProduct_of_finite`, `TopologicalSpace.isOpen_complementPolyhedralProduct_of_finite`, `TopologicalSpace.isOpen_polyhedralProduct`, `TopologicalSpace.isClosed_complementPolyhedralProduct`, `TopologicalSpace.isCompact_polyhedralProduct_of_finite`, `TopologicalSpace.closure_polyhedralProduct_of_finite`, `TopologicalSpace.dense_polyhedralProduct_of_ne_bot`, `TopologicalSpace.dense_complementPolyhedralProduct_of_ne_top`: point-set topology in product spaces.
- `TopologicalSpace.simplexOneBoundary`, `TopologicalSpace.unitIntervalBoundary`, `TopologicalSpace.realMomentAngleSquare`: concrete nontrivial witnesses over $\mathrm{Fin}\,2$.

**Sources**: [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Engelking 1989, *General Topology*


### Complement--Alexander Duality and Coordinate Subspace Complements

`PaperLib.Topology.ComplementPolyhedralProduct.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplementPolyhedralProduct/Duality.lean) · 54 public theorems · 9 definitions · 559 lines

Given an index type $\iota$, pairs $(X_i, A_i)$ with $A_i \subseteq X_i$, and a lower set $F \in \mathrm{LowerSet}(\mathcal{P}(\iota))$, this module establishes Complement--Alexander Duality, simplicial specializations, missing-face presentations, and coordinate subspace arrangement complements:

**Main declarations**

- `PreAbstractSimplicialComplex.polyhedralProduct`, `AbstractSimplicialComplex.polyhedralProduct`, `PreAbstractSimplicialComplex.complementPolyhedralProduct`, `AbstractSimplicialComplex.complementPolyhedralProduct`: simplicial polyhedral products.
- `TopologicalSpace.complementPolyhedralProduct_eq_polyhedralProduct_alexanderDual`, `TopologicalSpace.polyhedralProduct_eq_complementPolyhedralProduct_alexanderDual`, `TopologicalSpace.complementPolyhedralProductDualHomeomorph`, `PreAbstractSimplicialComplex.complementPolyhedralProduct_eq_polyhedralProduct_alexanderDual`: Complement--Alexander Duality and canonical subspace homeomorphisms.
- `TopologicalSpace.complementPolyhedralProduct_eq_biUnion_notMem`, `TopologicalSpace.polyhedralProduct_eq_biInter_notMem`: missing-face presentations over $T \notin F$.
- `TopologicalSpace.coordSubspace`, `TopologicalSpace.vanishingCoordSubspace`, `TopologicalSpace.compl_biUnion_coordSubspace_eq_polyhedralProduct_alexanderDual`, `TopologicalSpace.compl_biUnion_vanishingCoordSubspace_notMem_eq_punctured`: coordinate subspace arrangements and punctured polyhedral product complements.
- `TopologicalSpace.simplexOneBoundary_eq_faceIdeal_simplexBoundary`, `TopologicalSpace.alexanderDual_simplexOneBoundary`, `TopologicalSpace.complement_realMomentAngleSquare_eq_dual`: dual witnesses on $\mathrm{Fin}\,2$.

**Sources**: [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*; [Bahri, Bendersky, Cohen & Gitler 2015](https://doi.org/10.4310/hha.2015.v17.n2.a8), *Operations on polyhedral products and a new topological construction of infinite families of toric manifolds*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*


### Functoriality and Pair Homotopy Invariance of Polyhedral and Complement Polyhedral Products

`PaperLib.Topology.ComplementPolyhedralProduct.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplementPolyhedralProduct/Functoriality.lean) · 53 public theorems · 14 definitions · 898 lines

Given an index type $\iota$, a lower set $F \in \mathrm{LowerSet}(\mathcal{P}(\iota))$, and coordinatewise families of pairs $(X_i, A_i)$ and $(Y_i, B_i)$, this module develops the set-theoretic, continuous, homeomorphic, and pair-homotopy functoriality of polyhedral products $\mathcal{Z}_F(\underline{X}, \underline{A})$ and complement polyhedral products $\mathcal{U}_F(\underline{X}, \underline{A})$:

- Coordinatewise maps $f_i : X_i \to Y_i$ satisfying $f_i(A_i) \subseteq B_i$ restrict to maps `TopologicalSpace.polyhedralProductFun` and bundled continuous maps `TopologicalSpace.polyhedralProductMap`, preserving identities and compositions.
- Coordinatewise maps satisfy $f_i(X_i \setminus A_i) \subseteq Y_i \setminus B_i$ if and only if $f_i^{-1}(B_i) \subseteq A_i$ (`TopologicalSpace.mapsTo_compl_iff_preimage_subset`). Under this condition they restrict to `TopologicalSpace.complementPolyhedralProductFun` and `TopologicalSpace.complementPolyhedralProductMap`, agreeing pointwise with `TopologicalSpace.polyhedralProductMap` on $F^\vee$ and complementary pairs (`TopologicalSpace.coe_complementPolyhedralProductMap_eq_dual`).
- Coordinatewise pair homeomorphisms $e_i : X_i \simeq_{\mathrm{t}} Y_i$ with $e_i(A_i) = B_i$ induce homeomorphisms `TopologicalSpace.polyhedralProductHomeomorph` and `TopologicalSpace.complementPolyhedralProductHomeomorph`.
- Coordinatewise pair homotopies and pair homotopy equivalences induce homotopies and bundled homotopy equivalences `TopologicalSpace.polyhedralProductHomotopyEquiv` and `TopologicalSpace.complementPolyhedralProductHomotopyEquiv`. Multiplying each coordinate pair $(X_i, A_i)$ by a contractible space $W_i$ preserves the homotopy types of both constructions (`TopologicalSpace.polyhedralProductProdContractibleHomotopyEquiv` and `TopologicalSpace.complementPolyhedralProductProdContractibleHomotopyEquiv`), witnessed nontrivially on $\mathrm{Fin}\,2$ with $X_i = W_i = \mathbb{R}$.

**Main declarations**

- `TopologicalSpace.polyhedralProductFun`, `TopologicalSpace.polyhedralProductMap`: set-theoretic and continuous functoriality of polyhedral products under $f_i(A_i) \subseteq B_i$.
- `TopologicalSpace.mapsTo_compl_iff_preimage_subset`, `TopologicalSpace.complementPolyhedralProductFun`, `TopologicalSpace.complementPolyhedralProductMap`, `TopologicalSpace.coe_complementPolyhedralProductMap_eq_dual`: preimage functoriality of complement polyhedral products and agreement with combinatorial Alexander duality.
- `TopologicalSpace.polyhedralProductHomeomorph`, `TopologicalSpace.complementPolyhedralProductHomeomorph`: pair homeomorphism invariance.
- `TopologicalSpace.polyhedralProductHomotopy`, `TopologicalSpace.polyhedralProductHomotopyEquiv`, `TopologicalSpace.complementPolyhedralProductHomotopy`, `TopologicalSpace.complementPolyhedralProductHomotopyEquiv`: pair homotopy and pair homotopy equivalence invariance.
- `TopologicalSpace.polyhedralProductProdContractibleHomotopyEquiv`, `TopologicalSpace.complementPolyhedralProductProdContractibleHomotopyEquiv`: homotopy invariance under products with contractible factors, with concrete nontrivial witnesses on $\mathrm{Fin}\,2$ and $\mathbb{R}$.

**Sources**: [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*


### Join, Cojoin, and Cone Product Decompositions

`PaperLib.Topology.ComplementPolyhedralProduct.JoinProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ComplementPolyhedralProduct/JoinProduct.lean) · 58 public theorems · 8 definitions · 698 lines

Under a disjoint-sum index decomposition $\alpha \oplus \beta$, combinatorial joins `LowerSet.sumJoin` on polyhedral products and combinatorial cojoins `LowerSet.sumCojoin` on complement polyhedral products decompose into Cartesian products, while their dual counterparts decompose into unions of coordinate cylinder blocks and cones (`sumJoin` with $\top$) factor off full ambient product factors simultaneously for both $\mathcal{Z}$ and $\mathcal{U}$.

**Main declarations**

- `TopologicalSpace.preimage_inl_polyhedralSupport`, `TopologicalSpace.preimage_inr_polyhedralSupport`: outside-$A$ support pullbacks along `Sum.inl` and `Sum.inr`.
- `TopologicalSpace.image_sumPiEquivProdPi_polyhedralProduct_sumJoin`, `TopologicalSpace.image_sumPiEquivProdPi_complementPolyhedralProduct_sumJoin`, `TopologicalSpace.image_sumPiEquivProdPi_complementPolyhedralProduct_sumCojoin`, `TopologicalSpace.image_sumPiEquivProdPi_polyhedralProduct_sumCojoin`: set-theoretic product and cylinder-union decompositions under `Equiv.sumPiEquivProdPi`.
- `TopologicalSpace.polyhedralProductSumJoinHomeomorph`, `TopologicalSpace.polyhedralProductSimplicialJoinHomeomorph`, `TopologicalSpace.polyhedralProductAbstractJoinHomeomorph`, `TopologicalSpace.complementPolyhedralProductSumCojoinHomeomorph`: explicit join and cojoin product homeomorphisms.
- `TopologicalSpace.polyhedralProductConeRightHomeomorph`, `TopologicalSpace.complementPolyhedralProductConeRightHomeomorph`, `TopologicalSpace.polyhedralProductConeLeftHomeomorph`, `TopologicalSpace.complementPolyhedralProductConeLeftHomeomorph`: simultaneous cone product homeomorphisms for $\mathcal{Z}$ and $\mathcal{U}$.

**Sources**: [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*; [Iriye & Kishimoto 2013](https://doi.org/10.1016/j.aim.2013.05.003), *Decompositions of polyhedral products for shifted complexes*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


