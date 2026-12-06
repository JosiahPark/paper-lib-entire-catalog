# Pseudo MV Algebra

Area `PaperLib.Algebra.PseudoMVAlgebra` of DeepMind's PaperLib: 26 modules, 1,558 public theorems, 238 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 98 | Unit-Interval Pseudo MV-Algebras $\Gamma(G, u)$, Bridges, and Boolean Skeleton |
| `Defs/Basic` | 46 | Georgescu–Iorgulescu Pseudo MV-Algebras, Minimal Axioms, and Equational Calculus |
| `Defs/Order` | 112 | Order, Residuation, Lattice Structure, and Riesz Decomposition on Pseudo MV-Algebras |
| `Divisibility` | 43 | Linearly Ordered Pseudo MV-Chains, Divisibility, and Unique Extraction of Roots |
| `Hom` | 143 | Pseudo MV-Algebra Homomorphisms, Isomorphisms, Subalgebras, and Products |
| `Ideal/Defs` | 87 | Ideals, Generated Ideals, Functoriality, Infinitesimals, and Radical |
| `Ideal/HollandWitness` | 50 | Dvurečenskij–Holland Phenomenon: Disjointness of Maximal and Normal Ideals |
| `Ideal/Normal` | 26 | Normal Ideals and Left–Right Coset Characterizations in Pseudo MV-Algebras |
| `Ideal/Prime` | 50 | Georgescu–Iorgulescu Primality Criteria, Separation, Maximal Ideals, and Concrete Witnesses |
| `Ideal/Quotient` | 78 | Congruences, Quotient Pseudo MV-Algebras, Isomorphism Theorems, and Simple Algebras |
| `Ideal/Representable` | 36 | Polar Ideals and Dvurečenskij's Representability Theory for Pseudo MV-Algebras |
| `Ideal/Simple` | 15 | Simple Pseudo MV-Algebras, Hölder's Commutativity & Real Embedding, and Subdirect Semisimplicity |
| `Interval` | 35 | Principal Lower and Upper Interval Pseudo MV-Algebras and Boolean Decomposition |
| `PartialAdd` | 49 | Partial Addition, Partial Multiples, and Symmetry in Pseudo MV-Algebras |
| `Representation/Carry` | 40 | Carry Calculus, Good Pairs, and Braid Equations in Pseudo MV-Algebras |
| `Representation/Equivalence` | 46 | Functoriality of $\Gamma$, Unital $\ell$-Group Reconstruction, and Categorical Equivalence |
| `Representation/GoodCone` | 27 | Opposite Duality, Right Subtraction, and Lattice Cone Structure on Good Sequences |
| `Representation/GoodSequence` | 79 | Good Sequences and the Positive-Cone Monoid of a Pseudo MV-Algebra |
| `Representation/Perfect` | 80 | Lexicographic Unit Intervals and Strongly $(H, u)$-Perfect Pseudo MV-Algebras |
| `Representation/Reflection` | 34 | Structural Reflections, $\ell$-Ideal Quotients, and Bounded-Product Unit Intervals |
| `Representation/UniversalGroup` | 77 | Universal Unital $\ell$-Group and Dvurečenskij's Representation Theorem |
| `SigmaComplete` | 28 | $\sigma$-Complete Pseudo MV-Algebras |
| `SquareRoot/Basic` | 69 | Equational Calculus, Submultiplicativity, Homomorphism Transfer, and Products of Square Roots |
| `SquareRoot/Decomposition` | 62 | Boolean/Strict Square Root Decomposition, Symmetry, and Chain Dichotomy |
| `SquareRoot/Defs` | 88 | Weak Square Roots, Square Roots, and Strict Square Roots on Pseudo MV-Algebras |
| `SquareRoot/UnitInterval` | 60 | Unit-Interval Square Roots, Separation Witnesses, and Non-Commutative Chains |

### Unit-Interval Pseudo MV-Algebras $\Gamma(G, u)$, Bridges, and Boolean Skeleton

`PaperLib.Algebra.PseudoMVAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Basic.lean) · 98 public theorems · 14 definitions · 1,093 lines

This module develops Dvurečenskij's unit-interval pseudo MV-algebra $\Gamma(G, u) = [0, u]$ of an arbitrary (not necessarily commutative) additive lattice-ordered group ($\ell$-group) $G$, bridges with commutative `MVAlgebra`s and `BooleanAlgebra`s, opposite pseudo MV-algebras (`AddOpposite`), and the Boolean skeleton $\mathcal{B}(M)$ (`PseudoMVAlgebra.IsBooleanElement`, `PseudoMVAlgebra.BooleanSkeleton`, `PseudoMVSubalgebra.booleanSkeleton`) with central commutativity.

**Main declarations**

- `AddGroup.toDistribLattice`, `UnitIntervalPseudoMV`, `UnitIntervalPseudoMV.instPseudoMVAlgebra`, `UnitIntervalPseudoMV.instPseudoMVAlgebraFact`, `UnitIntervalPseudoMV.iccOrderIso`: Birkhoff's distributivity theorem for arbitrary additive $\ell$-groups and Dvurečenskij's unit-interval pseudo MV-algebra $\Gamma(G, u) = [0, u]$ with explicit operation formulas and symmetry criterion (`UnitIntervalPseudoMV.isSymmetricPseudoMV_iff_comm_unit`).
- `HeisenbergLex4`: linearly ordered non-commutative $\ell$-group whose central positive element `HeisenbergLex4.unit` yields a symmetric yet non-commutative pseudo MV-algebra.
- `MVAlgebra.toPseudoMVAlgebra`, `PseudoMVAlgebra.toMVAlgebraOfAddComm`, `BooleanAlgebra.toPseudoMVAlgebra`, `AddOpposite.instPseudoMVAlgebra`: canonical bridges with commutative MV-algebras, Boolean algebras, and dual addition `Mᵃᵒᵖ` (swapping `PseudoMVAlgebra.pNegL` and `PseudoMVAlgebra.pNegR`).
- `PseudoMVAlgebra.IsBooleanElement`, `PseudoMVAlgebra.isBooleanElement_tfae`, `PseudoMVAlgebra.BooleanSkeleton`, `PseudoMVSubalgebra.booleanSkeleton`, `PseudoMVAlgebra.IsBooleanElement.add_comm`, `PseudoMVAlgebra.IsBooleanElement.pMul_comm`: six-way equivalence of Boolean elements ($e \oplus e = e$), central commutativity, and `PseudoMVAlgebra.BooleanSkeleton.instBooleanAlgebra`.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Birkhoff 1942](https://doi.org/10.2307/1968871), *Lattice-Ordered groups*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*


### Georgescu–Iorgulescu Pseudo MV-Algebras, Minimal Axioms, and Equational Calculus

`PaperLib.Algebra.PseudoMVAlgebra.Defs.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Defs/Basic.lean) · 46 public theorems · 9 definitions · 657 lines

This module defines Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), provides the constructor from minimal equational axioms (`PseudoMVAlgebra.ofMinimalAxioms`), defines the derived operations (`pMul`, `pPow`, `pImpL`, `pImpR`, `pSubL`, `pSubR`, `pNegEquiv`), and establishes their foundational equational identities and De Morgan laws.

**Main declarations**

- `PseudoMVAlgebra`, `PseudoMVAlgebra.ofMinimalAxioms`: Georgescu–Iorgulescu pseudo MV-algebras $(M, \oplus, (-)^-, (-)^\sim, 0, 1)$ extending `AddMonoid`, `DistribLattice`, `BoundedOrder`, and `One` via forgetful inheritance, together with a constructor building the induced order and distributive lattice from minimal equational axioms (A1)–(A8).
- `PseudoMVAlgebra.pNegL`, `PseudoMVAlgebra.pNegR`, `PseudoMVAlgebra.pNegEquiv`: left and right negations $x^-$ and $x^\sim$ with their bundled bijection $M \simeq M$.
- `PseudoMVAlgebra.pMul`, `PseudoMVAlgebra.pPow`, `PseudoMVAlgebra.pImpL`, `PseudoMVAlgebra.pImpR`, `PseudoMVAlgebra.pSubL`, `PseudoMVAlgebra.pSubR`: strong conjunction $x \odot y = (y^- \oplus x^-)^\sim = (y^\sim \oplus x^\sim)^-$, iterated multiplicative power $x^n$, left and right implications $x \to y = x^- \oplus y$ and $x \rightsquigarrow y = y \oplus x^\sim$, and left and right truncated subtractions, together with De Morgan, involution, monoid, excluded-middle, and non-contradiction identities.

**Sources**: [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Order, Residuation, Lattice Structure, and Riesz Decomposition on Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.Defs.Order` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Defs/Order.lean) · 112 public theorems · 1 definitions · 695 lines

This module develops the natural partial order, residuation adjunctions, negation order duality, bounded distributive lattice identities, implication prelinearity, Riesz decomposition, interval-bridge associativity, multiplicative power laws, orthogonality, and degeneracy criteria on Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`).

**Main declarations**

- `PseudoMVAlgebra.le_tfae`, `PseudoMVAlgebra.le_iff_pImpL_eq_one`, `PseudoMVAlgebra.le_iff_add_pNegR_eq_one`, `PseudoMVAlgebra.le_iff_pMul_pNegL_eq_zero`, `PseudoMVAlgebra.le_iff_pNegR_pMul_eq_zero`, `PseudoMVAlgebra.le_iff_exists_add_right`, `PseudoMVAlgebra.le_iff_exists_add_left`: the 7-way `List.TFAE` equivalence characterizing the natural order $x \le y$ via left/right implications, truncated subtractions, and additive complements.
- `PseudoMVAlgebra.pNegOrderIso`, `PseudoMVAlgebra.pMul_le_iff_le_pImpL`, `PseudoMVAlgebra.pMul_le_iff_le_pImpR`: bundled order-reversing isomorphism $M \simeq_o M^{\mathrm{op}}$ and left/right residuation adjunctions between `pMul` and `pImpL`/`pImpR`.
- `PseudoMVAlgebra.sup_eq_add_pMul_pNegR`, `PseudoMVAlgebra.sup_eq_pMul_pNegL_add`, `PseudoMVAlgebra.inf_eq_pMul_pNegL_add`, `PseudoMVAlgebra.inf_eq_add_pNegR_pMul`, `PseudoMVAlgebra.pImpL_sup_pImpL`, `PseudoMVAlgebra.pImpR_sup_pImpR`: lattice join/meet formulas, distributivity of `⊕` and `⊙` over `⊔` and `⊓`, De Morgan lattice laws, and implication prelinearity.
- `PseudoMVAlgebra.exists_add_of_le_add`, `PseudoMVAlgebra.pMul_add_pNegR_eq_pMul_pNegL_add`, `PseudoMVAlgebra.pPow_add`, `PseudoMVAlgebra.pPow_mul`, `PseudoMVAlgebra.pNegL_nsmul`, `PseudoMVAlgebra.pNegR_nsmul`, `PseudoMVAlgebra.subsingleton_iff_one_eq_zero`, `PseudoMVAlgebra.nontrivial_iff_one_ne_zero`: Riesz decomposition for $x \le a \oplus b$, the interval-bridge identity $(x \oplus a^\sim) \odot y = x \odot (a^- \oplus y)$ for $x, y \le a$, power/scalar-multiple laws, orthogonality commutativity, and nontriviality criteria.

**Sources**: [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Linearly Ordered Pseudo MV-Chains, Divisibility, and Unique Extraction of Roots

`PaperLib.Algebra.PseudoMVAlgebra.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Divisibility.lean) · 43 public theorems · 17 definitions · 831 lines

This module develops linearly ordered pseudo MV-algebras (`PseudoMVAlgebra.IsPseudoMVChain`), strict monotonicity of partial addition and partial scalar multiples, triviality of the Boolean skeleton of any chain, and the theory of $n$-divisibility (`PseudoMVAlgebra.IsNDivisible`), divisibility (`PseudoMVAlgebra.IsDivisible`), and unique extraction of roots (`PseudoMVAlgebra.HasUniqueRoots`) in pseudo MV-algebras.

**Main declarations**

- `PseudoMVAlgebra.IsPseudoMVChain`, `PseudoMVAlgebra.IsPseudoMVChain.toLinearOrder`: linearly ordered pseudo MV-algebras, triviality of their Boolean skeleton (`PseudoMVAlgebra.IsPseudoMVChain.eq_zero_or_eq_one_of_isBooleanElement`), and strict monotonicity of partial addition (`PseudoMVAlgebra.partialAdd_strictMono_left`, `PseudoMVAlgebra.partialAdd_strictMono_right`, `PseudoMVAlgebra.partialNSMul_strictMono`).
- `PseudoMVAlgebra.IsNDivisible`, `PseudoMVAlgebra.IsDivisible`, `PseudoMVAlgebra.HasUniqueRoots`: $n$-divisibility, divisibility, and unique extraction of roots on pseudo MV-algebras, including:
- unique extraction of roots on every linearly ordered pseudo MV-chain (`PseudoMVAlgebra.IsPseudoMVChain.hasUniqueRoots`),
- preservation under isomorphisms and arbitrary products (`PseudoMVAlgebra.HasUniqueRoots.prod`, `PseudoMVAlgebra.HasUniqueRoots.pi`, `PseudoMVAlgebra.IsNDivisible.prod`, `PseudoMVAlgebra.IsNDivisible.pi`, `PseudoMVAlgebra.IsDivisible.prod`, `PseudoMVAlgebra.IsDivisible.pi`),
- criteria on unit-interval pseudo MV-algebras $\Gamma(G, u)$ (`UnitIntervalPseudoMV.isNDivisible_iff_forall_icc`, `UnitIntervalPseudoMV.hasUniqueRoots_of_nsmul_right_injective`), and
- nontrivial positive and negative witnesses (`isDivisible_unitIntervalPseudoMV_real`, `hasUniqueRoots_unitIntervalPseudoMV_real`, `not_isNDivisible_two_threeChain`, `UnitIntervalPseudoMV.exists_nontrivial_not_hasUniqueRoots`, `UnitIntervalPseudoMV.exists_distinct_partialTwoNSMul_eq_one`, and `exists_nontrivial_not_hasUniqueRoots`).

**Sources**: [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Leuştean 2001](https://doi.org/10.1007/s005000100141), *Local pseudo MV-algebras*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*


### Pseudo MV-Algebra Homomorphisms, Isomorphisms, Subalgebras, and Products

`PaperLib.Algebra.PseudoMVAlgebra.Hom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Hom.lean) · 143 public theorems · 29 definitions · 1,244 lines

This module develops bundled homomorphisms (`PseudoMVHom`), isomorphisms (`PseudoMVEquiv`), subalgebras (`PseudoMVSubalgebra`), and binary and dependent products (`Prod`, `Pi.instPseudoMVAlgebraPi`) of Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`).

**Main declarations**

- `PseudoMVHomClass`, `PseudoMVHom`, `PseudoMVHom.ofMapPNegL`, `PseudoMVHom.ofMapPNegR`, `PseudoMVHom.id`, `PseudoMVHom.comp`: morphism typeclass and bundled pseudo MV-algebra homomorphisms preserving $0$, $\oplus$, `PseudoMVAlgebra.pNegL`, and `PseudoMVAlgebra.pNegR`, together with automatic preservation of $1$, `PseudoMVAlgebra.pMul`, `PseudoMVAlgebra.pImpL`, `PseudoMVAlgebra.pImpR`, `PseudoMVAlgebra.pSubL`, `PseudoMVAlgebra.pSubR`, `PseudoMVAlgebra.pPow`, joins, meets, the natural order, and partial sums.
- `PseudoMVEquivClass`, `PseudoMVEquiv`, `PseudoMVEquiv.refl`, `PseudoMVEquiv.symm`, `PseudoMVEquiv.trans`, `PseudoMVEquiv.toOrderIso`, `PseudoMVEquiv.ofBijective`: isomorphism typeclass and bundled pseudo MV-algebra equivalences.
- `PseudoMVSubalgebra`, `PseudoMVSubalgebra.instCompleteLattice`, `PseudoMVSubalgebra.closure`, `PseudoMVSubalgebra.gi`, `PseudoMVSubalgebra.comap`, `PseudoMVSubalgebra.map`, `PseudoMVSubalgebra.instPseudoMVAlgebraSubtype`, `PseudoMVSubalgebra.subtypeHom`, `PseudoMVHom.range`, `PseudoMVHom.rangeRestrict`: subalgebras, Galois-insertion closure, functorial images and preimages, subtype algebra structure, and range subalgebra.
- `Prod.instPseudoMVAlgebraProd`, `Pi.instPseudoMVAlgebraPi`, `PseudoMVHom.fst`, `PseudoMVHom.snd`, `PseudoMVHom.prod`, `PseudoMVHom.prodEquiv`, `PseudoMVHom.proj`, `PseudoMVHom.pi`, `PseudoMVHom.piEquiv`: binary and dependent product pseudo MV-algebras and universal pairing equivalences.

**Sources**: [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Grätzer 1978](https://doi.org/10.1007/978-3-0348-7633-9), *General Lattice Theory*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Ideals, Generated Ideals, Functoriality, Infinitesimals, and Radical

`PaperLib.Algebra.PseudoMVAlgebra.Ideal.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Ideal/Defs.lean) · 87 public theorems · 15 definitions · 812 lines

Flags: 1 formalization caveat

This module develops the foundational ideal theory of Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVIdeal`), including their complete frame and distributive lattice structure, generated (`PseudoMVIdeal.span`) and principal (`PseudoMVIdeal.principal`) ideals, functorial preimages (`PseudoMVIdeal.comap`), generated images (`PseudoMVIdeal.map`), and kernels (`PseudoMVHom.ker`), together with proper, prime, and maximal ideals, infinitesimals, Archimedean pseudo MV-algebras, the Jacobson-type radical, and semisimplicity (the inclusion-preserving `OrderIso` bridge `MVAlgebra.idealOrderIsoPseudoMVIdeal` with commutative Chang `MVAlgebra.Ideal`s is established in `PaperLib.Algebra.PseudoMVAlgebra.Ideal.Prime`).

**Main declarations**

- `PseudoMVIdeal`, `PseudoMVIdeal.span`, `PseudoMVIdeal.principal`, `PseudoMVIdeal.gi`, `PseudoMVIdeal.instCompleteLattice`, `PseudoMVIdeal.instFrame`, `PseudoMVIdeal.instDistribLattice`: ideals of a pseudo MV-algebra, Galois insertion of `span`, finite-sum membership characterization, complete Heyting/frame and distributive lattice structure, principal meet formula `principal x ⊓ principal y = principal (x ⊓ y)`, and Boolean interval characterization `principal e = [0, e]`.
- `PseudoMVIdeal.comap`, `PseudoMVIdeal.map`, `PseudoMVIdeal.gc_map_comap`, `PseudoMVHom.ker`, `PseudoMVHom.injective_iff_ker_eq_bot`: functorial ideal operations, surjective image formula, and kernel criterion for injectivity.
- `PseudoMVIdeal.IsProper`, `PseudoMVIdeal.IsPrime`, `PseudoMVIdeal.IsMaximal`, `PseudoMVAlgebra.maximalIdeals`, `PseudoMVAlgebra.IsInfinitesimal`, `PseudoMVAlgebra.IsArchimedeanPseudoMV`, `PseudoMVAlgebra.radical`, `PseudoMVAlgebra.IsSemisimplePseudoMV`: proper, prime, and maximal ideals, infinitesimals, Archimedeanity, the Jacobson-type radical $\mathrm{Rad}(M) = \bigcap \mathcal{M}(M)$, and semisimplicity.

**Sources**: [Dvurečenskij 2001](https://doi.org/10.1023/a:1012490620450), *States on Pseudo MV-Algebras*; [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Leuştean 2001](https://doi.org/10.1007/s005000100141), *Local pseudo MV-algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Dvurečenskij–Holland Phenomenon: Disjointness of Maximal and Normal Ideals

`PaperLib.Algebra.PseudoMVAlgebra.Ideal.HollandWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Ideal/HollandWitness.lean) · 50 public theorems · 11 definitions · 785 lines

This module formalizes item (4) of `\label{thm:pseudo-mv-normal-ideals}`: whereas every nontrivial commutative pseudo MV-algebra (and hence every nontrivial Chang `MVAlgebra`) admits at least one normal maximal ideal ($\mathcal{M}(A) \cap \mathcal{N}(A) \ne \emptyset$), there exists a nontrivial Georgescu–Iorgulescu pseudo MV-algebra `M` whose maximal ideals and normal ideals are completely disjoint ($\mathcal{M}(M) \cap \mathcal{N}(M) = \emptyset$).

**Main declarations**

- `PseudoMVAlgebra.maximalIdeals_inter_normalIdeals_nonempty_of_add_comm`, `MVAlgebra.maximalIdeals_inter_normalIdeals_nonempty`: nonemptiness of $\mathcal{M}(A) \cap \mathcal{N}(A)$ for every nontrivial commutative pseudo MV-algebra / `MVAlgebra`.
- `PeriodicOrderAutR`, `PseudoMVAlgebra.HollandUnitInterval`: the $\ell$-group of `1`-periodic order-automorphisms of `ℝ` and its unit-interval pseudo MV-algebra $\Gamma(G, u)$.
- `PseudoMVAlgebra.HollandUnitInterval.not_add_comm`, `PseudoMVAlgebra.HollandUnitInterval.eq_bot_or_eq_top_of_isNormal`, `PseudoMVAlgebra.HollandUnitInterval.maximalIdeals_inter_normalIdeals_eq_empty`, `PseudoMVAlgebra.exists_nontrivial_maximalIdeals_inter_normalIdeals_eq_empty`: non-commutativity, normal-simplicity, and the Dvurečenskij–Holland theorem $\mathcal{M}(M) \cap \mathcal{N}(M) = \emptyset$.

**Sources**: [Dvurečenskij 2001](https://doi.org/10.1023/a:1012490620450), *States on Pseudo MV-Algebras*; [Holland 1963](https://doi.org/10.1307/mmj/1028998976), *The lattice-ordered groups of automorphisms of an ordered set*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*


### Normal Ideals and Left–Right Coset Characterizations in Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.Ideal.Normal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Ideal/Normal.lean) · 26 public theorems · 5 definitions · 344 lines

This module develops normal ideals (`PseudoMVIdeal.IsNormal`, `PseudoMVAlgebra.normalIdeals`) in Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), establishing their closure under intersections, homomorphism preimages, kernels, Boolean principal intervals, and commutative pseudo MV-algebras, proving Georgescu–Iorgulescu's four-way `List.TFAE` characterization in terms of left and right truncated differences, coset equality $x \oplus I = I \oplus x$, and two-sided absorptive conjugation, and exhibiting a concrete non-normal ideal in `PseudoMVAlgebra.TwistChang`.

**Main declarations**

- `PseudoMVIdeal.IsNormal`, `PseudoMVAlgebra.normalIdeals`: normal ideals ($x \odot y^- \in I \iff y^\sim \odot x \in I$ for all $x, y \in M$) and the set $\mathcal{N}(M)$ of normal ideals of $M$.
- `PseudoMVIdeal.isNormal_bot`, `PseudoMVIdeal.isNormal_top`, `PseudoMVIdeal.isNormal_sInf`, `PseudoMVIdeal.isNormal_iInf`, `PseudoMVIdeal.IsNormal.comap`, `PseudoMVHom.isNormal_ker`, `PseudoMVIdeal.isNormal_principal_of_isBooleanElement`, `PseudoMVIdeal.isNormal_of_add_comm`, `MVAlgebra.isNormal_idealOrderIsoPseudoMVIdeal`: closure properties and automatic normality on Boolean intervals and commutative pseudo MV-algebras / Chang MV-algebras.
- `PseudoMVIdeal.leftCoset`, `PseudoMVIdeal.rightCoset`, `PseudoMVIdeal.isNormal_tfae`: 4-way `List.TFAE` equivalence between `I.IsNormal`, mutual difference implications, coset equality `x + I = I + x` for all `x : M`, and two-sided conjugation absorption `pSubR (i + x) x ∈ I ∧ pSubL (x + i) x ∈ I` for all `x : M` and `i ∈ I`.
- `PseudoMVAlgebra.TwistChang.fstLowerIdeal`, `PseudoMVAlgebra.TwistChang.not_isNormal_fstLowerIdeal`: concrete non-normal ideal $\{(0, a, 0) \mid a \in \mathbb{N}\}$ in the twisted Komori–Chang algebra.

**Sources**: [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij 2001](https://doi.org/10.1023/a:1012490620450), *States on Pseudo MV-Algebras*; [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Georgescu–Iorgulescu Primality Criteria, Separation, Maximal Ideals, and Concrete Witnesses

`PaperLib.Algebra.PseudoMVAlgebra.Ideal.Prime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Ideal/Prime.lean) · 50 public theorems · 8 definitions · 684 lines

This module proves Georgescu–Iorgulescu's five-way `List.TFAE` characterization of prime ideals (`PseudoMVIdeal.isPrime_tfae`), Zorn separation by prime ideals (`PseudoMVIdeal.exists_isPrime_le_and_notMem`), prime-intersection representations of arbitrary ideals and `{0}`, maximal-to-prime implication (`PseudoMVIdeal.IsMaximal.isPrime`), existence of maximal ideals above proper ideals (`PseudoMVIdeal.IsProper.exists_le_isMaximal`, `PseudoMVAlgebra.maximalIdeals_nonempty`), and concrete separating witnesses on `ThreeChain`, `ThreeChain × ThreeChain`, and `TwistChang`.

**Main declarations**

- `PseudoMVIdeal.isPrime_tfae`, `PseudoMVIdeal.isPrime_iff_pSubL_mem_or`, `PseudoMVIdeal.isPrime_iff_pSubR_mem_or`, `PseudoMVIdeal.isPrime_iff_of_inf_eq_zero`, `PseudoMVIdeal.isPrime_iff_ideal_inf_le`: five-way equivalence characterizing prime ideals.
- `PseudoMVIdeal.exists_isPrime_le_and_notMem`, `PseudoMVIdeal.sInf_isPrime_ge_eq`, `PseudoMVIdeal.sInf_isPrime_eq_bot`: prime ideal separation and intersection formulas.
- `PseudoMVIdeal.IsMaximal.isPrime`, `PseudoMVIdeal.IsProper.exists_le_isMaximal`, `PseudoMVAlgebra.maximalIdeals_nonempty`: maximal ideals are prime and exist above every proper ideal.
- `PseudoMVAlgebra.isMaximal_bot_threeChain`, `PseudoMVAlgebra.isArchimedeanPseudoMV_threeChain`, `PseudoMVAlgebra.isSemisimplePseudoMV_threeChain`, `PseudoMVAlgebra.not_isPrime_bot_prod_threeChain`, `PseudoMVAlgebra.TwistChang.not_isArchimedeanPseudoMV`, `PseudoMVAlgebra.TwistChang.not_isSemisimplePseudoMV`: concrete nontrivial witnesses.

**Sources**: [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Dvurečenskij 2001](https://doi.org/10.1023/a:1012490620450), *States on Pseudo MV-Algebras*; [Leuştean 2001](https://doi.org/10.1007/s005000100141), *Local pseudo MV-algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Congruences, Quotient Pseudo MV-Algebras, Isomorphism Theorems, and Simple Algebras

`PaperLib.Algebra.PseudoMVAlgebra.Ideal.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Ideal/Quotient.lean) · 78 public theorems · 17 definitions · 939 lines

This module develops congruences (`PseudoMVCongruence`), quotient pseudo MV-algebras (`PseudoMVIdeal.Quotient`), and simple pseudo MV-algebras (`PseudoMVAlgebra.IsSimplePseudoMV`) for Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), establishing the inclusion-preserving order isomorphism between congruences and normal ideals, the universal quotient factorization, the First Isomorphism Theorem (`PseudoMVHom.quotientKerEquivRange`), and the Fourth Isomorphism Theorem (`PseudoMVIdeal.quotientIdealOrderIso`) together with the quotient criteria for pseudo MV-chains and simple pseudo MV-algebras.

**Main declarations**

- `PseudoMVCongruence`, `PseudoMVIdeal.setoid`, `PseudoMVIdeal.toCongruence`, `PseudoMVCongruence.toNormalIdeal`, `PseudoMVCongruence.orderIsoNormalIdeal`: congruences on `M`, the equivalence relation $\sim_I$ of any ideal `I`, and the canonical inclusion-preserving order isomorphism $\mathrm{Con}(M) \simeq_o \mathcal{N}(M)$.
- `PseudoMVIdeal.Quotient`, `PseudoMVIdeal.quotientMk`, `PseudoMVIdeal.IsNormalClass`, `PseudoMVIdeal.quotientMkHom`, `PseudoMVIdeal.quotientLift`, `PseudoMVIdeal.quotientLiftEquiv`: quotient carrier $M / I$, induced `PseudoMVAlgebra` structure for normal `I`, surjective projection $\pi_I : M \to M / I$ with $\ker(\pi_I) = I$ and order characterization $\pi_I(x) \le \pi_I(y) \iff pSubL x y \in I \iff pSubR x y \in I$, and the universal hom-set bijection `{φ : PseudoMVHom M N // I ≤ φ.ker} ≃ PseudoMVHom I.Quotient N`.
- `PseudoMVHom.quotientKerEquivRange`: First Isomorphism Theorem $M / \ker(\varphi) \simeq \mathrm{im}(\varphi)$ as a bundled `PseudoMVEquiv`.
- `PseudoMVAlgebra.IsSimplePseudoMV`, `PseudoMVIdeal.quotientIdealOrderIso`, `PseudoMVIdeal.isPseudoMVChain_quotient_iff_isPrime`, `PseudoMVIdeal.isSimplePseudoMV_quotient_iff_isMaximal`: simple pseudo MV-algebras, the Fourth Isomorphism Theorem `{J : PseudoMVIdeal M // I ≤ J} ≃o PseudoMVIdeal I.Quotient` preserving and reflecting `IsNormal`, `IsPrime`, and `IsMaximal`, and quotient criteria for chains and simple algebras.

**Sources**: [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij 2001](https://doi.org/10.1023/a:1012490620450), *States on Pseudo MV-Algebras*; [Grätzer 1978](https://doi.org/10.1007/978-3-0348-7633-9), *General Lattice Theory*; [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Polar Ideals and Dvurečenskij's Representability Theory for Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.Ideal.Representable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Ideal/Representable.lean) · 36 public theorems · 4 definitions · 664 lines

This module develops polar ideals (`PseudoMVIdeal.polar`, `PseudoMVIdeal.principalPolar`) and representable pseudo MV-algebras (`PseudoMVAlgebra.IsRepresentablePseudoMV`) for Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), establishing Dvurečenskij's six-way `List.TFAE` characterization of representability, variety closure under isomorphisms, subalgebras, direct products, surjective homomorphisms, and normal quotients, unique extraction of roots on representable models, bridges with representable/linearly-ordered/abelian $\ell$-groups via `UnitIntervalPseudoMV`, and positive and negative witnesses.

**Main declarations**

- `PseudoMVIdeal.polar`, `PseudoMVIdeal.principalPolar`, `PseudoMVIdeal.polar_span`, `PseudoMVIdeal.principal_inf_principalPolar`, `PseudoMVIdeal.gc_polar`: polar and principal polar ideals, invariance under `span`, disjointness $\langle a \rangle \sqcap a^\perp = \{0\}$, and antitone Galois connection.
- `PseudoMVAlgebra.IsRepresentablePseudoMV`, `PseudoMVAlgebra.primeNormalQuotientPi`, `PseudoMVAlgebra.isRepresentablePseudoMV_tfae`: representable pseudo MV-algebras ($\bigcap (\mathrm{Spec}(M) \cap \mathcal{N}(M)) = \{0\}$), canonical evaluation homomorphism into prime normal quotients, and Dvurečenskij's 6-way `List.TFAE` equivalence (including equational identities $(x \odot y^-) \sqcap (x^\sim \odot y) = 0$ and $((y^-)^- \oplus x^-) \sqcup (y^- \oplus x) = 1$, subdirect chain embeddability, and normality of all polar and principal polar ideals).
- `PseudoMVEquiv.isRepresentablePseudoMV_iff`, `PseudoMVSubalgebra.isRepresentablePseudoMV`, `PseudoMVAlgebra.IsRepresentablePseudoMV.prod`, `PseudoMVAlgebra.IsRepresentablePseudoMV.pi`, `PseudoMVAlgebra.IsRepresentablePseudoMV.of_surjective`, `PseudoMVIdeal.isRepresentablePseudoMV_quotient`, `PseudoMVAlgebra.IsRepresentablePseudoMV.hasUniqueRoots`: variety closure and unique extraction of roots.
- `PseudoMVAlgebra.isRepresentablePseudoMV_of_add_comm`, `MVAlgebra.isRepresentablePseudoMV`, `PseudoMVAlgebra.IsPseudoMVChain.isRepresentablePseudoMV`, `UnitIntervalPseudoMV.isRepresentablePseudoMV_of_isRepresentableLatticeGroup`, `UnitIntervalPseudoMV.isRepresentableLatticeGroup_iff_isRepresentablePseudoMV`, `UnitIntervalPseudoMV.isRepresentablePseudoMV_of_total`, `UnitIntervalPseudoMV.isRepresentablePseudoMV_of_addComm`, `PseudoMVAlgebra.TwistChang.not_isRepresentablePseudoMV`: positive theorems and negative witness on `TwistChang`.

**Sources**: [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Simple Pseudo MV-Algebras, Hölder's Commutativity & Real Embedding, and Subdirect Semisimplicity

`PaperLib.Algebra.PseudoMVAlgebra.Ideal.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Ideal/Simple.lean) · 15 public theorems · 4 definitions · 465 lines

This module establishes the simplicity characterization, Hölder's commutativity and real unit-interval embedding theorems, and the Chang–Belluce–Di Nola subdirect semisimplicity theorem for Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`).

**Main declarations**

- `PseudoMVAlgebra.isSimplePseudoMV_iff_isArchimedean_and_isChain`: `M` is simple if and only if `M` is an Archimedean pseudo MV-chain.
- `PseudoMVAlgebra.add_comm_of_isArchimedean_and_isChain`, `PseudoMVAlgebra.IsSimplePseudoMV.add_comm`, `PseudoMVAlgebra.IsSimplePseudoMV.toMVAlgebra`: Hölder's commutativity theorem (every Archimedean pseudo MV-chain — and hence every simple pseudo MV-algebra — has commutative addition `⊕` and upgrades to a Chang `MVAlgebra`).
- `PseudoMVAlgebra.IsSimplePseudoMV.existsUnique_realUnitIntervalHom`, `PseudoMVAlgebra.IsSimplePseudoMV.realUnitIntervalHom`, `PseudoMVAlgebra.IsSimplePseudoMV.realUnitIntervalHom_injective`, `PseudoMVIdeal.existsUnique_quotient_realUnitIntervalHom`, `PseudoMVIdeal.quotientRealUnitIntervalHom`: Hölder's real embedding into `UnitIntervalPseudoMV ℝ (1 : ℝ)` for simple pseudo MV-algebras and normal maximal quotients.
- `PseudoMVAlgebra.normalMaximalRealEvalHom`, `PseudoMVAlgebra.normalMaximalRealEvalHom_injective_of_sInf_eq_bot`, `PseudoMVAlgebra.normalMaximalRealEvalHom_injective_of_add_comm_of_isSemisimple`: Chang–Belluce–Di Nola subdirect product embedding into $\prod_{I \in \mathcal{M}(M) \cap \mathcal{N}(M)} \Gamma(\mathbb{R}, 1)$ whenever $\bigcap (\mathcal{M}(M) \cap \mathcal{N}(M)) = \{0\}$ (in particular for every commutative semisimple pseudo MV-algebra).

**Sources**: [Dvurečenskij 2001](https://doi.org/10.1023/a:1012490620450), *States on Pseudo MV-Algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Birkhoff 1942](https://doi.org/10.2307/1968871), *Lattice-Ordered groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*


### Principal Lower and Upper Interval Pseudo MV-Algebras and Boolean Decomposition

`PaperLib.Algebra.PseudoMVAlgebra.Interval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Interval.lean) · 35 public theorems · 5 definitions · 629 lines

This module constructs the principal lower interval pseudo MV-algebra $[0, a]$ (`PseudoMVAlgebra.IntervalZero`) at any element $a \in M$, the principal upper interval pseudo MV-algebra $[e, 1]$ (`PseudoMVAlgebra.IntervalOne`) above any Boolean element $e \in \mathcal{B}(M)$, the canonical isomorphism $[e, 1] \simeq [0, e^-]$ (`PseudoMVAlgebra.IntervalOne.equivIntervalZeroPNegL`), and the Boolean direct-product decomposition $M \simeq [0, e] \times [0, e^-]$ (`PseudoMVAlgebra.IsBooleanElement.prodIntervalZeroEquiv`).

**Main declarations**

- `PseudoMVAlgebra.IntervalZero`, `PseudoMVAlgebra.IntervalZero.instPseudoMVAlgebra`, `PseudoMVAlgebra.IntervalZero.val_pMul`, `PseudoMVAlgebra.IntervalZero.val_pMul_eq_pMul_pNegL_add`, `PseudoMVAlgebra.IntervalZero.val_pNegL_of_pMul_comm`, `PseudoMVAlgebra.IntervalZero.val_pNegR_of_pMul_comm`, `PseudoMVAlgebra.IntervalZero.val_add_of_isBooleanElement`, `PseudoMVAlgebra.IntervalZero.val_pMul_of_isBooleanElement`: principal lower interval $[0, a]$ for any $a \in M$ together with its induced `PseudoMVAlgebra` structure, strong conjunction formulas, and specializations for $\odot$-central and Boolean upper bounds.
- `PseudoMVAlgebra.IntervalOne`, `PseudoMVAlgebra.IntervalOne.instPseudoMVAlgebraOfBoolean`, `PseudoMVAlgebra.IntervalOne.instPseudoMVAlgebraFactBoolean`, `PseudoMVAlgebra.IntervalOne.val_pNegL_eq_sup`, `PseudoMVAlgebra.IntervalOne.val_pNegR_eq_sup`, `PseudoMVAlgebra.IntervalOne.val_pMul`, `PseudoMVAlgebra.IntervalOne.val_add_eq_add_pMul_pNegL`, `PseudoMVAlgebra.IntervalOne.equivIntervalZeroPNegL`: principal upper interval $[e, 1]$ above a Boolean element $e \in \mathcal{B}(M)$ together with its induced `PseudoMVAlgebra` structure and canonical isomorphism $[e, 1] \simeq [0, e^-]$.
- `PseudoMVAlgebra.IsBooleanElement.prodIntervalZeroEquiv`: canonical direct-product decomposition $M \simeq [0, e] \times [0, e^-]$ along any Boolean element $e \in \mathcal{B}(M)$.

**Sources**: [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Partial Addition, Partial Multiples, and Symmetry in Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.PartialAdd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/PartialAdd.lean) · 49 public theorems · 6 definitions · 466 lines

This module develops Dvurečenskij's partial addition (`PseudoMVAlgebra.IsPartialAddDefined`), iterated partial natural-number multiples (`PseudoMVAlgebra.IsPartialNSMulDefined`), and symmetry (`PseudoMVAlgebra.IsSymmetricPseudoMV`) on Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), together with concrete nontrivial symmetric (`PseudoMVAlgebra.ThreeChain`) and non-symmetric (`PseudoMVAlgebra.TwistChang`) models.

**Main declarations**

- `PseudoMVAlgebra.IsPartialAddDefined`, `PseudoMVAlgebra.partialAdd_left_cancel`, `PseudoMVAlgebra.partialAdd_right_cancel`, `PseudoMVAlgebra.isPartialAddDefined_assoc`: partial addition domain ($y \odot x = 0 \iff x \le y^- \iff y \le x^\sim$), two-sided cancellation, and associativity of definedness.
- `PseudoMVAlgebra.IsPartialNSMulDefined`, `PseudoMVAlgebra.isPartialNSMulDefined_succ_iff_pMul_eq_zero`, `PseudoMVAlgebra.isPartialNSMulDefined_succ_iff_nsmul_le_pNegL`, `PseudoMVAlgebra.isPartialNSMulDefined_succ_iff_le_pNegR_nsmul`: inductive $n$-fold partial multiples and their order characterizations $nx \le x^- \iff x \le (nx)^\sim$.
- `PseudoMVAlgebra.IsSymmetricPseudoMV`, `PseudoMVAlgebra.isSymmetricPseudoMV_of_add_comm`, `PseudoMVAlgebra.add_comm_iff_pMul_comm`: symmetry ($x^- = x^\sim$ for all $x$) and sufficiency of commutativity.
- `PseudoMVAlgebra.ThreeChain`, `PseudoMVAlgebra.TwistChang`: concrete nontrivial symmetric and non-symmetric pseudo MV-algebras witnessing both branches of `PseudoMVAlgebra.IsSymmetricPseudoMV` and `PseudoMVAlgebra.IsPartialAddDefined`.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Jenča & Pulmannová 2002](https://doi.org/10.1007/s00012-002-8199-7), *Quotients of partial abelian monoids and the Riesz decomposition property*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Carry Calculus, Good Pairs, and Braid Equations in Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.Representation.Carry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Representation/Carry.lean) · 40 public theorems · 2 definitions · 431 lines

This module develops Dvurečenskij's overflow carry operation `PseudoMVAlgebra.pCarry`, good pairs `PseudoMVAlgebra.IsGoodPair`, their four-way equational characterization, unit-interval group-sum splitting in $\Gamma(G, u)$, and the three-variable braid (Yang–Baxter) equations governing carry normalization on an arbitrary (not necessarily commutative) Georgescu–Iorgulescu pseudo MV-algebra.

**Main declarations**

- `PseudoMVAlgebra.pCarry`, `PseudoMVAlgebra.pCarry_eq_zero_iff`, `map_pCarry`, `UnitIntervalPseudoMV.val_pCarry`, `UnitIntervalPseudoMV.val_add_add_val_pCarry`: overflow carry $x^{\sim\sim} \odot y = (y^- \oplus x^\sim)^\sim$, equivalence of vanishing carry with `PseudoMVAlgebra.IsPartialAddDefined`, homomorphism preservation, and exact group-sum splitting $(x \oplus y) + \mathrm{pCarry}(x, y) = x + y$ in $\Gamma(G, u)$.
- `PseudoMVAlgebra.IsGoodPair`, `PseudoMVAlgebra.isGoodPair_tfae`, `PseudoMVAlgebra.isGoodPair_add_pCarry`: good-pair orthogonality $a^\sim \sqcap b = 0$, its four-way `List.TFAE` equivalence, and automatic goodness of $(x \oplus y, \mathrm{pCarry}(x, y))$.
- `PseudoMVAlgebra.pCarry_braid_fst`, `PseudoMVAlgebra.pCarry_braid_snd`, `PseudoMVAlgebra.pCarry_braid_thd`, `PseudoMVAlgebra.IsGoodPair.add_pCarry_add`, `PseudoMVAlgebra.pCarry_op_eq`: the three-variable braid equations for $(x, y) \mapsto (x \oplus y, \mathrm{pCarry}(x, y))$, good-pair preservation under carry insertion, and the opposite-algebra carry bridge on `Mᵃᵒᵖ`.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Functoriality of $\Gamma$, Unital $\ell$-Group Reconstruction, and Categorical Equivalence

`PaperLib.Algebra.PseudoMVAlgebra.Representation.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Representation/Equivalence.lean) · 46 public theorems · 8 definitions · 663 lines

This module establishes the functorial action of Dvurečenskij's unit-interval construction `UnitIntervalPseudoMV` on monotone endpoint-preserving maps (`UnitIntervalPseudoMV.mapOrderHom`), unital $\ell$-group homomorphisms (`UnitalLatticeAddMonoidHom`), and isomorphisms (`UnitalOrderAddMonoidIso`), proves that every unital $\ell$-group `(G, u)` with a strong order unit is canonically isomorphic to the universal unital $\ell$-group of `UnitIntervalPseudoMV G u`, and derives the full-and-faithful bijection of homomorphisms and isomorphisms between unital $\ell$-groups and Georgescu–Iorgulescu pseudo MV-algebras.

**Main declarations**

- `UnitIntervalPseudoMV.mapOrderHom`, `UnitIntervalPseudoMV.mapHom`, `UnitIntervalPseudoMV.mapEquiv`: functorial unit-interval restriction of monotone endpoint-preserving maps (`0 ↦ 0`, `u₁ ↦ u₂`), `UnitalLatticeAddMonoidHom`, and `UnitalOrderAddMonoidIso`, preserving identities, compositions, and inverses.
- `UnitIntervalPseudoMV.universalGroupEquiv`: canonical unital $\ell$-group isomorphism `(UniversalGroup (UnitIntervalPseudoMV G u), universalUnit _) ≃ (G, u)` when `Order.IsStrongOrderUnit u`.
- `UnitIntervalPseudoMV.liftUnitalHom`, `UnitIntervalPseudoMV.liftUnitalHom_unique`, `UnitIntervalPseudoMV.unitalHomEquiv`, `PseudoMVAlgebra.UniversalGroup.liftUnitalHom_injective_iff`, `UnitIntervalPseudoMV.mapHom_injective_iff`, `UnitIntervalPseudoMV.liftUnitalHom_injective_iff`, `UnitIntervalPseudoMV.mapHom_surjective_iff`, `UnitIntervalPseudoMV.liftUnitalHom_surjective_iff`: unique lifting of `PseudoMVHom (UnitIntervalPseudoMV G₁ u₁) (UnitIntervalPseudoMV G₂ u₂)` to `UnitalLatticeAddMonoidHom G₁ G₂ u₁ u₂`, the resulting `Equiv` of morphism sets, and injectivity and surjectivity reflections.
- `UnitIntervalPseudoMV.liftUnitalEquiv`, `UnitIntervalPseudoMV.unitalEquivEquiv`: unique lifting and `Equiv` between unital $\ell$-group isomorphisms and pseudo MV-algebra isomorphisms.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Opposite Duality, Right Subtraction, and Lattice Cone Structure on Good Sequences

`PaperLib.Algebra.PseudoMVAlgebra.Representation.GoodCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Representation/GoodCone.lean) · 27 public theorems · 4 definitions · 475 lines

This module completes the ordered-cone calculus of `PseudoMVAlgebra.GoodSeq` via additive-reversing duality with `Mᵃᵒᵖ`, establishing right order reflection and cancellation, right order subtraction `PseudoMVAlgebra.GoodSeq.subR`, bilateral distributivity of addition over joins and meets, commutativity of orthogonal good sequences, and domination by natural multiples of `single 1`.

**Main declarations**

- `PseudoMVAlgebra.GoodSeq.toOp`, `PseudoMVAlgebra.GoodSeq.fromOp`, `PseudoMVAlgebra.GoodSeq.toOp_add`, `PseudoMVAlgebra.GoodSeq.toOp_le_toOp_iff`: involutive order-preserving additive anti-equivalence between `GoodSeq M` and `GoodSeq Mᵃᵒᵖ`.
- `PseudoMVAlgebra.GoodSeq.add_le_add_iff_right`, `PseudoMVAlgebra.GoodSeq.instIsRightCancelAdd`, `PseudoMVAlgebra.GoodSeq.subR`, `PseudoMVAlgebra.GoodSeq.subR_add_of_le`: right order reflection, right cancellation, and right subtraction on `GoodSeq M`.
- `PseudoMVAlgebra.GoodSeq.add_sup`, `PseudoMVAlgebra.GoodSeq.sup_add`, `PseudoMVAlgebra.GoodSeq.add_inf`, `PseudoMVAlgebra.GoodSeq.inf_add`, `PseudoMVAlgebra.GoodSeq.add_comm_of_inf_eq_zero`, `PseudoMVAlgebra.GoodSeq.add_eq_sup_of_inf_eq_zero_goodSeq`, `PseudoMVAlgebra.GoodSeq.exists_le_nsmul_single_one`: bilateral distributivity over `⊔` and `⊓`, orthogonality commutativity, and strong-unit domination.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Birkhoff 1942](https://doi.org/10.2307/1968871), *Lattice-Ordered groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*


### Good Sequences and the Positive-Cone Monoid of a Pseudo MV-Algebra

`PaperLib.Algebra.PseudoMVAlgebra.Representation.GoodSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Representation/GoodSequence.lean) · 79 public theorems · 12 definitions · 725 lines

This module constructs the cancellative, bi-subtractive distributive-lattice monoid `PseudoMVAlgebra.GoodSeq` of finitely supported good sequences over an arbitrary (not necessarily commutative) Georgescu–Iorgulescu pseudo MV-algebra `M`, forming the positive cone of Dvurečenskij's universal unital $\ell$-group.

**Main declarations**

- `PseudoMVAlgebra.IsGoodSeqFn`, `PseudoMVAlgebra.GoodSeq`, `PseudoMVAlgebra.GoodSeq.single`, `PseudoMVAlgebra.GoodSeq.tail`, `PseudoMVAlgebra.GoodSeq.cons`: finitely supported good sequences $f : \mathbb{N} \to M$ equipped with componentwise `DistribLattice` and `OrderBot`, single-term embedding, tail shift, and carry-propagating left insertion.
- `PseudoMVAlgebra.GoodSeq.instAddMonoid`, `PseudoMVAlgebra.GoodSeq.add_le_add_iff_left`, `PseudoMVAlgebra.GoodSeq.subL`: monoid addition, left order reflection and cancellation, and left order subtraction.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*


### Lexicographic Unit Intervals and Strongly $(H, u)$-Perfect Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.Representation.Perfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Representation/Perfect.lean) · 80 public theorems · 14 definitions · 1,009 lines

This module develops lexicographic unit-interval pseudo MV-algebras `UnitIntervalPseudoMV (LexLatticeProd H G) ⟨u, 0⟩`, restricted kernel $\ell$-groups on `(f : K →+ H).ker`, $(H, u)$-perfect and strongly $(H, u)$-perfect Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra.IsPerfect`, `PseudoMVAlgebra.IsStronglyPerfect`), and the bidirectional lexicographic representation theorem over nontrivial linearly ordered commutative unital $\ell$-groups `(H, u)`.

**Main declarations**

- `LatticeAddMonoidHom.instLatticeKer`, `LatticeAddMonoidHom.instAddLeftMonoKer`, `LatticeAddMonoidHom.instAddRightMonoKer`: restricted $\ell$-group instances on kernels.
- `LexLatticeProd.zero_le_mk_zero`, `LexLatticeProd.instFactZeroLeMkZero`, `LexLatticeProd.inlHom`, `LexLatticeProd.inlUnitalHom`, `LexLatticeProd.fstUnitalHom`, `LexLatticeProd.quotientKerFstUnitalIso`, `LexLatticeProd.mem_Icc_zero_mk_zero_iff`.
- `UnitIntervalPseudoMV.lexInlHom`, `UnitIntervalPseudoMV.lexFstHom`, `UnitIntervalPseudoMV.lexFstHom_comp_lexInlHom`, `UnitIntervalPseudoMV.lexFstHom_surjective`, `UnitIntervalPseudoMV.lexFstHom_eq_zero_iff`, `UnitIntervalPseudoMV.lexInlEquivOfSubsingleton`, `UnitIntervalPseudoMV.lexQuotientKerFstEquiv`, `UnitIntervalPseudoMV.mem_unitInterval_lexLatticeProd_iff`.
- `PseudoMVAlgebra.IsPerfectDecomposition`, `PseudoMVAlgebra.IsStrongPerfectSection`, `PseudoMVAlgebra.IsPerfect`, `PseudoMVAlgebra.IsStronglyPerfect`, `PseudoMVAlgebra.isPerfect_iff_exists_surjective_hom`, `PseudoMVAlgebra.IsStronglyPerfect.isPerfect`, `PseudoMVAlgebra.IsStronglyPerfect.isSymmetricPseudoMV`, `PseudoMVEquiv.isPerfect_iff`, `PseudoMVEquiv.isStronglyPerfect_iff`.
- `UnitIntervalPseudoMV.isStronglyPerfect_lexLatticeProd`, `PseudoMVAlgebra.isStronglyPerfect_iff_exists_lexLatticeProd_equiv`, `PseudoMVAlgebra.isStronglyPerfect_int_one_lexLatticeProd`, `PseudoMVAlgebra.TwistChang.isPerfect_int_one`, `PseudoMVAlgebra.TwistChang.not_isStronglyPerfect_int_one`, `PseudoMVAlgebra.ThreeChain.not_isPerfect_int_one`, `PseudoMVAlgebra.ThreeChain.not_isStronglyPerfect_int_one`.

**Sources**: [Di Nola & Lettieri 1994](https://doi.org/10.1007/bf01057937), *Perfect MV-algebras are categorically equivalent to abelian l-groups*; [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*


### Structural Reflections, $\ell$-Ideal Quotients, and Bounded-Product Unit Intervals

`PaperLib.Algebra.PseudoMVAlgebra.Representation.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Representation/Reflection.lean) · 34 public theorems · 5 definitions · 821 lines

This module establishes the structural dictionary between a unital $\ell$-group `(G, u)` (with `Order.IsStrongOrderUnit u`) and its unit-interval pseudo MV-algebra `UnitIntervalPseudoMV G u`, characterizing centrality, commutativity, linear ordering, representability, unique root extraction, quotient unit intervals modulo $\ell$-ideals, and bounded-product unit intervals.

**Main declarations**

- `UnitIntervalPseudoMV.mem_center_iff_comm_unitInterval`, `UnitIntervalPseudoMV.unit_mem_center_iff_isSymmetricPseudoMV`, `UnitIntervalPseudoMV.add_comm_iff`: reflections of central elements, central strong units (symmetry), and group commutativity between `(G, u)` and $\Gamma(G, u)$.
- `UnitIntervalPseudoMV.total_le_iff`, `UnitIntervalPseudoMV.nontrivial_and_total_iff_isPseudoMVChain`, `UnitIntervalPseudoMV.total_iff_isPseudoMVChain`: equivalence between linear ordering of `G` and `IsPseudoMVChain (UnitIntervalPseudoMV G u)`.
- `UnitIntervalPseudoMV.val_pSubL`, `UnitIntervalPseudoMV.val_pSubR`, `UnitIntervalPseudoMV.isRepresentableLatticeGroup_iff`: equational characterization of `IsRepresentableLatticeGroup G` via `pSubL x y ⊓ pSubR y x = 0` on `UnitIntervalPseudoMV G u`.
- `IsRepresentableLatticeGroup.hasUniqueRoots_unitInterval`, `UnitIntervalPseudoMV.nsmul_injective_nonneg_iff_forall_hasUniqueRoots`, `ScrimgerLGroup.isStrongOrderUnit_unitOne`, `ScrimgerLGroup.hasUniqueRoots_unitInterval_unitOne`, `ScrimgerLGroup.not_nsmul_right_injective`: root uniqueness on representable unit intervals, multi-interval characterization on $G^+$, and Scrimger's strong-unit counterexample showing that single-interval `HasUniqueRoots` does not imply group-wide root uniqueness.
- `QuotientAddGroup.mkUnitalLatticeAddMonoidHom`, `UnitIntervalPseudoMV.quotientMkHom`, `UnitIntervalPseudoMV.quotientMkHom_surjective`, `UnitIntervalPseudoMV.latticeIdeal_ext_of_unitInterval`, `UnitIntervalPseudoMV.isPrimeLatticeIdeal_iff_isPseudoMVChain_quotient`: surjective quotient unit interval homomorphisms and $\ell$-ideal correspondence.
- `UnitIntervalPseudoMV.boundedPiEquiv`, `UnitIntervalPseudoMV.boundedPiReconstructionEquiv`: canonical isomorphism $\Gamma(\prod^{\mathrm{bdd}}_i G_i, (u_i)_i) \simeq \prod_i \Gamma(G_i, u_i)$ and unital $\ell$-group reconstruction of direct products.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Scrimger 1975](https://doi.org/10.1090/s0002-9939-1975-0384644-7), *A Large Class of Small Varieties of Lattice-Ordered Groups*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*


### Universal Unital $\ell$-Group and Dvurečenskij's Representation Theorem

`PaperLib.Algebra.PseudoMVAlgebra.Representation.UniversalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/Representation/UniversalGroup.lean) · 77 public theorems · 17 definitions · 1,247 lines

This module defines bundled unital $\ell$-group homomorphisms (`UnitalLatticeAddMonoidHom`), constructs Dvurečenskij's universal unital $\ell$-group `(PseudoMVAlgebra.UniversalGroup M, PseudoMVAlgebra.universalUnit M)` of an arbitrary (not necessarily commutative) Georgescu–Iorgulescu pseudo MV-algebra `M` as the additive Ore localization of its positive-cone good-sequence monoid `PseudoMVAlgebra.GoodSeq M`, proves Dvurečenskij's representation theorem (`PseudoMVAlgebra.universalUnitIntervalEquiv`) identifying every pseudo MV-algebra `M` canonically with $\Gamma(\mathrm{UniversalGroup}(M), u_M)$, and establishes the universal extension of pseudo MV-algebra homomorphisms $M \to \Gamma(H, v)$ to unital $\ell$-group homomorphisms.

**Main declarations**

- `UnitalLatticeAddMonoidHom`, `UnitalLatticeAddMonoidHom.equivUnitalLGroupHom`, `UnitalOrderAddMonoidIso`: bundled homomorphisms and isomorphisms of unital additive $\ell$-groups $(G, u) \to (H, v)$, together with the canonical bridge equivalence identifying `UnitalLatticeAddMonoidHom` with `UnitalLGroupHom` on commutative $\ell$-groups.
- `PseudoMVAlgebra.GoodSeq.instAddOreSetTop`, `PseudoMVAlgebra.UniversalGroup`, `PseudoMVAlgebra.UniversalGroup.diff`, `PseudoMVAlgebra.UniversalGroup.ofGoodSeq`: left Ore localization of `GoodSeq M` equipped with its induced `AddGroup`, `Lattice`, `AddLeftMono`, and `AddRightMono` instances, together with the injective lattice-preserving positive-cone embedding `GoodSeq M →+ UniversalGroup M`.
- `PseudoMVAlgebra.universalUnit`, `PseudoMVAlgebra.isStrongOrderUnit_universalUnit`, `PseudoMVAlgebra.universalUnitIntervalEquiv`: distinguished strong order unit $u_M = \iota(\mathrm{single}(1))$ and canonical isomorphism $M \simeq_{\mathrm{pMV}} \Gamma(\mathrm{UniversalGroup}(M), u_M)$ translating `PseudoMVAlgebra.IsPartialAddDefined` to group addition in `UniversalGroup M`.
- `PseudoMVAlgebra.UniversalGroup.liftUnitalHom`, `PseudoMVAlgebra.UniversalGroup.liftUnitalHom_unique`: universal lifting and uniqueness of any `PseudoMVHom M (UnitIntervalPseudoMV H v)` to `UnitalLatticeAddMonoidHom (UniversalGroup M) H (universalUnit M) v`.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Birkhoff 1942](https://doi.org/10.2307/1968871), *Lattice-Ordered groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### $\sigma$-Complete Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.SigmaComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/SigmaComplete.lean) · 28 public theorems · 1 definitions · 451 lines

This module develops $\sigma$-completeness (`PseudoMVAlgebra.IsSigmaCompletePseudoMV`) on Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), requiring every countable nonempty subset $S \subseteq M$ to admit a least upper bound in $M$.

**Main declarations**

- `PseudoMVAlgebra.IsSigmaCompletePseudoMV`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_iff`: $\sigma$-completeness predicate requiring every countable nonempty subset of $M$ to admit a least upper bound.
- `PseudoMVAlgebra.isLUB_pNegL_image_iff`, `PseudoMVAlgebra.isLUB_pNegR_image_iff`, `PseudoMVAlgebra.isGLB_pNegL_image_iff`, `PseudoMVAlgebra.isGLB_pNegR_image_iff`, `PseudoMVAlgebra.IsSigmaCompletePseudoMV.exists_isGLB`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_iff_forall_isGLB`: De Morgan duality between `IsLUB` and `IsGLB` under `pNegL` and `pNegR`, and equivalence between countable nonempty joins and countable nonempty meets.
- `PseudoMVAlgebra.isSigmaCompletePseudoMV_iff_forall_countable`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_iff_forall_countable_isGLB`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_iff_forall_seq`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_iff_forall_seq_isGLB`, `PseudoMVAlgebra.IsSigmaCompletePseudoMV.exists_isLUB_range`, `PseudoMVAlgebra.IsSigmaCompletePseudoMV.exists_isGLB_range`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_tfae`: countable-set, sequence (`ℕ → M`), and seven-way `List.TFAE` characterizations of $\sigma$-completeness.
- `PseudoMVEquiv.isSigmaCompletePseudoMV_iff`, `PseudoMVAlgebra.IsSigmaCompletePseudoMV.of_equiv`, `AddOpposite.isSigmaCompletePseudoMV_iff`, `PseudoMVAlgebra.IsSigmaCompletePseudoMV.prod`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_prod_iff`, `PseudoMVAlgebra.IsSigmaCompletePseudoMV.pi`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_pi_iff`: isomorphism invariance, additive-opposite invariance, and binary and dependent product preservation and reflection.
- `UnitIntervalPseudoMV.isSigmaCompletePseudoMV_of_conditionallyCompleteLattice`, `PseudoMVAlgebra.isSigmaCompletePseudoMV_unitIntervalPseudoMV_real`, `PseudoMVAlgebra.exists_nontrivial_isSigmaCompletePseudoMV`, `PseudoMVAlgebra.not_isSigmaCompletePseudoMV_changLex`, `PseudoMVAlgebra.exists_nontrivial_not_isSigmaCompletePseudoMV`: Dedekind-complete unit-interval criterion, real unit-interval positive witness, and Chang's lexicographic negative witness.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Grätzer 1978](https://doi.org/10.1007/978-3-0348-7633-9), *General Lattice Theory*


### Equational Calculus, Submultiplicativity, Homomorphism Transfer, and Products of Square Roots

`PaperLib.Algebra.PseudoMVAlgebra.SquareRoot.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/SquareRoot/Basic.lean) · 69 public theorems · 6 definitions · 929 lines

Flags: 1 formalization caveat

This module develops the equational and order-theoretic calculus of square roots (`PseudoMVAlgebra.IsSquareRoot`, `PseudoMVAlgebra.SquareRoot`) on Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), including join and arbitrary supremum preservation, the canonical half-element $R(x) = r(x^\sim)^- = r(x^-)^\sim \le r(0)^-$, additive centrality of $r(0)$, the diagonal conjunction identity $r(x \odot x) = x \sqcup r(0)$, the `List.TFAE` equivalence governing multiplicative submultiplicativity and implication preservation, Boolean element and interval-image characterizations, homomorphism congruence and surjective descent, and preservation under isomorphisms, binary products, and dependent products.

**Main declarations**

- `PseudoMVAlgebra.IsSquareRoot.apply_sup`, `PseudoMVAlgebra.SquareRoot.toLatticeHom`, `PseudoMVAlgebra.IsSquareRoot.isLUB_image`: preservation of finite joins and arbitrary existing suprema.
- `PseudoMVAlgebra.IsSquareRoot.pNegL_apply_pNegR_eq_pNegR_apply_pNegL`, `PseudoMVAlgebra.IsSquareRoot.add_apply_zero_comm`, `PseudoMVAlgebra.IsSquareRoot.pMul_pNegL_apply_zero_comm`, `PseudoMVAlgebra.IsSquareRoot.apply_pMul_self`, `PseudoMVAlgebra.IsSquareRoot.existsUnique_le_pNegL_apply_zero_and_add_self_eq`: canonical half-element $R(x) \le r(0)^-$ with $R(x) \oplus R(x) = x$ and $R(x) \oplus r(0) = r(x)$, additive centrality $x \oplus r(0) = r(0) \oplus x$, diagonal formula $r(x \odot x) = (r(x) \odot r(x)) \sqcup r(0) = x \sqcup r(0)$, and uniqueness of $R(x)$.
- `PseudoMVAlgebra.IsSquareRoot.implication_pMul_tfae`, `PseudoMVAlgebra.IsSquareRoot.isBooleanElement_tfae`, `PseudoMVAlgebra.IsSquareRoot.isBooleanElement_pMul_pNegL_apply_zero`, `PseudoMVAlgebra.IsSquareRoot.image_icc`, `PseudoMVAlgebra.IsSquareRoot.range_eq_icc`: submultiplicativity/implication `List.TFAE`, Boolean element characterization $x \in \mathcal{B}(M) \iff r(x) = x \oplus r(0)$, Boolean idempotence of $r(0)^- \odot r(0)^-$, and interval image $r([a, b]) = [r(a), r(b)]$.
- `PseudoMVAlgebra.IsSquareRoot.map_apply_eq_iff`, `PseudoMVAlgebra.IsSquareRoot.map_congr`, `PseudoMVAlgebra.descendSquareRootMap`, `PseudoMVAlgebra.IsSquareRoot.isSquareRoot_descendSquareRootMap`, `PseudoMVEquiv.conjSquareRoot`, `Prod.isSquareRoot_prod_iff`, `Pi.isSquareRoot_pi_iff`: intertwining criterion, surjective homomorphism descent (covering all normal-ideal quotients and projections), isomorphism conjugation, and binary/dependent product characterizations.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*


### Boolean/Strict Square Root Decomposition, Symmetry, and Chain Dichotomy

`PaperLib.Algebra.PseudoMVAlgebra.SquareRoot.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/SquareRoot/Decomposition.lean) · 62 public theorems · 5 definitions · 914 lines

This module establishes the intrinsic decomposition and chain structure theory of Georgescu–Iorgulescu pseudo MV-algebras equipped with square roots (`PseudoMVAlgebra.IsSquareRoot`, `PseudoMVAlgebra.IsStrictSquareRoot`), including the canonical direct-product decomposition into a Boolean algebra and a strict square-root factor, the equivalence between strictness and $2$-divisibility, universal symmetry and multiplicative centrality of $r(0)$ on every pseudo MV-algebra admitting a square root, the dichotomy of linearly ordered pseudo MV-chains with square roots, non-existence of weak square roots on finite Łukasiewicz chains of cardinality $\ge 3$, and separation of weak square roots from square roots on the positive affine group $\Gamma(\mathrm{PosAff2}, (4, 0))$.

**Main declarations**

- `PseudoMVAlgebra.booleanSquareRootPart`, `PseudoMVAlgebra.IsSquareRoot.boolean_tfae`, `PseudoMVAlgebra.IsSquareRoot.isStrictSquareRoot_iff_booleanSquareRootPart_eq_zero`, `BooleanAlgebra.isSquareRoot_id`, `BooleanAlgebra.not_hasStrictSquareRoot`: the Boolean idempotent $v = r(0)^- \odot r(0)^- \in \mathcal{B}(M)$, characterizations of the purely Boolean ($r(0) = 0 \iff r = \mathrm{id} \iff M = \mathcal{B}(M) \iff v = 1$) and purely strict ($v = 0$) regimes, and Boolean algebra witnesses.
- `PseudoMVAlgebra.strictSquareRootIntervalMap`, `PseudoMVAlgebra.IsSquareRoot.isStrictSquareRoot_strictSquareRootIntervalMap`, `PseudoMVAlgebra.IsSquareRoot.apply_eq_sup_booleanSquareRootPart`: induced strict square root on $[0, v^-]$ and direct-product decomposition formula along $M \simeq [0, v] \times [0, v^-]$.
- `PseudoMVAlgebra.IsSquareRoot.isStrictSquareRoot_iff_isNDivisible_two`, `PseudoMVAlgebra.IsSquareRoot.isSymmetricPseudoMV`, `PseudoMVAlgebra.HasSquareRoot.isSymmetricPseudoMV`, `PseudoMVAlgebra.IsSquareRoot.pMul_apply_zero_comm`: equivalence of strictness with $2$-divisibility, universal symmetry ($x^- = x^\sim$), and multiplicative centrality $r(0) \odot x = x \odot r(0)$.
- `PseudoMVAlgebra.IsPseudoMVChain.apply_zero_eq_zero_or_isStrictSquareRoot`, `PseudoMVAlgebra.IsPseudoMVChain.isStrictSquareRoot_of_exists_ne`, `PseudoMVAlgebra.not_hasWeakSquareRoot_threeChain`, `UnitIntervalPseudoMV.not_hasWeakSquareRoot_int_of_two_le`: chain dichotomy ($M = \{0, 1\}$ or strict and $2$-divisible) and non-existence of weak square roots on `PseudoMVAlgebra.ThreeChain` and $\Gamma(\mathbb{Z}, n)$ for $n \ge 2$.
- `PosAff2`, `PosAff2.unit`, `PosAff2.isStrongOrderUnit_unit`, `PosAff2.isPseudoMVChain_unitInterval`, `PosAff2.weakRoot`, `PosAff2.isWeakSquareRoot_weakRoot`, `PosAff2.not_isSymmetricPseudoMV_unitInterval`, `PosAff2.not_hasSquareRoot_unitInterval`, `PosAff2.not_isSquareRoot_weakRoot`, `PseudoMVAlgebra.exists_nontrivial_isWeakSquareRoot_not_isSquareRoot`, `PseudoMVAlgebra.exists_nontrivial_hasWeakSquareRoot_not_hasSquareRoot`: the lexicographically linearly ordered positive affine group $\mathbb{R}_{>0} \ltimes \mathbb{R}$ (`PosAff2`), strong unit $(4, 0)$, and explicit weak square root on $\Gamma(\mathrm{PosAff2}, (4, 0))$ separating `PseudoMVAlgebra.IsWeakSquareRoot` / `PseudoMVAlgebra.HasWeakSquareRoot` from `PseudoMVAlgebra.IsSquareRoot` / `PseudoMVAlgebra.HasSquareRoot`.

**Sources**: [Dvurečenskij 2001](https://doi.org/10.1007/s005000100136), *On pseudo MV-algebras*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Weak Square Roots, Square Roots, and Strict Square Roots on Pseudo MV-Algebras

`PaperLib.Algebra.PseudoMVAlgebra.SquareRoot.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/SquareRoot/Defs.lean) · 88 public theorems · 11 definitions · 760 lines

This module defines weak square roots (`PseudoMVAlgebra.IsWeakSquareRoot`), square roots (`PseudoMVAlgebra.IsSquareRoot`), strict square roots (`PseudoMVAlgebra.IsStrictSquareRoot`), their algebra-level existence predicates (`PseudoMVAlgebra.HasWeakSquareRoot`, `PseudoMVAlgebra.HasSquareRoot`, `PseudoMVAlgebra.HasStrictSquareRoot`), and bundled square root operators (`PseudoMVAlgebra.SquareRoot`) on Georgescu–Iorgulescu pseudo MV-algebras (`PseudoMVAlgebra`), and establishes uniqueness, order-embedding properties, variational formulas, basic equational inequalities, equivalence of weak and full square roots on commutative pseudo MV-algebras, and additive-opposite duality.

**Main declarations**

- `PseudoMVAlgebra.IsWeakSquareRoot`, `PseudoMVAlgebra.HasWeakSquareRoot`, `PseudoMVAlgebra.HasWeakSquareRoot.weakSquareRoot`: weak square root predicate (axioms Sq1 and Sq2), existence predicate, and canonical extracted map.
- `PseudoMVAlgebra.IsSquareRoot`, `PseudoMVAlgebra.HasSquareRoot`, `PseudoMVAlgebra.IsStrictSquareRoot`, `PseudoMVAlgebra.HasStrictSquareRoot`: square root predicate (axioms Sq1–Sq3), strict square root predicate ($r(0) = r(0)^-$), and existence predicates.
- `PseudoMVAlgebra.SquareRoot`, `PseudoMVAlgebra.HasSquareRoot.squareRoot`: bundled square root operator with `FunLike`, `@[ext]`, and `Subsingleton` uniqueness.
- `PseudoMVAlgebra.IsWeakSquareRoot.eq_of_isWeakSquareRoot`, `PseudoMVAlgebra.IsWeakSquareRoot.toOrderEmbedding`, `PseudoMVAlgebra.IsWeakSquareRoot.pNegL_apply_zero_eq_pNegR`, `PseudoMVAlgebra.IsWeakSquareRoot.apply_inf`, `PseudoMVAlgebra.IsWeakSquareRoot.isGreatest_inf_pImpL`, `PseudoMVAlgebra.IsWeakSquareRoot.isGreatest_inf_pImpR`: uniqueness, strict order-reflection, negation symmetry $r(0)^- = r(0)^\sim$, meet preservation, variational maximum formulas, and foundational weak square root properties.
- `PseudoMVAlgebra.isWeakSquareRoot_iff_isSquareRoot_of_add_comm`, `MVAlgebra.isWeakSquareRoot_iff_isSquareRoot`, `AddOpposite.isSquareRoot_iff`: coincidence of weak and full square roots on commutative pseudo MV-algebras and MV-algebras, together with additive-opposite duality.

**Sources**: [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Rachůnek 2002](https://doi.org/10.1023/a:1021766309509), *A non-commutative generalization of MV-algebras*


### Unit-Interval Square Roots, Separation Witnesses, and Non-Commutative Chains

`PaperLib.Algebra.PseudoMVAlgebra.SquareRoot.UnitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PseudoMVAlgebra/SquareRoot/UnitInterval.lean) · 60 public theorems · 8 definitions · 842 lines

This module develops square roots on Dvurečenskij's unit-interval pseudo MV-algebras $\Gamma(G, u)$ (`UnitIntervalPseudoMV`), proves explicit halving constructions alongside necessary group-doubling and group-center equations, characterizes the unique strict square root $r(x) = (x + 1)/2$ on the real unit interval $\Gamma(\mathbb{R}, 1)$, and formalizes the rational Heisenberg-lexicographic chain $\Gamma(\mathrm{HeisenbergLex4Q}, u)$ admitting a strict square root while refuting general non-commutative submultiplicativity and implication sub-preservation.

**Main declarations**

- `UnitIntervalPseudoMV.halfSquareRoot`, `UnitIntervalPseudoMV.isStrictSquareRoot_halfSquareRoot`, `UnitIntervalPseudoMV.halfSquareRootBundle`: explicit strict square root `x ↦ half (x + u)` on $\Gamma(G, u)$ constructed from a root-monotone halving map with `half u ∈ AddSubgroup.center G`.
- `UnitIntervalPseudoMV.two_nsmul_val_apply_zero_of_isStrictSquareRoot`, `UnitIntervalPseudoMV.two_nsmul_val_apply_of_isStrictSquareRoot`, `UnitIntervalPseudoMV.two_nsmul_sub_val_apply_pNegL_of_isStrictSquareRoot`, `UnitIntervalPseudoMV.two_nsmul_val_apply_zero_eq_sub_booleanSquareRootPart`, `UnitIntervalPseudoMV.val_apply_zero_mem_center_of_strongUnit`, `UnitIntervalPseudoMV.unit_mem_center_of_strongUnit_of_isStrictSquareRoot`: ambient $\ell$-group doubling formulas and group-center membership of $r(0)$ and $u$.
- `UnitIntervalPseudoMV.realSquareRoot`, `UnitIntervalPseudoMV.isStrictSquareRoot_realSquareRoot`, `UnitIntervalPseudoMV.hasStrictSquareRoot_real`, `UnitIntervalPseudoMV.eq_realSquareRoot_of_isWeakSquareRoot`: the canonical strict square root $r(x) = (x + 1)/2$ on $\Gamma(\mathbb{R}, 1)$ and its uniqueness among weak square roots.
- `HeisenbergLex4Q`, `HeisenbergLex4Q.squareRoot`, `HeisenbergLex4Q.isStrictSquareRoot_squareRoot`, `HeisenbergLex4Q.hasStrictSquareRoot_unitInterval`, `HeisenbergLex4Q.not_forall_pMul_squareRoot_le`, `HeisenbergLex4Q.not_forall_squareRoot_pMul_le_sup`, `HeisenbergLex4Q.not_forall_pImpL_squareRoot_le`, `HeisenbergLex4Q.not_forall_pImpR_squareRoot_le`: $2$-divisible non-abelian rational Heisenberg-lexicographic $\ell$-group whose unit interval is a symmetric non-commutative chain with strict square root refuting general submultiplicativity and implication inequalities.

**Sources**: [Dvurečenskij 2002](https://doi.org/10.1017/s1446788700036806), *Pseudo MV-algebras are intervals in l-groups*; [Dvurečenskij & Pulmannová 2000](https://doi.org/10.1007/978-94-017-2422-7), *New Trends in Quantum Structures*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*


