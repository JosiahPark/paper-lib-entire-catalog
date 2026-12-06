# Skew Brace

Area `PaperLib.Algebra.SkewBrace` of DeepMind's PaperLib: 28 modules, 1,985 public theorems, 491 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianMap` | 82 | Abelian Maps, Koch Bi-Skew Braces, and Brace Blocks |
| `Basic` | 106 | Skew Left Brace Star Product, Morphisms, and Products |
| `BiSkew` | 24 | Bi-Skew Brace Closure Properties, $\lambda$-Automorphisms, and the $\lambda$-Kernel Ideal |
| `Bicyclic` | 60 | Finite Bicyclic Skew Left Braces and Rump's Classification |
| `Cocycle` | 87 | Bijective 1-Cocycles, Trifactorized Constructions, and Opposite Skew Left Braces |
| `Extension` | 65 | Skew Left Brace Extensions, Descendant Groups, and Complete Group Rigidity |
| `Holomorph` | 62 | Skew Left Braces and Regular Subgroups of the Holomorph |
| `IdealProduct` | 92 | Ideal Products, Extension–Contraction, Compactness, Weight, Direct Sums, and Radical-Ring Braces |
| `JordanHolder` | 52 | Chief Factors, Butterfly Dichotomy, and Refined Jordan–Hölder Theorem for Skew Left Braces |
| `LambdaHomomorphic` | 46 | Graph Subgroups of the Holomorph and $\lambda$-Homomorphic Skew Left Braces |
| `LeftClassTwo` | 70 | Left Braces of Left Nilpotency Class at Most Two |
| `Minimal` | 17 | Minimal Finite Skew Left Braces and Cauchy's Theorem |
| `Nilpotency` | 56 | Ideal Commutators, Centralizers, Global Nilpotency Equivalences, and Sylow Decompositions |
| `Opposite` | 37 | Opposite Skew Left Braces and Bi-Skew Braces |
| `PostGroup` | 110 | Post-Groups and Relative Rota–Baxter Operators on Groups |
| `RegularSubgroup` | 107 | Regular Subgroups, Skew Left Braces on a Fixed Group, and Orbit--Stabilizer Counting |
| `Right` | 125 | Skew Right Braces, Opposite Braces, Bi-Skew Braces, and Morphisms |
| `RightIdeal` | 52 | Right Ideals, Kernel Subbrace, Sum–Product Identities, and Global Commutators |
| `RotaBaxter` | 97 | Rota–Baxter Operators on Groups, Exact Factorizations, and Associated Skew Left Braces |
| `SemiBrace` | 101 | Left Semi-Braces, Structure Maps, and Matched Products |
| `Semidirect` | 66 | Automorphism Groups, Semidirect Products, Bijective 1-Cocycles, and (Semi)primality of Skew Braces |
| `Series` | 109 | Lateral, Socle, and Ascending Central Series of Skew Left Braces |
| `Simple` | 53 | Almost Trivial Skew Braces, Square Ideals, Simple Braces, and Prime-Order Braces |
| `SmallTrifactorized` | 25 | The Small Trifactorized Group of a Skew Left Brace and its Automorphism Projection |
| `Solvable` | 25 | Soluble Skew Left Braces and Minimal Ideals |
| `Subbrace` | 150 | Subbraces, Left Ideals, Ideals, Quotients, Isomorphism Theorems, and Hall $\pi$-Subbraces |
| `Trifactorized` | 65 | Trifactorized Semidirect Product and Hall/Sylow Subbrace Existence for Skew Left Braces |
| `TwoSided` | 44 | Two-Sided Skew Braces, Inner Conjugation Automorphisms, and Jacobson Radical Nilpotency |

### Abelian Maps, Koch Bi-Skew Braces, and Brace Blocks

`PaperLib.Algebra.SkewBrace.AbelianMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/AbelianMap.lean) · 82 public theorems · 20 definitions · 903 lines

This module formalizes **abelian maps** between groups, Alan Koch's construction of bi-skew braces from abelian endomorphisms (`Koch 2021`), and the recursively defined **brace block** family $\{\psi_n, \circ_n : n \ge 0\}$ (`Koch 2022`):

- An **abelian map** (`Group.AbelianMap G G'`) is a group homomorphism $\psi : G \to G'$ whose image is commutative ($\psi(x) \psi(y) = \psi(y) \psi(x)$ for all $x, y \in G$).
- Given an abelian endomorphism $\psi \in \mathrm{Ab}(G) := \mathrm{Ab}(G, G)$, the twisted operation $g \circ h := g \psi(g^{-1}) h \psi(g)$ defines a group structure on $G$ with inverse $\overline{g} = \psi(g) g^{-1} \psi(g^{-1})$ and makes `AbelianMap.BiSkew ψ` a **bi-skew brace** $(G, \cdot, \circ)$ with `AbelianMap.phi ψ g = g * ψ g⁻¹` a group homomorphism $(G, \circ) \to (G, \cdot)$.
- The recursively defined sequence $\psi_0 = 1$, $\psi_{n+1}(g) = \psi(g) \psi_n(\phi(g))$ (`AbelianMap.iter`) consists of abelian endomorphisms of $G$ whose associated maps $\phi_n(g) = g \psi_n(g^{-1})$ satisfy $\phi_n = \phi^n$ (`AbelianMap.phi_iter`) and whose operations $g \circ_n h = g \psi_n(g^{-1}) h \psi_n(g)$ form a **brace block**: every pair $(G, \circ_m, \circ_n)$ is a bi-skew brace (`AbelianMap.BraceBlock.instBiSkewBrace`).

**Main declarations**

- `Group.AbelianMap`, `Group.AbelianMap.comm`, `Group.AbelianMap.map_conj`, `Group.AbelianMap.triv`, `Group.AbelianMap.compMonoidHom`, `Group.AbelianMap.fixedSubgroup`, `Group.AbelianMap.IsFixedPointFree`: abelian maps between groups, fixed-point subgroup, and fixed-point-freeness.
- `Group.AbelianMap.phi`, `Group.AbelianMap.circleMul`, `Group.AbelianMap.circleInv`, `Group.AbelianMap.phi_circleMul`, `Group.AbelianMap.phi_circleInv`, `Group.AbelianMap.psi_circleMul`, `Group.AbelianMap.psi_circleInv`, `Group.AbelianMap.circleMul_eq_phi_mul`, `Group.AbelianMap.circleInv_eq_phi_inv_mul`: the Koch circle operation and the homomorphism $\phi : (G, \circ) \to (G, \cdot)$.
- `Group.AbelianMap.BiSkew`, `Group.AbelianMap.BiSkew.instBiSkewBrace`, `Group.AbelianMap.BiSkew.phiHom`, `Group.AbelianMap.BiSkew.injective_phiHom_of_isFixedPointFree`: Koch's bi-skew brace associated to $\psi \in \mathrm{Ab}(G)$.
- `Group.AbelianMap.iter`, `Group.AbelianMap.phi_iter`, `Group.AbelianMap.BraceBlock`, `Group.AbelianMap.BraceBlock.instBiSkewBrace`: the Koch brace block $\{\circ_n : n \ge 0\}$.
- `Group.AbelianMap.exists_nontrivial_nonabelian_biSkew`: concrete non-abelian witness on $S_3$.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Childs 2019](https://doi.org/10.48550/arxiv.1904.08814), *Bi-skew braces and Hopf Galois structures*; [Koch & Truman 2020](https://openalex.org/W2983447844), *Opposite Skew Left Braces and Applications*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Skew Left Brace Star Product, Morphisms, and Products

`PaperLib.Algebra.SkewBrace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Basic.lean) · 106 public theorems · 18 definitions · 972 lines

This module builds the core algebraic toolkit for skew left braces (`SkewLeftBrace`, defined in `PaperLib.Algebra.YangBaxter.SkewBrace`):

- Additional identities for the $\lambda$-action (`SkewLeftBrace.lambdaFun`), including negation, subtraction, inverse formulas, and the non-abelian multiplicative conjugation identity relating $a \cdot u \cdot a^{-1}$ to the star product.
- The star product $a \ast b = -a + a \cdot b - b = \lambda_a(b) - b$ (`SkewLeftBrace.star`), its additive and multiplicative expansion laws, triviality criterion, and the setwise star subgroup $X \ast Y = \langle x \ast y \mid x \in X, y \in Y \rangle_+$ (`SkewLeftBrace.starSubgroup`), together with additive normality of $X \ast A$ in $(A, +)$.
- Bundled skew left brace homomorphisms (`SkewLeftBraceHom`) and isomorphisms (`SkewLeftBraceEquiv`) preserving addition, multiplication, $\lambda$, and $\ast$.
- Direct products (`Prod.instSkewLeftBrace`) and indexed products (`Pi.instSkewLeftBrace`) of skew left braces with canonical projections and inclusions.

**Main declarations**

- `PaperLib.SkewLeftBrace.lambdaFun_zero_right`, `PaperLib.SkewLeftBrace.lambdaFun_neg`, `PaperLib.SkewLeftBrace.lambdaFun_sub`, `PaperLib.SkewLeftBrace.neg_eq_lambdaFun_inv_self`, `PaperLib.SkewLeftBrace.inv_eq_lambdaFun_inv_neg`, `PaperLib.SkewLeftBrace.inv_mul_eq_lambdaFun_inv_neg_add`, `PaperLib.SkewLeftBrace.mul_add_inv_eq_add_lambdaFun_sub`, `PaperLib.SkewLeftBrace.conj_eq_add_lambdaFun_add_star`, `PaperLib.SkewLeftBrace.star_inv_eq_neg_add_lambdaFun_inv_conj`: core $\lambda$-action and conjugation identities.
- `PaperLib.SkewLeftBrace.star`, `PaperLib.SkewLeftBrace.star_eq_lambdaFun_sub`, `PaperLib.SkewLeftBrace.lambdaFun_eq_star_add`, `PaperLib.SkewLeftBrace.mul_eq_add_star_add`, `PaperLib.SkewLeftBrace.star_add`, `PaperLib.SkewLeftBrace.star_neg`, `PaperLib.SkewLeftBrace.mul_star`, `PaperLib.SkewLeftBrace.isTrivial_iff_star_eq_zero`: star product and expansion identities.
- `PaperLib.SkewLeftBrace.starSubgroup`, `PaperLib.SkewLeftBrace.star_mem_starSubgroup`, `PaperLib.SkewLeftBrace.starSubgroup_le_iff`, `PaperLib.SkewLeftBrace.isTrivial_iff_starSubgroup_univ_eq_bot`, `PaperLib.SkewLeftBrace.instNormalStarSubgroupUniv`, `PaperLib.SkewLeftBrace.normal_starSubgroup_univ`: setwise star subgroup and additive normality of $X \ast A$.
- `PaperLib.SkewLeftBraceHom`, `PaperLib.SkewLeftBraceHom.id`, `PaperLib.SkewLeftBraceHom.comp`, `PaperLib.SkewLeftBraceHom.map_lambdaFun`, `PaperLib.SkewLeftBraceHom.map_star`, `PaperLib.SkewLeftBraceHom.map_starSubgroup`, `PaperLib.SkewLeftBraceEquiv`, `PaperLib.SkewLeftBraceEquiv.refl`, `PaperLib.SkewLeftBraceEquiv.symm`, `PaperLib.SkewLeftBraceEquiv.trans`, `PaperLib.SkewLeftBraceEquiv.map_lambdaFun`, `PaperLib.SkewLeftBraceEquiv.map_star`: morphisms and isomorphisms.
- `PaperLib.Prod.instSkewLeftBrace`, `PaperLib.SkewLeftBraceHom.fst`, `PaperLib.SkewLeftBraceHom.snd`, `PaperLib.SkewLeftBraceHom.inl`, `PaperLib.SkewLeftBraceHom.inr`, `PaperLib.SkewLeftBraceHom.prod`, `PaperLib.Pi.instSkewLeftBrace`, `PaperLib.SkewLeftBraceHom.proj`, `PaperLib.SkewLeftBraceHom.pi`: binary and indexed direct products.
- `PaperLib.SkewLeftBrace.exists_nontrivial_star_eq_zero`, `PaperLib.SkewLeftBrace.exists_nontrivial_star_ne_zero`: nontrivial positive and negative witnesses for the star product.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*


### Bi-Skew Brace Closure Properties, $\lambda$-Automorphisms, and the $\lambda$-Kernel Ideal

`PaperLib.Algebra.SkewBrace.BiSkew` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/BiSkew.lean) · 24 public theorems · 8 definitions · 479 lines

This module extends Childs's **bi-skew braces** (`BiSkewBrace` and `BiSkewBrace.Swap` from `PaperLib.Algebra.SkewBrace.Opposite`) with subbrace lattice duality, structural closure properties, the promotion of every $\lambda_a$ to a skew left brace automorphism of $A$, the skew left brace homomorphism $\lambda : A \to \mathrm{Aut}(A, +)^{\mathrm{op}}$ into the almost trivial automorphism brace, its kernel ideal $\ker(\lambda)$, and a finite non-abelian separation witness of order $36$:

1. **Swapped cardinality and subbrace lattice order isomorphism**: `BiSkewBrace.Swap.natCard_eq` and `BiSkewBrace.Swap.subbraceOrderIso` between `SkewLeftBrace.Subbrace A` and `SkewLeftBrace.Subbrace (BiSkewBrace.Swap A)`.
2. **Closure properties of `BiSkewBrace`**: constructors from `IsTrivial` and `IsAlmostTrivial`, opposite trivial bi-skew braces, and inheritance by subbraces, ideals, surjective homomorphisms, quotients by ideals, and binary direct products.
3. **$\lambda$-automorphisms, $\lambda$-homomorphism, and $\ker(\lambda)$**: swapped $\lambda$-map identity $\gamma_{a^{-1}}(b) = \lambda_a(b)$, promotion of $\lambda_a$ to a skew left brace automorphism (`BiSkewBrace.lambdaBraceEquiv`), the identities $\lambda_{\lambda_a(b) \cdot a} = \lambda_{a \cdot b}$ and $\lambda_{a + b} = \lambda_{b \cdot a}$, the skew left brace homomorphism `BiSkewBrace.lambdaHom` into `SkewLeftBrace.AutAlmostTrivialBrace A`, its kernel ideal `BiSkewBrace.lambdaKer A`, containment $(A^{\mathrm{op}})^2 \le \ker(\lambda)$, and almost triviality of $A / \ker(\lambda)$.
4. **Finite nontrivial separation witness**: $\mathrm{Sym}(3)_{\mathrm{triv}} \times \mathrm{Sym}(3)_{\mathrm{triv}}^{\mathrm{op}}$ of order $36$ separating `BiSkewBrace` from both `SkewLeftBrace.IsTrivial` and `SkewLeftBrace.IsAlmostTrivial`.

**Main declarations**

- `BiSkewBrace.Swap.instSubsingleton`, `BiSkewBrace.Swap.natCard_eq`, `BiSkewBrace.Swap.subbraceOrderIso`: cardinality and subbrace order isomorphism for `BiSkewBrace.Swap A`.
- `BiSkewBrace.ofIsTrivial`, `BiSkewBrace.ofIsAlmostTrivial`, `SkewLeftBrace.Opposite.instBiSkewBraceTrivial`, `SkewLeftBrace.Subbrace.instBiSkewBrace`, `SkewLeftBrace.Ideal.instBiSkewBrace`, `BiSkewBrace.ofSurjective`, `SkewLeftBrace.Ideal.instBiSkewBraceQuotient`, `Prod.instBiSkewBrace`: closure properties of `BiSkewBrace`.
- `BiSkewBrace.val_swap_lambdaFun`, `BiSkewBrace.val_swap_lambdaFun_inv`, `BiSkewBrace.lambdaFun_mul_right`, `BiSkewBrace.lambdaFun_inv`, `BiSkewBrace.lambdaBraceEquiv`, `BiSkewBrace.lambdaFun_lambdaFun_mul_self`, `BiSkewBrace.lambda_lambdaFun_mul_self`, `BiSkewBrace.lambdaFun_add_eq_lambdaFun_mul_swap`, `BiSkewBrace.lambda_add_eq_lambda_mul_swap`: swapped $\lambda$-map identity $\gamma_{a^{-1}}(b) = \lambda_a(b)$, $\lambda_a$ as a skew left brace automorphism, and braiding/sum-product identities.
- `SkewLeftBrace.AutAlmostTrivialBrace`, `SkewLeftBrace.isAlmostTrivial_autAlmostTrivialBrace`, `BiSkewBrace.lambdaHom`, `BiSkewBrace.lambdaKer`, `BiSkewBrace.mem_lambdaKer_iff`, `BiSkewBrace.mem_lambdaKer_iff_forall`, `BiSkewBrace.lambdaKer_eq_top_iff_isTrivial`, `BiSkewBrace.oppSquareIdeal_le_lambdaKer`, `BiSkewBrace.isAlmostTrivial_quotient_lambdaKer`: $\lambda$ as a skew left brace homomorphism into the almost trivial automorphism brace and properties of its kernel ideal $\ker(\lambda)$.
- `BiSkewBrace.exists_nontrivial_not_isTrivial_not_isAlmostTrivial`: finite nontrivial bi-skew brace of order $36$ separating `BiSkewBrace` from both `IsTrivial` and `IsAlmostTrivial`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Childs 2019](https://doi.org/10.48550/arxiv.1904.08814), *Bi-skew braces and Hopf Galois structures*; [Koch & Truman 2020](https://openalex.org/W2983447844), *Opposite Skew Left Braces and Applications*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Finite Bicyclic Skew Left Braces and Rump's Classification

`PaperLib.Algebra.SkewBrace.Bicyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Bicyclic.lean) · 60 public theorems · 13 definitions · 1,186 lines

This module formalizes **bicyclic skew left braces**—skew left braces $(A, +, \cdot)$ whose additive and multiplicative groups are both cyclic—and Rump's classification of finite bicyclic skew left braces on $\mathbb{Z}/n\mathbb{Z}$ via admissible quadratic-linear parameters $\delta \in \mathbb{Z}/n\mathbb{Z}$.

**Main declarations**

- `SkewLeftBrace.IsBicyclic`, `SkewLeftBrace.isBicyclic_iff`, `SkewLeftBraceEquiv.isBicyclic_iff`: bicyclic predicate on skew left braces and invariance under skew left brace isomorphism.
- `ZMod.IsBicyclicParam`, `ZMod.isBicyclicParam_iff`, `ZMod.isBicyclicParam_zero`, `ZMod.IsBicyclicParam.isUnit_one_add_mul`, `ZMod.IsBicyclicParam.mul_right`, `ZMod.BicyclicParam`, `ZMod.BicyclicParam.zero`: admissible bicyclic parameters modulo $n$ and invertibility of $1 + \delta x$ in `ZMod n`.
- `ZMod.BicyclicBrace`, `ZMod.BicyclicBrace.addEquiv`, `ZMod.BicyclicBrace.instLeftBrace`, `ZMod.BicyclicBrace.toZMod_ofZMod_one_pow`, `ZMod.BicyclicBrace.ofZMod_one_pow_eq_one_iff`, `ZMod.BicyclicBrace.orderOf_ofZMod_one`, `ZMod.BicyclicBrace.instIsCyclic`, `ZMod.BicyclicBrace.isBicyclic`, `ZMod.BicyclicBrace.isTrivial_iff`, `ZMod.BicyclicBrace.nonempty_skewLeftBraceEquiv_iff`: construction of the bicyclic brace $B(n, \delta)$ with $x \cdot_\delta y = x + y + \delta x y$, geometric-sum power formula, Lifting-the-Exponent order and cyclicity theorems, triviality criterion, and isomorphism classification modulo $(\mathbb{Z}/n\mathbb{Z})^\times$.
- `SkewLeftBrace.existsUnique_isBicyclicParam_of_addEquiv`, `SkewLeftBrace.bicyclicParamOfAddEquiv`, `SkewLeftBrace.equivBicyclicBraceOfMulLaw`, `SkewLeftBrace.equivBicyclicBraceOfAddEquiv`, `SkewLeftBrace.isBicyclic_iff_exists_bicyclicBrace_equiv`: Rump's necessity and completeness theorem identifying every finite bicyclic skew left brace with $B(n, \delta)$ for a unique admissible parameter $\delta \in \mathbb{Z}/n\mathbb{Z}$ relative to $e : A \simeq_+ \mathbb{Z}/n\mathbb{Z}$.
- `ZMod.one_add_sq_eq_one_iff`, `ZMod.isBicyclicParam_and_one_add_sq_eq_one_iff`, `ZMod.isBicyclicParam_and_mul_two_add_eq_zero_iff`: dihedral-compatibility involution criterion characterizing admissible $\delta$ with $(1 + \delta)^2 = 1$ as $\delta = 0$ or ($8 \mid n$ and $\delta = \overline{n / 2}$).
- `ZMod.isBicyclicParam_eight_four`, `ZMod.bicyclicParamEightFour`, `ZMod.BicyclicBrace.not_isTrivial_eight_four`, `ZMod.BicyclicBrace.exists_nontrivial_bicyclic_involution`, `ZMod.not_isBicyclicParam_four_two`, `ZMod4LeftBrace.not_isCyclic`: concrete examples at $(n, \delta) = (8, 4)$ and counterexample at $(n, \delta) = (4, 2)$.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Rump 2006](https://doi.org/10.1016/j.jpaa.2006.07.001), *Classification of cyclic braces*; [Rump 2018](https://doi.org/10.1090/tran/7569), *Classification of cyclic braces, II*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Bijective 1-Cocycles, Trifactorized Constructions, and Opposite Skew Left Braces

`PaperLib.Algebra.SkewBrace.Cocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Cocycle.lean) · 87 public theorems · 18 definitions · 1,233 lines

This module develops the bijective $1$-cocycle formulation of skew left braces, the construction of bijective $1$-cocycles from trifactorized semidirect products, and the opposite (almost-trivial) skew left brace on an arbitrary additive group:

- **Bijective $1$-cocycles** (`SkewLeftBrace.BijectiveCocycle`): pairs consisting of a group homomorphism $\lambda : C \to \mathrm{Aut}(B, +)$ and a bijection $\delta : C \xrightarrow{\sim} B$ satisfying $\delta(c \cdot d) = \delta(c) + \lambda_c(\delta(d))$, with full evaluation, identity, inverse, and extensionality API, together with the canonical bijective $1$-cocycle of any skew left brace (`SkewLeftBrace.BijectiveCocycle.ofSkewLeftBrace`).
- **Cocycle skew left braces** (`SkewLeftBrace.CocycleBrace`): the carrier wrapper equipping $B$ with the skew left brace (and classical left brace when $(B, +)$ is abelian) induced by a bijective $1$-cocycle $\delta : C \xrightarrow{\sim} B$, together with additive and multiplicative group isomorphisms, $\lambda$-action and star-product formulas, and subgroup characterizations of subbraces, left ideals, and ideals.
- **Trifactorized-group construction** (`SkewLeftBrace.BijectiveCocycle.ofTrifactorization`, `SkewLeftBrace.BijectiveCocycle.ofTrifactorizationCard`, `SkewLeftBrace.BijectiveCocycle.graphSubgroup`): the correspondence between bijective $1$-cocycles $C \xrightarrow{\sim} B$ and complementary trifactorizations of $(B, +) \rtimes_\varphi C$ via a subgroup $D$ complementing both $K = \mathrm{inl}(B)$ and $R = \mathrm{inr}(C)$, plus the finite cardinality criterion deriving factorizations automatically.
- **Opposite skew left braces** (`OppositeSkewLeftBrace`): for any additive group $G$, the skew left brace on $G$ with multiplication $x \cdot y = y + x$, whose $\lambda$-action is additive conjugation and whose left ideals, strong left ideals, and ideals all coincide with the normal subgroups of $(G, +)$.
- **Concrete `[Nontrivial]` witnesses**: a nontrivial non-trivial bijective $1$-cocycle and trifactorization witness on `ZMod 4` / `ZMod4LeftBrace`, and a nontrivial non-trivial opposite skew left brace witness on `Additive (Equiv.Perm (Fin 3))`.

**Main declarations**

- `SkewLeftBrace.BijectiveCocycle`, `SkewLeftBrace.BijectiveCocycle.ext`, `SkewLeftBrace.BijectiveCocycle.map_mul`, `SkewLeftBrace.BijectiveCocycle.map_one`, `SkewLeftBrace.BijectiveCocycle.map_inv`, `SkewLeftBrace.BijectiveCocycle.toEquiv_symm_zero`, `SkewLeftBrace.BijectiveCocycle.ofSkewLeftBrace`.
- `SkewLeftBrace.CocycleBrace`, `SkewLeftBrace.CocycleBrace.equiv`, `SkewLeftBrace.CocycleBrace.instAddGroup`, `SkewLeftBrace.CocycleBrace.instAddCommGroup`, `SkewLeftBrace.CocycleBrace.instGroup`, `SkewLeftBrace.CocycleBrace.instSkewLeftBrace`, `SkewLeftBrace.CocycleBrace.instLeftBrace`, `SkewLeftBrace.CocycleBrace.lambdaFun_toAdd`, `SkewLeftBrace.CocycleBrace.star_toAdd`, `SkewLeftBrace.CocycleBrace.addEquiv`, `SkewLeftBrace.CocycleBrace.mulEquiv`, `SkewLeftBrace.CocycleBrace.ofSkewLeftBraceEquiv`, `SkewLeftBrace.CocycleBrace.subbraceOfSubgroup`, `SkewLeftBrace.CocycleBrace.isLeftIdeal_iff_action_mem`, `SkewLeftBrace.CocycleBrace.isIdeal_iff_action_normal`.
- `SkewLeftBrace.BijectiveCocycle.ofTrifactorization`, `SkewLeftBrace.BijectiveCocycle.mem_D_iff`, `SkewLeftBrace.BijectiveCocycle.ofTrifactorizationCard`, `SkewLeftBrace.BijectiveCocycle.ofTrifactorizationCard_mem_D_iff`, `SkewLeftBrace.BijectiveCocycle.semidirectAction`, `SkewLeftBrace.BijectiveCocycle.graphSubgroup`, `SkewLeftBrace.BijectiveCocycle.ofTrifactorization_graphSubgroup`.
- `SkewLeftBrace.OppositeSkewLeftBrace`, `SkewLeftBrace.OppositeSkewLeftBrace.equiv`, `SkewLeftBrace.OppositeSkewLeftBrace.addEquiv`, `SkewLeftBrace.OppositeSkewLeftBrace.instAddGroup`, `SkewLeftBrace.OppositeSkewLeftBrace.instGroup`, `SkewLeftBrace.OppositeSkewLeftBrace.instSkewLeftBrace`, `SkewLeftBrace.OppositeSkewLeftBrace.lambdaFun_toAdd`, `SkewLeftBrace.OppositeSkewLeftBrace.star_toAdd`, `SkewLeftBrace.OppositeSkewLeftBrace.isLeftIdeal_iff_addNormal`, `SkewLeftBrace.OppositeSkewLeftBrace.isStrongLeftIdeal_iff_addNormal`, `SkewLeftBrace.OppositeSkewLeftBrace.isIdeal_iff_addNormal`, `SkewLeftBrace.OppositeSkewLeftBrace.isTrivial_iff_add_comm`.
- `SkewLeftBrace.zmod4BijectiveCocycle`, `SkewLeftBrace.zmod4BijectiveCocycle_witness`, `SkewLeftBrace.oppositeSkewLeftBrace_sym3_witness`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*


### Skew Left Brace Extensions, Descendant Groups, and Complete Group Rigidity

`PaperLib.Algebra.SkewBrace.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Extension.lean) · 65 public theorems · 23 definitions · 743 lines

This module connects `RotaBaxterGroup.GroupClass`, `SkewLeftBrace`, `AddGroupExtension`, and `Group.IsComplete` following Guarnieri–Vendramin (2017) and Bardakov–Gubarev (2022):

- **Descendant group of a Rota–Baxter group** (`RotaBaxterGroup.descendantMul`, `RotaBaxterGroup.descendantInv`, `RotaBaxterGroup.Descendant`): the group $(G, \circ_{R_G})$ with multiplication $x \circ_{R_G} y = x R_G(x) y R_G(x)^{-1}$, the homomorphism `RotaBaxterGroup.rbOpDescendantHom : Descendant G →* G`, functoriality on morphisms, isomorphisms, and quotients, and abelian triviality.
- **Skew left brace extensions** (`SkewLeftBrace.Extension`, `SkewLeftBrace.Extension.Equiv`): short exact sequences `0 → I → E → H → 0` of `SkewLeftBrace`s over `AddGroupExtension I E H` whose inclusion and projection preserve circle multiplication `*`.
- **Bardakov–Gubarev skew left brace functor** (`RotaBaxterGroup.Brace`, `RotaBaxterGroup.Hom.toSkewLeftBraceHom`, `RotaBaxterGroup.Equiv.toSkewLeftBraceEquiv`, `RotaBaxterGroup.Brace.exists_skewLeftBraceEquiv_not_commute_rbOp`): equips `Additive G` with the canonical `SkewLeftBrace` structure induced by `descendantMul`, together with the $\mathbb{Z}/3\mathbb{Z}$ non-fullness witness.
- **Additive complete groups and Bardakov–Gubarev uniqueness** (`AddGroup.IsComplete`, `Group.rbOp_eq_of_descendantMul_eq`, `Group.not_isComplete_zmod_two`, `Group.not_isComplete_perm_fin_three_prod`, `SkewLeftBrace.existsUnique_isRotaBaxterOp_of_isComplete`): every skew left brace whose additive group is complete arises from a unique weight-$1$ Rota–Baxter operator.

**Main declarations**

- `RotaBaxterGroup.descendantMul`, `RotaBaxterGroup.descendantInv`, `RotaBaxterGroup.Descendant`, `RotaBaxterGroup.rbOpDescendantHom`, `RotaBaxterGroup.Hom.toDescendantHom`, `RotaBaxterGroup.Equiv.toDescendantMulEquiv`, `QuotientGroup.mk_descendantMul`.
- `SkewLeftBrace.Extension`, `SkewLeftBrace.Extension.inlBraceHom`, `SkewLeftBrace.Extension.rightBraceHom`, `SkewLeftBrace.Extension.Equiv`.
- `RotaBaxterGroup.Brace`, `RotaBaxterGroup.Brace.mulEquivDescendant`, `RotaBaxterGroup.Hom.toSkewLeftBraceHom`, `RotaBaxterGroup.Equiv.toSkewLeftBraceEquiv`, `RotaBaxterGroup.Brace.exists_skewLeftBraceEquiv_not_commute_rbOp`.
- `AddGroup.IsComplete`, `AddGroup.isComplete_iff`, `Group.rbOp_eq_of_descendantMul_eq`, `Group.not_isComplete_zmod_two`, `Group.not_isComplete_perm_fin_three_prod`, `SkewLeftBrace.existsUnique_isRotaBaxterOp_of_isComplete`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Bachiller 2017](https://doi.org/10.1016/j.jpaa.2017.07.017), *Extensions, matched products, and simple braces*; [Bardakov & Gubarev 2022](https://doi.org/10.1016/j.jalgebra.2021.12.036), *Rota–Baxter groups, skew left braces, and the Yang–Baxter equation*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Skew Left Braces and Regular Subgroups of the Holomorph

`PaperLib.Algebra.SkewBrace.Holomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Holomorph.lean) · 62 public theorems · 45 definitions · 1,432 lines

This module establishes the Guarnieri--Vendramin correspondence between skew left braces on an additive group $(G, +)$ and regular subgroups of the holomorph $\mathrm{Hol}(G, +) = (G, +) \rtimes \mathrm{Aut}(G, +)$ (represented canonically as `Holomorph (Multiplicative G)`), together with the resulting isomorphism-class bijections, Sylow $p$-subgroup reduction for finite $p$-groups, and the exact classification of left braces on $\mathbb{Z}/4\mathbb{Z}$.

**Main declarations**

- `SkewLeftBrace.toHolomorphHom`, `SkewLeftBrace.regularSubgroup`, `SkewLeftBrace.isRegularSubgroup_regularSubgroup`, `SkewLeftBrace.mulEquivRegularSubgroup`: embedding $(B, \cdot) \hookrightarrow \mathrm{Hol}(B, +)$ sending $a \mapsto (a, \lambda_a)$ onto a regular subgroup.
- `SkewLeftBrace.RegularSubgroupBrace`, `SkewLeftBrace.RegularSubgroupBrace.instSkewLeftBrace`, `SkewLeftBrace.RegularSubgroupBrace.instLeftBrace`, `SkewLeftBrace.RegularSubgroupBrace.addEquiv`, `SkewLeftBrace.RegularSubgroupBrace.mulEquiv`: canonical skew left brace (and left brace when $(G, +)$ is abelian) carried by any regular subgroup $H \le \mathrm{Hol}(G, +)$.
- `SkewLeftBrace.regularSubgroupBraceEquiv`, `SkewLeftBrace.nonempty_skewLeftBraceEquiv_iff_exists_aut_conj`, `SkewLeftBrace.nonempty_skewLeftBraceEquiv_iff_exists_holomorph_conj`, `LeftBrace.nonempty_leftBraceEquiv_iff_exists_aut_conj`, `LeftBrace.nonempty_leftBraceEquiv_iff_exists_holomorph_conj`: round-trip equivalence and identification of brace isomorphism with $\mathrm{Aut}(G, +)$-conjugacy and $\mathrm{Hol}(G, +)$-conjugacy of regular subgroups.
- `SkewLeftBraceOn`, `SkewLeftBraceIsoClass`, `LeftBraceOn`, `LeftBraceIsoClass`, `Holomorph.RegularSubgroup`, `Holomorph.RegularSubgroupConjClass`, `Holomorph.SylowRegularSubgroupConjClass`, `Holomorph.SylowRegularSubgroupPConjClass`: canonical isomorphism-class and conjugacy-class types.
- `SkewLeftBrace.isoClassEquivRegularSubgroupConjClass`, `LeftBrace.isoClassEquivRegularSubgroupConjClass`, `Holomorph.regularSubgroupConjClassEquivSylow`, `Holomorph.sylowRegularSubgroupPConjClass_surjective`, `SkewLeftBrace.isoClassEquivSylowRegularSubgroupConjClass`, `SkewLeftBrace.natCard_isoClass_le_sylowPConj`, `LeftBrace.isoClassEquivSylowRegularSubgroupConjClass`, `LeftBrace.natCard_isoClass_le_sylowPConj`: canonical bijections between brace isomorphism classes, $\mathrm{Hol}$-conjugacy classes of regular subgroups, and $\mathrm{Hol}$-conjugacy classes of regular subgroups inside a fixed Sylow $p$-subgroup $P$, together with $P$-conjugacy upper bounds.
- `LeftBrace.natCard_isoClass_zmod_four`: exact witness that there are precisely $2$ isomorphism classes of left braces with additive group $\mathbb{Z}/4\mathbb{Z}$.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Bachiller 2016](https://doi.org/10.1016/j.jalgebra.2016.01.011), *Counterexample to a conjecture about braces*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*


### Ideal Products, Extension–Contraction, Compactness, Weight, Direct Sums, and Radical-Ring Braces

`PaperLib.Algebra.SkewBrace.IdealProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/IdealProduct.lean) · 92 public theorems · 21 definitions · 1,284 lines

This module develops the multiplicative lattice and algebraic structure of two-sided ideals in arbitrary skew left braces (`SkewLeftBrace.Ideal`), extension and contraction of ideals along skew left brace homomorphisms, maximal and finitely generated ideals, ideal compactness and compact generation of `Ideal A`, Jespers–Kubat–Van Antwerpen–Vendramin brace weight and Noetherian skew left braces, finitely supported direct sums `SkewLeftBrace.DirectSum`, and Jacobson radical-ring skew braces `RadicalRingBrace` with their order isomorphism of two-sided ideals.

**Main declarations**

- `SkewLeftBrace.Ideal.instZero`, `SkewLeftBrace.Ideal.instAdd`, `SkewLeftBrace.Ideal.instMul`, `SkewLeftBrace.Ideal.instNonUnitalNonAssocSemiring`, `SkewLeftBrace.Ideal.instIsMulLattice`, `SkewLeftBrace.Ideal.mul_sSup`, `SkewLeftBrace.Ideal.sSup_mul`, `SkewLeftBrace.Ideal.mul_iSup`, `SkewLeftBrace.Ideal.iSup_mul`: ideal multiplication $I \ast J = (I \ast J)^A$, zero/join non-unital non-associative semiring structure, multiplicative lattice instance, and complete distribution over `sSup`/`iSup`.
- `SkewLeftBrace.exists_ideal_mul_ne_comm`, `SkewLeftBrace.exists_ideal_mul_not_assoc`: finite separation witnesses on $\mathbb{Z}/3\mathbb{Z} \rtimes \mathbb{Z}/2\mathbb{Z}$ for non-commutativity and non-associativity of ideal multiplication.
- `SkewLeftBrace.Ideal.extend`, `SkewLeftBrace.Ideal.galoisConnection_extend_comap`, `SkewLeftBrace.Ideal.extend_eq_map_of_surjective`, `SkewLeftBrace.Ideal.map_mul`: extension–contraction Galois adjunction and preservation of ideal products under surjections.
- `SkewLeftBrace.Ideal.IsMaximal`, `SkewLeftBrace.Ideal.IsFG`, `SkewLeftBrace.Ideal.isCompactElement_iff_isFG`, `SkewLeftBrace.Ideal.instIsCompactlyGeneratedIdeal`, `SkewLeftBrace.Ideal.exists_le_isMaximal_of_isFG_top`: maximal and finitely generated ideals, compact generation of `Ideal A`, and Krull-style maximal-ideal existence when $\top$ is finitely generated.
- `SkewLeftBrace.weight`, `SkewLeftBrace.weight_pos`, `SkewLeftBrace.weight_lt_top_iff_isFG_top`, `SkewLeftBrace.Ideal.isFG_of_weight_lt_top`, `SkewLeftBrace.IsNoetherian`, `SkewLeftBrace.isNoetherian_iff_forall_isFG`, `SkewLeftBrace.isNoetherian_of_forall_weight_lt_top`: brace weight, finite generation from finite weight, and Noetherian skew left braces.
- `SkewLeftBrace.DirectSum`, `SkewLeftBrace.DirectSum.proj`, `SkewLeftBrace.DirectSum.single`: finitely supported direct sum skew left braces on `DFinsupp`.
- `IsRadicalRing`, `RadicalRingBrace`, `NonUnitalRingHom.toRadicalRingBraceHom`, `RingEquiv.toRadicalRingBraceEquiv`, `RadicalRingBrace.twoSidedIdealOrderIsoIdeal`, `RadicalRingBrace.exists_nontrivial_not_isTrivial`: radical rings, associated left/skew braces under $a \circ b = a + b - a b$, two-sided ideal correspondence, and nontriviality witness on $2\mathbb{Z}/8\mathbb{Z}$.

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jespers, Kubat, Van Antwerpen & Vendramin 2021](https://doi.org/10.1016/j.aim.2021.107767), *Radical and weight of skew braces and their applications to structure groups of solutions of the Yang–Baxter equation*; [Jespers, Kubat, Van Antwerpen & Vendramin 2019](https://doi.org/10.1007/s00208-019-01909-1), *Factorizations of skew braces*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*


### Chief Factors, Butterfly Dichotomy, and Refined Jordan–Hölder Theorem for Skew Left Braces

`PaperLib.Algebra.SkewBrace.JordanHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/JordanHolder.lean) · 52 public theorems · 11 definitions · 1,350 lines

This module develops minimal ideals, chief steps, chief series, $s$-factors, $c$-factors, factor quotients, the butterfly dichotomy and centrality invariance for chief factors, and the refined Jordan–Hölder theorem for chief series of skew left braces.

**Main declarations**

- `SkewLeftBrace.Ideal.IsMinimal`, `SkewLeftBrace.Ideal.isAtom_iff_isMinimal`, `SkewLeftBrace.Ideal.IsChiefStep`, `SkewLeftBrace.Ideal.IsChiefSeries`: minimal ideals (atoms of `Ideal A`), chief covering steps $J \lessdot I$ in `Ideal A`, and chief series from $\bot$ to $\top$.
- `SkewLeftBrace.Ideal.IsSFactor`, `SkewLeftBrace.Ideal.IsCFactor`: $s$-factors ($I / J \le \mathrm{Soc}(A / J)$) and $c$-factors ($I / J \le \zeta(A / J)$) with global commutator and centralizer characterizations.
- `SkewLeftBrace.Ideal.FactorQuotient`, `SkewLeftBrace.Ideal.factorQuotientEquivMapQuotient`, `SkewLeftBrace.Ideal.exists_isChiefSeries`, `SkewLeftBrace.Ideal.exists_isChiefSeries_mem`: factor quotients $I / J$ (`I ⧸ (J.comap I.subtype).toAddSubgroup`), canonical isomorphism with `I.map (Ideal.Quotient.mk_surjective J)`, and existence of chief series passing through any prescribed ideal $S$ in finite skew left braces.
- `SkewLeftBrace.Ideal.IsChiefStep.sup_ne_iff_inf_eq`, `SkewLeftBrace.Ideal.IsChiefStep.sup_left`, `SkewLeftBrace.Ideal.IsChiefStep.sup_equiv`, `SkewLeftBrace.Ideal.IsChiefStep.factorCentralizer_sup`, `SkewLeftBrace.Ideal.IsChiefStep.isSFactor_sup_iff`, `SkewLeftBrace.Ideal.IsChiefStep.isCFactor_sup_iff`, `SkewLeftBrace.Ideal.IsChiefStep.inf_left`, `SkewLeftBrace.Ideal.IsChiefStep.inf_equiv`, `SkewLeftBrace.Ideal.IsChiefStep.factorCentralizer_inf`, `SkewLeftBrace.Ideal.IsChiefStep.isSFactor_inf_iff`, `SkewLeftBrace.Ideal.IsChiefStep.isCFactor_inf_iff`: butterfly dichotomy and centrality invariance for chief factors.
- `SkewLeftBrace.Ideal.FactorEquiv`, `SkewLeftBrace.Ideal.jordanHolder_interval`, `SkewLeftBrace.Ideal.jordanHolder_chiefSeries_mem`, `SkewLeftBrace.Ideal.jordanHolder_chiefSeries`, `SkewLeftBrace.Ideal.jordanHolder_chiefSeries_top`: chief-factor equivalence and the endpoint-matched, split-at-$S$, and full refined Jordan–Hölder theorems for chief series.
- `SkewLeftBrace.Ideal.exists_nontrivial_chiefSeries_length_two_zmod6`, `SkewLeftBrace.Ideal.exists_nontrivial_chiefStep_isSFactor_not_isCFactor`: domain-authentic `[Nontrivial]` witnesses on $\mathbb{Z}/6\mathbb{Z}$ and $\mathbb{Z}/3\mathbb{Z} \rtimes \mathbb{Z}/2\mathbb{Z}$.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Jespers, Kubat, Van Antwerpen & Vendramin 2019](https://doi.org/10.1007/s00208-019-01909-1), *Factorizations of skew braces*; [Bachiller 2017](https://doi.org/10.1016/j.jpaa.2017.07.017), *Extensions, matched products, and simple braces*


### Graph Subgroups of the Holomorph and $\lambda$-Homomorphic Skew Left Braces

`PaperLib.Algebra.SkewBrace.LambdaHomomorphic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/LambdaHomomorphic.lean) · 46 public theorems · 11 definitions · 683 lines

This module formalizes the unquotiented Bachiller bijection between skew left brace structures on a fixed additive group `(G, +)` and regular subgroups of `Holomorph (Multiplicative G)`, graph subgroups of the group holomorph $\mathrm{Hol}(G)$, and the theory and generating-set construction of $\lambda$-homomorphic skew left braces (Bardakov--Neshchadim--Yadav), building directly on `Holomorph.IsRegularSubgroup`, `SkewLeftBraceOn`, and `SkewLeftBrace.regularSubgroup` from `PaperLib.Algebra.SkewBrace.Holomorph`.

**Main declarations**

- `SkewLeftBraceOn.equivRegularSubgroup`, `SkewLeftBraceOn.equivRegularSubgroup_apply`, `SkewLeftBraceOn.equivRegularSubgroup_symm_apply`: canonical unquotiented bijection `SkewLeftBraceOn G ≃ Holomorph.RegularSubgroup G` sending `B` to `B.regularSubgroup`.
- `Holomorph.graphSet`, `Holomorph.graphSubgroup`, `Holomorph.isRegularSubgroup_of_coe_eq_graphSet`, `Holomorph.isRegularSubgroup_graphSubgroup`, `Holomorph.exists_subgroup_coe_eq_graphSet_iff`: graph subsets `{(g, φ g) | g : G}` in `Holomorph G`, regularity of subgroups with carrier `graphSet φ`, and the generating-set criterion `x⁻¹ * φ y x ∈ φ.ker`.
- `SkewLeftBrace.IsLambdaHomomorphic`, `SkewLeftBrace.lambdaAddGroupHom`, `SkewLeftBrace.lambdaMulAutAddHom`, `SkewLeftBrace.addGraphSet`, `SkewLeftBrace.addGraphSet_lambdaAddGroupHom`, `SkewLeftBrace.exists_subgroup_coe_eq_addGraphSet_iff`, `SkewLeftBrace.isRegularSubgroup_of_coe_eq_addGraphSet`, `SkewLeftBrace.ofAddGroupHom`, `SkewLeftBrace.ofLambdaHomOnGenerators`, `LeftBrace.ofLambdaHomOnGenerators`, `SkewLeftBrace.existsUnique_lambdaHom_of_isLambdaHomomorphic`: $\lambda$-homomorphic skew left braces, identification of their canonical regular holomorph subgroup `regularSubgroup A` with `addGraphSet (lambdaAddGroupHom A)`, and generating-set builders and converse.
- `LeftBrace.IntSign`, `LeftBrace.IntSign.not_isTrivial`, `LeftBrace.IntSign.instIsLambdaHomomorphic`, `ZMod4LeftBrace.instIsLambdaHomomorphic`, `ZMod8TwoSidedBrace.not_isLambdaHomomorphic`: positive and negative witnesses.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Bachiller 2016](https://doi.org/10.1016/j.jalgebra.2016.01.011), *Counterexample to a conjecture about braces*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Left Braces of Left Nilpotency Class at Most Two

`PaperLib.Algebra.SkewBrace.LeftClassTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/LeftClassTwo.lean) · 70 public theorems · 10 definitions · 1,107 lines

This module develops the bridge between classical left braces (`LeftBrace`, i.e., skew left braces with abelian additive groups) and `SkewLeftBrace`, the star-product and power calculus for left braces of left nilpotency class at most two ($B^3 = B \ast (B \ast B) = \bot$), the proof that $B^3 = \bot$ implies $B^{(4)} = \bot$ (right nilpotency class at most $3$ and central nilpotency), and sharpness witnesses on $\mathbb{Z}^3$ and $\mathbb{Z}/4\mathbb{Z}$.

**Main declarations**

- `LeftBraceHom.toSkewLeftBraceHom`, `SkewLeftBraceHom.toLeftBraceHom`, `LeftBraceHom.equivSkewLeftBraceHom`, `LeftBraceEquiv.toSkewLeftBraceEquiv`, `SkewLeftBraceEquiv.toLeftBraceEquiv`, `LeftBraceEquiv.equivSkewLeftBraceEquiv`, `LeftBrace.instSubbrace`, `LeftBrace.instQuotientIdeal`: morphism and substructure bridges.
- `LeftBrace.mul_eq_add_add_star`, `LeftBrace.add_eq_mul_sub_star`, `LeftBrace.star_add_right`, `LeftBrace.star_neg_right`, `LeftBrace.star_sub_right`, `LeftBrace.star_nsmul_right`, `LeftBrace.star_zsmul_right`, `LeftBrace.starRightAddMonoidHom`, `LeftBrace.finset_sum_star_right`, `LeftBrace.isTrivial_iff_skewLeftBrace`, `LeftBrace.mem_center_iff`, `LeftBrace.isSocleNilpotent_iff_isRightNilpotent`, `LeftBrace.isCentrallyNilpotent_iff_left_and_right`: abelian star identities and center / nilpotency characterizations.
- `LeftBrace.star_star_right_eq_zero`, `LeftBrace.star_eq_zero_of_mem_leftPower_one`, `LeftBrace.mul_eq_add_of_mem_leftPower_one`, `LeftBrace.inv_eq_neg_of_mem_leftPower_one`, `LeftBrace.npow_eq_nsmul_of_mem_leftPower_one`, `LeftBrace.zpow_eq_zsmul_of_mem_leftPower_one`, `LeftBrace.mul_star_of_leftPower_two_eq_bot`, `LeftBrace.inv_star_of_leftPower_two_eq_bot`, `LeftBrace.npow_star_of_leftPower_two_eq_bot`, `LeftBrace.zpow_star_of_leftPower_two_eq_bot`, `LeftBrace.list_prod_star_of_leftPower_two_eq_bot`, `LeftBrace.add_eq_mul_star_inv_of_leftPower_two_eq_bot`, `LeftBrace.add_star_of_mem_leftPower_one`, `LeftBrace.neg_star_of_mem_leftPower_one`, `LeftBrace.sub_star_of_mem_leftPower_one`, `LeftBrace.zsmul_star_of_mem_leftPower_one`, `LeftBrace.finset_sum_star_of_mem_leftPower_one`, `LeftBrace.npow_eq_nsmul_add_star_self`, `LeftBrace.zpow_eq_zsmul_add_star_self`, `LeftBrace.zsmul_eq_zpow_mul_star_self`, `LeftBrace.zsmul_star_of_leftPower_two_eq_bot`, `LeftBrace.zsmul_star_zsmul_of_leftPower_two_eq_bot`: power and star calculus under $B^3 = \bot$.
- `LeftBrace.inv_mul_mul_eq_star_sub_star`, `LeftBrace.star_star_comm_of_leftPower_two_eq_bot`, `LeftBrace.star_mem_leftPower_one_star_eq_zero`, `LeftBrace.mem_rightPower_one_iff_mem_leftPower_one`, `LeftBrace.star_eq_zero_of_mem_rightPower_two`, `LeftBrace.rightPower_three_eq_bot_of_leftPower_two_eq_bot`, `LeftBrace.isRightNilpotent_of_leftPower_two_eq_bot`, `LeftBrace.isCentrallyNilpotent_of_leftPower_two_eq_bot`: right nilpotency class at most $3$ and central nilpotency for left braces with $B^3 = \bot$.
- `LeftBrace.IntCubeClassTwoBrace`, `LeftBrace.exists_leftPower_two_eq_bot_and_rightPower_two_ne_bot`, `LeftBrace.exists_leftPower_two_eq_bot_and_rightPower_two_eq_bot_not_isTrivial`: concrete sharpness witnesses on $\mathbb{Z}^3$ and $\mathbb{Z}/4\mathbb{Z}$.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Minimal Finite Skew Left Braces and Cauchy's Theorem

`PaperLib.Algebra.SkewBrace.Minimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Minimal.lean) · 17 public theorems · 4 definitions · 640 lines

This module develops the minimal-subbrace theory and Cauchy's theorem for finite skew left braces:

1. **Additive subgroups of trivial braces, subbrace transport, and minimal subbraces**: every additive subgroup of a trivial skew left brace forms a subbrace (`SkewLeftBrace.Subbrace.ofAddSubgroupOfIsTrivial`), injective homomorphisms induce subbrace equivalences (`SkewLeftBrace.Subbrace.equivMapOfInjective`), and every nontrivial finite skew left brace contains a minimal nontrivial subbrace (`SkewLeftBrace.exists_minimal_subbrace`).
2. **The $\lambda$-fixed additive-center subbrace**: `SkewLeftBrace.lambdaFixedAddCenterSubbrace` collects the additive-central elements fixed by all $\lambda_a$; it is always a trivial subbrace (`SkewLeftBrace.isTrivial_lambdaFixedAddCenterSubbrace`), and is nontrivial whenever both $(A, \cdot)$ and $(A, +)$ are finite nontrivial $p$-groups (`SkewLeftBrace.lambdaFixedAddCenterSubbrace_ne_bot_of_isPGroup`).
3. **Classification of minimal nontrivial finite skew left braces**: the Ballester-Bolinches--Esteban-Romero--Jiménez-Seral--Pérez-Calabuig theorem proving that every minimal nontrivial finite skew left brace is trivial of prime order $p$, with both $(A, +)$ and $(A, \cdot)$ cyclic, and isomorphic to `TrivialSkewLeftBrace (ZMod p)` (`SkewLeftBraceEquiv.ofIsTrivialOfPrimeCard`, `SkewLeftBrace.isTrivial_and_prime_card_of_minimal`).
4. **Cauchy's theorem for finite skew left braces**: for every prime $p \mid |A|$, a finite skew left brace $A$ contains a trivial subbrace of order $p$ isomorphic to `TrivialSkewLeftBrace (ZMod p)` (`SkewLeftBrace.exists_subbrace_card_eq_prime`).
5. **Domain-authentic `[Nontrivial]` witnesses**: `TrivialSkewLeftBrace (ZMod 3)` as a minimal nontrivial skew left brace, and `ZMod4LeftBrace` as a nontrivial non-minimal brace exhibiting an explicit proper nontrivial subbrace `{0, 2}` isomorphic to `TrivialSkewLeftBrace (ZMod 2)` witnessing Cauchy's theorem at $p = 2$.

**Main declarations**

- `SkewLeftBrace.Subbrace.ofAddSubgroupOfIsTrivial`, `SkewLeftBrace.Subbrace.mem_ofAddSubgroupOfIsTrivial`, `SkewLeftBrace.Subbrace.toAddSubgroup_ofAddSubgroupOfIsTrivial`, `SkewLeftBrace.Subbrace.equivMapOfInjective`, `SkewLeftBrace.Subbrace.map_subtype_le`, `SkewLeftBrace.isTrivial_of_equiv`, `SkewLeftBrace.isTrivial_congr`, `SkewLeftBrace.exists_minimal_subbrace`, `SkewLeftBrace.subbrace_eq_bot_or_eq_top_of_prime_card`.
- `SkewLeftBrace.lambdaFixedAddCenterSubbrace`, `SkewLeftBrace.lambdaFixedAddCenterSubbrace_def`, `SkewLeftBrace.mem_lambdaFixedAddCenterSubbrace`, `SkewLeftBrace.isTrivial_lambdaFixedAddCenterSubbrace`, `SkewLeftBrace.lambdaFixedAddCenterSubbrace_ne_bot_of_isPGroup`.
- `SkewLeftBraceEquiv.ofIsTrivialOfPrimeCard`, `SkewLeftBraceEquiv.toAdd_ofIsTrivialOfPrimeCard_apply`, `SkewLeftBrace.isTrivial_and_prime_card_of_minimal`.
- `SkewLeftBrace.exists_subbrace_card_eq_prime`.
- `SkewLeftBrace.trivialZMod3_minimal_witness`, `SkewLeftBrace.zmod4LeftBrace_proper_subbrace_cauchy_witness`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*


### Ideal Commutators, Centralizers, Global Nilpotency Equivalences, and Sylow Decompositions

`PaperLib.Algebra.SkewBrace.Nilpotency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Nilpotency.lean) · 56 public theorems · 12 definitions · 1,385 lines

This module develops:

1. **Ideal commutators and the descending central series**: the ideal commutator $[I, J]^A$ (`SkewLeftBrace.idealCommutator` / `SkewLeftBrace.Ideal.commutator`), symmetry, monotonicity, surjective functoriality, finite and arbitrary join distributivity, central factor duality, and the $0$-indexed descending central series $\Gamma_{n+1}(A)$ (`SkewLeftBrace.lowerCentralSeries`), culminating in $\zeta_n(A) = \top \iff \Gamma_{n+1}(A) = \bot$.
2. **Ideal and factor centralizers**: the ideal centralizer $C_A(I)$ (`SkewLeftBrace.Ideal.centralizer`) and factor centralizer $C_A(I / J)$ (`SkewLeftBrace.Ideal.factorCentralizer`), proved unconditionally without finiteness hypotheses.
3. **Global nilpotency equivalences and closure properties**: without finiteness assumptions, `IsSocleNilpotent A ↔ IsRightNilpotent A ∧ Group.IsNilpotent (Multiplicative A)` and `IsCentrallyNilpotent A ↔ IsSocleNilpotent A ∧ IsLeftNilpotent A`, nilpotency of both $(A, +)$ and $(A, \cdot)$ for centrally nilpotent skew left braces, and closure of central nilpotency under subbraces, binary products, and finite indexed products.
4. **Hall and Sylow decompositions of finite skew left braces**: the canonical strong-left-ideal Hall $\pi$-subbrace (`SkewLeftBrace.nilpotentHallSubbrace`) when $(A, +)$ is nilpotent, and the canonical Hall $\pi$-ideal (`SkewLeftBrace.centrallyNilpotentHallIdeal`), binary Hall direct product (`SkewLeftBrace.hallProdEquiv`), and Sylow direct product (`SkewLeftBrace.sylowPiEquiv`, `SkewLeftBrace.eq_iSup_sylowIdeal`) for finite centrally nilpotent skew left braces.
5. **Domain-authentic `[Nontrivial]` separation witnesses**: separating lateral nilpotency from socle nilpotency on $S_3$, and right + socle nilpotency from left + central nilpotency on the semidirect brace $\mathbb{Z}/3\mathbb{Z} \rtimes \mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- `SkewLeftBrace.idealCommutator`, `SkewLeftBrace.Ideal.commutator`, `SkewLeftBrace.idealCommutator_le_iff`, `SkewLeftBrace.idealCommutator_symm`, `SkewLeftBrace.idealCommutator_sup_right`, `SkewLeftBrace.idealCommutator_sup_left`, `SkewLeftBrace.idealCommutator_sSup_left`, `SkewLeftBrace.idealCommutator_sSup_right`, `SkewLeftBrace.map_idealCommutator`, `SkewLeftBrace.map_quotient_le_socle_iff`, `SkewLeftBrace.map_quotient_le_center_iff`.
- `SkewLeftBrace.lowerCentralSeries`, `SkewLeftBrace.lowerCentralSeries_le_upperCentralSeries_iff`, `SkewLeftBrace.upperCentralSeries_eq_top_iff_lowerCentralSeries_eq_bot`, `SkewLeftBrace.isCentrallyNilpotent_iff_lowerCentralSeries`.
- `SkewLeftBrace.Ideal.centralizer`, `SkewLeftBrace.Ideal.idealCommutator_centralizer_eq_bot`, `SkewLeftBrace.Ideal.le_centralizer_iff`, `SkewLeftBrace.Ideal.factorCentralizer`, `SkewLeftBrace.Ideal.le_factorCentralizer_iff`, `SkewLeftBrace.Ideal.factorCentralizer_quotient`.
- `SkewLeftBrace.isSocleNilpotent_iff_isRightNilpotent_and_isNilpotent`, `SkewLeftBrace.isCentrallyNilpotent_iff_isSocleNilpotent_and_isLeftNilpotent`, `SkewLeftBrace.isCentrallyNilpotent_iff_isLeftNilpotent_and_isRightNilpotent_and_isNilpotent`, `SkewLeftBrace.IsCentrallyNilpotent.toIsLeftNilpotent`, `SkewLeftBrace.IsCentrallyNilpotent.toIsRightNilpotent`, `SkewLeftBrace.IsCentrallyNilpotent.isNilpotent_addGroup`, `SkewLeftBrace.IsCentrallyNilpotent.isNilpotent_mulGroup`, `SkewLeftBrace.instIsCentrallyNilpotentSubtype`, `SkewLeftBrace.instIsCentrallyNilpotentProd`, `SkewLeftBrace.instIsCentrallyNilpotentPi`.
- `SkewLeftBrace.nilpotentHallSubbrace`, `SkewLeftBrace.centrallyNilpotentHallIdeal`, `SkewLeftBrace.sylowIdeal`, `SkewLeftBrace.isSylowSubbrace_iff_eq_sylowIdeal`, `SkewLeftBrace.hallProdEquiv`, `SkewLeftBrace.sylowPiEquiv`, `SkewLeftBrace.sylowPiEquiv_apply_single`, `SkewLeftBrace.eq_iSup_sylowIdeal`.
- `SkewLeftBrace.exists_nontrivial_leftRightNilpotent_not_socleNilpotent`, `SkewLeftBrace.exists_nontrivial_socleNilpotent_not_leftNilpotent`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Jespers, Kubat, Van Antwerpen & Vendramin 2021](https://doi.org/10.1016/j.aim.2021.107767), *Radical and weight of skew braces and their applications to structure groups of solutions of the Yang–Baxter equation*


### Opposite Skew Left Braces and Bi-Skew Braces

`PaperLib.Algebra.SkewBrace.Opposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Opposite.lean) · 37 public theorems · 8 definitions · 490 lines

This module formalizes **opposite skew left braces** (Koch--Truman) and **bi-skew braces** (Childs):

- For any skew left brace $(A, +, \cdot)$, the **opposite skew left brace** `SkewLeftBrace.Opposite A` replaces the additive operation $+$ with the opposite addition $a +_{\mathrm{op}} b = b + a$ while keeping the multiplicative group $(A, \cdot)$ unchanged. Its $\lambda$-map is $\lambda^{\mathrm{op}}_a(b) = a \cdot b - a = a + \lambda_a(b) - a$.
- Taking the opposite twice returns the original skew left brace via a canonical `SkewLeftBraceEquiv`.
- A subbrace $S$ of $A$ is a strong left ideal (respectively two-sided ideal) of `Opposite A` if and only if it is a strong left ideal (respectively two-sided ideal) of $A$.
- A **bi-skew brace** (`BiSkewBrace A`) is a skew left brace $(A, +, \cdot)$ whose swapped structure $(A, \cdot, +)$ is also a skew left brace, i.e., $a + (b \cdot c) = (a + b) \cdot a^{-1} \cdot (a + c)$ for all $a, b, c \in A$. Equivalently, `BiSkewBrace.Swap A` carries a canonical `BiSkewBrace` instance with addition given by $\cdot$ and multiplication given by $+$.

**Main declarations**

- `SkewLeftBrace.Opposite`, `SkewLeftBrace.Opposite.equiv`, `SkewLeftBrace.Opposite.instAddGroup`, `SkewLeftBrace.Opposite.instGroup`, `SkewLeftBrace.Opposite.instSkewLeftBrace`, `SkewLeftBrace.Opposite.lambdaFun_eq`, `SkewLeftBrace.Opposite.oppositeOppositeEquiv`, `SkewLeftBrace.Opposite.subbraceEquiv`, `SkewLeftBrace.Opposite.isStrongLeftIdeal_subbraceEquiv_iff`, `SkewLeftBrace.Opposite.isIdeal_subbraceEquiv_iff`: opposite skew left braces and invariance of strong left ideals and ideals.
- `BiSkewBrace`, `BiSkewBrace.Swap`, `BiSkewBrace.Swap.equiv`, `BiSkewBrace.Swap.instSkewLeftBrace`, `BiSkewBrace.Swap.instBiSkewBrace`, `BiSkewBrace.Swap.swapSwapEquiv`, `TrivialSkewLeftBrace.instBiSkewBrace`: bi-skew braces and the operation-swap functor.
- `SkewLeftBrace.Opposite.exists_nontrivial_opposite_ne_self`, `BiSkewBrace.exists_nontrivial_nonabelian_biSkewBrace`: concrete nontrivial witnesses.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Koch & Truman 2020](https://openalex.org/W2983447844), *Opposite Skew Left Braces and Applications*; [Childs 2019](https://doi.org/10.48550/arxiv.1904.08814), *Bi-skew braces and Hopf Galois structures*


### Post-Groups and Relative Rota–Baxter Operators on Groups

`PaperLib.Algebra.SkewBrace.PostGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/PostGroup.lean) · 110 public theorems · 29 definitions · 716 lines

This module formalizes **relative Rota–Baxter operators** (of weight $1$) on groups and **post-groups** following Bai, Guo, Sheng, and Tang and Jiang, Sheng, and Zhu, proved under standard Lean axioms. Given $\Phi : G \to_* \mathrm{Aut}(H)$, a map $B : H \to G$ is a relative Rota–Baxter operator if $B(h) \cdot B(k) = B(h \cdot \Phi(B(h))(k))$, endowing $H$ with the descendant group law $h \star_B k = h \cdot \Phi(B(h))(k)$. A post-group $(G, \cdot, \triangleright)$ equips $(G, \cdot)$ with left automorphisms $L^\triangleright_a = (a \triangleright -)$ obeying $(a \cdot (a \triangleright b)) \triangleright c = a \triangleright (b \triangleright c)$, yielding the sub-adjacent group $G_\circ$, the action $L^\triangleright : G_\circ \to_* \mathrm{Aut}(G)$, the skew left brace $(G, \cdot, \circ)$, and a correspondence with relative Rota–Baxter operators.

**Main declarations**

- `Group.IsRelativeRotaBaxterOp`, `Group.isRelativeRotaBaxterOp_mulAutConj_iff`, `Group.RelativeRotaBaxterOp`, `Group.RelativeRotaBaxterDescendant`, `Group.RelativeRotaBaxterOp.descendantHom`: relative Rota–Baxter operators and descendant group.
- `PostGroup`, `PostGroup.leftMulAut`, `PostGroup.subadjMul`, `PostGroup.subadjInv`, `PostGroup.Subadjacent`, `PostGroup.subadjacentAction`, `PostGroup.SubadjacentSkewBrace`: post-groups, unit/inverse laws, sub-adjacent group, action, and associated skew left brace.
- `PostGroupHom`, `PostGroupEquiv`, `PostGroupHom.toSubadjacentMonoidHom`, `PostGroupEquiv.toSubadjacentMulEquiv`: morphisms, isomorphisms, and functoriality.
- `Group.RelativeRotaBaxterOp.toPostGroup`, `PostGroup.toRelativeRotaBaxterOp`, `PostGroup.ofTrivial`, `PostGroup.ofConjInv`, `PostGroup.exists_nontrivial_post_ne_id`: operator/post-group correspondence and nontrivial separation witnesses on `Equiv.Perm (Fin 3)`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Bai, Guo, Sheng & Tang 2023](https://doi.org/10.1007/s00208-023-02592-z), *Post-groups, (Lie-)Butcher groups and the Yang–Baxter equation*; [Bardakov & Gubarev 2022](https://doi.org/10.1016/j.jalgebra.2021.12.036), *Rota–Baxter groups, skew left braces, and the Yang–Baxter equation*


### Regular Subgroups, Skew Left Braces on a Fixed Group, and Orbit--Stabilizer Counting

`PaperLib.Algebra.SkewBrace.RegularSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/RegularSubgroup.lean) · 107 public theorems · 27 definitions · 1,429 lines

This module develops the Byott--Vendramin correspondence between skew left brace structures on a fixed ambient multiplicative group $\Gamma$ and regular subgroups of $\mathrm{Sym}(\Gamma)$ normalized by left translations of $\Gamma$, together with the natural action of $\mathrm{Aut}(\Gamma)$ and the Koch--Truman / Nejabati-Zenouz orbit--stabilizer enumeration formula filtered by additive isomorphism type:

- The automorphism group instance on `SkewLeftBraceEquiv A A` (`SkewLeftBraceEquiv.instGroup`), transport of automorphism groups along brace isomorphisms (`SkewLeftBraceEquiv.congr`), and finiteness of `SkewLeftBraceEquiv A B` when `A` is finite (`SkewLeftBraceEquiv.instFinite`).
- **Normalized regular subgroups** (`NormalizedRegularSubgroup Γ`) in `Equiv.Perm Γ`: equivalence of pointed regularity at $1$ with full two-point regularity, equivalence of left-translation normalization with `Holomorph.leftRegSubgroup Γ ≤ Subgroup.normalizer N`, unique point-evaluation elements `NormalizedRegularSubgroup.uniqueElem`, `Nat.card N.subgroup = Nat.card Γ`, and finiteness for `[Finite Γ]`.
- **Skew left brace structures on $\Gamma$** (`SkewLeftBraceOnMul Γ`), their type-wrapped carrier `SkewLeftBraceOnMul.Brace`, canonical multiplicative isomorphism `SkewLeftBraceOnMul.mulEquiv`, finiteness for `[Finite Γ]`, and realization completeness (`SkewLeftBraceOnMul.ofMulEquiv`, `SkewLeftBraceOnMul.braceEquivOfMulEquiv`) transporting skew left braces along $A \simeq_* \Gamma$.
- The **Byott--Vendramin bijection** `normalizedRegularSubgroupEquivSkewLeftBraceOnMul :` `NormalizedRegularSubgroup Γ ≃ SkewLeftBraceOnMul Γ` and additive-type preservation `Multiplicative B.Brace ≃* N.subgroup` (`NormalizedRegularSubgroup.multiplicativeBraceMulEquiv`, `SkewLeftBraceOnMul.multiplicativeBraceMulEquiv`).
- The **$\mathrm{Aut}(\Gamma)$-action and orbit--stabilizer counting formula**: `SkewLeftBraceOnMul.instMulActionMulAut`, orbit characterization by brace isomorphism (`SkewLeftBraceOnMul.mem_orbit_mulAut_iff`), stabilizer identification with brace automorphisms (`SkewLeftBraceOnMul.stabilizerMulAutEquiv`), single-orbit cardinality `SkewLeftBraceOnMul.card_orbit_mulAut`, and the type-filtered enumeration theorem `NormalizedRegularSubgroup.card_subtype_mulEquiv`.
- Canonical trivial (`SkewLeftBraceOnMul.trivial`, `NormalizedRegularSubgroup.leftRegular`) and opposite-trivial (`SkewLeftBraceOnMul.oppositeTrivial`, `NormalizedRegularSubgroup.rightRegular`) constructions, instantiated as distinct non-isomorphic `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)`.

**Main declarations**

- `SkewLeftBraceEquiv.instGroup`, `SkewLeftBraceEquiv.congr`, `SkewLeftBraceEquiv.instFinite`: automorphism group structure, conjugation transport, and finiteness for skew left brace isomorphisms.
- `NormalizedRegularSubgroup`, `NormalizedRegularSubgroup.forall_existsUnique_apply_one_iff`, `NormalizedRegularSubgroup.forall_mulLeft_conj_mem_iff`, `NormalizedRegularSubgroup.existsUnique_apply`, `NormalizedRegularSubgroup.uniqueElem`, `NormalizedRegularSubgroup.equivGroup`, `NormalizedRegularSubgroup.card_subgroup`, `NormalizedRegularSubgroup.instFinite`: normalized regular subgroups of `Equiv.Perm Γ`.
- `SkewLeftBraceOnMul`, `SkewLeftBraceOnMul.ext`, `SkewLeftBraceOnMul.instFinite`, `SkewLeftBraceOnMul.Brace`, `SkewLeftBraceOnMul.mulEquiv`, `SkewLeftBraceOnMul.ofMulEquiv`, `SkewLeftBraceOnMul.braceEquivOfMulEquiv`: skew left brace structures on an ambient group $\Gamma$ and realization completeness.
- `NormalizedRegularSubgroup.toSkewLeftBraceOnMul`, `SkewLeftBraceOnMul.addLeftPerm`, `SkewLeftBraceOnMul.addLeftPermHom`, `SkewLeftBraceOnMul.toNormalizedRegularSubgroup`, `normalizedRegularSubgroupEquivSkewLeftBraceOnMul`, `NormalizedRegularSubgroup.multiplicativeBraceMulEquiv`, `SkewLeftBraceOnMul.multiplicativeBraceMulEquiv`: the Byott--Vendramin bijection and additive-type isomorphism.
- `SkewLeftBraceOnMul.instMulActionMulAut`, `SkewLeftBraceOnMul.smulBraceEquiv`, `SkewLeftBraceOnMul.multiplicativeSmulBraceMulEquiv`, `SkewLeftBraceOnMul.mulAutOfBraceEquiv`, `SkewLeftBraceOnMul.mem_orbit_mulAut_iff`, `SkewLeftBraceOnMul.stabilizerMulAutEquiv`, `SkewLeftBraceOnMul.card_aut_dvd_card_mulAut`, `SkewLeftBraceOnMul.card_orbit_mulAut`, `SkewLeftBraceOnMul.card_subtype_mulEquiv`, `NormalizedRegularSubgroup.card_subtype_mulEquiv`: $\mathrm{Aut}(\Gamma)$-orbits, stabilizers, and the type-filtered enumeration formula.
- `SkewLeftBraceOnMul.trivial`, `SkewLeftBraceOnMul.oppositeTrivial`, `NormalizedRegularSubgroup.leftRegular`, `NormalizedRegularSubgroup.rightRegular`, `NormalizedRegularSubgroup.leftRegularMulEquiv`, `NormalizedRegularSubgroup.rightRegularMulEquiv`, `NormalizedRegularSubgroup.instNontrivialPermFin3`, `SkewLeftBraceOnMul.instNontrivialPermFin3`, `NormalizedRegularSubgroup.leftRegular_ne_rightRegular_perm_fin3`, `SkewLeftBraceOnMul.isEmpty_skewLeftBraceEquiv_trivial_oppositeTrivial_perm_fin3`, `SkewLeftBraceOnMul.perm_fin3_regular_subgroup_separation_witness`: canonical left and right regular subgroups and nontrivial separation witnesses on `Equiv.Perm (Fin 3)`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Bachiller 2016](https://doi.org/10.1016/j.jalgebra.2016.01.011), *Counterexample to a conjecture about braces*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*


### Skew Right Braces, Opposite Braces, Bi-Skew Braces, and Morphisms

`PaperLib.Algebra.SkewBrace.Right` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Right.lean) · 125 public theorems · 24 definitions · 1,278 lines

This module formalizes **skew right braces** $(A, +, \cdot)$—sets equipped with (not necessarily abelian) groups $(A, +)$ and $(A, \cdot)$ satisfying $(a + b) \cdot c = a \cdot c - c + b \cdot c$—together with:

- Basic arithmetic identities (`zero_mul`, `one_eq_zero`, `mul_zero`, `neg_mul`, `sub_mul`) and the $\gamma$-anti-action $\gamma_b(a) = a \cdot b - b$ (`SkewRightBrace.gammaFun`, `SkewRightBrace.gammaAddAut`, `SkewRightBrace.gammaHom : Aᵐᵒᵖ →* Multiplicative (AddAut A)`).
- The involutive **skew opposite** `SkewOpposite A` reversing both $+$ and $\cdot$, transferring between `SkewRightBrace` and `SkewLeftBrace`, transferring `BiSkewBrace` and `SkewRightBrace.IsBiSkewBrace`, identifying `SkewLeftBrace.lambdaFun` with `SkewRightBrace.gammaFun`, and giving the additive isomorphism `SkewRightBrace.toSkewLeftBraceOpposite : A ≃+ SkewLeftBrace.Opposite (SkewOpposite A)`.
- Trivial skew right braces (`SkewRightBrace.IsTrivial`, `TrivialSkewRightBrace`) on arbitrary additive groups, and **bi-skew braces** (`SkewRightBrace.IsBiSkewBrace`) via the operation-swapping wrapper `SkewRightBrace.SwappedOps`.
- Bundled homomorphisms (`SkewRightBraceHom`) and isomorphisms (`SkewRightBraceEquiv`).
- Finite nontrivial separation witnesses on $\mathbb{Z}/4\mathbb{Z}$ (cyclic addition of order $4$, $C_2 \times C_2$ multiplication, non-trivial bi-skew brace) and $\mathbb{Z}/27\mathbb{Z}$ (skew right brace failing bi-skewness).

**Main declarations**

- `SkewBrace.SkewRightBrace`, `SkewBrace.SkewRightBrace.zero_mul`, `SkewBrace.SkewRightBrace.one_eq_zero`, `SkewBrace.SkewRightBrace.mul_zero`, `SkewBrace.SkewRightBrace.neg_mul`, `SkewBrace.SkewRightBrace.sub_mul`.
- `SkewBrace.SkewRightBrace.gammaFun`, `SkewBrace.SkewRightBrace.mul_eq_gammaFun_add`, `SkewBrace.SkewRightBrace.gammaFun_add`, `SkewBrace.SkewRightBrace.gammaFun_zero`, `SkewBrace.SkewRightBrace.gammaFun_one`, `SkewBrace.SkewRightBrace.gammaFun_mul`, `SkewBrace.SkewRightBrace.add_eq_gammaFun_inv_mul`, `SkewBrace.SkewRightBrace.gammaAddAut`, `SkewBrace.SkewRightBrace.gammaAddAut_mul`, `SkewBrace.SkewRightBrace.gammaHom`.
- `SkewBrace.SkewOpposite`, `SkewBrace.SkewOpposite.instSkewLeftBrace`, `SkewBrace.SkewOpposite.instSkewRightBrace`, `SkewBrace.SkewOpposite.instBiSkewBrace`, `SkewBrace.SkewOpposite.instIsBiSkewBrace`, `SkewBrace.SkewOpposite.unop_lambdaFun`, `SkewBrace.SkewOpposite.lambdaFun_of`, `SkewBrace.SkewOpposite.unop_gammaFun`, `SkewBrace.SkewOpposite.gammaFun_of`, `SkewBrace.SkewRightBrace.toSkewLeftBraceOpposite`.
- `SkewBrace.SkewRightBrace.IsTrivial`, `SkewBrace.SkewRightBrace.isTrivial_iff_gammaFun_eq_id`, `SkewBrace.TrivialSkewRightBrace`.
- `SkewBrace.SkewRightBrace.IsBiSkewBrace`, `SkewBrace.SkewRightBrace.SwappedOps`, `SkewBrace.SkewRightBrace.isBiSkewBrace_iff_add_mul_swappedOps`, `SkewBrace.SkewRightBrace.isBiSkewBrace_iff_skewRightBrace_swappedOps`, `SkewBrace.SkewRightBrace.isBiSkewBrace_iff_biSkewBrace_skewOpposite`, `SkewBrace.SkewRightBrace.isBiSkewBrace_skewOpposite_of_biSkewBrace`, `SkewBrace.SkewRightBrace.isBiSkewBrace_of_biSkewBrace_skewOpposite`, `SkewBrace.SkewRightBrace.IsTrivial.isBiSkewBrace`.
- `SkewBrace.SkewRightBraceHom`, `SkewBrace.SkewRightBraceEquiv`.
- `SkewBrace.SkewRightBrace.exists_nonabelian_trivial_skewRightBrace`, `SkewBrace.SkewRightBrace.exists_nontrivial_isTrivial`, `SkewBrace.SkewRightBrace.exists_nontrivial_not_isTrivial_isBiSkewBrace`, `SkewBrace.SkewRightBrace.exists_nontrivial_not_isBiSkewBrace`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Koch & Truman 2020](https://openalex.org/W2983447844), *Opposite Skew Left Braces and Applications*; [Childs 2019](https://doi.org/10.48550/arxiv.1904.08814), *Bi-skew braces and Hopf Galois structures*


### Right Ideals, Kernel Subbrace, Sum–Product Identities, and Global Commutators

`PaperLib.Algebra.SkewBrace.RightIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/RightIdeal.lean) · 52 public theorems · 6 definitions · 922 lines

This module develops structural infrastructure for skew left braces (`SkewLeftBrace`) building on `Basic`, `Subbrace`, `Series`, `Nilpotency`, and `Simple`:

1. **Right ideals**: `SkewLeftBrace.Subbrace.IsRightIdeal`, its star-subgroup and $\lambda$-action characterizations, decomposition of ideals into strong left ideals and right ideals, and trivial-brace ideal closure.
2. **Fixed subbrace extensions and $\lambda$-kernel subbrace**: additional characterizations and left-ideal property of `SkewLeftBrace.fixSubbrace` ($\mathrm{Fix}(A)$), the $\lambda$-kernel subbrace `SkewLeftBrace.kerLambda` ($\ker \lambda$), its right-ideal and triviality properties, and lattice bridges to `SkewLeftBrace.socle` and `SkewLeftBrace.center`.
3. **Triviality on additive generating sets**: characterizations of `IsTrivial S` for a subbrace $S$ and verification of triviality from pairwise vanishing of the star product on an additive generating set.
4. **Sum–product identities and global factorizations**: coincidence of pointwise sums and products for left ideals and ideals, and equivalence between additive and multiplicative global factorizations (`AddSubgroup.IsFactorization` and `Subgroup.IsFactorization`) when either subbrace factor is a left ideal.
5. **Global commutator ideal decomposition**: unconditional proof (without finiteness hypotheses) that $[A, A]^A = A \ast A + [A, A]_+ = A \ast A + [A, A]_\bullet$.
6. **Domain-authentic `[Nontrivial]` separation witnesses**: separation of $B \ast B$ from $[B, B]^B$ on the trivial skew left brace over $S_3$, and mutual separation of `IsRightIdeal` from `IsLeftIdeal` and `IsStrongLeftIdeal` on an $8$-element skew left brace.

**Main declarations**

- `SkewLeftBrace.Subbrace.IsRightIdeal`, `SkewLeftBrace.Subbrace.isRightIdeal_def`, `SkewLeftBrace.Subbrace.isRightIdeal_iff`, `SkewLeftBrace.Subbrace.IsRightIdeal.star_mem`, `SkewLeftBrace.Subbrace.isRightIdeal_iff_starSubgroup_le`, `SkewLeftBrace.Subbrace.isRightIdeal_iff_lambdaFun_sub_mem`, `SkewLeftBrace.Subbrace.isIdeal_iff_isStrongLeftIdeal_and_isRightIdeal`, `SkewLeftBrace.Subbrace.IsIdeal.isRightIdeal`, `SkewLeftBrace.Subbrace.isRightIdeal_bot`, `SkewLeftBrace.Subbrace.isRightIdeal_top`, `SkewLeftBrace.Subbrace.IsRightIdeal.inf`, `SkewLeftBrace.Subbrace.isLeftIdeal_of_isTrivial`, `SkewLeftBrace.Subbrace.isRightIdeal_of_isTrivial`, `SkewLeftBrace.Ideal.isRightIdeal`.
- `SkewLeftBrace.mem_fixSubbrace_iff_star_eq_zero`, `SkewLeftBrace.mul_eq_add_of_mem_fixSubbrace`, `SkewLeftBrace.isLeftIdeal_fixSubbrace`, `SkewLeftBrace.kerLambda`, `SkewLeftBrace.kerLambda_def`, `SkewLeftBrace.mem_kerLambda_iff`, `SkewLeftBrace.mem_kerLambda_iff_star_eq_zero`, `SkewLeftBrace.mem_kerLambda_iff_mul_eq_add`, `SkewLeftBrace.kerLambda_toSubgroup_eq_ker`, `SkewLeftBrace.instNormalToSubgroupKerLambda`, `SkewLeftBrace.isRightIdeal_kerLambda`, `SkewLeftBrace.isTrivial_kerLambda`, `SkewLeftBrace.socle_toAddSubgroup_eq_kerLambda_inf_center`, `SkewLeftBrace.socle_toSubbrace_le_kerLambda`, `SkewLeftBrace.center_toSubgroup_eq_socle_inf_center`, `SkewLeftBrace.center_toSubbrace_eq_socle_inf_fixSubbrace`, `SkewLeftBrace.center_toSubbrace_le_fixSubbrace`.
- `SkewLeftBrace.Subbrace.isTrivial_iff_mul_eq_add`, `SkewLeftBrace.Subbrace.isTrivial_iff_lambdaFun_eq`, `SkewLeftBrace.Subbrace.isTrivial_iff_forall_mem`, `SkewLeftBrace.Subbrace.isTrivial_of_addSubgroup_closure`.
- `SkewLeftBrace.set_add_eq_set_mul_of_isLeftIdeal`, `SkewLeftBrace.coe_add_eq_coe_mul_of_isLeftIdeal`, `SkewLeftBrace.Subbrace.coe_add_eq_coe_mul_of_isLeftIdeal`, `SkewLeftBrace.Ideal.coe_add_set_comm`, `SkewLeftBrace.Ideal.coe_mul_set_comm`, `SkewLeftBrace.Ideal.coe_add_subgroup_comm`, `SkewLeftBrace.Ideal.coe_mul_subgroup_comm`, `SkewLeftBrace.Ideal.coe_add_subgroup_eq_coe_mul`, `SkewLeftBrace.Subbrace.isFactorization_add_iff_mul_of_isLeftIdeal_right`, `SkewLeftBrace.Subbrace.isFactorization_add_iff_mul_of_isLeftIdeal_left`.
- `SkewLeftBrace.idealCommutator_top_top_toAddSubgroup`, `SkewLeftBrace.coe_idealCommutator_top_top_eq_add_addCommSubgroup`, `SkewLeftBrace.coe_addCommSubgroup_univ_eq_coe_commutator_of_isTrivial`, `SkewLeftBrace.coe_idealCommutator_top_top_eq_mul_commutator`, `SkewLeftBrace.idealCommutator_top_top_toSubgroup`, `SkewLeftBrace.coe_idealCommutator_top_top_eq_add_commutator`.
- `SkewLeftBrace.sym3_rightPower_eq_bot_and_idealCommutator_ne_bot`, `SkewLeftBrace.exists_nontrivial_rightPower_eq_bot_idealCommutator_ne_bot`, `SkewLeftBrace.exists_nontrivial_rightIdeal_not_isLeftIdeal`, `SkewLeftBrace.exists_nontrivial_strongLeftIdeal_not_isRightIdeal`.

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers, Kubat, Van Antwerpen & Vendramin 2019](https://doi.org/10.1007/s00208-019-01909-1), *Factorizations of skew braces*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*


### Rota–Baxter Operators on Groups, Exact Factorizations, and Associated Skew Left Braces

`PaperLib.Algebra.SkewBrace.RotaBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/RotaBaxter.lean) · 97 public theorems · 18 definitions · 959 lines

This module formalizes Rota–Baxter operators (of weight $1$) on arbitrary multiplicative and additive groups following Guo–Lang–Sheng and Bardakov–Gubarev, the classification of idempotent Rota–Baxter group endomorphisms via abelian-quotient kernels and coset transversals following Childs and Catino–Mazzotta–Stefanelli, and the Bardakov–Gubarev functor associating a skew left brace to every Rota–Baxter operator on a group together with its two-group-normality ideal criterion.

**Main declarations**

- `Group.IsRotaBaxterOp`, `AddGroup.IsRotaBaxterOp`, `Group.IsRotaBaxterOp.rangeSubgroup`, `AddGroup.IsRotaBaxterOp.rangeAddSubgroup`: Rota–Baxter operators and their image subgroups.
- `Group.rotaBaxterOp`, `AddGroup.rotaBaxterOp`, `Group.AreRotaBaxterEquiv`, `AddGroup.AreRotaBaxterEquiv`: opposite involution and isomorphism equivalence of operators.
- `AddSubgroup.IsComplement.equiv`, `Subgroup.IsComplement'.rotaBaxterOp`, `AddSubgroup.IsComplement'.rotaBaxterOp`: exact factorization Rota–Baxter operators.
- `MonoidHom.IsAbelianHom`, `AddMonoidHom.IsAbelianHom`, `Group.IsRotaBaxterEnd`, `AddGroup.IsRotaBaxterEnd`, `Subgroup.IsCosetTransversal`, `AddSubgroup.IsCosetTransversal`, `Subgroup.IsCosetTransversal.isRotaBaxterOp_of_quotient_mul_comm`, `MonoidHom.idempotent_isRotaBaxterOp_classification`: abelian homomorphisms, coset transversals, and classification of idempotent Rota–Baxter group endomorphisms.
- `AddGroup.RotaBaxterOp`, `AddGroup.RotaBaxterOp.SkewBrace`, `AddGroup.RotaBaxterOp.SkewBrace.instSkewLeftBrace`, `AddGroup.RotaBaxterOp.toMulHom`, `AddGroup.RotaBaxterOp.isRotaBaxterOp_skewBrace`, `AddGroup.RotaBaxterOp.skewBraceEquivOfAddEquiv`, `AddGroup.AreRotaBaxterEquiv.skewBraceEquiv`, `AddGroup.RotaBaxterOp.SkewBrace.isIdeal_subbrace_iff`, `AddGroup.RotaBaxterOp.SkewBrace.exists_ideal_coe_eq_iff`: the Bardakov–Gubarev skew left brace, induced morphisms, equivalence invariance, and automatic $\lambda$-invariance ideal criterion.
- `Group.isRotaBaxterOp_inv_perm_fin3`, `Group.not_isRotaBaxterOp_id_perm_fin3`, `Group.exists_nontrivial_isRotaBaxterOp`, `Group.exists_nontrivial_not_isRotaBaxterOp`, `AddGroup.RotaBaxterOp.exists_nontrivial_skewBrace_not_isTrivial`: nontrivial witnesses on $S_3$.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Bardakov & Gubarev 2022](https://doi.org/10.1016/j.jalgebra.2021.12.036), *Rota–Baxter groups, skew left braces, and the Yang–Baxter equation*; [Bai, Guo, Sheng & Tang 2023](https://doi.org/10.1007/s00208-023-02592-z), *Post-groups, (Lie-)Butcher groups and the Yang–Baxter equation*


### Left Semi-Braces, Structure Maps, and Matched Products

`PaperLib.Algebra.SkewBrace.SemiBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/SemiBrace.lean) · 101 public theorems · 34 definitions · 1,090 lines

This module develops the theory of left semi-braces following Catino, Colazzo, and Stefanelli (2017, *J. Algebra* 475), Jespers and Van Antwerpen (2019, *Forum Math.* 31), and Catino, Colazzo, and Stefanelli (2020, *Proc. Edinb. Math. Soc.* 63). Every theorem in this file is proved under standard Lean axioms.

**Main declarations**

- `SemiBrace.LeftSemiBrace`, `SemiBrace.LeftCancelSemiBrace`, `SemiBrace.toSkewLeftBraceOfAddGroup`, `SemiBrace.skewLeftBrace_iff_semiBrace`: left semi-brace typeclasses and bridges to `SkewLeftBrace`.
- `SemiBrace.add_eq_add_one_add`, `SemiBrace.one_add_one`, `SemiBrace.one_add`: additive idempotency of $1$ and left-identity law under left cancellation.
- `SemiBrace.AddSemigroupEnd`, `SemiBrace.lambdaFun`, `SemiBrace.rhoFun`, `SemiBrace.lambdaMulHom`, `SemiBrace.lambdaAddEquiv`, `SemiBrace.lambda`, `SemiBrace.toBraidSolution`, `SemiBrace.isYBESolution_toBraidSolution`: structure maps, endomorphism/automorphism actions, left-cancellation criteria, and Yang–Baxter braid solutions.
- `SemiBrace.Hom`, `SemiBrace.Equiv`, `SemiBrace.RightZeroSemiBrace`, `SemiBrace.LeftZeroSemiBrace`: bundled morphisms, isomorphisms, and right-zero/left-zero semi-brace sharpness models on groups.
- `SemiBrace.MatchedPair`, `SemiBrace.MatchedPair.toGroupMatchedPair`, `SemiBrace.MatchedProduct`, `SemiBrace.MatchedProduct.mulEquivZappaSzep`, `SemiBrace.MatchedProduct.instLeftSemiBrace`: matched pairs and matched products of left semi-braces.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Catino, Colazzo & Stefanelli 2017](https://doi.org/10.1016/j.jalgebra.2017.03.035), *Semi-braces and the Yang–Baxter equation*; [Bachiller 2017](https://doi.org/10.1016/j.jpaa.2017.07.017), *Extensions, matched products, and simple braces*


### Automorphism Groups, Semidirect Products, Bijective 1-Cocycles, and (Semi)primality of Skew Braces

`PaperLib.Algebra.SkewBrace.Semidirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Semidirect.lean) · 66 public theorems · 24 definitions · 988 lines

This module formalizes the Rump--Smoktunowicz--Vendramin semidirect product of skew left braces, the bijective $1$-cocycle construction of skew left braces, and the basic theory of simple, Artinian, semiprime, prime, strongly semiprime, and strongly prime skew left braces:

1. **Automorphism group (`SkewLeftBraceAut`)**: the group of skew left brace automorphisms $A \simeq A$ under composition, with canonical homomorphisms into `AddAut A` and `MulAut A`, plus a constructor `SkewLeftBraceAut.ofMulAut` from additive-preserving multiplicative automorphisms.
2. **Semidirect product (`SkewLeftBraceSemidirect`)**: given skew left braces $B_1, B_2$ and a multiplicative action $\alpha : (B_2, \cdot) \to \mathrm{Aut}(B_1, +, \cdot)$, equips $B_1 \times B_2$ with $(a_1, a_2) + (b_1, b_2) = (a_1 + b_1, a_2 + b_2)$ and $(a_1, a_2) \cdot (b_1, b_2) = (a_1 \cdot \alpha_{a_2}(b_1), a_2 \cdot b_2)$, together with canonical embeddings `inl`, `inr`, projection `sndHom`, kernel ideal `inlRangeIdeal`, quotient identification `quotientInlRangeEquiv`, and the Smoktunowicz--Vendramin--Kinnear ideal transfer constructions `mapSnd`, `inrIdeal`, and `inlIdeal`.
3. **Bijective $1$-cocycles (`SkewLeftBrace.ofBijective1Cocycle`)**: constructs a skew left brace structure on an additive group $(A, +)$ from a group action $\varphi : G \to \mathrm{Multiplicative}(\mathrm{Aut}(A, +))$ and a bijective $1$-cocycle $c : G \xrightarrow{\sim} A$.
4. **Abelian type, Artinian, and (strongly) (semi)prime skew left braces**: definitions `SkewLeftBrace.IsAbelianType`, `SkewLeftBrace.IsArtinian`, `SkewLeftBrace.IteratedStarProdFrom`, `SkewLeftBrace.IsSemiprime`, `SkewLeftBrace.IsPrime`, `SkewLeftBrace.IsStronglySemiprime`, and `SkewLeftBrace.IsStronglyPrime`, implication hierarchy, equivalence transfer, Kinnear's theorem on semidirect products of semiprime skew left braces (`IsSemiprime.semidirect`), and concrete witnesses on $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Z}$.

**Main declarations**

- `SkewLeftBraceAut`, `SkewLeftBraceAut.toAddAutMonoidHom`, `SkewLeftBraceAut.toMulAutMonoidHom`, `SkewLeftBraceAut.ofMulAut`: automorphism group of a skew left brace.
- `SkewLeftBraceSemidirect`, `SkewLeftBraceSemidirect.inl`, `SkewLeftBraceSemidirect.inr`, `SkewLeftBraceSemidirect.sndHom`, `SkewLeftBraceSemidirect.inlRangeIdeal`, `SkewLeftBraceSemidirect.inlRangeEquiv`, `SkewLeftBraceSemidirect.quotientInlRangeEquiv`, `SkewLeftBraceSemidirect.mapSnd`, `SkewLeftBraceSemidirect.inrIdeal`, `SkewLeftBraceSemidirect.inlIdeal`: semidirect product of skew left braces and ideal transfer.
- `SkewLeftBrace.ofBijective1Cocycle`, `SkewLeftBrace.mulEquivOfBijective1Cocycle`, `SkewLeftBrace.lambdaFun_ofBijective1Cocycle`: bijective $1$-cocycle construction.
- `SkewLeftBrace.IsAbelianType`, `SkewLeftBrace.IsArtinian`, `SkewLeftBrace.IsArtinian.of_finite`, `SkewLeftBrace.IsArtinian.exists_isMinimal_le`, `SkewLeftBrace.IteratedStarProdFrom`, `SkewLeftBrace.IsSemiprime`, `SkewLeftBrace.IsPrime`, `SkewLeftBrace.IsStronglySemiprime`, `SkewLeftBrace.IsStronglyPrime`, `SkewLeftBrace.IsStronglyPrime.isPrime`, `SkewLeftBrace.IsStronglyPrime.isStronglySemiprime`, `SkewLeftBrace.IsPrime.isSemiprime`, `SkewLeftBrace.IsStronglySemiprime.isSemiprime`, `SkewLeftBrace.IsStronglyPrime.of_ideals_eq_bot_or_top`, `SkewLeftBrace.IsSemiprime.of_ideal_and_quotient`, `SkewLeftBrace.IsSemiprime.semidirect`: abelian type, Artinian ideal lattices, (strong) (semi)primality, and Kinnear's theorem.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Jespers, Kubat, Van Antwerpen & Vendramin 2021](https://doi.org/10.1016/j.aim.2021.107767), *Radical and weight of skew braces and their applications to structure groups of solutions of the Yang–Baxter equation*


### Lateral, Socle, and Ascending Central Series of Skew Left Braces

`PaperLib.Algebra.SkewBrace.Series` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Series.lean) · 109 public theorems · 16 definitions · 1,340 lines

This module develops relative and global left, right, additive commutator, and extended lateral series, the socle, center, and ascending socle and central series, together with the extended right-series adjunction and `[Nontrivial]` witnesses for skew left braces.

**Main declarations**

- `SkewLeftBrace.leftSeries`, `SkewLeftBrace.rightSeries`, `SkewLeftBrace.addCommSubgroup`, `SkewLeftBrace.extLeftSeries`, `SkewLeftBrace.extRightSeries`.
- `SkewLeftBrace.leftPower`, `SkewLeftBrace.rightPower`, `SkewLeftBrace.IsLeftNilpotent`, `SkewLeftBrace.IsRightNilpotent`.
- `SkewLeftBrace.socle`, `SkewLeftBrace.center`, `SkewLeftBrace.IsAbelian`, `SkewLeftBrace.upperSocleSeries`, `SkewLeftBrace.upperCentralSeries`, `SkewLeftBrace.IsSocleNilpotent`, `SkewLeftBrace.IsCentrallyNilpotent`.
- `SkewLeftBrace.extRightSeries_succ_le_upperSocleSeries_iff`, `SkewLeftBrace.extRightSeries_le_upperSocleSeries_iff`, `SkewLeftBrace.extRightSeries_eq_bot_iff_subset_upperSocleSeries`, `SkewLeftBrace.isSocleNilpotent_iff_extRightSeries`.
- `SkewLeftBrace.exists_nontrivial_isAbelian`, `SkewLeftBrace.exists_nontrivial_isCentrallyNilpotent_not_isAbelian`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Jespers, Kubat, Van Antwerpen & Vendramin 2021](https://doi.org/10.1016/j.aim.2021.107767), *Radical and weight of skew braces and their applications to structure groups of solutions of the Yang–Baxter equation*


### Almost Trivial Skew Braces, Square Ideals, Simple Braces, and Prime-Order Braces

`PaperLib.Algebra.SkewBrace.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Simple.lean) · 53 public theorems · 10 definitions · 704 lines

This module extends the Koch--Truman opposite skew left brace `SkewLeftBrace.Opposite` (`Opposite A` with reversed addition $x +_{\mathrm{op}} y = y + x$ and unchanged multiplication $x \cdot y$) with the opposite star product, order isomorphisms of subbrace and ideal lattices, almost trivial skew left braces, the universal trivial and almost-trivial commutator ideals $A^2$ and $(A^{\mathrm{op}})^2$, simple skew left braces, minimal ideals, the fixed-point subbrace $\mathrm{Fix}(A)$, and the structure of prime-order skew left braces:

1. **Opposite cardinality, opposite star product, and lattice order isomorphisms**: `SkewLeftBrace.Opposite.natCard_eq`, the opposite star product $a \ast^{\mathrm{op}} b = -b + a \cdot b - a$ (`SkewLeftBrace.starOpp`) and setwise subgroup (`SkewLeftBrace.starOppSubgroup`), and order isomorphisms `SkewLeftBrace.Subbrace.equivOpposite` and `SkewLeftBrace.Ideal.equivOpposite` between subbraces and ideals of $A$ and `Opposite A`.
2. **Almost trivial skew left braces and commutator ideals**: almost trivial skew left braces (`SkewLeftBrace.IsAlmostTrivial`, $a \cdot b = b + a$), duality with `SkewLeftBrace.IsTrivial` via `SkewLeftBrace.Opposite`, and the universal trivial / almost-trivial quotient ideals $A^2 = A \ast A$ (`SkewLeftBrace.squareIdeal`) and $(A^{\mathrm{op}})^2 = A \ast^{\mathrm{op}} A$ (`SkewLeftBrace.oppSquareIdeal`).
3. **Simple skew left braces, minimal ideals, $\mathrm{Fix}(A)$, and prime-order braces**: simple skew left braces (`SkewLeftBrace.IsSimple`), invariance under `SkewLeftBrace.Opposite` and isomorphisms, existence of minimal ideals in finite skew left braces, the fixed-point subbrace $\mathrm{Fix}(A)$ (`SkewLeftBrace.fixSubbrace`), $p$-divisibility of $|\mathrm{Fix}(A)|$ for finite $p$-group skew left braces, and the theorem that every skew left brace of prime order is abelian and simple (`SkewLeftBrace.isAbelian_of_prime_natCard`, `SkewLeftBrace.isSimple_of_prime_natCard`).

**Main declarations**

- `SkewLeftBrace.Opposite.instSubsingleton`, `SkewLeftBrace.Opposite.natCard_eq`, `SkewLeftBrace.mul_sub_self_eq_add_lambdaFun_sub`, `SkewLeftBrace.starOpp`, `SkewLeftBrace.unop_star_opposite`, `SkewLeftBrace.starOppSubgroup`, `SkewLeftBraceHom.map_starOpp`, `SkewLeftBraceHom.map_starOppSubgroup`: opposite cardinality and opposite star product.
- `SkewLeftBrace.Subbrace.equivOpposite`, `SkewLeftBrace.Ideal.equivOpposite`: order isomorphisms of subbraces and ideals between $A$ and `Opposite A`.
- `SkewLeftBrace.IsAlmostTrivial`, `SkewLeftBrace.isAlmostTrivial_iff_isTrivial_opposite`, `SkewLeftBrace.isTrivial_iff_isAlmostTrivial_opposite`, `SkewLeftBrace.isAlmostTrivial_iff_starOpp_eq_zero`, `SkewLeftBrace.IsAbelian.isTrivial`, `SkewLeftBrace.IsAbelian.isAlmostTrivial`, `SkewLeftBrace.squareIdeal`, `SkewLeftBrace.isTrivial_quotient_iff_squareIdeal_le`, `SkewLeftBrace.oppSquareIdeal`, `SkewLeftBrace.isAlmostTrivial_quotient_iff_oppSquareIdeal_le`: almost trivial skew braces and commutator ideals $A^2$ and $(A^{\mathrm{op}})^2$.
- `SkewLeftBrace.IsSimple`, `SkewLeftBrace.isSimple_opposite_iff`, `SkewLeftBrace.isSimple_congr`, `SkewLeftBrace.Ideal.exists_isMinimal_le`, `SkewLeftBrace.Ideal.exists_isMinimal`, `SkewLeftBrace.Ideal.exists_isMinimal_lt_top`: simple skew braces and minimal ideals.
- `SkewLeftBrace.fixSubbrace`, `SkewLeftBrace.isTrivial_fixSubbrace`, `SkewLeftBrace.dvd_natCard_fixSubbrace_of_isPGroup`, `SkewLeftBrace.isAbelian_of_prime_natCard`, `SkewLeftBrace.isSimple_of_prime_natCard`, `SkewLeftBrace.exists_nontrivial_isAlmostTrivial_not_isTrivial`: fixed-point subbrace, prime-order skew braces, and `[Nontrivial]` separation witness.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Bachiller 2017](https://doi.org/10.1016/j.jpaa.2017.07.017), *Extensions, matched products, and simple braces*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Koch & Truman 2020](https://openalex.org/W2983447844), *Opposite Skew Left Braces and Applications*


### The Small Trifactorized Group of a Skew Left Brace and its Automorphism Projection

`PaperLib.Algebra.SkewBrace.SmallTrifactorized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/SmallTrifactorized.lean) · 25 public theorems · 3 definitions · 354 lines

This module formalizes the Ballester-Bolinches--Esteban-Romero small trifactorized group $\mathsf{S}(B) = (S_B, K_0, H_B, E_B) \le \mathrm{Hol}(B, +)$ associated with a skew left brace $(B, +, \cdot)$ and its conjugation projection to $\mathrm{Aut}(B, +)$, building on `SkewLeftBrace.toHolomorphHom`, `SkewLeftBrace.regularSubgroup`, `SkewLeftBrace.SemidirectGroup`, and `Holomorph.conjMulAut`.

**Main declarations**

- `SkewLeftBrace.rightHom_comp_toHolomorphHom`, `SkewLeftBrace.conjMulAut_toHolomorphHom`: automorphism-coordinate and conjugation projections of `toHolomorphHom`.
- `SkewLeftBrace.smallTrifactorizedHom`, `SkewLeftBrace.smallTrifactorizedHom_def`, `SkewLeftBrace.left_smallTrifactorizedHom`, `SkewLeftBrace.right_smallTrifactorizedHom`, `SkewLeftBrace.smallTrifactorizedHom_diagHom`: canonical homomorphism `SemidirectGroup A →* Holomorph (Multiplicative A)`.
- `SkewLeftBrace.holomorphAutSubgroup`, `SkewLeftBrace.holomorphAutSubgroup_def`, `SkewLeftBrace.mem_holomorphAutSubgroup_iff`: the $\lambda$-automorphism stabilizer subgroup $E_A = \{(0, \lambda_b) \mid b \in A\} \le \mathrm{Hol}(A, +)$.
- `SkewLeftBrace.smallTrifactorizedSubgroup`, `SkewLeftBrace.smallTrifactorizedSubgroup_def`, `SkewLeftBrace.map_smallTrifactorizedHom_kerSubgroup`, `SkewLeftBrace.map_smallTrifactorizedHom_diagSubgroup`, `SkewLeftBrace.map_smallTrifactorizedHom_compSubgroup`, `SkewLeftBrace.range_smallTrifactorizedHom`: the small trifactorized subgroup $S_A = K_0 H_A \le \mathrm{Hol}(A, +)$ and its images from `SemidirectGroup A`.
- `SkewLeftBrace.isLocalFactorization_translation_regularSubgroup`, `SkewLeftBrace.isLocalFactorization_translation_holomorphAut`, `SkewLeftBrace.isLocalFactorization_regularSubgroup_holomorphAut`, `SkewLeftBrace.disjoint_translation_holomorphAut`, `SkewLeftBrace.disjoint_regularSubgroup_holomorphAut`, `SkewLeftBrace.disjoint_centralizer_translation_holomorphAut`: the triple local factorization $S_A = K_0 H_A = K_0 E_A = H_A E_A$ and pairwise/centralizer disjointness relations.
- `SkewLeftBrace.map_conjMulAut_holomorphAutSubgroup`, `SkewLeftBrace.map_rightHom_regularSubgroup`, `SkewLeftBrace.isLocalFactorization_conjMulAut_regular_lambda`, `SkewLeftBrace.isLocalFactorization_conjMulAut_regular_innerAut`, `SkewLeftBrace.isLocalFactorization_lambda_innerAut`: projected factorizations in $\mathrm{Aut}(A, +)$ linking $\alpha(H_A)$, $\mathrm{Im}(\lambda)$, and $\mathrm{Inn}(A, +)$.
- `SkewLeftBrace.zmod4LeftBrace_smallTrifactorized_witness`: domain-authentic nontrivial witness on `ZMod4LeftBrace`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Jespers, Kubat, Van Antwerpen & Vendramin 2019](https://doi.org/10.1007/s00208-019-01909-1), *Factorizations of skew braces*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*


### Soluble Skew Left Braces and Minimal Ideals

`PaperLib.Algebra.SkewBrace.Solvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Solvable.lean) · 25 public theorems · 6 definitions · 768 lines

This module develops the derived series, soluble (solvable) skew left braces, their ideal-chain characterization, closure properties, and minimal ideals:

1. **Derived series**: the $0$-indexed derived series $\partial_n(A)$ (`SkewLeftBrace.derivedSeries`) of iterated ideal commutators $\partial_0(A) = \top$ and $\partial_{n+1}(A) = [\partial_n(A), \partial_n(A)]^A$, antitonicity, comparison with the descending central series $\Gamma_{n+1}(A)$ (`SkewLeftBrace.lowerCentralSeries`), surjective functoriality, and subbrace inclusion.
2. **Soluble skew left braces and ideal-chain characterization**: soluble skew left braces (`SkewLeftBrace.IsSolvable`), characterization of abelian factor quotients $K / J$ via $[K, K]^A \le J$, and equivalence between solubility and the existence of a finite ascending ideal chain $\bot = I_0 \le I_1 \le \cdots \le I_n = \top$ with abelian factor skew left braces $I_{k+1} / I_k$.
3. **Closure properties and underlying group solubility**: implication from central nilpotency and abelianness to solubility, closure of `SkewLeftBrace.IsSolvable` under subbraces, ideals, surjective homomorphisms, quotients, isomorphisms, extensions by abelian ideals, and binary direct products, and solubility of both the additive group $(A, +)$ and the multiplicative group $(A, \cdot)$.
4. **Minimal ideals and simple soluble skew left braces**: abelianness of every minimal ideal $M$ of a soluble skew left brace, elementary abelian prime-power structure $|M| = q^n$ ($q$ prime, $n \ge 1$, $q x = 0$, $x^q = 1$) when $A$ is also finite, and abelianness of prime order for every finite simple soluble skew left brace, together with a nontrivial finite soluble skew left brace on $\mathrm{Sym}(3)$ that is not centrally nilpotent.

**Main declarations**

- `SkewLeftBrace.derivedSeries`, `SkewLeftBrace.derivedSeries_def`, `SkewLeftBrace.derivedSeries_zero`, `SkewLeftBrace.derivedSeries_succ`, `SkewLeftBrace.derivedSeries_one`, `SkewLeftBrace.derivedSeries_antitone`, `SkewLeftBrace.derivedSeries_le_lowerCentralSeries`, `SkewLeftBrace.map_derivedSeries`, `SkewLeftBrace.map_subtype_derivedSeries_le`: derived series of ideals and functoriality.
- `SkewLeftBrace.IsSolvable`, `SkewLeftBrace.isSolvable_iff`, `SkewLeftBrace.isAbelian_factorQuotient_iff_idealCommutator_le`, `SkewLeftBrace.idealCommutator_self_eq_bot_of_isAbelian`, `SkewLeftBrace.isAbelian_quotient_iff_idealCommutator_top_le`, `SkewLeftBrace.isSolvable_iff_exists_idealChain`: soluble skew left braces, abelian factor criterion, and ascending abelian-factor ideal-chain characterization.
- `SkewLeftBrace.IsCentrallyNilpotent.toIsSolvable`, `SkewLeftBrace.IsAbelian.isSolvable`, `SkewLeftBrace.instIsSolvableSubtype`, `SkewLeftBrace.instIsSolvableIdealSubtype`, `SkewLeftBrace.IsSolvable.of_surjective`, `SkewLeftBrace.instIsSolvableQuotient`, `SkewLeftBrace.isSolvable_congr`, `SkewLeftBrace.IsSolvable.of_isAbelian_ideal_of_quotient`, `SkewLeftBrace.instIsSolvableProd`, `SkewLeftBrace.IsSolvable.isSolvable_addGroup`, `SkewLeftBrace.IsSolvable.isSolvable_mulGroup`: closure properties and group solubility.
- `SkewLeftBrace.Ideal.IsMinimal.isAbelian_of_isSolvable`, `SkewLeftBrace.Ideal.IsMinimal.exists_prime_pow_of_isSolvable`, `SkewLeftBrace.isAbelian_and_prime_natCard_of_isSimple_of_isSolvable`, `SkewLeftBrace.IsSimple.isAbelian_of_isSolvable`, `SkewLeftBrace.IsSimple.prime_natCard_of_isSolvable`, `SkewLeftBrace.exists_nontrivial_isSolvable_not_isCentrallyNilpotent`: minimal ideals of soluble skew braces, finite simple soluble skew braces, and nontrivial separation witness.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Bachiller 2017](https://doi.org/10.1016/j.jpaa.2017.07.017), *Extensions, matched products, and simple braces*


### Subbraces, Left Ideals, Ideals, Quotients, Isomorphism Theorems, and Hall $\pi$-Subbraces

`PaperLib.Algebra.SkewBrace.Subbrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Subbrace.lean) · 150 public theorems · 51 definitions · 1,493 lines

This module develops subbraces, left ideals, strong left ideals, ideals, quotient skew left braces, the four isomorphism theorems, and Hall $\pi$-subbraces / Sylow $p$-subbraces for skew left braces.

**Main declarations**

- `PaperLib.SkewLeftBrace.Subbrace`, `PaperLib.SkewLeftBrace.Subbrace.closure`, `PaperLib.SkewLeftBrace.Subbrace.subtype`, `PaperLib.SkewLeftBrace.Subbrace.IsLeftIdeal`, `PaperLib.SkewLeftBrace.Subbrace.IsStrongLeftIdeal`, `PaperLib.SkewLeftBrace.Subbrace.IsIdeal`, `PaperLib.SkewLeftBrace.Subbrace.ofLambdaInvariant`, `PaperLib.SkewLeftBrace.Subbrace.ofCharacteristicAddSubgroup`, `PaperLib.SkewLeftBrace.Subbrace.coset_add_eq_mul`, `PaperLib.SkewLeftBrace.Subbrace.isIdeal_iff_exists_ker`, `PaperLib.SkewLeftBrace.Subbrace.quotientOrderIso`.
- `PaperLib.SkewLeftBrace.Ideal`, `PaperLib.SkewLeftBrace.Ideal.closure`, `PaperLib.SkewLeftBrace.Ideal.coe_sup_add`, `PaperLib.SkewLeftBrace.Ideal.coe_sup_mul`, `PaperLib.SkewLeftBrace.Ideal.instIsModularLatticeIdeal`, `PaperLib.SkewLeftBrace.Ideal.isIdeal_map_of_characteristic`, `PaperLib.SkewLeftBrace.Ideal.mapOfCharacteristic`.
- `PaperLib.SkewLeftBrace.instSkewLeftBraceQuotient`, `PaperLib.SkewLeftBrace.Ideal.Quotient.mk`, `PaperLib.SkewLeftBrace.Ideal.Quotient.lift`, `PaperLib.SkewLeftBrace.Ideal.quotientMulEquiv`, `PaperLib.SkewLeftBraceHom.ker`, `PaperLib.SkewLeftBraceHom.range`, `PaperLib.SkewLeftBrace.Ideal.comap`, `PaperLib.SkewLeftBrace.Ideal.map`, `PaperLib.SkewLeftBraceHom.quotientKerEquivRange`, `PaperLib.SkewLeftBraceHom.quotientKerEquivOfSurjective`, `PaperLib.SkewLeftBrace.Subbrace.quotientInfEquivSupQuotient`, `PaperLib.SkewLeftBrace.Ideal.quotientInfEquivSupQuotient`, `PaperLib.SkewLeftBrace.Ideal.quotientQuotientEquivQuotient`, `PaperLib.SkewLeftBrace.Ideal.quotientOrderIso`.
- `PaperLib.SkewLeftBrace.Subbrace.index`, `PaperLib.SkewLeftBrace.Subbrace.addIndex_eq_index`, `PaperLib.SkewLeftBrace.Subbrace.IsPiSubbrace`, `PaperLib.SkewLeftBrace.Subbrace.IsHallPiSubbrace`, `PaperLib.SkewLeftBrace.Subbrace.IsSylowSubbrace`, `PaperLib.SkewLeftBrace.Ideal.IsPiIdeal`, `PaperLib.SkewLeftBrace.Ideal.IsHallPiIdeal`.
- `PaperLib.SkewLeftBrace.exists_nontrivial_subbrace_not_leftIdeal`, `PaperLib.SkewLeftBrace.exists_nontrivial_strongLeftIdeal_not_ideal`, `PaperLib.SkewLeftBrace.exists_nontrivial_leftIdeal_not_strongLeftIdeal`, `PaperLib.SkewLeftBrace.exists_nontrivial_ideal_hallPiIdeal`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*; [Jespers, Kubat, Van Antwerpen & Vendramin 2019](https://doi.org/10.1007/s00208-019-01909-1), *Factorizations of skew braces*


### Trifactorized Semidirect Product and Hall/Sylow Subbrace Existence for Skew Left Braces

`PaperLib.Algebra.SkewBrace.Trifactorized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/Trifactorized.lean) · 65 public theorems · 15 definitions · 1,078 lines

This module develops the associated semidirect product $G_B = (B, +) \rtimes_\lambda (B, \cdot)$ of a skew left brace $B$, its canonical trifactorization $G_B = K C = D C = K D$, the group-commutator dictionary translating star products and additive commutators into commutators in $G_B$, the subbrace correspondence for subgroups of $G_B$, and the resulting existence theorems for Hall $\pi$-subbraces and Sylow $p$-subbraces.

**Main declarations**

- `SkewLeftBrace.lambdaMulAut`, `SkewLeftBrace.SemidirectGroup`, `SkewLeftBrace.SemidirectGroup.inl`, `SkewLeftBrace.SemidirectGroup.inr`, `SkewLeftBrace.SemidirectGroup.diagHom`, `SkewLeftBrace.SemidirectGroup.rightHom`: the $\lambda$-action homomorphism into `MulAut (Multiplicative A)`, the associated semidirect product $G_A = (A, +) \rtimes_\lambda (A, \cdot)$, and its canonical embeddings and projection.
- `SkewLeftBrace.SemidirectGroup.kerSubgroup`, `SkewLeftBrace.SemidirectGroup.compSubgroup`, `SkewLeftBrace.SemidirectGroup.diagSubgroup`, `SkewLeftBrace.SemidirectGroup.kerEquiv`, `SkewLeftBrace.SemidirectGroup.compEquiv`, `SkewLeftBrace.SemidirectGroup.diagEquiv`, `SkewLeftBrace.SemidirectGroup.quotientKerEquiv`, `SkewLeftBrace.SemidirectGroup.disjoint_kerSubgroup_compSubgroup`, `SkewLeftBrace.SemidirectGroup.disjoint_diagSubgroup_compSubgroup`, `SkewLeftBrace.SemidirectGroup.disjoint_kerSubgroup_diagSubgroup`, `SkewLeftBrace.SemidirectGroup.isComplement'_kerSubgroup_compSubgroup`, `SkewLeftBrace.SemidirectGroup.isComplement'_diagSubgroup_compSubgroup`, `SkewLeftBrace.SemidirectGroup.isComplement'_kerSubgroup_diagSubgroup`, `SkewLeftBrace.SemidirectGroup.isFactorization_kerSubgroup_compSubgroup`, `SkewLeftBrace.SemidirectGroup.isFactorization_diagSubgroup_compSubgroup`, `SkewLeftBrace.SemidirectGroup.isFactorization_compSubgroup_diagSubgroup`, `SkewLeftBrace.SemidirectGroup.isFactorization_kerSubgroup_diagSubgroup`, `SkewLeftBrace.SemidirectGroup.natCard_eq`, `SkewLeftBrace.SemidirectGroup.natCard_kerSubgroup`, `SkewLeftBrace.SemidirectGroup.natCard_compSubgroup`, `SkewLeftBrace.SemidirectGroup.natCard_diagSubgroup`: canonical subgroups $K, C, D$, pairwise trivial intersections, trifactorization $G_A = K C = D C = C D = K D$, and cardinalities.
- `SkewLeftBrace.SemidirectGroup.commutator_inr_inl`, `SkewLeftBrace.SemidirectGroup.commutator_inl_inl`, `SkewLeftBrace.SemidirectGroup.commutator_map_inr_map_inl`, `SkewLeftBrace.SemidirectGroup.commutator_map_inl_map_inl`, `SkewLeftBrace.SemidirectGroup.starSubgroup_map_inl_eq_commutator`, `SkewLeftBrace.SemidirectGroup.addCommutator_map_inl_eq_commutator`: the commutator dictionary relating star products and additive commutators to group commutators in $G_A$.
- `SkewLeftBrace.SemidirectGroup.subbraceProdSubgroup`, `SkewLeftBrace.SemidirectGroup.isSubgroup_prod_iff_exists_subbrace`, `SkewLeftBrace.SemidirectGroup.subbraceOfFactorized`, `SkewLeftBrace.SemidirectGroup.subbraceOfCardEq`: subbrace correspondence in $G_A$.
- `SkewLeftBrace.SemidirectGroup.isSolvable_of_isSolvable`, `SkewLeftBrace.exists_isHallPiSubbrace_of_satisfiesPiSylow`, `SkewLeftBrace.exists_isHallPiSubbrace_of_isSolvable`, `SkewLeftBrace.exists_isSylowSubbrace`: solvability of $G_A$ and existence of Hall $\pi$-subbraces and Sylow $p$-subbraces.
- `SkewLeftBrace.SemidirectGroup.zmod4LeftBrace_trifactorization_witness`, `SkewLeftBrace.SemidirectGroup.sym3_sylowSubbrace_witness`: domain-authentic `[Nontrivial]` witnesses.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*; [Jespers, Kubat, Van Antwerpen & Vendramin 2019](https://doi.org/10.1007/s00208-019-01909-1), *Factorizations of skew braces*


### Two-Sided Skew Braces, Inner Conjugation Automorphisms, and Jacobson Radical Nilpotency

`PaperLib.Algebra.SkewBrace.TwoSided` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/SkewBrace/TwoSided.lean) · 44 public theorems · 6 definitions · 716 lines

This module develops **two-sided skew braces** (`SkewLeftBrace.IsTwoSided`)—skew left braces $(A, +, \cdot)$ satisfying the right skew distributivity law $(a + b) \cdot c = a \cdot c - c + b \cdot c$ alongside left skew distributivity—together with their inner multiplicative conjugation automorphisms, ideal promotion for characteristic additive subgroups, closure properties, Jacobson radical ring identities and lateral nilpotency when $(A, +)$ is abelian and finite, and a concrete $8$-element separation witness on $\mathbb{Z}/8\mathbb{Z}$.

**Main declarations**

- `SkewLeftBrace.IsTwoSided`, `SkewLeftBrace.isTwoSided_iff`, `SkewLeftBrace.add_mul`, `SkewLeftBrace.neg_mul`, `SkewLeftBrace.sub_mul`, `SkewLeftBrace.conj_add`: two-sided skew brace typeclass and right-side distributivity and multiplicative conjugation identities.
- `SkewLeftBrace.conjEquiv`, `SkewLeftBrace.Subbrace.isIdeal_ofCharacteristicAddSubgroup`, `SkewLeftBrace.Ideal.ofCharacteristicAddSubgroup`: inner multiplicative conjugation as a skew left brace automorphism $x \mapsto a \cdot x \cdot a^{-1}$, and promotion of characteristic subgroups of $(A, +)$ to two-sided ideals.
- `SkewLeftBrace.IsTrivial.isTwoSided`, `SkewLeftBrace.IsAlmostTrivial.isTwoSided`, `SkewLeftBrace.IsTwoSided.of_surjective`, `SkewLeftBrace.instIsTwoSidedQuotient`, `SkewLeftBrace.isTwoSided_congr`, `SkewLeftBrace.instIsTwoSidedSubtype`, `SkewLeftBrace.instIsTwoSidedIdealSubtype`, `SkewLeftBrace.instIsTwoSidedOpposite`, `SkewLeftBrace.instIsTwoSidedProd`: closure of two-sided skew braces under triviality, almost triviality, surjective homomorphisms, quotients, isomorphisms, subbraces, ideals, opposite skew left braces, and binary direct products.
- `SkewLeftBrace.star_add_of_addComm`, `SkewLeftBrace.add_star_of_addComm`, `SkewLeftBrace.star_neg_right_of_addComm`, `SkewLeftBrace.star_neg_left_of_addComm`, `SkewLeftBrace.star_assoc_of_addComm`, `SkewLeftBrace.add_inv_add_star_inv_of_addComm`, `SkewLeftBrace.starSubgroup_assoc_of_addComm`, `SkewLeftBrace.leftSeries_univ_eq_rightSeries_univ_of_addComm`, `SkewLeftBrace.isRightNilpotent_of_isTwoSided_of_addComm`, `SkewLeftBrace.isLeftNilpotent_of_isTwoSided_of_addComm`, `SkewLeftBrace.squareIdeal_lt_top_of_isTwoSided_of_addComm`: Jacobson radical ring identities and right/left nilpotency of finite additively commutative two-sided skew braces.
- `ZMod8TwoSidedBrace`, `ZMod8TwoSidedBrace.instSkewLeftBrace`, `ZMod8TwoSidedBrace.instIsTwoSided`, `ZMod8TwoSidedBrace.not_isTrivial`, `ZMod8TwoSidedBrace.not_isAlmostTrivial`, `ZMod8TwoSidedBrace.star_star_one_ne_zero`, `SkewLeftBrace.exists_nontrivial_isTwoSided_not_isTrivial_not_isAlmostTrivial`: concrete two-sided brace of order $8$ with $a \cdot b = a + b + 2 a b$ separating `IsTwoSided` from both `IsTrivial` and `IsAlmostTrivial` with nilpotency index $3$.

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Nasybullov 2019](https://doi.org/10.1016/j.jalgebra.2019.05.005), *Connections between properties of the additive and the multiplicative groups of a two-sided skew brace*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*


