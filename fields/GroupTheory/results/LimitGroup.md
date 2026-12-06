# Limit Group

Area `PaperLib.GroupTheory.LimitGroup` of DeepMind's PaperLib: 6 modules, 212 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Baumslag` | 31 | Benjamin Baumslag's Criterion, Subgroup Alternatives, and Free Products of Limit Groups |
| `BiOrderability` | 34 | Bi-Orderability, Indicability, Residual $p$-Finiteness, and Hopficity of Limit Groups |
| `CoordinateGroup` | 40 | Free Residuals, Irreducible Coordinate Groups, and Finite Limit-Quotient Factorization |
| `Magnus` | 51 | Magnus Formal Power Series, Brzozowski Derivatives, and Bi-Orderability of Free Groups |
| `SurfaceGroup` | 18 | Residual Freeness, Limit Group Structure, and Amenability of Closed Surface Groups |
| `Ultraproduct` | 38 | Reduced Products, Ultrapower Embeddings, Local Full Residual Freeness, and Universally Free Groups |

### Benjamin Baumslag's Criterion, Subgroup Alternatives, and Free Products of Limit Groups

`PaperLib.GroupTheory.LimitGroup.Baumslag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LimitGroup/Baumslag.lean) · 31 public theorems · 1 definitions · 849 lines

This module formalizes Benjamin Baumslag's 1967 commutative-transitivity characterization of full residual freeness and limit groups, the free abelian rank classification of commutative limit groups, the solvable/nilpotent/amenable Tits subgroup alternative for residually free groups, and the permanence and Benjamin Baumslag free-product theorems for indexed and binary free products of residually free and fully residually free groups.

**Main declarations**

- `TauCeti.LimitGroup.IsResiduallyFree.isFullyResiduallyFree_of_isMulCommutative`: every commutative residually free group is fully residually free.
- `TauCeti.LimitGroup.IsResiduallyFree.isCSA_of_isCommTransitive`, `TauCeti.LimitGroup.IsResiduallyFree.isFullyResiduallyFree_of_isCSA`, `TauCeti.LimitGroup.isFullyResiduallyFree_tfae`, `TauCeti.LimitGroup.isFullyResiduallyFree_iff_isResiduallyFree_and_isCSA`, `TauCeti.LimitGroup.isFullyResiduallyFree_iff_isResiduallyFree_and_isCommTransitive`, `TauCeti.LimitGroup.isLimitGroup_iff_isResiduallyFree_and_isCommTransitive`, `TauCeti.LimitGroup.isLimitGroup_iff_isResiduallyFree_and_isCSA`: Benjamin Baumslag's criterion identifying full residual freeness (and limit groups) with residual freeness plus the CSA property or commutation transitivity.
- `TauCeti.LimitGroup.isLimitGroup_multiplicative_fin_int`, `TauCeti.LimitGroup.isLimitGroup_fin_multiplicative_int`, `TauCeti.LimitGroup.IsResiduallyFree.exists_mulEquiv_multiplicative_fin_int`, `TauCeti.LimitGroup.IsLimitGroup.exists_mulEquiv_multiplicative_fin_int`, `TauCeti.LimitGroup.isLimitGroup_and_isMulCommutative_iff_exists_mulEquiv_fin_int`, `TauCeti.LimitGroup.IsResiduallyFree.exists_subgroup_mulEquiv_multiplicative_fin_int`: free abelian groups `ℤ^k` are limit groups, and every finitely generated commutative residually free group (or subgroup) is isomorphic to `ℤ^k` for some `k : ℕ`.
- `FreeGroup.not_isSolvable_fin_two`, `FreeGroup.not_isSolvable`, `TauCeti.LimitGroup.IsResiduallyFree.isMulCommutative_tfae`, `TauCeti.LimitGroup.IsResiduallyFree.isNilpotent_iff_isMulCommutative`, `TauCeti.LimitGroup.IsResiduallyFree.isSolvable_iff_isMulCommutative`, `TauCeti.LimitGroup.IsResiduallyFree.not_exists_injective_freeGroup_fin_two_iff_isMulCommutative`, `TauCeti.LimitGroup.IsResiduallyFree.amenable_iff_isMulCommutative`, `TauCeti.LimitGroup.IsResiduallyFree.amenable_tfae`, `TauCeti.LimitGroup.IsResiduallyFree.isMulCommutative_or_exists_injective_freeGroup_fin_two`, `TauCeti.LimitGroup.IsLimitGroup.isMulCommutative_or_exists_injective_freeGroup_fin_two`: collapse of nilpotency, solvability, non-embedding of `F₂`, and discrete amenability to commutativity, together with the Tits alternative for all subgroups of residually free and limit groups.
- `TauCeti.LimitGroup.IsFullyResiduallyFree.coprodI`, `TauCeti.LimitGroup.IsFullyResiduallyFree.coprod`, `TauCeti.LimitGroup.IsLimitGroup.coprod`, `TauCeti.LimitGroup.isResiduallyFree_coprod_tfae`, `TauCeti.LimitGroup.isResiduallyFree_coprod_iff`, `TauCeti.LimitGroup.isFullyResiduallyFree_coprod_iff`, `TauCeti.LimitGroup.not_isResiduallyFree_coprod_freeGroup_prod_int_int`: full residual freeness of arbitrary free products, Benjamin Baumslag's free-product theorem for nontrivial factors, and the finitely generated separating witness `(F₂ × ℤ) * ℤ`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Baumslag 1967](https://doi.org/10.1112/plms/s3-17.3.402), *Residually Free Groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*; [Sela 2001](https://doi.org/10.1007/s10240-001-8188-y), *Diophantine geometry over groups I: Makanin-Razborov diagrams*


### Bi-Orderability, Indicability, Residual $p$-Finiteness, and Hopficity of Limit Groups

`PaperLib.GroupTheory.LimitGroup.BiOrderability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LimitGroup/BiOrderability.lean) · 34 public theorems · 2 definitions · 348 lines

This module establishes indexed direct product closure for left-orderable and bi-orderable groups, deduces bi-orderability, indicability, infinite abelianization, and local indicability for residually free and limit groups, and proves residual $p$-finiteness, residual finiteness, LEF, soficity, and Mal'cev Hopficity alongside non-co-Hopficity witnesses on `Multiplicative ℤ` and `FreeGroup (Fin 2)`.

**Main declarations**

- `Group.IsLeftOrderable.pi`, `Group.IsBiOrderable.pi`: indexed direct product closure for left-orderable and bi-orderable groups.
- `TauCeti.LimitGroup.IsResiduallyFree.isBiOrderable`, `TauCeti.LimitGroup.IsResiduallyFree.isLeftOrderable`, `TauCeti.LimitGroup.IsFullyResiduallyFree.isBiOrderable`, `TauCeti.LimitGroup.IsLimitGroup.isBiOrderable`, `TauCeti.LimitGroup.IsResiduallyFree.isIndicable`, `TauCeti.LimitGroup.IsResiduallyFree.infinite_abelianization`, `TauCeti.LimitGroup.IsLimitGroup.isIndicable`, `TauCeti.LimitGroup.IsLimitGroup.infinite_abelianization`, `TauCeti.LimitGroup.IsResiduallyFree.isLocallyIndicable`, `TauCeti.LimitGroup.IsFullyResiduallyFree.isLocallyIndicable`, `TauCeti.LimitGroup.IsLimitGroup.isLocallyIndicable`: bi-orderability and Nielsen–Schreier indicability and local indicability of residually free and limit groups.
- `TauCeti.LimitGroup.IsResiduallyFree.exists_normal_isPGroup_quotient_notMem`, `TauCeti.LimitGroup.IsResiduallyFree.exists_normal_isPGroup_quotient_notMem_of_fact`, `TauCeti.LimitGroup.IsResiduallyFree.residuallyFinite`, `TauCeti.LimitGroup.IsResiduallyFree.isLEF`, `TauCeti.LimitGroup.IsResiduallyFree.isSofic`, `TauCeti.LimitGroup.IsFullyResiduallyFree.residuallyFinite`, `TauCeti.LimitGroup.IsFullyResiduallyFree.isLEF`, `TauCeti.LimitGroup.IsFullyResiduallyFree.isSofic`, `TauCeti.LimitGroup.IsLimitGroup.residuallyFinite`, `TauCeti.LimitGroup.IsLimitGroup.isLEF`, `TauCeti.LimitGroup.IsLimitGroup.isSofic`, `TauCeti.LimitGroup.IsResiduallyFree.isHopfian`, `TauCeti.LimitGroup.IsLimitGroup.isHopfian`, `TauCeti.LimitGroup.isLimitGroup_multiplicative_int`, `Group.not_isCoHopfian_multiplicative_int`, `FreeGroup.sanovEndoFinTwo`, `FreeGroup.sanovEndoFinTwo_injective`, `FreeGroup.not_surjective_sanovEndoFinTwo`, `FreeGroup.not_isCoHopfian_fin_two`: residual $p$-finiteness, residual finiteness, LEF, soficity, Mal'cev Hopficity, and non-co-Hopficity.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*; [Sela 2001](https://doi.org/10.1007/s10240-001-8188-y), *Diophantine geometry over groups I: Makanin-Razborov diagrams*


### Free Residuals, Irreducible Coordinate Groups, and Finite Limit-Quotient Factorization

`PaperLib.GroupTheory.LimitGroup.CoordinateGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LimitGroup/CoordinateGroup.lean) · 40 public theorems · 6 definitions · 684 lines

This module connects residually free groups and limit groups to coefficient-free affine algebraic geometry over the rank-two free group $F_2 = \mathrm{FreeGroup}(\mathrm{Fin}\,2)$ (modeled via the trivial coefficient homomorphism `1 : Unit →* FreeGroup (Fin 2)` on `GX Unit (Fin n)`) and derives the Makanin–Razborov / Baumslag–Myasnikov–Remeslennikov universal finite limit-quotient factorization theorem for arbitrary finitely generated groups.

**Main declarations**

- `LimitGroup.freeResidual`: the normal subgroup `⨅ φ : G →* FreeGroup (Fin 2), φ.ker` of a group `G`.
- `LimitGroup.ResFreeQuotient`, `LimitGroup.mkFreeResidual`: the maximum residually free quotient `G ⧸ freeResidual G` and its canonical projection `G →* ResFreeQuotient G`.
- `LimitGroup.isResiduallyFree_resFreeQuotient`, `LimitGroup.liftFreeResidual`, `LimitGroup.resFreeQuotientHomEquiv`: residual freeness and universal reflection property of `ResFreeQuotient G`.
- `GroupAlgGeom.GX.unitEquivFreeGroup`: canonical isomorphism `GX Unit X ≃* FreeGroup X`.
- `LimitGroup.isLimitGroup_coordGroup_one_iff_isIrreducible`, `LimitGroup.fg_and_isResiduallyFree_iff_exists_finset_coordGroup`, `LimitGroup.isLimitGroup_iff_exists_finset_irreducible_coordGroup`: coordinate-group characterizations of finitely generated residually free groups and limit groups over `F₂`.
- `LimitGroup.exists_limitGroup_quotients_factorization`: Makanin–Razborov / BMR finite limit-quotient factorization for arbitrary finitely generated groups.
- `LimitGroup.isResiduallyFree_iff_exists_injective_pi_limitGroup`: finite limit-product embedding characterization of finitely generated residually free groups.
- `LimitGroup.not_exists_limitGroup_factorization_id_freeGroup_prod_int`: sharpness counterexample showing that `MonoidHom.id (FreeGroup (Fin 2) × Multiplicative ℤ)` does not factor through any limit group.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*; [Kharlampovich & Myasnikov 1998](https://doi.org/10.1006/jabr.1997.7184), *Irreducible Affine Varieties over a Free Group*; [Sela 2001](https://doi.org/10.1007/s10240-001-8188-y), *Diophantine geometry over groups I: Makanin-Razborov diagrams*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*


### Magnus Formal Power Series, Brzozowski Derivatives, and Bi-Orderability of Free Groups

`PaperLib.GroupTheory.LimitGroup.Magnus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LimitGroup/Magnus.lean) · 51 public theorems · 15 definitions · 892 lines

This module develops Brzozowski left derivatives and unipotent Magnus unit subgroups on noncommutative formal word series (`TauCeti.WordSeries`), establishes normal-syllable vanishing and carrier-word evaluation for the Magnus homomorphism over arbitrary alphabets (without decidability or countability assumptions), proves Magnus's injectivity theorem, and constructs the shortlex bi-positive cone yielding bi-orderability of Magnus unit groups and free groups of arbitrary rank.

**Main declarations**

- `TauCeti.WordSeries.leftDeriv`, `TauCeti.WordSeries.leftDeriv_mul`, `TauCeti.WordSeries.invOne`, `TauCeti.WordSeries.unitOfConstantCoeffEqOne`, `TauCeti.WordSeries.magnusUnitSubgroup`, `TauCeti.WordSeries.MagnusUnitGroup`, `TauCeti.WordSeries.magnusUnitOfConstantCoeffEqOne`, `TauCeti.WordSeries.existsUnique_magnusUnitSubgroup_of_constantCoeff_eq_one`, `TauCeti.WordSeries.isUnit_iff_isUnit_constantCoeff`, `TauCeti.WordSeries.magnusElemUnit`, `FreeGroup.magnusHom`: Brzozowski left derivatives, formal inverses, Magnus unit subgroup, elementary Magnus units, and the Magnus homomorphism.
- `FreeGroup.coeff_magnusHom_syllableProd_eq_zero_of_length_lt`, `FreeGroup.coeff_magnusHom_syllableProd_carrier`, `FreeGroup.coeff_magnusHom_int_syllableProd_carrier`, `FreeGroup.magnusHom_injective`, `FreeGroup.magnusHom_int_injective`: normal-syllable vanishing, carrier evaluation, and Magnus's injectivity theorem.
- `TauCeti.WordSeries.magnusBiPositiveCone`, `TauCeti.WordSeries.isBiOrderable_magnusUnitSubgroup`, `TauCeti.WordSeries.isBiOrderable_magnusUnitGroup`, `FreeGroup.isBiOrderable`, `IsFreeGroup.isBiOrderable`: shortlex bi-positive cone and bi-orderability of Magnus unit groups and free groups.
- `TauCeti.WordSeries.instNontrivialMagnusUnitGroupFinTwo`, `FreeGroup.magnusHom_int_of_zero_ne_one`, `FreeGroup.magnusHom_int_of_zero_ne_of_one`, `FreeGroup.isBiOrderable_fin_two_witness`: concrete `[Nontrivial]` non-vacuity witnesses on `MagnusUnitGroup (Fin 2)` and the nonabelian free group `FreeGroup (Fin 2)`.

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*; [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*


### Residual Freeness, Limit Group Structure, and Amenability of Closed Surface Groups

`PaperLib.GroupTheory.LimitGroup.SurfaceGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LimitGroup/SurfaceGroup.lean) · 18 public theorems · 24 definitions · 1,086 lines

This module establishes residual `p`-finiteness for arbitrary residually free groups, Gilbert Baumslag's 1962 theorem that every closed orientable surface group `Orientable g 0` is fully residually free (and hence a limit group and residually `p`-finite for every prime `p`), and the complete discrete and elementary amenability classifications of closed orientable and non-orientable surface groups.

**Main declarations**

- `TauCeti.LimitGroup.IsResiduallyFree.isResiduallyPFinite`: every residually free group is residually `p`-finite for every prime `p`.
- `TauCeti.SurfaceGroup.Orientable.exists_injective_orientable_two`: for every `g ≥ 2`, the closed orientable surface group `Orientable g 0` embeds injectively into the genus-two surface group `Orientable 2 0` via a cyclic `(g - 1)`-sheeted covering homomorphism.
- `TauCeti.SurfaceGroup.Orientable.isFullyResiduallyFree`, `TauCeti.SurfaceGroup.Orientable.isLimitGroup`, `TauCeti.SurfaceGroup.Orientable.isResiduallyFree`, `TauCeti.SurfaceGroup.Orientable.isResiduallyPFinite`, `TauCeti.SurfaceGroup.Orientable.isMulTorsionFree`, `TauCeti.SurfaceGroup.Orientable.hasUniqueRoots`, `TauCeti.SurfaceGroup.Orientable.isCSA`, `TauCeti.SurfaceGroup.Orientable.isCommTransitive`: Gilbert Baumslag's theorem (1962) and its structural consequences for all closed orientable surface groups `Orientable g 0`.
- `TauCeti.SurfaceGroup.Orientable.isMulCommutative_iff`, `TauCeti.SurfaceGroup.Orientable.isNilpotent_iff`, `TauCeti.SurfaceGroup.Orientable.isSolvable_iff`, `TauCeti.SurfaceGroup.Orientable.isElementaryAmenable_iff`, `TauCeti.SurfaceGroup.Orientable.amenable_iff`: a closed orientable surface group `Orientable g 0` is commutative, nilpotent, solvable, elementary amenable, or discretely amenable if and only if `g ≤ 1`.
- `TauCeti.SurfaceGroup.Nonorientable.subsingleton_zero_zero`, `TauCeti.SurfaceGroup.Nonorientable.isElementaryAmenable_iff`, `TauCeti.SurfaceGroup.Nonorientable.amenable_iff`: a closed non-orientable surface group `Nonorientable g 0` is elementary amenable or discretely amenable if and only if `g ≤ 2`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Baumslag 1962](https://doi.org/10.1007/bf01195185), *On generalised free products*; [Baumslag 1963](https://doi.org/10.1090/s0002-9947-1963-0144949-8), *On the residual finiteness of generalised free products of nilpotent groups*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*


### Reduced Products, Ultrapower Embeddings, Local Full Residual Freeness, and Universally Free Groups

`PaperLib.GroupTheory.LimitGroup.Ultraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LimitGroup/Ultraproduct.lean) · 38 public theorems · 4 definitions · 760 lines

This module develops filter reduced products and ultraproducts of groups on `Filter.Product`, ultralimit convergence in the Cantor space `TauCeti.LimitGroup.MarkedGroup n` of `n`-marked groups, the ultraproduct and countable nonprincipal ultrapower characterizations of limit groups, local full residual freeness (`TauCeti.LimitGroup.IsLocallyFullyResiduallyFree`) and its separation from residual freeness via `Multiplicative ℚ`, Remeslennikov's universally free (`∀`-free) groups (`TauCeti.LimitGroup.IsUniversallyFree`), and the unified Champetier–Guirardel equivalence theorem (incorporating Benjamin Baumslag's criterion alongside the topological, universal-theoretic, and ultraproduct characterizations).

**Main declarations**

- `Filter.Product.instGroup`, `Filter.Product.mkMonoidHom`: coordinatewise group structure and surjective quotient homomorphism `((i : ι) → G i) →* F.Product G` on dependent filter products.
- `TauCeti.LimitGroup.IsLocallyFullyResiduallyFree`, `TauCeti.LimitGroup.IsUniversallyFree`: locally fully residually free groups and Remeslennikov's universally free (`∀`-free) groups.
- `TauCeti.LimitGroup.lift_product_eq`, `TauCeti.LimitGroup.mem_ofMarking_product_ker_iff`, `TauCeti.LimitGroup.tendsto_ofMarking_ultrafilter`: ultralimit convergence in `MarkedGroup n`.
- `TauCeti.LimitGroup.isLimitGroup_of_injective_ultraproduct`, `TauCeti.LimitGroup.IsLimitGroup.exists_injective_ultrapower_nat`: ultraproduct sufficiency and countable nonprincipal `F₂^ℕ / U` ultrapower embedding for limit groups.
- `TauCeti.LimitGroup.isLocallyFullyResiduallyFree_tfae`, `TauCeti.LimitGroup.isLocallyFullyResiduallyFree_multiplicative_rat`, `TauCeti.LimitGroup.not_isResiduallyFree_multiplicative_rat`: three-way local characterization and rational separation witness `Multiplicative ℚ`.
- `TauCeti.LimitGroup.IsResiduallyFree.isUniversallyFree_iff`, `TauCeti.LimitGroup.isUniversallyFree_of_isFreeGroup`, `TauCeti.LimitGroup.isUniversallyFree_iff_isLimitGroup_and_not_isMulCommutative`, `TauCeti.LimitGroup.isLimitGroup_champetier_guirardel_tfae`: Remeslennikov's theorems and the seven-way Champetier–Guirardel equivalence theorem.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Champetier & Guirardel 2005](https://doi.org/10.1007/bf02773526), *Limit groups as limits of free groups*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*; [Sela 2001](https://doi.org/10.1007/s10240-001-8188-y), *Diophantine geometry over groups I: Makanin-Razborov diagrams*; [Baumslag 1967](https://doi.org/10.1112/plms/s3-17.3.402), *Residually Free Groups*


