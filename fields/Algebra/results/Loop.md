# Loop

Area `PaperLib.Algebra.Loop` of DeepMind's PaperLib: 22 modules, 1,141 public theorems, 294 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 113 | Quasigroups, Loops, Nuclei, Varieties, and Non-Associative Witnesses |
| `CheinDecomposition` | 4 | Finite Primary Decomposition and Direct-Product Splitting of Chein RA-Loops |
| `CheinLoop` | 68 | Chein Loops from Groups with Klein-Four Central Quotient |
| `CheinRALoop` | 7 | Jespers–Leal–Milies Structure Theorem for Nonassociative RA-Loops |
| `CodeCocycle` | 43 | Binary Doubly Even Codes, Code Cocycles, Code Loops, and Griess's Uniqueness Theorem |
| `CommMoufang` | 38 | Commutative Moufang Loops, Bruck's Cube Theorem, and Diassociativity |
| `Extension` | 97 | Loop Extensions, Nuclear Actions, Factor Sets, and Extension Classes |
| `GriessConstruction` | 43 | Griess's Inductive Existence Construction and Coordinate Polynomials for Code Loops |
| `HalfHom` | 88 | Half-Homomorphisms, Scott's Theorem, and Moufang Loop Structure |
| `InnerMapping` | 106 | Inner Mappings, Normal Subloops, Quotient Loops, and Factor Groups |
| `Isotope` | 42 | Opposite Loops, Principal Loop Isotopes, and Universal Properties |
| `KepkaIsotopy` | 4 | Kepka's Isotopy Theorem for Countable Quasigroups |
| `LeftLoop` | 8 | Left Loops: Unital Left Quasigroups |
| `Medial` | 34 | Medial Quasigroups and the Bruck--Murdoch--Toyoda Theorem |
| `MoufangAssociativity` | 31 | Moufang's Theorem and Diassociativity of Moufang Loops |
| `Nilpotent` | 61 | Central Extensions, Torsion Centers, and Central Nilpotency of Loops |
| `Parastrophe` | 65 | Quasigroup Parastrophes, Subquasigroups, Normal Congruences, and Distributive Quasigroups |
| `RingAlternative` | 28 | Ring-Alternative Loops, Chein–Goodaire's Criterion, and Separating Witnesses |
| `Subquasigroup` | 98 | Subquasigroups, Multiplication Groups, Isotopies, and Simplicity |
| `TwistedCocycle` | 28 | Twisted Cocycles, Central Loop Extensions, and Coboundary Equivalence |
| `Variety` | 95 | Loop Varieties, Powers, Middle Bol Loops, and Universal Flexibility |
| `WardQuasigroup` | 40 | Ward Quasigroups, Unipotent Quasigroups, and Paramedial Quasigroups |

### Quasigroups, Loops, Nuclei, Varieties, and Non-Associative Witnesses

`PaperLib.Algebra.Loop.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Basic.lean) · 113 public theorems · 32 definitions · 1,024 lines

Foundational theory of quasigroups and loops: left and right division, multiplication permutations, cancellation, group embeddings, binary products, left and right inverses, homomorphism preservation, inverse properties, subloops, nuclei and center, classical loop varieties (commutative, left/right Bol, Moufang), and three finite `[Nontrivial]` non-associative separating witnesses.

**Main declarations**

- `Quasigroup`, `Quasigroup.leftMulPerm`, `Quasigroup.rightMulPerm`, `Quasigroup.mul_left_cancel`, `Quasigroup.mul_right_cancel`, `Quasigroup.instIsLeftCancelMul`, `Quasigroup.instIsRightCancelMul`, `Quasigroup.ldiv_eq_iff`, `Quasigroup.rdiv_eq_iff`, `Prod.instQuasigroup`: quasigroups, cancellation, and binary products.
- `Loop`, `Group.toLoop`, `Prod.instLoop`, `Loop.leftInv`, `Loop.rightInv`, `Loop.map_ldiv`, `Loop.map_rdiv`, `Loop.map_leftInv`, `Loop.map_rightInv`, `Loop.HasTwoSidedInverses`, `Loop.HasLeftInverseProperty`, `Loop.HasRightInverseProperty`, `Loop.HasInverseProperty`: loops, inverses, homomorphism preservation, and inverse properties.
- `Loop.IsSubloop`, `Loop.subloopClosure`, `Loop.leftNucleus`, `Loop.midNucleus`, `Loop.rightNucleus`, `Loop.nucleus`, `Loop.center`, `Loop.isSubloop_nucleus`, `Loop.nucleus_eq_univ_iff_mul_assoc`, `Loop.groupOfMulAssoc`: subloops, nuclei, and center.
- `Loop.IsCommutative`, `Loop.IsLeftBol`, `Loop.IsRightBol`, `Loop.IsMoufang`, `Loop.IsLeftBol.hasLeftInverseProperty`, `Loop.IsLeftBol.hasTwoSidedInverses`, `Loop.IsLeftBol.leftNucleus_eq_midNucleus`, `Loop.IsLeftBol.midNucleus_inter_rightNucleus_eq_nucleus`, `Loop.IsMoufang.isLeftBol`, `Loop.IsMoufang.hasInverseProperty`, `Loop.IsMoufang.isRightBol`: loop varieties.
- `Loop.CommLoop6`, `Loop.LeftBolLoop8`, `Loop.OctonionUnitLoop`, `Loop.OctonionUnitLoop.mul_assoc_of_two_gen`: finite `[Nontrivial]` non-associative witnesses.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Albert 1944](https://doi.org/10.1090/s0002-9947-1944-0010597-1), *Quasigroups. II*


### Finite Primary Decomposition and Direct-Product Splitting of Chein RA-Loops

`PaperLib.Algebra.Loop.CheinDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/CheinDecomposition.lean) · 4 public theorems · 2 definitions · 406 lines

Primary decomposition for finite groups `G` with Klein-four central quotient `G / Z(G) ≅ (ℤ/2ℤ)²` and direct-product splitting of finite Chein RA-loops (`[JesLeaMil95, Theorem 1.1]`):

- Every finite group `G` with `G / Z(G) ≅ (ℤ/2ℤ)²` splits as `G ≃* P × A`, where `P ≤ G` is a `2`-subgroup with Klein-four central quotient and `A ≤ Z(G)` has odd order (`Loop.IsKleinFourCentralQuotient.exists_prod_twoGroup_oddCenter`).
- Any multiplicative group isomorphism induces a Chein loop isomorphism (`Loop.CheinLoop.ofMulEquiv`), and splitting an odd-order abelian direct factor gives `CheinLoop (P × A) hVPA (p₀, a₀) ≃* CheinLoop P hVP p₀ × A` (`Loop.CheinLoop.mulEquivProd`, `Loop.CheinLoop.mulEquiv_prod_of_mulEquiv`).
- Combining with `Loop.IsRALoop.exists_cheinLoop_mulEquiv`, every finite nonassociative RA-loop is isomorphic to `CheinLoop P hVP p₀ × A` for a finite `2`-group `P` with Klein-four central quotient, `p₀ ∈ Z(P)`, and an odd-order abelian group `A` (`Loop.IsRALoop.exists_prod_cheinLoop_twoGroup`).

**Main declarations**

- `Loop.IsKleinFourCentralQuotient.exists_prod_twoGroup_oddCenter`: splitting of a finite group with Klein-four central quotient into a `2`-group and a central odd-order abelian factor.
- `Loop.CheinLoop.ofMulEquiv`, `Loop.CheinLoop.mulEquivProd`, `Loop.CheinLoop.mulEquiv_prod_of_mulEquiv`: functoriality and odd-abelian direct-product splitting for Chein loops.
- `Loop.IsRALoop.exists_prod_cheinLoop_twoGroup`: finite Jespers–Leal–Milies structure classification `L ≃* CheinLoop P hVP p₀ × A`.
- `Loop.CheinLoop.dihedralFourProdZMod3_witness`: concrete `48`-element splitting witness on `DihedralGroup 4 × Multiplicative (ZMod 3)`.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Chein & Goodaire 1986](https://doi.org/10.1080/00927878608823308), *Loops whose loop rings are alternative*; [Goodaire 2022](https://doi.org/10.5486/pmd.1983.30.1-2.02), *Alternative loop rings*; [Chein & Goodaire 1990](https://doi.org/10.1016/0021-8693(90)90087-5), *Moufang loops with a unique nonidentity commutator (associator, square)*


### Chein Loops from Groups with Klein-Four Central Quotient

`PaperLib.Algebra.Loop.CheinLoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/CheinLoop.lean) · 68 public theorems · 11 definitions · 1,196 lines

Theory of Chein loops `L(G, *, g₀)` built from groups `G` with Klein-four central quotient `G / Z(G) ≅ (ℤ/2ℤ)²`:

- Any group `G` with `G / Z(G) ≅ (ℤ/2ℤ)²` (`Loop.IsKleinFourCentralQuotient G`) has derived subgroup `G' = {1, s} ⊆ Z(G)` for a unique central involution `s := Loop.centralCommutator hV4`, and its central-flip map `Loop.centralFlip hV4` (`g ↦ g` if `g ∈ Z(G)`, else `g * s`) is an involutory anti-automorphism of `G`.
- For any parameter `g₀ : G`, `Loop.CheinLoop G hV4 g₀` carried by `G × Bool` is a loop (`Loop.CheinLoop.instLoop`) that is always nonassociative (`Loop.CheinLoop.not_mul_assoc`).
- When `g₀ ∈ Z(G)`, `Loop.CheinLoop G hV4 g₀` is a nonassociative ring-alternative (RA) loop (`Loop.CheinLoop.isRALoop`) whose left, middle, and right nuclei and center all coincide with `Z(G) × {false}`, of index `8`, and in which every square lies in the center.
- Taking `G = DihedralGroup 4` and `g₀ = 1` yields a concrete `16`-element finite nonassociative RA-loop (`Loop.dihedralFour_isKleinFourCentralQuotient`, `Loop.CheinLoop.dihedralFour_isRALoop`, `Loop.CheinLoop.not_mul_assoc_dihedralFour`).

**Main declarations**

- `Loop.IsKleinFourCentralQuotient`, `Loop.centralCommutator`, `Loop.centralFlip`, `Loop.centralQuotientProdEquiv`, `Loop.IsKleinFourCentralQuotient.prod_commGroup`, `Loop.IsKleinFourCentralQuotient.of_prod_commGroup`: groups with Klein-four central quotient, their unique nontrivial central commutator, and their central-flip anti-automorphism.
- `Loop.CheinLoop`, `Loop.CheinLoop.instDecidableEq`, `Loop.CheinLoop.instLoop`: Chein's loop construction `L(G, *, g₀)` on `G × Bool`.
- `Loop.CheinLoop.isRALoop`, `Loop.CheinLoop.not_mul_assoc`, `Loop.CheinLoop.mem_center_iff`, `Loop.CheinLoop.center_eq`, `Loop.CheinLoop.rightNucleus_eq_center`, `Loop.CheinLoop.nucleus_eq_center`, `Loop.CheinLoop.leftNucleus_eq_center`, `Loop.CheinLoop.midNucleus_eq_center`, `Loop.CheinLoop.sq_mem_center`, `Loop.CheinLoop.card_quotient_center_eq_eight`, `Loop.CheinLoop.fintype_card_quotient_center_eq_eight`: RA-loop, nuclear, center, square, and index properties of `CheinLoop G hV4 g₀`.
- `Loop.dihedralFour_isKleinFourCentralQuotient`, `Loop.CheinLoop.dihedralFour_isRALoop`, `Loop.CheinLoop.not_mul_assoc_dihedralFour`: concrete `16`-element dihedral Chein loop witness.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Chein 1974](https://doi.org/10.1090/s0002-9947-1974-0330336-3), *Moufang Loops of Small Order. I*; [Chein 1978](https://doi.org/10.1090/memo/0197), *Moufang loops of small order*; [Chein & Goodaire 1986](https://doi.org/10.1080/00927878608823308), *Loops whose loop rings are alternative*


### Jespers–Leal–Milies Structure Theorem for Nonassociative RA-Loops

`PaperLib.Algebra.Loop.CheinRALoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/CheinRALoop.lean) · 7 public theorems · 3 definitions · 1,341 lines

Classification of arbitrary nonassociative ring-alternative (RA) loops as Chein loops `Loop.CheinLoop G hV4 g₀` over groups with Klein-four central quotient (`[JesLeaMil95]`):

- In any nonassociative RA-loop `L`, the nucleus coincides with the center (`IsRALoop.nucleus_eq_center`), and every square `x * x` lies in `center L` (`IsRALoop.sq_mem_center`).
- Any nonassociative RA-loop `L` contains an index-`2` associative normal subloop `G₀ ⊆ L` with `Z(G₀) = Z(L)` and `G₀ / Z(G₀) ≅ (ℤ/2ℤ)²` such that `L ≃* CheinLoop G₀ hV4 g₀` for some `g₀ ∈ Z(G₀)` (`IsRALoop.exists_subloop_cheinLoop_mulEquiv`, `IsRALoop.exists_cheinLoop_mulEquiv`).
- Consequently, the central quotient `L / Z(L)` has order `8` (`IsRALoop.card_quotient_center_eq_eight`), and every finite nonassociative RA-loop satisfies `|L| = 8 |Z(L)|` (`IsRALoop.card_eq_eight_mul_card_center`).

**Main declarations**

- `Loop.IsRALoop.nucleus_eq_center`: coincidence of nucleus and center in nonassociative RA-loops.
- `Loop.IsRALoop.sq_mem_center`: centrality of squares in nonassociative RA-loops.
- `Loop.IsRALoop.exists_subloop_cheinLoop_mulEquiv`, `Loop.IsRALoop.exists_cheinLoop_mulEquiv`: realization of every nonassociative RA-loop as a Chein loop `CheinLoop G hV4 g₀`.
- `Loop.IsRALoop.card_quotient_center_eq_eight`, `Loop.IsRALoop.card_eq_eight_mul_card_center`: index-`8` law for the center of a nonassociative RA-loop.
- `Loop.OctonionUnitLoop.structure_witness`: concrete `16`-element witness verifying all structural properties on `OctonionUnitLoop`.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Chein & Goodaire 1986](https://doi.org/10.1080/00927878608823308), *Loops whose loop rings are alternative*; [Chein & Goodaire 1990](https://doi.org/10.1016/0021-8693(90)90087-5), *Moufang loops with a unique nonidentity commutator (associator, square)*; [Goodaire 2022](https://doi.org/10.5486/pmd.1983.30.1-2.02), *Alternative loop rings*


### Binary Doubly Even Codes, Code Cocycles, Code Loops, and Griess's Uniqueness Theorem

`PaperLib.Algebra.Loop.CodeCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/CodeCocycle.lean) · 43 public theorems · 7 definitions · 733 lines

This module develops Griess's theory of code cocycles and code loops over arbitrary doubly even binary linear codes $\mathcal{C} \le \mathbb{F}_2^\iota$ (`TauCeti.BinaryCode.IsDoublyEven`):

1. **Binary weight & intersection invariants**: `BinaryWord.quarterWeight`, `BinaryWord.halfInterWeight`, and `BinaryWord.tripleInterParity` (representing $\tfrac{1}{4}\lvert v\rvert \pmod 2$, $\tfrac{1}{2}\lvert v \mathbin{\&} w\rvert \pmod 2$, and $\lvert u \mathbin{\&} v \mathbin{\&} w\rvert \pmod 2$), together with their exact polarization and trilinearity identities over doubly even codes.
2. **Code cocycles and code loops (`Loop.IsCodeCocycle`, `Loop.CodeLoop`, `Loop.IsCodeLoop`)**: proof that every code cocycle is automatically normalized and forms a twisted cocycle with twisting function $\lvert u \mathbin{\&} v \mathbin{\&} w\rvert \pmod 2$, that every code loop is a Moufang loop (hence has two-sided inverses and the inverse property) and is diassociative, and that the natural projection is a nuclear loop extension.
3. **Griess's Uniqueness Theorem**: any two code cocycles on the same doubly even code differ by a normalized $2$-coboundary (proved by splitting the resulting exponent-$2$ central extension over $\mathbb{F}_2$), whence they define isomorphic code loops and equivalent extensions.

**Main declarations**

- `BinaryWord.quarterWeight`, `BinaryWord.halfInterWeight`, `BinaryWord.tripleInterParity`, `BinaryWord.quarterWeight_add`, `BinaryWord.halfInterWeight_add_left`, `BinaryWord.halfInterWeight_add_right`, `BinaryWord.halfInterWeight_self_add`, `BinaryWord.tripleInterParity_add_left`, `BinaryWord.tripleInterParity_self_left`.
- `Loop.IsCodeCocycle`, `Loop.isCodeCocycle_iff`, `Loop.IsCodeCocycle.zero_left`, `Loop.IsCodeCocycle.zero_right`, `Loop.IsCodeCocycle.isTwistedCocycle`, `Loop.CodeLoop`, `Loop.IsCodeLoop`, `Loop.CodeLoop.isMoufang`, `Loop.IsCodeLoop.isMoufang`, `Loop.CodeLoop.hasTwoSidedInverses`, `Loop.CodeLoop.mul_assoc_of_two_gen`.
- `Loop.IsCodeCocycle.areCoboundaryEquiv`, `Loop.CodeLoop.mulEquivOfIsCodeCocycle`, `Loop.CodeLoop.areEquivalentExtensionsOfIsCodeCocycle`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Griess 1986](https://doi.org/10.1016/0021-8693(86)90075-x), *Code loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*


### Commutative Moufang Loops, Bruck's Cube Theorem, and Diassociativity

`PaperLib.Algebra.Loop.CommMoufang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/CommMoufang.lean) · 38 public theorems · 4 definitions · 596 lines

Building on `PaperLib.Algebra.Loop.Basic`, this module develops commutative Moufang loops, proves Bruck's cube theorem (`(x * x) * x ∈ Loop.center L` for every `x : L`), proves Moufang's diassociativity theorem on any 2-generated commutative Moufang subloop (`Loop.subloopClosure {a, b}`), and constructs the canonical 81-element non-associative 3-generated commutative Moufang loop `Loop.CommMoufang81` of exponent 3.

**Main declarations**

- `Loop.IsCommutative.leftNucleus_eq_rightNucleus`, `Loop.IsMoufang.leftInv_eq_rightInv`, `Loop.IsMoufang.leftInv_leftInv`, `Loop.IsMoufang.mul_leftInv`, `Loop.IsMoufang.ldiv_eq_leftInv_mul`, `Loop.IsMoufang.rdiv_eq_mul_leftInv`, `Loop.IsMoufang.mul_self_mul`, `Loop.IsMoufang.mul_mul_self`, `Loop.IsMoufang.mul_mul_mul_eq`, `Loop.IsMoufang.leftInv_mul_of_isCommutative`, `Loop.IsMoufang.sq_mul_mul_assoc_of_isCommutative`, `Loop.commMoufang_sq_mul_mul`: foundational identities for Moufang and commutative Moufang loops.
- `Loop.cube_mem_leftNucleus`, `Loop.cube_mem_center`, `Loop.sq_eq_cube_mul_leftInv`: Bruck's cube theorem showing `(x * x) * x` is central and `x * x = ((x * x) * x) * leftInv x`.
- `Loop.mul_assoc_on_subloopClosure_pair`: Moufang's diassociativity theorem on the subloop generated by any two elements of a commutative Moufang loop.
- `Loop.CommMoufang81`, `Loop.CommMoufang81.equivTuple`, `Loop.CommMoufang81.instFintype`, `Loop.CommMoufang81.card_eq`, `Loop.CommMoufang81.instNontrivial`, `Loop.CommMoufang81.instLoop`, `Loop.CommMoufang81.isCommutative`, `Loop.CommMoufang81.isMoufang`, `Loop.CommMoufang81.cube_eq_one`, `Loop.CommMoufang81.sq_eq_leftInv`, `Loop.CommMoufang81.not_mul_assoc`: explicit 81-element non-associative commutative Moufang loop witness of exponent 3.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Bruck 1960](https://doi.org/10.1007/bf01163269), *Some theorems on Moufang loops*; [Smith 1978](https://doi.org/10.1017/s0305004100055225), *On the nilpotence class of commutative Moufang loops*


### Loop Extensions, Nuclear Actions, Factor Sets, and Extension Classes

`PaperLib.Algebra.Loop.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Extension.lean) · 97 public theorems · 25 definitions · 1,085 lines

Exact and nuclear loop extensions, extension equivalence, the Loop Short Five Lemma, equivalence transfer of nuclearity and loop varieties, normalized sections and factor sets, right loop actions and the section-independent nuclear quotient action, Cartesian factor-set extensions `Loop.CartesianExt` with commutativity and inverse-property characterizations, bundled nuclear extensions `Loop.NuclearExtension`, extension classes `Loop.NuclearExtClass`, and `[Nontrivial]` separating witnesses.

**Main declarations**

- `Loop.IsExtension`, `Loop.IsNuclearExtension`, `Loop.AreEquivalentExtensions`, `Loop.bijective_of_comp_inl_of_proj_comp`, `Loop.areEquivalentExtensions_of_hom`, `Loop.IsNuclearExtension.of_equiv`, `Loop.IsCommutative.of_equiv`, `Loop.HasTwoSidedInverses.of_equiv`, `Loop.HasInverseProperty.of_equiv`, `Loop.IsLeftBol.of_equiv`: loop extensions, Short Five Lemma, and equivalence transfer.
- `Loop.IsNormalizedSection`, `Loop.exists_normalizedSection`, `Loop.sectionFactorSet`, `Loop.addSectionFactorSet`, `Loop.existsUnique_section_mul_inl`: sections and factor sets.
- `Loop.IsRightLoopAction`, `Loop.IsRightLoopAction.toAddEquiv`, `Loop.trivialRightAction`, `Loop.isRightLoopAction_trivialRightAction`, `Loop.addNuclearAction`, `Loop.inl_mul_eq_mul_inl_addNuclearAction`, `Loop.isRightLoopAction_addNuclearAction`, `Loop.addNuclearAction_eq_of_conj_eq`, `Loop.addNuclearAction_eq_of_areEquivalentExtensions`, `Loop.addNuclearAction_eq_trivial_of_isCommutative`, `Loop.nuclear_section_mul_inl_mul`: right loop actions, nuclear quotient action, and nuclear coset multiplication.
- `Loop.CartesianExt`, `Loop.IsNormalizedFactorSet`, `Loop.CartesianExt.loopOfAction`, `Loop.CartesianExt.inl`, `Loop.CartesianExt.proj`, `Loop.CartesianExt.sec`, `Loop.CartesianExt.isNuclearExtension`, `Loop.CartesianExt.addNuclearAction_eq`, `Loop.CartesianExt.isNormalizedSection_sec`, `Loop.CartesianExt.addSectionFactorSet_sec`, `Loop.areEquivalentExtensions_cartesianExt_of_section`: Cartesian factor-set extensions.
- `Loop.CartesianExt.isCommutative_iff`, `Loop.CartesianExt.hasTwoSidedInverses_iff`, `Loop.CartesianExt.hasLeftInverseProperty_iff`, `Loop.CartesianExt.hasRightInverseProperty_iff`, `Loop.CartesianExt.hasInverseProperty_iff`, `Loop.NuclearExtension`, `Loop.NuclearExtension.equivSetoid`, `Loop.NuclearExtClass`, `Loop.NuclearExtClass.mk`, `Loop.NuclearExtClass.mk_eq_mk_iff`, `Loop.NuclearExtension.ofCartesianExt`, `Loop.bolNuclearExtension`, `Loop.exists_nonNuclear_extension`: characterizations, classes, and `[Nontrivial]` witnesses.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Bruck & Paige 1956](https://doi.org/10.2307/1969612), *Loops Whose Inner Mappings are Automorphisms*


### Griess's Inductive Existence Construction and Coordinate Polynomials for Code Loops

`PaperLib.Algebra.Loop.GriessConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/GriessConstruction.lean) · 43 public theorems · 15 definitions · 1,092 lines

This module formalizes Griess's (1986) inductive existence construction and canonical basis coordinate polynomials for code cocycles and code loops over arbitrary doubly even binary linear codes $\mathcal{C} \le \mathbb{F}_2^\iota$:

1. **One-step subcode decomposition**: for a subcode $U \le \mathbb{F}_2^\iota$ and a word $b \notin U$, the one-step extension $U' = U \oplus \mathbb{F}_2 b$ (`Loop.griessStepSubcode`) with canonical $\mathbb{F}_2$-linear coordinate isomorphism `Loop.griessStepEquiv : griessStepSubcode U b ≃ₗ[ZMod 2] U × ZMod 2` and doubly-evenness characterization `Loop.isDoublyEven_griessStepSubcode_iff`.
2. **Canonical one-step extension**: the closed bilinear coset extension `Loop.griessCanonicalStep` extending a code cocycle $\theta_0$ on $U$ to $U' = U \oplus \mathbb{F}_2 b$, proved to satisfy `Loop.IsCodeCocycle` via `Loop.isCodeCocycle_griessCanonicalStep`.
3. **Inductive prefix tower and coordinate polynomials**: prefix subcodes `Loop.griessPrefixCode`, the inductive canonical cocycle tower `Loop.griessCanonicalPrefixCocycle` with restriction compatibility `Loop.griessCanonicalPrefixCocycle_restrict`, the canonical basis cocycle `Loop.griessCocycle`, prefix-sum formula `Loop.griessCocycle_eq_sum_prefix`, and cubic coordinate polynomial expansion `Loop.griessCocycle_eq_cubic_sum`.
4. **Unconditional existence, cardinality, and classification**: `Loop.canonicalCodeCocycle`, `Loop.exists_isCodeCocycle`, `Loop.natCard_codeLoop`, and `Loop.exists_codeLoop` establishing that every doubly even binary linear code over a finite coordinate set admits a diassociative Moufang code loop of exact order $2^{\dim_{\mathbb{F}_2}\mathcal{C} + 1}$, unique up to loop isomorphism and central extension equivalence, complemented by non-associative positive and sharpness counterexample witnesses.

**Main declarations**

- `Loop.griessStepSubcode`, `Loop.griessStepInl`, `Loop.griessStepGen`, `Loop.griessStepEquiv`, `Loop.isDoublyEven_griessStepSubcode_iff`.
- `Loop.griessCanonicalStep`, `Loop.isCodeCocycle_griessCanonicalStep`.
- `Loop.griessPrefixCode`, `Loop.griessLastEquiv`, `Loop.griessCanonicalPrefixCocycle`, `Loop.isCodeCocycle_griessCanonicalPrefixCocycle`, `Loop.griessCanonicalPrefixCocycle_restrict`.
- `Loop.griessCocycle`, `Loop.griessCocycle_eq_canonicalPrefix`, `Loop.isCodeCocycle_griessCocycle`, `Loop.griessCocycle_eq_sum_prefix`, `Loop.griessCocycle_eq_cubic_sum`.
- `Loop.canonicalCodeCocycle`, `Loop.isCodeCocycle_canonicalCodeCocycle`, `Loop.exists_isCodeCocycle`, `Loop.natCard_codeLoop`, `Loop.exists_codeLoop`.
- `Loop.exists_nontrivial_nonAssoc_codeLoop`, `Loop.not_isCodeCocycle_griessCanonicalStep_of_not_doublyEven`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Griess 1986](https://doi.org/10.1016/0021-8693(86)90075-x), *Code loops*; [Chein 1978](https://doi.org/10.1090/memo/0197), *Moufang loops of small order*


### Half-Homomorphisms, Scott's Theorem, and Moufang Loop Structure

`PaperLib.Algebra.Loop.HalfHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/HalfHom.lean) · 88 public theorems · 16 definitions · 1,018 lines

Theory of multiplicative half-homomorphisms, anti-homomorphisms, and bundled half-isomorphisms `HalfMulEquiv`, W. R. Scott's 1957 theorem classifying half-homomorphisms between groups as homomorphisms or anti-homomorphisms, an explicit separating witness on `Equiv.Perm (Fin 3)`, and the structural identities of Moufang loops: equivalence with left-and-right Bol loops, all four Moufang identities, alternativity and flexibility, coincidence of the three nuclei, invertibility and commutativity preservation of half-isomorphisms between Moufang loops, and Chein's theorem that every Moufang loop of exponent two is an abelian group.

**Main declarations**

- `IsHalfHom`, `IsAntiHom`, `IsHalfIso`, `HalfMulEquiv`, `HalfMulEquiv.refl`, `HalfMulEquiv.trans`, `HalfMulEquiv.ofMulEquiv`, `HalfMulEquiv.ofMulEquivOp`, `IsHalfHom.map_sq`, `IsHalfHom.map_one`, `IsHalfHom.map_leftInv`, `IsHalfHom.map_rightInv`, `IsHalfHom.map_inv`: half-homomorphisms, anti-homomorphisms, half-isomorphisms, and preservation of identity, squares, inverses, and commutativity.
- `IsHalfHom.map_mul_ne_of_ne`, `IsHalfHom.map_mul_self_right`, `IsHalfHom.hom_or_antiHom`, `IsHalfHom.toMonoidHomSum`, `HalfMulEquiv.toMulEquivSum`, `HalfMulEquiv.symm`, `HalfMulEquiv.toGroupMulEquiv`, `exists_isHalfIso_not_monoidHom_perm_fin3`: W. R. Scott's theorem on half-homomorphisms of groups and the symmetric-group inversion witness.
- `Loop.isMoufang_iff_leftBol_and_rightBol`, `Loop.IsMoufang.moufang_left_outer`, `Loop.IsMoufang.moufang_right_outer`, `Loop.IsMoufang.moufang_middle_right`, `Loop.IsMoufang.moufang_middle_left`, `Loop.IsMoufang.isLeftAlternative`, `Loop.IsMoufang.isRightAlternative`, `Loop.IsMoufang.toIsFlexible`, `Loop.IsMoufang.toIsAlternative`, `Loop.IsMoufang.leftNucleus_eq_nucleus`, `Loop.IsMoufang.midNucleus_eq_nucleus`, `Loop.IsMoufang.rightNucleus_eq_nucleus`, `HalfMulEquiv.symmOfIsMoufang`, `Loop.IsMoufang.mul_comm_of_sq_eq_one`, `Loop.IsMoufang.mul_assoc_of_sq_eq_one`, `Loop.IsMoufang.commGroupOfSqEqOne`: Moufang loop characterizations, four Moufang laws, nuclei, half-isomorphism symmetry, and Chein's exponent-two theorem.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Scott 1957](https://doi.org/10.1090/s0002-9939-1957-0095890-3), *Half-Homomorphisms of Groups*; [Bruck 1960](https://doi.org/10.1007/bf01163269), *Some theorems on Moufang loops*; [Grishkov & Zavarnitsine 2005](https://doi.org/10.1017/s0305004105008388), *Lagrange's theorem for Moufang loops*


### Inner Mappings, Normal Subloops, Quotient Loops, and Factor Groups

`PaperLib.Algebra.Loop.InnerMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/InnerMapping.lean) · 106 public theorems · 18 definitions · 928 lines

Bruck's inner mapping permutations (`leftInnerPerm`, `rightInnerPerm`, `conjInnerPerm`, `midInnerPerm`), the multiplication and inner mapping groups of a loop, the general inner-mapping coset product expansion, normal subloops and their equivalence with coset equalities, quotient loops with universal property and first isomorphism theorem, Nishigori's factor group theorem for loop homomorphisms into groups, and `[Nontrivial]` separating witnesses.

**Main declarations**

- `Loop.leftInnerPerm`, `Loop.rightInnerPerm`, `Loop.conjInnerPerm`, `Loop.midInnerPerm`, `Loop.midInnerPerm_eq_innerPerm`, `Loop.conjInnerPerm_mul_of_mem_nucleus`: Bruck's inner mapping permutations, inverse formulas, homomorphism equivariance, and behavior on nuclei.
- `Loop.mulGroup`, `Loop.innerMappingGroup`, `Loop.innerMappingGroup_eq_closure`: the multiplication group and Bruck's generator theorem for the inner mapping group.
- `Loop.mul_mul_eq_mul_innerPerm`, `Loop.mul_mul_eq_mul_conjInnerPerm_of_mem_nucleus`: general inner-mapping coset product expansion and its nuclear specialization.
- `Loop.IsNormalSubloop`, `Loop.isNormalSubloop_iff_generators`, `Loop.isNormalSubloop_iff_coset`, `Loop.isNormalSubloop_ker`, `Loop.normalSetoid`, `Loop.Quotient`, `Loop.Quotient.instLoop`, `Loop.Quotient.mk'`, `Loop.Quotient.lift`, `Loop.Quotient.kerEquivRange`: normal subloops, two-sided congruences, quotient loops, and the first isomorphism theorem.
- `Loop.rangeSubgroup`, `Loop.Quotient.groupOfHomToGroup`, `Loop.Quotient.liftGroupHom`, `Loop.Quotient.equivRangeGroup`: Nishigori's factor group theorem for homomorphisms into groups.
- `Loop.leftInnerPerm_ne_one_commLoop6`, `Loop.conjInnerPerm_ne_one_leftBolLoop8`, `Loop.exists_isNormalSubloop_leftBolLoop8`, `Loop.exists_not_isNormalSubloop_leftBolLoop8`, `Loop.LeftBolLoop8.toKleinFour`, `Loop.LeftBolLoop8.quotient_nontrivial`: `[Nontrivial]` positive and negative witnesses.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Bruck & Paige 1956](https://doi.org/10.2307/1969612), *Loops Whose Inner Mappings are Automorphisms*; [Kepka & Niemenmaa 1993](https://doi.org/10.1007/bf01198806), *On loops with cyclic inner mapping groups*; [Kreuzer 1998](https://doi.org/10.1017/s0305004197001771), *Inner mappings of Bruck loops*


### Opposite Loops, Principal Loop Isotopes, and Universal Properties

`PaperLib.Algebra.Loop.Isotope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Isotope.lean) · 42 public theorems · 10 definitions · 438 lines

Opposite loops (`MulOpposite.instLoop`), principal loop isotopes (`Loop.PrincipalIsotope`), general loop isotopisms (`Loop.IsIsotopism`) and Bruck–Albert's reduction of arbitrary isotopisms to principal isotopes (`Loop.IsIsotopism.mulEquivPrincipalIsotope`), and the left semi-universal, right semi-universal, semi-universal, and universal property modifiers for loop properties.

**Main declarations**

- `MulOpposite.instLoop`, `MulOpposite.op_ldiv`, `MulOpposite.op_rdiv`, `MulOpposite.leftInv_op`, `MulOpposite.rightInv_op`, `Loop.hasTwoSidedInverses_mulOpposite_iff`, `Loop.hasLeftInverseProperty_mulOpposite_iff`, `Loop.hasRightInverseProperty_mulOpposite_iff`, `Loop.hasInverseProperty_mulOpposite_iff`, `Loop.isLeftBol_mulOpposite_iff`, `Loop.isRightBol_mulOpposite_iff`, `Loop.isMoufang_mulOpposite_iff`: opposite loop structure and variety/inverse-property dualities.
- `Loop.PrincipalIsotope`, `Loop.PrincipalIsotope.instLoop`, `Loop.PrincipalIsotope.equivSelfOneOne`, `Loop.PrincipalIsotope.mulOppositeRightEquiv`, `Loop.IsIsotopism`, `Loop.PrincipalIsotope.isIsotopism`, `Loop.IsIsotopism.mulEquivPrincipalIsotope`: principal loop isotopes and general isotopisms.
- `Loop.IsLeftSemiUniversal`, `Loop.IsRightSemiUniversal`, `Loop.IsSemiUniversal`, `Loop.IsUniversal`, `Loop.isUniversal_iff_forall_isIsotopism`: universal and semi-universal properties of loops.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Albert 1944](https://doi.org/10.1090/s0002-9947-1944-0010597-1), *Quasigroups. II*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*


### Kepka's Isotopy Theorem for Countable Quasigroups

`PaperLib.Algebra.Loop.KepkaIsotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/KepkaIsotopy.lean) · 4 public theorems · 1 definitions · 589 lines

Every countable quasigroup `(Q, *)` of order at least $3$ is isotopic to a quasigroup having no nonempty proper subquasigroups (Kepka 1978), together with the $3$-element simple witness `Quasigroup.KepkaFin3` (`x * y = -(x + y) + 1` on `Fin 3`).

**Main declarations**

- `Quasigroup.exists_isotope_no_proper_subquasigroup_of_countable`: every countable quasigroup `Q` with `3 ≤ ENat.card Q` admits permutations `π₁, π₂, π` such that `Isotope Q π₁ π₂ π` has no nonempty proper subquasigroup.
- `Quasigroup.exists_isotopic_no_proper_subquasigroup_of_countable`: unbundled `Quasigroup Q` formulation of Kepka's isotopy theorem with an explicit `Isotopism`.
- `Quasigroup.KepkaFin3`, `Quasigroup.KepkaFin3.eq_top_of_nonempty`, `Quasigroup.KepkaFin3.isSimple`: $3$-element simple quasigroup devoid of nonempty proper subquasigroups.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Kepka & Niemenmaa 1993](https://doi.org/10.1007/bf01198806), *On loops with cyclic inner mapping groups*; [Albert 1944](https://doi.org/10.1090/s0002-9947-1944-0010597-1), *Quasigroups. II*


### Left Loops: Unital Left Quasigroups

`PaperLib.Algebra.Loop.LeftLoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/LeftLoop.lean) · 8 public theorems · 2 definitions · 130 lines

Foundational theory of left loops (`LeftLoop`), defined as left quasigroups equipped with a two-sided identity element (`[LeftQuasigroup Q]`, `[MulOneClass Q]`):

1. **Definition and bridges (`LeftLoop`, `Loop.toLeftLoop`, `Prod.instLeftLoop`)**: A left loop is a unital magma `(Q, *, 1)` that is also a left quasigroup (`x * (x \ y) = y` and `x \ (x * y) = y`). Every two-sided `Loop` (and hence every `Group` via `Group.toLoop`, as well as `PUnit`, `Loop.CommLoop6`, `Loop.LeftBolLoop8`, and `Loop.OctonionUnitLoop`) canonically inherits a `LeftLoop` structure without `MulOneClass` diamonds, and binary products inherit `Prod.instLeftLoop`.
2. **Basic cancellation and homomorphism API (`LeftLoop.one_ldiv`, `LeftLoop.ldiv_self`, `LeftLoop.eq_of_ldiv_eq_one`, `LeftLoop.mul_left_injective`, `LeftLoop.mul_left_bijective`, `LeftLoop.map_ldiv`)**: left division by `1` is the identity, `x \ x = 1`, left multiplication is bijective, and every `MulOneClass` homomorphism between left loops preserves left division.

**Main declarations**

- `LeftLoop`, `LeftLoop.ext`, `LeftLoop.ofLeftQuasigroup`, `Loop.toLeftLoop`, `Prod.instLeftLoop`: left loop class, extensionality, and canonical bridges from `Loop` and products.
- `LeftLoop.one_ldiv`, `LeftLoop.ldiv_self`, `LeftLoop.eq_of_ldiv_eq_one`, `LeftLoop.mul_left_injective`, `LeftLoop.mul_left_surjective`, `LeftLoop.mul_left_bijective`, `LeftLoop.map_ldiv`: elementary identities, bijectivity of left translations, and preservation by `MulOneClass` homomorphisms.

**Sources**: [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Robinson 1966](https://doi.org/10.1090/s0002-9947-1966-0194545-4), *Bol loops*; [Kreuzer 1998](https://doi.org/10.1017/s0305004197001771), *Inner mappings of Bruck loops*


### Medial Quasigroups and the Bruck--Murdoch--Toyoda Theorem

`PaperLib.Algebra.Loop.Medial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Medial.lean) · 34 public theorems · 11 definitions · 583 lines

Building on `PaperLib.Algebra.Loop.Basic`, this module develops medial (entropic) quasigroups and loops, proves the Eckmann--Hilton promotion of medial loops to commutative groups, constructs affine quasigroups `Quasigroup.Affine A φ ψ z` (`x * y = φ x + ψ y + z`) over additive commutative groups together with their mediality criterion `φ ∘ ψ = ψ ∘ φ`, and proves the Bruck--Murdoch--Toyoda representation theorem: every nonempty medial quasigroup `Q` is isomorphic (around any chosen basepoint `e : Q`) to an affine quasigroup on the Toyoda abelian group `Quasigroup.ToyodaGroup Q e` with commuting automorphisms. Both non-associative and empty sharpness witnesses (`Loop.CommLoop6` and `PEmpty`) are included.

**Main declarations**

- `Quasigroup.Medial`, `Quasigroup.medial_iff`, `Prod.instMedialQuasigroup`, `Pi.instQuasigroup`, `Pi.instMedialQuasigroup`, `Quasigroup.Medial.of_mulEquiv`, `Quasigroup.medial_congr`, `PEmpty.instQuasigroup`, `PEmpty.instMedialQuasigroup`: mediality mixin class for quasigroups, closure under binary and indexed products, isomorphism invariance, and empty quasigroup instance.
- `Loop.mul_comm_of_medial`, `Loop.mul_assoc_of_medial`, `Loop.commGroupOfMedial`, `Loop.CommLoop6.not_medial`: Eckmann--Hilton commutativity and associativity for medial loops, promotion to `CommGroup`, and nontrivial non-medial finite witness `Loop.CommLoop6`.
- `Quasigroup.Affine`, `Quasigroup.Affine.equiv`, `Quasigroup.Affine.instQuasigroup`, `Quasigroup.Affine.mapEquiv`, `Quasigroup.medial_affine_iff`, `Quasigroup.Affine.medial_of_commute`: affine quasigroups `x * y = φ x + ψ y + z` over additive commutative groups and characterization of mediality via commutation of `φ` and `ψ`.
- `Quasigroup.ToyodaGroup`, `Quasigroup.ToyodaGroup.instAddCommGroup`, `Quasigroup.toyodaLeftAut`, `Quasigroup.toyodaRightAut`, `Quasigroup.toyodaConst`, `Quasigroup.toyodaLeftAut_commute`, `Quasigroup.toyodaEquiv`, `Quasigroup.exists_affine_of_medial`, `Quasigroup.not_exists_affine_pempty`: Toyoda abelian group construction around a basepoint, commuting automorphisms, the Bruck--Murdoch--Toyoda representation theorem, and emptiness sharpness witness.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*


### Moufang's Theorem and Diassociativity of Moufang Loops

`PaperLib.Algebra.Loop.MoufangAssociativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/MoufangAssociativity.lean) · 31 public theorems · 12 definitions · 1,069 lines

This module establishes Moufang's theorem and diassociativity for arbitrary Moufang loops:

- Every Moufang loop satisfies Bruck's left-right inner mapping identity `leftInnerPerm a b = rightInnerPerm (leftInv b) (leftInv a)` (`IsMoufang.leftInnerPerm_eq_rightInnerPerm_leftInv`), so the associativity predicate `Loop.Associates u v w` is invariant under all six permutations (`IsMoufang.associates_perm`) and under inversion of any subset of its arguments.
- Using Moufang's shift lemma (`IsMoufang.associates_mul_left_iff`), the universal square lemma (`IsMoufang.associates_mul_self`), and integer power associativity (`Loop.intPow`, `IsMoufang.associates_intPow`), word-length induction on three generators yields **Moufang's theorem**: whenever `Associates a b c` holds in a Moufang loop `L`, the generated subloop `subloopClosure {a, b, c}` is associative (a group).
- Setting `c = 1` gives **diassociativity** (`Loop.IsDiassociativeLoop`): any two elements of a Moufang loop generate an associative subloop (a group).

**Main declarations**

- `Loop.IsDiassociativeLoop`, `Loop.isDiassociativeLoop_def`, `Loop.isDiassociativeLoop_iff`: predicate asserting that every two-generator subloop of a loop `L` is associative.
- `Loop.natPow`, `Loop.intPow`: natural and integer powers in an arbitrary loop `L` via right recursion and `Loop.leftInv`.
- `Loop.IsSubloop.toLoop`, `Loop.IsSubloop.groupOfMulAssoc`: canonical `Loop` and associative `Group` structures on a subloop carrier `↥S`.
- `Loop.IsMoufang.leftInnerPerm_eq_rightInnerPerm_leftInv`, `Loop.IsMoufang.associates_rev_inv`, `Loop.IsMoufang.associates_inv_right`, `Loop.IsMoufang.associates_inv_left`, `Loop.IsMoufang.associates_inv_mid`, `Loop.IsMoufang.associates_perm`: inner-mapping duality and `S₃ × {±1}³` invariance of `Associates` in Moufang loops.
- `Loop.IsMoufang.associates_mul_left_iff`, `Loop.IsMoufang.associates_mul_self`, `Loop.IsMoufang.natPow_mul_comm`, `Loop.IsMoufang.natPow_add`, `Loop.IsMoufang.intPow_neg`, `Loop.IsMoufang.intPow_add`, `Loop.IsMoufang.associates_intPow`, `Loop.IsMoufang.associates_intPow_intPow`: shift, squaring, and power-associativity lemmas.
- `Loop.IsMoufang.associates_subloopClosure`, `Loop.IsMoufang.mul_assoc_of_associates_subloopClosure`, `Loop.IsMoufang.isAssociative_subloopClosure`, `Loop.IsMoufang.mul_assoc_of_two_gen`, `Loop.IsMoufang.isDiassociativeLoop`, `Loop.IsMoufang.groupOfSubloopClosure`, `Loop.IsMoufang.groupOfTwoGen`: Moufang's theorem, diassociativity, and induced subgroup structures.
- `Loop.OctonionUnitLoop.isDiassociativeLoop`, `Loop.OctonionUnitLoop.mul_assoc_associating_three`: concrete non-associative witnesses on the `16`-element Cayley–Dickson octonion unit loop.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Bruck 1960](https://doi.org/10.1007/bf01163269), *Some theorems on Moufang loops*; [Grishkov & Zavarnitsine 2005](https://doi.org/10.1017/s0305004105008388), *Lagrange's theorem for Moufang loops*


### Central Extensions, Torsion Centers, and Central Nilpotency of Loops

`PaperLib.Algebra.Loop.Nilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Nilpotent.lean) · 61 public theorems · 17 definitions · 1,201 lines

Flags: 1 formalization caveat

Reusable theory extending `PaperLib.Algebra.Loop.Extension` with:

- the canonical commutative group structure on the center `Loop.centerGroup` and its torsion subgroups `Loop.centerTorsion` / `Loop.centerTorsionSet` (`Z_p(L)`), including elementary abelian structure and rank for primes `p`;
- order and cardinality factorization `Nat.card L = Nat.card (Loop.Quotient N hN) * Nat.card N` for normal subloops of a loop;
- the upper central series `Loop.upperCentralSeries` (`Z_{(i)}(L)`), monotonicity, normality, the quotient identity `Z_{(i+1)}(L) / Z_{(i)}(L) ≃ Z(L / Z_{(i)}(L))`, central nilpotency `Loop.IsCentrallyNilpotent`, `Loop.nilpotencyClass`, isomorphism transfer, group compatibility, quotient/central-extension permanence, non-triviality of the center of nontrivial nilpotent loops, and associativity/commutativity when `|L / Z(L)| ≤ 2`;
- left-associated loop powers `Loop.powLeft` and center/power characterizations for central Cartesian extensions `Loop.CartesianExt (Loop.trivialRightAction Q Z) θ`;
- positive and negative `[Nontrivial]` non-associative witnesses (`Loop.LeftBolLoop8` is centrally nilpotent of class 2; `Loop.CommLoop6` has trivial center and is not centrally nilpotent).

**Main declarations**

- `Loop.subloopLoop`, `Loop.subloopNucleusGroup`, `Loop.centerGroup`, `Loop.centerTorsion`, `Loop.centerTorsionSet`, `Loop.centerTorsion_isElemAbelian`, `Loop.centerTorsion_orderOf_dvd`, `Loop.natCard_centerTorsion_eq_prime_pow`: subloops, commutative group structure on `center L`, `p`-torsion subgroup `Z_p(L)`, and elementary abelian rank characterization.
- `Loop.IsNormalSubloop.quotientProdEquiv`, `Loop.IsNormalSubloop.natCard_eq_quotient_mul`: coset bijection and order factorization for normal subloops.
- `Loop.isNormalSubloop_preimage`, `Loop.upperCentralSeries`, `Loop.isNormalSubloop_upperCentralSeries`, `Loop.upperCentralSeries_mono`, `Loop.upperCentralSeriesSuccQuotientEquivCenter`: preimages of normal subloops and the upper central series.
- `Loop.IsCentrallyNilpotent`, `Loop.nilpotencyClass`, `Loop.IsCentrallyNilpotent.of_equiv`, `Loop.isCentrallyNilpotent_group_iff`, `Loop.IsCentrallyNilpotent.quotient`, `Loop.IsCentrallyNilpotent.of_centralExtension`, `Loop.IsCentrallyNilpotent.nontrivial_center`, `Loop.card_quotient_center_le_two_imp_mul_assoc`: central nilpotency, class, permanence, and index-2 center-quotient associativity.
- `Loop.powLeft`, `Loop.CartesianExt.mem_center_trivialAction_iff`, `Loop.CartesianExt.sec_powLeft_trivialAction`, `Loop.CartesianExt.mem_centerTorsionSet_trivialAction_iff`: loop powers and center/torsion characterizations in central Cartesian extensions.
- `Loop.LeftBolLoop8.isCentrallyNilpotent`, `Loop.LeftBolLoop8.nilpotencyClass_eq_two`, `Loop.CommLoop6.center_eq_singleton`, `Loop.CommLoop6.not_isCentrallyNilpotent`: finite `[Nontrivial]` non-associative witnesses.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Smith 1978](https://doi.org/10.1017/s0305004100055225), *On the nilpotence class of commutative Moufang loops*; [Kepka & Niemenmaa 1993](https://doi.org/10.1007/bf01198806), *On loops with cyclic inner mapping groups*


### Quasigroup Parastrophes, Subquasigroups, Normal Congruences, and Distributive Quasigroups

`PaperLib.Algebra.Loop.Parastrophe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Parastrophe.lean) · 65 public theorems · 33 definitions · 1,143 lines

Foundational theory of subgroupoids, subquasigroups, normal congruences, normal subquasigroups, quotient quasigroups, the five parastrophes (conjugates) of a quasigroup, and distributive quasigroups (idempotence, translation automorphisms, flexibility, parastrophe invariance, empty left and right nuclei for nontrivial distributive quasigroups, coset subquasigroups and normality, and distributivity of quotients).

**Main declarations**

- `Quasigroup.IsSubgroupoid`, `Quasigroup.IsSubquasigroup`, `Quasigroup.IsSubquasigroup.toSubgroupoid`, `Quasigroup.IsSubquasigroup.quasigroup`, `Quasigroup.loop_isSubloop_iff`, `Quasigroup.group_isSubloop_tfae`: subgroupoids, subquasigroups, and characterizations for loops and groups.
- `Quasigroup.IsNormalCongruence`, `Quasigroup.IsNormalSubquasigroup`, `Quasigroup.normalSetoid`, `Quasigroup.Quotient`, `Quasigroup.Quotient.instQuasigroup`, `Quasigroup.Quotient.equivLeftCosets`, `Quasigroup.Quotient.equivRightCosets`: normal congruence relations, normal subquasigroups, quotient quasigroups, and coset bijections.
- `Quasigroup.ParastropheLdiv`, `Quasigroup.ParastropheRdiv`, `Quasigroup.ParastropheOp`, `Quasigroup.ParastropheOpRdiv`, `Quasigroup.ParastropheOpLdiv`, `Quasigroup.isSubquasigroup_parastropheLdiv_iff`, `Quasigroup.isSubquasigroup_parastropheRdiv_iff`, `Quasigroup.isSubquasigroup_parastropheOp_iff`, `Quasigroup.isSubquasigroup_parastropheOpRdiv_iff`, `Quasigroup.isSubquasigroup_parastropheOpLdiv_iff`: the five parastrophes of a quasigroup and subquasigroup invariance.
- `Quasigroup.IsLeftDistributive`, `Quasigroup.IsRightDistributive`, `Quasigroup.IsDistributive`, `Quasigroup.IsDistributive.mul_self`, `Quasigroup.IsDistributive.leftMulEquiv`, `Quasigroup.IsDistributive.rightMulEquiv`, `Quasigroup.IsDistributive.flexible`, `Quasigroup.isDistributive_parastropheLdiv`, `Quasigroup.isDistributive_parastropheRdiv`, `Quasigroup.isDistributive_parastropheOp`, `Quasigroup.isDistributive_parastropheOpRdiv`, `Quasigroup.isDistributive_parastropheOpLdiv`, `Quasigroup.leftNucleus`, `Quasigroup.rightNucleus`, `Quasigroup.IsDistributive.leftNucleus_eq_empty`, `Quasigroup.IsDistributive.rightNucleus_eq_empty`, `Quasigroup.leftCoset`, `Quasigroup.rightCoset`, `Quasigroup.IsDistributive.isSubquasigroup_leftCoset`, `Quasigroup.IsDistributive.isSubquasigroup_rightCoset`, `Quasigroup.IsDistributive.leftCosetMulEquiv`, `Quasigroup.IsDistributive.rightCosetMulEquiv`, `Quasigroup.IsDistributive.isNormalSubquasigroup_leftCoset`, `Quasigroup.IsDistributive.isNormalSubquasigroup_rightCoset`, `Quasigroup.IsDistributive.isDistributive_quotient`: distributive quasigroups, nuclei, cosets, and quotients.
- `Quasigroup.MidpointZMod3`, `Quasigroup.AffineGF4`: concrete finite `[Nontrivial]` commutative and non-commutative distributive quasigroup witnesses.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Albert 1944](https://doi.org/10.1090/s0002-9947-1944-0010597-1), *Quasigroups. II*


### Ring-Alternative Loops, Chein–Goodaire's Criterion, and Separating Witnesses

`PaperLib.Algebra.Loop.RingAlternative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/RingAlternative.lean) · 28 public theorems · 6 definitions · 836 lines

A loop `L` is a *ring-alternative loop* (*RA loop*) if its loop algebra `MonoidAlgebra R L` over every commutative ring `R` is an alternative ring (`IsAlternative (MonoidAlgebra R L)`). By Chein–Goodaire's intrinsic loop-theoretic characterization, `L` is an RA loop if and only if the integral loop ring `MonoidAlgebra ℤ L` is alternative, if and only if for every triple `u, v, w` in `L`:

- **(a)** if `(u * v) * w = u * (v * w)`, then all six permutations of `u, v, w` associate; and
- **(b)** if `(u * v) * w ≠ u * (v * w)`, then `(u * v) * w = u * (w * v) = v * (u * w)`.

**Main declarations**

- `Loop.IsRALoop`, `Loop.isRALoop_def`, `Loop.isRALoop_iff`, `Loop.Associates`, `Loop.associates_def`, `Loop.associates_iff`: ring-alternative loops and the associativity predicate on triples.
- `Loop.IsRALoop.isAlternative_monoidAlgebra`, `Loop.isRALoop_iff_int`, `Loop.IsRALoop.isMoufang`, `Loop.IsRALoop.associates_perm`, `Loop.IsRALoop.mul_eq_of_not_associates`, `Loop.isRALoop_iff_cheinGoodaire`, `Loop.isRALoop_iff_cheinGoodaire_of_not_mul_assoc`, `Loop.MulEquiv.isRALoop_iff`, `Loop.Group.isRALoop`, `Loop.IsRALoop.prod_commGroup`: Chein–Goodaire's characterization, invariance, and closure properties of RA loops.
- `Loop.OctonionUnitLoop.isRALoop`: the `16`-element Cayley–Dickson octonion unit loop is a nonassociative RA loop.
- `Loop.CheinMoufangDouble`, `Loop.CheinMoufangDouble.instLoop`, `Loop.CheinMoufangDouble.isMoufang`, `Loop.CheinMoufangDouble.not_mul_assoc_perm_fin3`, `Loop.CheinMoufangDouble.not_isRALoop_perm_fin3`, `Loop.exists_fintype_isMoufang_and_not_isRALoop`: Chein's Moufang double `M(G, 2)` and the `12`-element Moufang non-RA loop `M(S₃, 2)`.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Okubo 1995](https://doi.org/10.1017/cbo9780511524479), *Introduction to Octonion and Other Non-Associative Algebras in Physics*; [Chein & Goodaire 1986](https://doi.org/10.1080/00927878608823308), *Loops whose loop rings are alternative*; [Goodaire 2022](https://doi.org/10.5486/pmd.1983.30.1-2.02), *Alternative loop rings*; [Chein & Goodaire 1990](https://doi.org/10.1016/0021-8693(90)90087-5), *Moufang loops with a unique nonidentity commutator (associator, square)*


### Subquasigroups, Multiplication Groups, Isotopies, and Simplicity

`PaperLib.Algebra.Loop.Subquasigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Subquasigroup.lean) · 98 public theorems · 26 definitions · 1,376 lines

Subquasigroups of a quasigroup (including empty subquasigroups via `IsSubquasigroup₀`, bridged to nonempty `IsSubquasigroup` from `PaperLib.Algebra.Loop.Parastrophe`), Wall's bound on proper subquasigroups, the quasigroup multiplication and inner multiplication groups, the bridge between quasigroups and Latin squares with isotopy and explicit `Isotope` carriers, quasigroup congruences, Phillips--Smith's two-transitivity criterion for simplicity, the order-$4$ subquasigroup characterization of non-simplicity, and finite `[Nontrivial]` separating witnesses.

**Main declarations**

- `Quasigroup.IsSubquasigroup₀`, `Quasigroup.IsSubquasigroup.isSubquasigroup₀`, `Quasigroup.Subquasigroup`, `Quasigroup.Subquasigroup.ofIsSubquasigroup`, `Quasigroup.Subquasigroup.isSubquasigroup_of_nonempty`, `Quasigroup.Subquasigroup.subquasigroupClosure`, `Quasigroup.Subquasigroup.instQuasigroup`, `Quasigroup.isSubquasigroup₀_of_finite_mul_mem`, `Quasigroup.Subquasigroup.ofFiniteMulMem`: subquasigroups, bridges with `Parastrophe`, complete lattice structure, closure, and finite multiplicative closure.
- `Quasigroup.Subquasigroup.two_mul_ncard_le`, `Quasigroup.Subquasigroup.ncard_le_half`, `Quasigroup.Subquasigroup.two_mul_card_le`, `Quasigroup.Subquasigroup.card_le_half`: Wall's cardinality bound on proper subquasigroups.
- `Quasigroup.mulGroup`, `Quasigroup.innerMulGroup`, `Quasigroup.instIsPretransitiveMulGroup`, `Quasigroup.mulGroup_eq_loop_mulGroup`: quasigroup multiplication and inner multiplication groups.
- `Quasigroup.toLatinSquare`, `Quasigroup.ofLatinSquare`, `Quasigroup.Isotopism`, `Quasigroup.Isotopic`, `Quasigroup.isotopic_iff_latinSquare`, `Quasigroup.isotopicMap`, `Quasigroup.Isotope`: Latin square and isotopy bridge.
- `Quasigroup.Congruence`, `Quasigroup.Congruence.ofMulFinite`, `Quasigroup.IsSimple`, `Quasigroup.Congruence.isBlock_mulGroup`, `Quasigroup.isSimple_of_isMultiplyPretransitive`, `Quasigroup.exists_subquasigroup_card_four_iff_not_isSimple`: congruences, Phillips--Smith simplicity, and the order-$4$ characterization.
- `Quasigroup.exists_proper_subquasigroup_commLoop6`, `Quasigroup.SimpleQuasigroup4`, `Quasigroup.not_isSimple_multiplicative_zmod4`: finite `[Nontrivial]` separating witnesses.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Paige 1956](https://doi.org/10.1090/s0002-9939-1956-0079596-1), *A Class of Simple Moufang Loops*; [Liebeck 1987](https://doi.org/10.1017/s0305004100067025), *The classification of finite simple Moufang loops*


### Twisted Cocycles, Central Loop Extensions, and Coboundary Equivalence

`PaperLib.Algebra.Loop.TwistedCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/TwistedCocycle.lean) · 28 public theorems · 20 definitions · 622 lines

This module develops central twisted extensions $Z \times_{\alpha} V$ of an additive commutative group $(V, +)$ by an additive commutative group $(Z, +)$ (most notably $Z = \mathbb{F}_2$) governed by a normalized twisted $2$-cocycle $\alpha \colon V \times V \to Z$, linking them directly to `Loop.CartesianExt` with trivial nuclear quotient action.

**Main declarations**

- `Loop.IsTwistedCocycle`, `Loop.isTwistedCocycle_iff`, `Loop.IsNormalizedCocycle`, `Loop.isNormalizedCocycle_iff`: twisted $2$-cocycle identity with coboundary function $f$, and the untwisted ($f = 0$) normalized $2$-cocycle condition.
- `Loop.AreCoboundaryEquiv`, `Loop.areCoboundaryEquiv_iff`, `Loop.AreCoboundaryEquiv.refl`, `Loop.AreCoboundaryEquiv.symm`, `Loop.AreCoboundaryEquiv.trans`: $2$-coboundary equivalence relation on normalized factor sets $\alpha, \beta \colon V \to V \to Z$.
- `Loop.CentralTwist`, `Loop.CentralTwist.loopOfNormalized`, `Loop.CentralTwist.inl`, `Loop.CentralTwist.proj`, `Loop.CentralTwist.isNuclearExtension`, `Loop.CentralTwist.equivCartesianExt`: the central loop extension $Z \times_{\alpha} V$ with multiplication $(s, v) \ast_{\alpha} (t, w) = (s + t + \alpha(v, w), v + w)$, shown to be a central nuclear loop extension isomorphic to `Loop.CartesianExt`.
- `Loop.CentralTwist.groupOfIsNormalizedCocycle`, `Loop.CentralTwist.commGroupOfIsNormalizedCocycle`, `Loop.CentralTwist.mulEquivOfCoboundaryMap`, `Loop.CentralTwist.mulEquivOfCoboundary`: associativity when the twisting function vanishes, commutativity for symmetric cocycles, and loop isomorphism induced by a $2$-coboundary.
- `Loop.CentralTwist.RestrictSubgroup`, `Loop.CentralTwist.restrictMulEquiv`, `Loop.CentralTwist.restrictEquivProd`: restriction of a central twist $Z \times_{\alpha} V$ along an additive subgroup $U \le V$, proving it forms a subloop isomorphic to $Z \times_{\alpha|_U} U$ and splits as the direct product group `Multiplicative (Z × U)` whenever $\alpha$ vanishes identically on $U \times U$.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Griess 1986](https://doi.org/10.1016/0021-8693(86)90075-x), *Code loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*; [Smith 1978](https://doi.org/10.1017/s0305004100055225), *On the nilpotence class of commutative Moufang loops*


### Loop Varieties, Powers, Middle Bol Loops, and Universal Flexibility

`PaperLib.Algebra.Loop.Variety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/Variety.lean) · 95 public theorems · 14 definitions · 1,129 lines

Flexibility, left/right alternativity, the antiautomorphic inverse property (AAIP), left-associated integer powers (`Loop.zpow`), power-associativity, diassociativity, the four equivalent Moufang identities (`M1`, `M2`, `N1`, `N2`), middle Bol loops and their equivalence with universal AAIP and pairwise Moufang characterization, universally flexible (UF) and left/right semi-universally flexible (SUF) loops with their division and permutation-commutator characterizations, and separating witnesses on `CommLoop6`, `LeftBolLoop8`, and `OctonionUnitLoop`.

**Main declarations**

- `Loop.IsFlexible`, `Loop.IsLeftAlternative`, `Loop.IsRightAlternative`, `Loop.IsAlternative`, `Loop.HasAAIP`, `Loop.HasAAIP.mulEquivOp`, `Loop.hasInverseProperty_iff_lip_aaip`, `Loop.hasInverseProperty_iff_rip_aaip`: flexibility, alternativity, and two-of-three AAIP/IP laws.
- `Loop.zpow`, `Loop.IsPowerAssociative`, `Loop.IsDiassociative`, `Loop.isPowerAssociative_iff_zpow_add`, `Loop.IsDiassociative.isPowerAssociative`, `Loop.IsDiassociative.isAlternative`, `Loop.IsDiassociative.isFlexible`, `Loop.IsDiassociative.hasInverseProperty`, `Loop.OctonionUnitLoop.isDiassociative`: powers, power-associativity, and diassociativity.
- `Loop.isMoufang_iff_M1`, `Loop.isMoufang_iff_M2`, `Loop.isMoufang_iff_N1`, `Loop.IsMiddleBol`, `Loop.isMiddleBol_iff_mirror`, `Loop.isMiddleBol_iff_isUniversal_hasAAIP`, `Loop.IsMoufang.isMiddleBol`, `Loop.isMoufang_iff_isLeftBol_and_isRightBol`, `Loop.isMoufang_iff_isLeftBol_and_isMiddleBol`, `Loop.isMoufang_iff_isRightBol_and_isMiddleBol`: Moufang identities and middle Bol loops.
- `Loop.IsUniversallyFlexible`, `Loop.IsLeftSUF`, `Loop.IsRightSUF`, `Loop.IsSUF`, `Loop.isUniversallyFlexible_iff_eq`, `Loop.isUniversallyFlexible_iff_commute`, `Loop.isLeftSUF_iff_eq`, `Loop.isLeftSUF_iff_commute`, `Loop.isRightSUF_iff_eq`, `Loop.isRightSUF_iff_commute`, `Loop.IsMoufang.isUniversallyFlexible`: universal and semi-universal flexibility.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Okubo 1995](https://doi.org/10.1017/cbo9780511524479), *Introduction to Octonion and Other Non-Associative Algebras in Physics*; [Robinson 1966](https://doi.org/10.1090/s0002-9947-1966-0194545-4), *Bol loops*; [Bruck 1960](https://doi.org/10.1007/bf01163269), *Some theorems on Moufang loops*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*


### Ward Quasigroups, Unipotent Quasigroups, and Paramedial Quasigroups

`PaperLib.Algebra.Loop.WardQuasigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Loop/WardQuasigroup.lean) · 40 public theorems · 9 definitions · 517 lines

Foundational theory of unipotent, paramedial, left modular, and Ward quasigroups, building on `PaperLib.Algebra.Loop.Basic`, `PaperLib.Algebra.Loop.Medial`, and `PaperLib.Algebra.TQuasigroup.Basic`.

**Main declarations**

- `Quasigroup.isMedial_iff_medial`: bridge between `Quasigroup.IsMedial` and `Quasigroup.Medial`.
- `Quasigroup.IsUnipotent`, `Quasigroup.isUnipotent_iff_diag_eq`, `Quasigroup.isUnipotent_prod`: unipotent magmas (`∃ q, ∀ x, x * x = q`) and products.
- `Quasigroup.IsParamedial`, `Quasigroup.isParamedial_prod`, `Quasigroup.isAffineOp_isParamedial_iff`, `TQuasigroup.isParamedial_tQuasigroup_iff`: paramedial magmas (`(x * y) * (z * u) = (u * y) * (z * x)`) and affine criterion `φ² = ψ²`.
- `Quasigroup.IsLeftModular`, `Quasigroup.IsWard`, `Quasigroup.IsWardCardoso`, `Quasigroup.isWard_iff_isWardCardoso`: left modular magmas, Polonijo's identity `(x * z) * (y * z) = x * y`, and equivalence with Cardoso--da Silva's axioms.
- `Quasigroup.wardNeutral`, `Quasigroup.wardGroup`, `Quasigroup.ward_eq_mul_inv`, `Quasigroup.WardOfGroup`: two-way Ward--Cardoso--da Silva correspondence between nonempty Ward quasigroups and groups via `x * y = x * y⁻¹`.
- `Quasigroup.IsWard.isMedial_iff_isLeftModular`, `Quasigroup.IsWard.isMedial_iff_comm`: subtractive (abelian Ward) quasigroup equivalence with mediality and left modularity, plus nontrivial medial and non-medial Ward quasigroup witnesses.

**Sources**: [Smith 2006](https://doi.org/10.1201/9781420010633), *An Introduction to Quasigroups and Their Representations*; [Sabinin 1999](https://doi.org/10.1007/978-94-011-4491-9), *Smooth Quasigroups and Loops*; [Albert 1943](https://doi.org/10.1090/s0002-9947-1943-0009962-7), *Quasigroups. I*; [Bruck 1946](https://doi.org/10.1090/s0002-9947-1946-0017288-3), *Contributions to the Theory of Loops*


