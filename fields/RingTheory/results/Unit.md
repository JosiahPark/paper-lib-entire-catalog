# Unit

Area `PaperLib.RingTheory.Unit` of DeepMind's PaperLib: 3 modules, 139 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PolynomialGroupRingUnits/PolynomialHigmanUnits` | 42 | Units of Polynomial, Laurent Polynomial, Power Series, and Group Rings, and Fuchs's Bounds |
| `RootsOfUnity` | 45 | Subgroup Decompositions, Exact Power Sequences, and Enough Roots of Unity |
| `SLCenterRootsUnityInterop/ScalarCenterBridge` | 52 | Bridge Between Scalar Roots of Unity, `SL₂` Borel Points, Center, and Matrix Coalgebra Duals |

### Units of Polynomial, Laurent Polynomial, Power Series, and Group Rings, and Fuchs's Bounds

`PaperLib.RingTheory.Unit.PolynomialGroupRingUnits.PolynomialHigmanUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Unit/PolynomialGroupRingUnits/PolynomialHigmanUnits.lean) · 42 public theorems · 6 definitions · 1,138 lines

This module develops classical unit-group characterizations across polynomial rings, Laurent polynomial rings, formal power series rings, and group rings of unique-product groups, together with Fuchs's structural constraints on rings whose unit group is finite, all proved under standard Lean axioms:

1. **Snapper's polynomial unit characterization**: For any commutative ring `R`, a polynomial `f : R[X]` is a unit if and only if `f.coeff 0` is a unit and `f.coeff i` is nilpotent for every `i ≥ 1` (`PaperLib.RingTheory.GaussSymbolicHigman.polynomialUnit_iff_constantUnit_nilpotentTail`). Over a reduced commutative ring, the unit group of `R[X]` reduces canonically to `Rˣ` (`PaperLib.RingTheory.GaussSymbolicHigman.polynomialUnit_iff_const_of_isReduced`, `PaperLib.RingTheory.GaussSymbolicHigman.polynomialUnitsMulEquivOfIsReduced`).
2. **Laurent-polynomial units on connected reduced rings**: Introducing the connected-ring predicate `PaperLib.RingTheory.GaussSymbolicHigman.IsConnectedRing` (nontrivial commutative rings whose only idempotents are `0` and `1`, holding for every integral domain by `PaperLib.RingTheory.GaussSymbolicHigman.isConnectedRing_of_isDomain`), every unit of `LaurentPolynomial R` is a monomial `C u * T k` (`PaperLib.RingTheory.GaussSymbolicHigman.laurentPolynomialUnit_iff_unit_mul_T`), yielding the canonical group isomorphism `PaperLib.RingTheory.GaussSymbolicHigman.laurentPolynomialUnitsMulEquiv` from `(LaurentPolynomial R)ˣ` to `Rˣ × Multiplicative ℤ`.
3. **Formal power-series units and the unipotent subgroup**: Every formal power series is a unit if and only if its constant term is a unit (`PaperLib.RingTheory.GaussSymbolicHigman.powerSeriesUnit_iff_constantCoeff`), and the subgroup `PaperLib.RingTheory.GaussSymbolicHigman.unipotentPowerSeriesSubgroup R` of units of the form `1 + X * g` splits the unit group canonically via `PaperLib.RingTheory.GaussSymbolicHigman.powerSeriesUnitsMulEquiv`.
4. **Strojnowski–Higman trivial-units theorem**: Over any integral domain `D` (not necessarily commutative) and any `UniqueProds` group `G`, the group ring `MonoidAlgebra D G` has no zero divisors and only trivial units (`PaperLib.RingTheory.GaussSymbolicHigman.uniqueProductGroup_groupRing_trivialUnits`), yielding `PaperLib.RingTheory.GaussSymbolicHigman.rightOrderable_groupRing_trivialUnits` for right-orderable groups and the group isomorphism `PaperLib.RingTheory.GaussSymbolicHigman.groupRingUnitsMulEquiv`.
5. **Fuchs's structural bounds for rings with finite unit group**: When `Rˣ` is finite, oddness of `Nat.card Rˣ` forces `(2 : R) = 0` (`PaperLib.RingTheory.GaussSymbolicHigman.two_eq_zero_of_odd_card_units`, and `ringChar R = 2` when nontrivial), positive characteristic gives `Nat.totient (ringChar R) ∣ Nat.card Rˣ`, the nilradical is finite of cardinality at most `Nat.card Rˣ` and annihilated by its cardinality, and when `2` is a unit the idempotents form a finite set of cardinality at most `Nat.card Rˣ` (`PaperLib.RingTheory.GaussSymbolicHigman.fuchs_finiteUnitGroup_char_torsionBound`).
6. **Non-vacuity and sharpness witnesses**: Concrete witnesses over `ZMod 4`, `ℚ × ℚ`, `ℤ`, `MonoidAlgebra ℤ (Multiplicative ℤ)`, and `(ZMod 2)[X]`.

**Main definitions**

- `PaperLib.RingTheory.GaussSymbolicHigman.polynomialUnitsMulEquivOfIsReduced`: canonical group isomorphism `R[X]ˣ ≃* Rˣ` for any reduced commutative ring `R`.
- `PaperLib.RingTheory.GaussSymbolicHigman.IsConnectedRing`: predicate for nontrivial commutative rings whose only idempotents are `0` and `1`.
- `PaperLib.RingTheory.GaussSymbolicHigman.laurentPolynomialUnitsMulEquiv`: canonical group isomorphism `(LaurentPolynomial R)ˣ ≃* Rˣ × Multiplicative ℤ` for connected reduced commutative rings.
- `PaperLib.RingTheory.GaussSymbolicHigman.unipotentPowerSeriesSubgroup`: subgroup of `(PowerSeries R)ˣ` consisting of units with constant coefficient `1`.
- `PaperLib.RingTheory.GaussSymbolicHigman.powerSeriesUnitsMulEquiv`: canonical splitting `(PowerSeries R)ˣ ≃* Rˣ × unipotentPowerSeriesSubgroup R`.
- `PaperLib.RingTheory.GaussSymbolicHigman.groupRingUnitsMulEquiv`: canonical group isomorphism `(MonoidAlgebra D G)ˣ ≃* Dˣ × G` for an integral domain `D` and a `UniqueProds` group `G`.

**Main results**

- `PaperLib.RingTheory.GaussSymbolicHigman.polynomialUnit_iff_constantUnit_nilpotentTail`, `PaperLib.RingTheory.GaussSymbolicHigman.polynomialUnit_iff_const_of_isReduced`: Snapper's polynomial unit characterization and its specialization to reduced rings.
- `PaperLib.RingTheory.GaussSymbolicHigman.isConnectedRing_of_isDomain`: every commutative integral domain is connected.
- `PaperLib.RingTheory.GaussSymbolicHigman.laurentPolynomialUnit_iff_unit_mul_T`: monomial characterization of units in `LaurentPolynomial R` over connected reduced rings.
- `PaperLib.RingTheory.GaussSymbolicHigman.powerSeriesUnit_iff_constantCoeff`, `PaperLib.RingTheory.GaussSymbolicHigman.exists_eq_one_add_X_mul_of_mem_unipotent`: unit criterion for formal power series and `1 + X * g` representation of unipotent units.
- `PaperLib.RingTheory.GaussSymbolicHigman.uniqueProductGroup_groupRing_trivialUnits`, `PaperLib.RingTheory.GaussSymbolicHigman.rightOrderable_groupRing_trivialUnits`, `PaperLib.RingTheory.GaussSymbolicHigman.leftOrderable_groupRing_trivialUnits`: Strojnowski–Higman trivial-units theorems for unique-product and orderable group rings.
- `PaperLib.RingTheory.GaussSymbolicHigman.two_eq_zero_of_odd_card_units`, `PaperLib.RingTheory.GaussSymbolicHigman.ringChar_eq_two_of_odd_card_units`, `PaperLib.RingTheory.GaussSymbolicHigman.totient_ringChar_dvd_card_units`, `PaperLib.RingTheory.GaussSymbolicHigman.finite_nilradical_and_card_le_card_units`, `PaperLib.RingTheory.GaussSymbolicHigman.finite_idempotents_and_card_le_card_units`, `PaperLib.RingTheory.GaussSymbolicHigman.fuchs_finiteUnitGroup_char_torsionBound`: Fuchs's bounds on characteristic, totient divisibility, nilradical, and idempotents.

**Literature-linked results**

- *theorem, exact match* — Connected-ring predicate, unit-group equivalences for reduced polynomial, Laurent polynomial, and formal power series rings, unipotent power series subgroup, and trivial-unit group ring equivalence. (6 declarations; Passman 1977; Atiyah & Macdonald 1969)
- *theorem, exact match* — Snapper's characterization of polynomial units via unit constant term and nilpotent tail, Laurent monomial unit criterion, and power series unit criterion. (4 declarations; Snapper 1950; Atiyah & Macdonald 1969)
- *theorem, exact match* — Higman's trivial-units theorem for unique-product and left/right orderable group rings, and Fuchs's characteristic, nilradical, and idempotent cardinality bounds for rings with finite unit groups. (8 declarations; Higman 1940; Passman 1977; Fuchs 1960; Gilmer 1963)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Fuchs 1960](https://openalex.org/W3135668875), *Abelian Groups*; [Snapper 1950](https://doi.org/10.2307/1969441), *Completely Primary Rings. I*; [Higman 1940](https://doi.org/10.1112/plms/s2-46.1.231), *The Units of Group-Rings*; [Gilmer 1963](https://doi.org/10.2307/2373134), *Finite Rings Having a Cyclic Multiplicative Group of Units*


### Subgroup Decompositions, Exact Power Sequences, and Enough Roots of Unity

`PaperLib.RingTheory.Unit.RootsOfUnity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Unit/RootsOfUnity.lean) · 45 public theorems · 7 definitions · 803 lines

This module develops the monoid-theoretic and ring-theoretic structure of groups of roots of unity `rootsOfUnity n M`, divisibility power transition homomorphisms `rootsOfUnityPowOfDvd`, and commutative monoids satisfying `HasEnoughRootsOfUnity M n`, proved under standard Lean axioms:

1. **Coprime subgroup join and Chinese remainder decompositions**: Over any commutative monoid `M` and coprime orders `m.Coprime n`, the subgroups `rootsOfUnity m M` and `rootsOfUnity n M` have trivial intersection (`PaperLib.rootsOfUnity.inf_eq_bot_of_coprime`) and generate `rootsOfUnity (m * n) M` (`PaperLib.rootsOfUnity.sup_eq_of_coprime`). Multiplication defines the group isomorphism `PaperLib.rootsOfUnity.prodMulEquivOfCoprime` with explicit Bézout inverse formulas (`PaperLib.rootsOfUnity.coe_prodMulEquivOfCoprime_symm_fst`, `PaperLib.rootsOfUnity.coe_prodMulEquivOfCoprime_symm_snd`), while for nonzero `m` and `n` the pair of divisibility transitions defines the inverse-direction isomorphism `PaperLib.rootsOfUnity.powProdMulEquivOfCoprime`. For any finite pairwise-coprime family `f : ι → ℕ`, coordinatewise multiplication yields `PaperLib.rootsOfUnity.piMulEquiv`, specializing for nonzero `n` to `PaperLib.rootsOfUnity.primaryMulEquiv` across `n.primeFactors`.
2. **Equivariance and exactness of divisibility transitions**: For `n ∣ m`, the transition map `rootsOfUnityPowOfDvd` is equivariant for any monoid action on `Mˣ` by multiplicative endomorphisms (`PaperLib.rootsOfUnity.powOfDvd_smul`), and subgroup inclusion identifies `rootsOfUnity (m / n) M` with `(rootsOfUnityPowOfDvd h).ker` (`PaperLib.rootsOfUnity.divMulEquivKerPowOfDvd`). When `m ≠ 0` and `HasEnoughRootsOfUnity M m`, `rootsOfUnityPowOfDvd` is surjective (`PaperLib.rootsOfUnity.powOfDvd_surjective`) and induces the quotient isomorphism `PaperLib.rootsOfUnity.quotientKerPowOfDvdMulEquiv`.
3. **Permanence, descent, and direct-product cyclicity obstruction**: `HasEnoughRootsOfUnity` is invariant under `MulEquiv` (`PaperLib.MulEquiv.hasEnoughRootsOfUnity_congr`, `PaperLib.HasEnoughRootsOfUnity.of_mulEquiv`), closed under coprime products of orders (`PaperLib.HasEnoughRootsOfUnity.mul_of_coprime`, `PaperLib.HasEnoughRootsOfUnity.mul_iff_of_coprime`) and least common multiples in integral domains (`PaperLib.HasEnoughRootsOfUnity.lcm`, `PaperLib.HasEnoughRootsOfUnity.lcm_iff`), descends and lifts across integrally closed extensions (`PaperLib.HasEnoughRootsOfUnity.iff_of_isIntegrallyClosedIn`) and Henselian local reductions at invertible orders (`PaperLib.HasEnoughRootsOfUnity.iff_residueField_of_henselian`), and fails on direct products `M × N` at orders `n ≥ 2` whenever both factors admit primitive `n`-th roots of unity (`PaperLib.IsPrimitiveRoot.prod_mk`, `PaperLib.rootsOfUnity.prodEquiv`, `PaperLib.rootsOfUnity.not_isCyclic_prod`, `PaperLib.HasEnoughRootsOfUnity.not_prod`), witnessed concretely on `ℤ`, `ℤ × ℤ`, and `ZMod 7`.

**Main definitions**

- `PaperLib.rootsOfUnity.prodMulEquivOfCoprime`, `PaperLib.rootsOfUnity.powProdMulEquivOfCoprime`: coprime Chinese remainder product and power-transition group isomorphisms.
- `PaperLib.rootsOfUnity.piMulEquiv`, `PaperLib.rootsOfUnity.primaryMulEquiv`: finite-family Chinese remainder isomorphism and primary decomposition over `n.primeFactors`.
- `PaperLib.rootsOfUnity.divMulEquivKerPowOfDvd`, `PaperLib.rootsOfUnity.quotientKerPowOfDvdMulEquiv`: kernel and quotient group isomorphisms for `rootsOfUnityPowOfDvd`.
- `PaperLib.rootsOfUnity.prodEquiv`: coordinatewise projection isomorphism for `rootsOfUnity n (M × N)`.

**Main results**

- `PaperLib.rootsOfUnity.inf_eq_bot_of_coprime`, `PaperLib.rootsOfUnity.sup_eq_of_coprime`, `PaperLib.rootsOfUnity.exists_mul_eq_of_mem_mul_of_coprime`: trivial intersection and internal join of `rootsOfUnity m M` and `rootsOfUnity n M` for `m.Coprime n`.
- `PaperLib.rootsOfUnity.powOfDvd_smul`, `PaperLib.rootsOfUnity.powOfDvd_surjective`: equivariance and surjectivity of `rootsOfUnityPowOfDvd`.
- `PaperLib.HasEnoughRootsOfUnity.of_mulEquiv`, `PaperLib.MulEquiv.hasEnoughRootsOfUnity_congr`, `PaperLib.IsPrimitiveRoot.mul_of_coprime`, `PaperLib.HasEnoughRootsOfUnity.mul_of_coprime`, `PaperLib.HasEnoughRootsOfUnity.mul_iff_of_coprime`, `PaperLib.HasEnoughRootsOfUnity.lcm`, `PaperLib.HasEnoughRootsOfUnity.lcm_iff`, `PaperLib.HasEnoughRootsOfUnity.iff_of_isIntegrallyClosedIn`, `PaperLib.HasEnoughRootsOfUnity.iff_residueField_of_henselian`: permanence, descent, and Henselian lifting laws for `HasEnoughRootsOfUnity`.
- `PaperLib.IsPrimitiveRoot.prod_mk`, `PaperLib.rootsOfUnity.not_isCyclic_prod`, `PaperLib.HasEnoughRootsOfUnity.not_prod`, `PaperLib.HasEnoughRootsOfUnity.int_two`, `PaperLib.HasEnoughRootsOfUnity.not_int_prod_two`, `PaperLib.HasEnoughRootsOfUnity.zmod_seven_six`: direct-product cyclicity obstruction and concrete nontrivial witnesses on `ℤ`, `ℤ × ℤ`, and `ZMod 7`.

**Literature-linked results**

- *theorem, exact match* — Coprime product, finite indexed product, and primary decompositions of rootsOfUnity, kernel/quotient isomorphisms for power maps, and direct-product equivalence. (7 declarations; Lang 2002; Bourbaki 1998)
- *theorem, exact match* — Coprime join/disjointness, exactness of power transitions, lcm/coprime closure and Henselian/integral-closure transfer of having enough roots of unity. (8 declarations; Lang 2002; Neukirch 1999)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Bridge Between Scalar Roots of Unity, `SL₂` Borel Points, Center, and Matrix Coalgebra Duals

`PaperLib.RingTheory.Unit.SLCenterRootsUnityInterop.ScalarCenterBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Unit/SLCenterRootsUnityInterop/ScalarCenterBridge.lean) · 52 public theorems · 6 definitions · 1,124 lines

This module establishes the explicit bridge connecting the roots-of-unity group scheme $\mu_n$, the center of $\mathrm{SL}_n$, the upper-triangular Borel subgroup $\mathrm{SL}_2\text{-Borel}$ and its Hopf-algebra functor of points, and the scalar trace functionals in the convolution dual of the matrix coalgebra $M_n^c(R)$:

1. **Borel diagonal embedding and exact center restriction**: defines `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarSL2Borel` sending $\zeta \in \mu_2(A)$ to the diagonal Borel matrix `TauCeti.SL2Borel.mk ζ 0`, establishes its `@[simp]`, injectivity, centrality, and ring-homomorphism functoriality API, lifts it to `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarBorelPoints`, and proves `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityCenter_borelRestriction_exact`, showing that every universally central point of $\mathrm{SL}_2$ vanishes on the lower-left coordinate and lifts uniquely through the Borel coordinate Hopf algebra into the range of `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarBorelPoints`.
2. **Base-change and functoriality API**: proves `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarPoints_baseChange_simp` together with naturality and functoriality for `TauCeti.SpecialLinear.rootsOfUnityScalarSL`, `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarBorelPoints`, `TauCeti.SpecialLinear.rootsOfUnityScalarCenterHom`, and `TauCeti.SpecialLinear.rootsOfUnityScalarCenterMulEquiv`.
3. **Scalar matrix coalgebra functionals**: defines `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityMatrixConvDual` mapping $\zeta \in \mu_n(R)$ to the central convolution-dual trace functional $A \mapsto \zeta \cdot \mathrm{tr}(A)$ on $M_n^c(R)$, identifies its image under `Coalgebra.MatrixCoalgebra.convDualAlgEquiv` with `TauCeti.SpecialLinear.rootsOfUnityScalarSL`, proves centrality, torsion, positive-rank injectivity, and entrywise agreement with `TauCeti.SpecialLinear.rootsOfUnityScalarPoints`.
4. **Explicit non-vacuity examples**: unnamed `example` blocks verify order-$2$ witnesses over $\mathbb{Z}$ (derived for any commutative ring with $2 \neq 0$ using $-1 \in \mu_2$) and order-$4$ witnesses for $\mu_4(\mathbb{Z}/5\mathbb{Z})$ using $2 \in (\mathbb{Z}/5\mathbb{Z})^\times$.

**Main definitions**

- `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarSL2Borel`: embedding $\mu_2(A) \to \mathrm{SL}_2\text{-Borel}(A)$.
- `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarBorelPoints`: lift of the scalar embedding to Hopf-algebra points of the Borel subgroup scheme of $\mathrm{SL}_2$.
- `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityMatrixConvDual`: scalar trace functionals from $\mu_n(R)$ into the convolution dual of $M_n^c(R)$.

**Main results**

- `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityCenter_borelRestriction_exact`: exactness of the restriction of the universal center of $\mathrm{SL}_2$ to the Borel subgroup.
- `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarPoints_baseChange_simp`, `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarBorelPoints_baseChange_simp`, `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarCenterHom_baseChange_simp`, `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityScalarCenterMulEquiv_baseChange_simp`: base-change naturality API (`@[simp↓]` / `@[scoped simp↓]`).
- `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityMatrixConvDual_mem_center` and `PaperLib.Algebra.SLHopfBicrossedInterop.rootsOfUnityMatrixConvDual_convDualAlgEquiv_pointsMulEquiv` give centrality and functor-of-points compatibility for scalar matrix coalgebra functionals.

**Literature-linked results**

- *theorem, exact match* — Embeddings of roots of unity into the SL_2 Borel subgroup, its Hopf-algebra functor of points, and the convolution dual of the matrix coalgebra. (3 declarations; Waterhouse 1979; Milne 2017; Montgomery 1993)
- *theorem, exact match* — Centrality, exact unique Borel lifting of scalar center points, and compatibility of convolution-dual scalar functionals with functor-of-points evaluations. (6 declarations; Waterhouse 1979; Milne 2017; Montgomery 1993)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


