# Binary Quadratic Form

Area `PaperLib.NumberTheory.BinaryQuadraticForm` of DeepMind's PaperLib: 15 modules, 492 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Ambiguous` | 17 | Ambiguous Reduced Binary Quadratic Forms and Elementary-2 Form Class Groups |
| `BhargavaCube/Action` | 37 | Slice Forms, Cayley's Hyperdeterminant, and the `SL(2, R)³` Action on Bhargava Cubes |
| `BhargavaCube/CubeLaw` | 7 | Reduction of Primitive Integral Bhargava Cubes and Bhargava's Cube Law |
| `BhargavaCube/Defs` | 48 | Bhargava Cubes, Matrix-Pair Binary Quadratic Forms, and Coordinate Contractions |
| `Cornacchia/Euclidean` | 11 | Cornacchia's Truncated Euclidean Algorithm for $x^2 + d y^2 = m$ |
| `Cornacchia/GaussReduction` | 36 | Constructive Gauss Reduction and Principal-Form Primitive Representations |
| `Cornacchia/Modified` | 1 | Modified Cornacchia Equation $u^2 + D v^2 = 4 m$ |
| `IndefiniteCycles` | 45 | Cycles of Gauss Reduced Indefinite Binary Quadratic Forms and Narrow Class Bijections |
| `IndefiniteOrbits` | 74 | Norm-One Automorphs and Fundamental-Domain Orbit Bounds for Indefinite Binary Quadratic Forms |
| `KroneckerHurwitz` | 31 | The Kronecker--Hurwitz Class Number Relation |
| `Loeschian` | 34 | Löschian Numbers and Binary Quadratic Representations of Discriminant $-3$ |
| `OrderNorm/ClassNumberBound` | 10 | Unconditional $O_\varepsilon(n^{1/2 + \varepsilon})$ Order Class Number Bounds and Benchmarks |
| `OrderNorm/Defs` | 22 | Order Norm Forms, Completing the Square, and Ideal Norms |
| `OrderNorm/Representation` | 15 | Cox Norm-Form Representation Theorem and Constructive Coordinate Extraction |
| `Polarization` | 104 | Characteristic-Free Polarization, Module Equivalences, and Matrix Actions |

### Ambiguous Reduced Binary Quadratic Forms and Elementary-2 Form Class Groups

`PaperLib.NumberTheory.BinaryQuadraticForm.Ambiguous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/Ambiguous.lean) · 17 public theorems · 0 definitions · 402 lines

This module formalizes the characterization of ambiguous (order dividing `2`) primitive reduced binary quadratic forms of negative discriminant (Cox, Lemma 3.10) and the resulting classification of Picard groups and imaginary quadratic class groups that are elementary abelian `2`-groups.

**Main declarations**

- `BinaryQuadraticForm.isReducedForm_reflected_of_ne`: if `f` is reduced with `f.b ≠ 0`, `f.a ≠ f.b`, and `f.a ≠ f.c`, then `f.reflected` is reduced and `f.reflected ≠ f`.
- `BinaryQuadraticForm.exists_smul_reflected_iff_of_isReducedForm`: for reduced `f ∈ posDef n`, `f` is `SL(2, ℤ)`-equivalent to `f.reflected` iff `f.b = 0 ∨ f.a = f.b ∨ f.a = f.c`.
- `BinaryQuadraticForm.picClass_sq_eq_one_iff_of_mem_primitiveReducedForms`, `BinaryQuadraticForm.orderOf_picClass_le_two_iff_of_mem_primitiveReducedForms`, `BinaryQuadraticForm.posDefProperClassToPic_sq_eq_one_iff_of_mem_primitiveReducedForms`, `BinaryQuadraticForm.orderOf_posDefProperClassToPic_le_two_iff_of_mem_primitiveReducedForms`: Cox's criterion characterizing order-`≤ 2` Picard classes of primitive reduced forms.
- `BinaryQuadraticForm.forall_pic_sq_eq_one_iff_forall_mem_primitiveReducedForms`, `BinaryQuadraticForm.forall_orderOf_pic_le_two_iff_forall_mem_primitiveReducedForms`: elementary-`2` criterion for `Pic(O_{-n})` in terms of `primitiveReducedForms n`.
- `BinaryQuadraticForm.nonempty_mulEquiv_multiplicative_fin_zmod_two_of_sq_eq_one`, `BinaryQuadraticForm.nonempty_addEquiv_fin_zmod_two_of_sq_eq_one`: structure theorem for finite commutative groups of exponent dividing `2` and cardinality `2 ^ k`.
- `BinaryQuadraticForm.nonempty_pic_mulEquiv_fin_zmod_two_of_forall_mem_primitiveReducedForms`, `BinaryQuadraticForm.nonempty_pic_addEquiv_fin_zmod_two_of_forall_mem_primitiveReducedForms`: specialization to `Pic(O_{-n})` when all primitive reduced forms are ambiguous.
- `BinaryQuadraticForm.nonempty_classGroup_mulEquiv_pic_four_mul`, `nonempty_classGroup_mulEquiv_fin_zmod_two_of_forall_mem_primitiveReducedForms`: transfer to `ClassGroup (𝓞 (QuadraticAlgebra ℚ (-(D : ℚ)) 0))` for squarefree `D ≥ 1` with `D % 4 = 1 ∨ D % 4 = 2`, plus concrete witnesses at `D = 5`, `D = 6`, and `n = 23`.

**Literature-linked results**

- *theorem, close match* — Characterization of order-2 reduced forms, elementary-2 classification of Picard and imaginary quadratic class groups, and witnesses at discriminants -5, -6, and -23. (6 declarations; Cox 2013)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### Slice Forms, Cayley's Hyperdeterminant, and the `SL(2, R)³` Action on Bhargava Cubes

`PaperLib.NumberTheory.BinaryQuadraticForm.BhargavaCube.Action` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/BhargavaCube/Action.lean) · 37 public theorems · 6 definitions · 458 lines

This module attaches to every `2 × 2 × 2` Bhargava cube `A` over a commutative ring `R` its three slice binary quadratic forms `sliceForm d A` (`d ∈ {0, 1, 2}`), Cayley's homogeneous quartic `2 × 2 × 2` hyperdeterminant `hyperdet A`, the directional `SL(2, R)` actions `actDir`, and the triply symmetric `SL(2, R)³` distributive action on `BhargavaCube R`. It establishes that all three slice forms share discriminant `A.hyperdet`, proves equivariance under `Perm (Fin 3)` and `SL(2, R)³`, proves the universal characteristic-free bilinear evaluation identity, and constructs the canonical Dirichlet united cube `unitedCube a₁ a₂ B C` together with its slice forms and reflections.

**Main declarations**

- `TauCeti.BhargavaCube.sliceForm`, `hyperdet`, `actDir`, `instSMulSL2Prod`, `instMulActionSL2Prod`, `instDistribMulActionSL2Prod`, `instSMulCommClassSL2Prod`: coordinate slice forms, Cayley's hyperdeterminant, directional `SL(2, R)` actions, and the `R`-linear `SL(2, R)³` action on `BhargavaCube R`.
- `TauCeti.BhargavaCube.discrim_sliceForm_eq_hyperdet`, `discrim_sliceForm_eq_discrim_sliceForm`, `sliceForm_permAxes`, `hyperdet_permAxes`, `sliceForm_actDir_self`, `sliceForm_actDir_ne`, `sliceForm_smul`, `hyperdet_smul_sl2`: coincidence of slice discriminants with Cayley's hyperdeterminant and equivariance under `Perm (Fin 3)` and `SL(2, R)³`.
- `TauCeti.BhargavaCube.eval_sliceForm_zero_mul_one`, `eval_sliceForm_zero_mul_one'`: universal characteristic-free bilinear evaluation identity `Q^{(0)}_A(u₀, u₁) Q^{(1)}_A(v₀, v₁) = Q^{(2)}_A(w₁, -w₀) = Q^{(2)}_A(-w₁, w₀)`.
- `TauCeti.BhargavaCube.unitedCube`, `sliceForm_zero_unitedCube`, `sliceForm_one_unitedCube`, `sliceForm_two_unitedCube`, `reflected_sliceForm_one_unitedCube`, `reflected_sliceForm_two_unitedCube`, `hyperdet_unitedCube`: canonical Dirichlet united cube over any commutative ring and its slice forms.

**Literature-linked results**

- *theorem, close match* — SL(2, R)^3 invariance of Cayley's hyperdeterminant and slice-form evaluations on Dirichlet united cubes. (5 declarations; Bhargava 2004)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Bhargava 2004](https://doi.org/10.4007/annals.2004.159.217), *Higher composition laws I: A new view on Gauss composition, and quadratic generalizations*


### Reduction of Primitive Integral Bhargava Cubes and Bhargava's Cube Law

`PaperLib.NumberTheory.BinaryQuadraticForm.BhargavaCube.CubeLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/BhargavaCube/CubeLaw.lean) · 7 public theorems · 0 definitions · 432 lines

This module proves that positive definiteness of two slice forms of an integral `2 × 2 × 2` Bhargava cube forces positive definiteness of the third (`sliceForm_two_mem_posDef`), reduces any integral positive definite Bhargava cube with a primitive slice form under `SL(2, ℤ)³` to a canonical Dirichlet united cube via `SL(2, ℤ)` Smith normal form (`exists_smul_eq_unitedCube`), establishes both soundness and strong representative-level completeness of Bhargava's cube law `[Q^{(0)}_A] * [Q^{(1)}_A] * [Q^{(2)}_A] = 1` in `PosDefProperClass D`, and provides concrete nontrivial primitive and non-primitive integral cube witnesses.

**Main declarations**

- `TauCeti.BhargavaCube.sliceForm_two_mem_posDef`: automatic positive definiteness of the third slice form from the first two.
- `TauCeti.BhargavaCube.exists_smul_eq_unitedCube`: `SL(2, ℤ)³`-reduction of primitive positive definite integral cubes to canonical Dirichlet united shape `unitedCube a₁ a₂ B C`.
- `TauCeti.BhargavaCube.cube_law_mul_eq_one`, `TauCeti.BhargavaCube.exists_bhargavaCube_eq_sliceForm_of_mul_eq_one`, `TauCeti.BhargavaCube.exists_bhargavaCube_of_mul_eq_one`: soundness and completeness of Bhargava's cube law in the proper form class group `PosDefProperClass D`.
- `TauCeti.BhargavaCube.instFactModFourNegTwentyThree`, `TauCeti.BhargavaCube.unitedCube_twenty_three_witness`, `TauCeti.BhargavaCube.exists_coprime_entries_not_isPrimitive_sliceForm`: concrete nontrivial witness at discriminant `-23` and coprime-entries non-primitive cube witness at discriminant `-32`.

**Literature-linked results**

- *theorem, close match* — SL(2, Z)^3 reduction of primitive integral Bhargava cubes to united cubes and Bhargava's cube law asserting that the three slice form classes multiply to the identity. (5 declarations; Bhargava 2004)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Bhargava 2004](https://doi.org/10.4007/annals.2004.159.217), *Higher composition laws I: A new view on Gauss composition, and quadratic generalizations*


### Bhargava Cubes, Matrix-Pair Binary Quadratic Forms, and Coordinate Contractions

`PaperLib.NumberTheory.BinaryQuadraticForm.BhargavaCube.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/BhargavaCube/Defs.lean) · 48 public theorems · 9 definitions · 450 lines

This module introduces the negative-determinant binary quadratic form `Q_{U, V}(x, y) = -det(x • U + y • V)` attached to an ordered pair `(U, V)` of `2 × 2` matrices over a commutative ring `R`, together with the `R`-module `TauCeti.BhargavaCube R` of `2 × 2 × 2` Bhargava cubes, coordinate slicings `slicePair`, axis permutations `permAxes`, entrywise ring-homomorphism functoriality `map`, and bilinear index contraction `contract01`.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.ofMatrixPair`, `eval_ofMatrixPair`, `ofMatrixPair_transpose`, `ofMatrixPair_map`, `ofMatrixPair_mul_left`, `ofMatrixPair_mul_right`, `ofMatrixPair_mul_left_sl2`, `ofMatrixPair_mul_right_sl2`, `ofMatrixPair_adjugate`: negative-determinant binary quadratic form of a `2 × 2` matrix pair, determinant evaluation, and transformation laws under transposition, ring homomorphisms, and `SL(2, R)`.
- `TauCeti.BhargavaCube`, `BhargavaCube.equivFun`, `BhargavaCube.ofOctuple`, `BhargavaCube.slicePair`, `BhargavaCube.permAxes`: the `2 × 2 × 2` cube carrier, octuple constructor, coordinate slice pairs `(U^{(d)}_A, V^{(d)}_A)`, and axis permutations.
- `BhargavaCube.instAddCommMonoid`, `BhargavaCube.instAddCommGroup`, `BhargavaCube.addEquivFun`, `BhargavaCube.instModule`, `BhargavaCube.map`, `BhargavaCube.contract01`: entrywise `R`-module structure, base change along ring homomorphisms, and bilinear `(0, 1)`-contraction.

**Literature-linked results**

- *theorem, close match* — Evaluation, transpose invariance, functoriality, and bilinear contraction identities for Bhargava cubes and matrix-pair forms. (4 declarations; Bhargava 2004)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Bhargava 2004](https://doi.org/10.4007/annals.2004.159.217), *Higher composition laws I: A new view on Gauss composition, and quadratic generalizations*


### Cornacchia's Truncated Euclidean Algorithm for $x^2 + d y^2 = m$

`PaperLib.NumberTheory.BinaryQuadraticForm.Cornacchia.Euclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/Cornacchia/Euclidean.lean) · 11 public theorems · 1 definitions · 492 lines

This module develops Cornacchia's truncated Euclidean remainder `Nat.cornacchiaRem`, its continuant and Diophantus–Brahmagupta identities, and the complete characterization of primitive natural-number solutions to the classical Cornacchia equation $x^2 + d y^2 = m$ ($d \ge 1$, $m \ge 1$).

**Main declarations**

- `Nat.cornacchiaRem`, `Nat.cornacchiaRem_def`, `Nat.cornacchiaRem_of_le`, `Nat.cornacchiaRem_zero_right_of_lt`, `Nat.cornacchiaRem_of_lt_of_pos`, `Nat.cornacchiaRem_le`
- `Nat.exists_cornacchia_continuant`, `Nat.cornacchia_factor_dvd_gcd`, `Nat.rk_sq_add_mul_tk_sq_dvd`, `Nat.diophantus_brahmagupta_step`
- `Nat.cornacchiaRem_eq_of_sq_add_mul_sq`, `Nat.exists_coprime_sq_add_mul_sq_eq_iff`

**Literature-linked results**

- *theorem, close match* — Continuant divisibility, Diophantus-Brahmagupta step, and Cornacchia's characterization of primitive solutions to x^2 + d y^2 = m. (5 declarations; Cohen 1993)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Constructive Gauss Reduction and Principal-Form Primitive Representations

`PaperLib.NumberTheory.BinaryQuadraticForm.Cornacchia.GaussReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/Cornacchia/GaussReduction.lean) · 36 public theorems · 7 definitions · 559 lines

Flags: 1 formalization caveat

Every positive definite integral binary quadratic form $f = (a, b, c)$ of discriminant $-D < 0$ is $\mathrm{SL}_2(\mathbb{Z})$-equivalent to a unique reduced form (`TauCeti.IsReducedForm`). This module develops:

- constructive Gauss reduction (`gaussShiftExp`, `gaussStepMatrix`, `gaussStep`), strict lexicographic descent along `gaussComplexity` in $\mathbb{N} \times_{\mathrm{lex}} \mathbb{N} \times_{\mathrm{lex}} \mathbb{N}$, and the terminating reduction pair `gaussReducePair` (`gaussReduce`, `gaussReduceMatrix`);
- the form-reduction criterion for primitive representations $f_0(x, y) = m$ by the principal form `principalForm (-D)`, explicit coordinate extraction, and the class-number-one prime corollary (including specialization to `TauCeti.heegnerDiscriminants`).

**Main declarations**

- `TauCeti.BinaryQuadraticForm.gaussShiftExp`, `TauCeti.BinaryQuadraticForm.gaussStepMatrix`, `TauCeti.BinaryQuadraticForm.gaussStep`, `TauCeti.BinaryQuadraticForm.gaussComplexity`
- `TauCeti.BinaryQuadraticForm.gaussReducePair`, `TauCeti.BinaryQuadraticForm.gaussReduce`, `TauCeti.BinaryQuadraticForm.gaussReduceMatrix`, `TauCeti.BinaryQuadraticForm.exists_smul_eq_iff_gaussReduce_eq`
- `TauCeti.BinaryQuadraticForm.exists_isCoprime_eval_principalForm_eq_iff`, `TauCeti.BinaryQuadraticForm.isCoprime_and_eval_principalForm_of_gaussReduce_eq`, `TauCeti.BinaryQuadraticForm.exists_eval_principalForm_eq_prime_iff_of_card_eq_one`, `TauCeti.BinaryQuadraticForm.exists_eval_principalForm_eq_prime_iff_of_mem_heegnerDiscriminants`

**Literature-linked results**

- *theorem, close match* — Proper-equivalence completeness of constructive Gauss reduction and principal-form prime representation criteria for class-number-one discriminants. (5 declarations; Cox 2013)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Modified Cornacchia Equation $u^2 + D v^2 = 4 m$

`PaperLib.NumberTheory.BinaryQuadraticForm.Cornacchia.Modified` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/Cornacchia/Modified.lean) · 1 public theorems · 0 definitions · 446 lines

Building on the Euclidean continuant infrastructure of `PaperLib.NumberTheory.BinaryQuadraticForm.Cornacchia.Euclidean`, this module establishes Cornacchia's criterion for primitive solutions to the modified equation $u^2 + D v^2 = 4 m$ ($D \ge 7$, $-D \equiv 0 \text{ or } 1 \pmod{4}$, $m \ge 2$).

**Main declarations**

- `Nat.exists_sq_add_mul_sq_eq_four_mul_iff`

**Literature-linked results**

- *theorem, close match* — Modified Cornacchia criterion for u^2 + D v^2 = 4m and concrete algorithmic verification witnesses. (2 declarations; Cohen 1993)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Cycles of Gauss Reduced Indefinite Binary Quadratic Forms and Narrow Class Bijections

`PaperLib.NumberTheory.BinaryQuadraticForm.IndefiniteCycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/IndefiniteCycles.lean) · 45 public theorems · 10 definitions · 1,431 lines

An integral binary quadratic form $f(x, y) = a x^2 + b x y + c y^2$ of positive nonsquare discriminant $D = b^2 - 4 a c$ has two irrational real roots $\xi(f) = (-b + \sqrt{D}) / (2 a)$ (`firstRoot`) and $\eta(f) = (-b - \sqrt{D}) / (2 a)$ (`secondRoot`). Under the proper left action $(f \mapsto f \circ \gamma^{-1})$ of $\mathrm{SL}_2(\mathbb{Z})$, both roots transform covariantly by fractional linear transformations (`firstRoot_smul`, `secondRoot_smul`), and $f$ is Gauss reduced (`IsGaussReduced`) if and only if $|\xi(f)| < 1 < |\eta(f)|$ and $\xi(f) \eta(f) < 0$ (`isGaussReduced_iff_roots`).

**Main declarations**

- `TauCeti.BinaryQuadraticForm.firstRoot`, `TauCeti.BinaryQuadraticForm.secondRoot`, `TauCeti.BinaryQuadraticForm.isGaussReduced_iff_roots`, `TauCeti.BinaryQuadraticForm.firstRoot_smul`, `TauCeti.BinaryQuadraticForm.secondRoot_smul`.
- `TauCeti.BinaryQuadraticForm.sameCycle_reductionPerm_of_smul_eq`, `TauCeti.BinaryQuadraticForm.exists_smul_eq_iff_sameCycle_reductionPerm`.
- `TauCeti.BinaryQuadraticForm.primitiveGaussReducedForms`, `TauCeti.BinaryQuadraticForm.primitiveReductionPerm`, `TauCeti.BinaryQuadraticForm.primitiveGaussCycleSetoid`, `TauCeti.BinaryQuadraticForm.primitiveGaussCycleEquivProperClass`, `TauCeti.BinaryQuadraticForm.primitiveGaussCycleEquivNarrowPic`, `TauCeti.BinaryQuadraticForm.natCard_properClass_eq_of_cycles`, `TauCeti.BinaryQuadraticForm.natCard_narrowPic_eq_of_cycles`, `TauCeti.BinaryQuadraticForm.reductionStepExplicit`, `TauCeti.BinaryQuadraticForm.isPrimitiveGaussReducedBool`.

**Literature-linked results**

- *theorem, close match* — Root sign characterization of Gauss-reduced indefinite forms and explicit cycle/narrow-class-number computations at discriminants 5 and 12. (6 declarations; Buell 1989)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Norm-One Automorphs and Fundamental-Domain Orbit Bounds for Indefinite Binary Quadratic Forms

`PaperLib.NumberTheory.BinaryQuadraticForm.IndefiniteOrbits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/IndefiniteOrbits.lean) · 74 public theorems · 10 definitions · 1,454 lines

This module develops the norm-one automorph matrix action of the quadratic order of discriminant `Δ = f.discrim` on integral binary quadratic forms `f : BinaryQuadraticForm ℤ`, its bridge to `TauCeti.QuadraticOrder`, its real module and order embeddings, the integer-power `SL(2, ℤ)` orbit action `automorphZPow`, the fundamental-domain orbit-representative bound for indefinite representations `f.eval x y = m`, square completion, and the pure-integer squared-bound corollary for diagonal Pell equations `a * x ^ 2 - y ^ 2 = m`.

**Main declarations**

- `BinaryQuadraticForm.rowMulMat`, `BinaryQuadraticForm.rowMulMat_mul`: right row-vector action of `Matrix (Fin 2) (Fin 2) ℤ` on `ℤ × ℤ`.
- `BinaryQuadraticForm.automorphMatrix`, `BinaryQuadraticForm.det_automorphMatrix_of_emod_four_eq_zero`, `BinaryQuadraticForm.det_automorphMatrix_of_emod_four_eq_one`, `BinaryQuadraticForm.automorphMatrix_one_zero`, `BinaryQuadraticForm.automorphStep`, `BinaryQuadraticForm.eval_automorphStep`: the `2 × 2` integral automorph matrix representing multiplication by `u + v * ρ_Δ` on the form module, its determinant formulas, and evaluation scaling by `det`.
- `BinaryQuadraticForm.automorphOrderElem`, `BinaryQuadraticForm.norm_automorphOrderElem`, `BinaryQuadraticForm.algebraNorm_equivToSubalgebra_automorphOrderElem`, `BinaryQuadraticForm.automorphOrderElem_mem_unitary_iff`: identification of `(automorphMatrix f u v).det` with the quadratic and algebra norms in `TauCeti.QuadraticOrder`.
- `BinaryQuadraticForm.formEmbed`, `BinaryQuadraticForm.formEmbedConj`, `BinaryQuadraticForm.orderEmbed`, `BinaryQuadraticForm.orderEmbedConj`, `BinaryQuadraticForm.formEmbed_mul_formEmbedConj`, `BinaryQuadraticForm.formEmbed_sub_formEmbedConj`, `BinaryQuadraticForm.formEmbed_automorphStep`, `BinaryQuadraticForm.formEmbedConj_automorphStep`, `BinaryQuadraticForm.orderEmbed_mul_orderEmbedConj`: real module and order embeddings and their multiplicative compatibility with `automorphStep`.
- `BinaryQuadraticForm.automorphSL`, `BinaryQuadraticForm.automorphZPow`, `BinaryQuadraticForm.eval_automorphZPow`, `BinaryQuadraticForm.formEmbed_automorphZPow`, `BinaryQuadraticForm.formEmbedConj_automorphZPow`: integer-power norm-one automorph orbit action preserving `f.eval` and scaling the embeddings by `τ ^ k` and `τ ^ (-k)`.
- `BinaryQuadraticForm.exists_orbit_rep_of_eval_eq`, `BinaryQuadraticForm.exists_orbit_rep_sq_bound_of_eval_eq`: existence of a fundamental-domain orbit representative `(x₀, y₀)` with `0 ≤ y₀` satisfying both the exact real bound and the pure-integer trace-squared bound.
- `BinaryQuadraticForm.four_mul_a_mul_eval_eq_sq_sub`, `BinaryQuadraticForm.eval_eq_iff_sq_eq_of_ne_zero`: exact square-completion identities.
- `BinaryQuadraticForm.exists_diag_pell_orbit_rep`: diagonal Pell orbit-representative theorem for `a * x ^ 2 - y ^ 2 = m`, supplying both `2 * y₀ ^ 2 ≤ m * (u - 1)` (for `m > 0`), `2 * y₀ ^ 2 ≤ (-m) * (u + 1)` (for `m < 0`), and the real bounds.

**Literature-linked results**

- *theorem, close match* — Fundamental-domain orbit representative bounds under Pell automorph actions and discriminant-5 unit determinant checks. (3 declarations; Buell 1989)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### The Kronecker--Hurwitz Class Number Relation

`PaperLib.NumberTheory.BinaryQuadraticForm.KroneckerHurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/KroneckerHurwitz.lean) · 31 public theorems · 6 definitions · 690 lines

This module establishes the classical Kronecker--Hurwitz class number relation and its arithmetic consequences for `TauCeti.hurwitzClassNumber` via a purely algebraic comparison on the projective determinant-`n` matrix module `TauCeti.TraceFormulaMatrixModule`.

**Main declarations**

- `TauCeti.hurwitzTraceSum`: the full Kronecker--Hurwitz trace sum `∑_{t ∈ [-4n, 4n], t^2 ≤ 4n} H(4n - |t|^2)`.
- `TauCeti.hurwitzEllipticSum`: the strict elliptic Hurwitz sum `∑_{t ∈ [-4n, 4n], t^2 < 4n} H(4n - |t|^2)`.
- `TauCeti.hurwitzTraceSum_eq_sum_Icc_sqrt`, `TauCeti.hurwitzEllipticSum_eq_sum_Icc_sqrt`: equivalence of the filtered trace windows with the integer square-root intervals `[-⌊√(4n)⌋, ⌊√(4n)⌋]` and `[-⌊√(4n - 1)⌋, ⌊√(4n - 1)⌋]`.
- `TauCeti.hurwitzTraceSum_eq_two_mul_sigma_sub_sum_min`, `TauCeti.sum_min_add_sum_max_divisorsAntidiagonal`, `TauCeti.hurwitzTraceSum_eq_sum_max_divisorsAntidiagonal`: the Kronecker--Hurwitz class number identities in divisor-minimum and divisor-maximum form.
- `TauCeti.sigma_le_hurwitzTraceSum`, `TauCeti.hurwitzTraceSum_le_two_mul_sigma_sub_one`, `TauCeti.hurwitzTraceSum_pos`: sharp divisor-sum bounds and positivity of `hurwitzTraceSum n`.
- `TauCeti.hurwitzEllipticSum_eq_hurwitzTraceSum_add`, `TauCeti.hurwitzEllipticSum_of_isSquare`, `TauCeti.hurwitzEllipticSum_of_not_isSquare`, `TauCeti.one_le_hurwitzEllipticSum`, `TauCeti.hurwitzEllipticSum_pos`: boundary-square separation `+ (1/6) 1_□(n)` and strict positivity of `hurwitzEllipticSum n`.
- `TauCeti.hurwitzTraceSum_prime`, `TauCeti.hurwitzEllipticSum_prime`: prime specialization `= 2 p`.
- `TauCeti.hurwitzEllipticSum_eq_sum_card_primitiveReducedForms`, `TauCeti.sum_sum_card_primitiveReducedForms_eq_sum_max_add`: expansion of the strict elliptic Hurwitz sum in primitive reduced form counts `#(primitiveReducedForms (D / g^2))`.

**Literature-linked results**

- *theorem, close match* — Kronecker-Hurwitz class number identity expressing the weighted sum of Hurwitz class numbers via divisor sums. (4 declarations; Eichler & Zagier 1985)

**Sources**: [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Löschian Numbers and Binary Quadratic Representations of Discriminant $-3$

`PaperLib.NumberTheory.BinaryQuadraticForm.Loeschian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/Loeschian.lean) · 34 public theorems · 3 definitions · 410 lines

Flags: states conjecture(s)

This module develops the elementary arithmetic and asymptotic gap theory of **Löschian numbers** $\mathscr{L} = \{p^2 + p q + q^2 \mid p, q \in \mathbb{N}\}$. These are the norms of Eisenstein integers $\mathbb{Z}[\omega]$ and equivalently the non-negative integers represented by the principal positive-definite binary quadratic form $x^2 + x y + y^2$ of discriminant $-3$.

**Main declarations**

- `Nat.IsLoeschian`, `Nat.loeschianSet`: predicate and set of natural numbers of the form $p^2 + p q + q^2$ with $p, q \in \mathbb{N}$.
- `Nat.isLoeschian_iff_exists_int`, `Nat.isLoeschian_iff_exists_eval_one_one_one`, `Nat.isLoeschian_iff_exists_eval_principalForm_neg_three`: equivalence between non-negative representations $p^2 + p q + q^2 = n$ ($p, q \in \mathbb{N}$), integral representations $x^2 + x y + y^2 = n$ ($x, y \in \mathbb{Z}$), and representations by `TauCeti.BinaryQuadraticForm.principalForm (-3)`.
- `Nat.isLoeschian_iff_sq_add_three_mul_sq`: equivalence with representations of the form $p^2 + 3 q^2 = n$ with $p, q \in \mathbb{N}$.
- `Nat.IsLoeschian.mul`, `Nat.mul_mem_loeschianSet`: closure of Löschian numbers under multiplication via the Brahmagupta–Eisenstein norm identity.
- `Nat.not_isLoeschian_of_mod_three_eq_two`: congruence obstruction $n \equiv 2 \pmod{3} \Rightarrow n \notin \mathscr{L}$.
- `Nat.exists_loeschian_in_Ioo`: Bambah–Chowla–Shiu short-interval theorem showing that for every real $t \ge 1$, the open interval $(t, t + 2 \sqrt{6} \, t^{1/4} + 3)$ contains a Löschian number.
- `Nat.LoeschianLogGapConjecture`: open conjecture asserting that consecutive gaps between Löschian numbers below $n$ are bounded by $O(\log n)$.

**Literature-linked results**

- *conjecture, exact match* — Open asymptotic logarithmic gap conjecture for consecutive Loschian numbers. (1 declaration; Guy 1981)
- *theorem, close match* — Equivalence with discriminant -3 principal form representations, multiplicative closure, mod-3 obstruction, and unconditional gap existence. (5 declarations; Cox 2013)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Guy 1981](https://doi.org/10.1007/978-1-4757-1738-9), *Unsolved Problems in Number Theory*


### Unconditional $O_\varepsilon(n^{1/2 + \varepsilon})$ Order Class Number Bounds and Benchmarks

`PaperLib.NumberTheory.BinaryQuadraticForm.OrderNorm.ClassNumberBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/OrderNorm/ClassNumberBound.lean) · 10 public theorems · 2 definitions · 429 lines

This module establishes the unconditional elementary upper bound $\#\mathrm{Pic}(\mathcal{O}_{-n}) = \#\mathrm{primitiveReducedForms}(n) \le \mathrm{orderClassNumberBoundConst}(\varepsilon)\, n^{1/2 + \varepsilon}$ in Lean with standard axioms (and zero megatheorems), together with concrete non-vacuity benchmarks at discriminants $-20$ (`orderNorm_witness_twenty`) and $-12$ (`orderNorm_witness_twelve`).

**Main declarations**

- `TauCeti.card_reducedForms_le_sum_card_divisors`, `TauCeti.orderClassNumberBoundConst`, `TauCeti.orderClassNumberBoundConst_def`, `TauCeti.orderClassNumberBoundConst_pos`, `TauCeti.card_reducedForms_le_orderClassNumberBoundConst_mul_rpow`, `TauCeti.card_primitiveReducedForms_le_orderClassNumberBoundConst_mul_rpow`, `TauCeti.exists_pos_card_primitiveReducedForms_le_rpow`
- `TauCeti.BinaryQuadraticForm.nat_card_pic_le_orderClassNumberBoundConst_mul_rpow`, `TauCeti.BinaryQuadraticForm.exists_pos_nat_card_pic_le_rpow`
- `TauCeti.BinaryQuadraticForm.nonPrincipalFormTwenty`, `TauCeti.BinaryQuadraticForm.orderNorm_witness_twenty`, `TauCeti.BinaryQuadraticForm.orderNorm_witness_twelve`

**Literature-linked results**

- *theorem, close match* — Elementary divisor-sum and O_epsilon(n^{1/2 + epsilon}) upper bounds on the number of primitive reduced forms and Picard group cardinality of imaginary quadratic orders. (4 declarations; Cox 2013)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Order Norm Forms, Completing the Square, and Ideal Norms

`PaperLib.NumberTheory.BinaryQuadraticForm.OrderNorm.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/OrderNorm/Defs.lean) · 22 public theorems · 2 definitions · 467 lines

This module provides the foundational algebraic and quadratic-order norm-form layer for `PaperLib.NumberTheory.BinaryQuadraticForm.OrderNorm` under standard Lean axioms:

- characteristic-free completing-the-square identities, inverse recovery, homogeneous scaling, and automatic primitivity of representations on squarefree targets;
- the rational oriented norm form `basisNormForm α β` on $\mathbb{Q}(\sqrt{D})$, its evaluation and unimodular $\mathrm{SL}_2(\mathbb{Z})$ transformation laws, and its agreement with $a \cdot f_{\mathbb{Q}}$ on canonical form generators;
- the absolute norm `absNormIntegralIdeal` ($[\mathcal{O}_D : I]$) of integral ideals of $\mathcal{O}_D$, its $k^2$-scaling under principal integer multiplication $k I$, and the integrality criterion for invertible fractional ideals.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.four_mul_a_mul_eval`, `TauCeti.BinaryQuadraticForm.four_mul_a_mul_eval_of_discrim_eq_neg`, `TauCeti.BinaryQuadraticForm.eval_mul_args`, `TauCeti.BinaryQuadraticForm.eval_completed_square_inv`, `TauCeti.BinaryQuadraticForm.exists_eval_eq_iff_exists_sq_add_mul_sq`, `TauCeti.BinaryQuadraticForm.isCoprime_of_eval_eq_of_squarefree`, `TauCeti.BinaryQuadraticForm.exists_eval_eq_iff_exists_isCoprime_of_squarefree`
- `TauCeti.BinaryQuadraticForm.basisNormForm`, `TauCeti.BinaryQuadraticForm.basisNormForm_def`, `TauCeti.BinaryQuadraticForm.basisNormForm_a`, `TauCeti.BinaryQuadraticForm.basisNormForm_b`, `TauCeti.BinaryQuadraticForm.basisNormForm_c`, `TauCeti.BinaryQuadraticForm.eval_basisNormForm_eq_norm`, `TauCeti.BinaryQuadraticForm.norm_smul_add_smul_eq_eval_basisNormForm`, `TauCeti.BinaryQuadraticForm.discrim_basisNormForm`, `TauCeti.BinaryQuadraticForm.basisNormForm_mul_left`, `TauCeti.BinaryQuadraticForm.basisNormForm_zsmul_change`, `TauCeti.BinaryQuadraticForm.basisNormForm_idealGenerators`, `TauCeti.BinaryQuadraticForm.im_mul_star_idealGenerator`
- `TauCeti.QuadraticOrder.absNormIntegralIdeal`, `TauCeti.QuadraticOrder.absNormIntegralIdeal_def`, `TauCeti.QuadraticOrder.absNormIntegralIdeal_fractionalIdeal`, `TauCeti.QuadraticOrder.absNormIntegralIdeal_spanSingleton_natCast_mul`, `TauCeti.BinaryQuadraticForm.exists_nat_pos_invertibleFractionalIdeal_eq_of_le_one`

**Literature-linked results**

- *theorem, close match* — Completing-the-square identity, automatic primitivity on squarefree targets, and ideal-generator norm form identities. (4 declarations; Cox 2013)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Cox Norm-Form Representation Theorem and Constructive Coordinate Extraction

`PaperLib.NumberTheory.BinaryQuadraticForm.OrderNorm.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/OrderNorm/Representation.lean) · 15 public theorems · 3 definitions · 981 lines

This module proves Cox's Theorem 7.7 / Theorem 5.1 bridge under standard Lean axioms between invertible integral ideals of imaginary quadratic orders $\mathcal{O}_{-n} = \mathbb{Z}[(-n + \sqrt{-n})/2]$ inside $K = \mathbb{Q}(\sqrt{-n})$ and integer representations by primitive positive definite binary quadratic forms $f \in \mathrm{posDef}(n) \cap \mathrm{primitiveForms}(-n)$, together with constructive coordinate extraction from any $\mathbb{Z}$-spanning pair $(\alpha, \beta)$ via rational-axis reduction (`rationalAxisPair`), integer norm normalization (`intBasisNormForm`), and terminating Gauss reduction (`gaussReduceMatrix`).

**Main declarations**

- `TauCeti.BinaryQuadraticForm.intBasisNormForm`, `TauCeti.BinaryQuadraticForm.intBasisNormForm_def`, `TauCeti.BinaryQuadraticForm.intBasisNormForm_zero_zero`, `TauCeti.BinaryQuadraticForm.cox_intBasisNormForm_spec`, `TauCeti.BinaryQuadraticForm.intBasisNormForm_mem_posDef_inf_primitiveForms`, `TauCeti.BinaryQuadraticForm.posDefProperClassToPic_intBasisNormForm`, `TauCeti.BinaryQuadraticForm.posDefProperClass_intBasisNormForm_eq`
- `TauCeti.BinaryQuadraticForm.exists_isCoprime_eval_eq_iff_exists_integral_invertibleIdeal`, `TauCeti.BinaryQuadraticForm.exists_eval_eq_iff_exists_integral_invertibleIdeal`, `TauCeti.BinaryQuadraticForm.exists_eval_eq_iff_exists_integral_invertibleIdeal_of_squarefree`
- `TauCeti.BinaryQuadraticForm.rationalAxisPair`, `TauCeti.BinaryQuadraticForm.rationalAxisPair_def`, `TauCeti.BinaryQuadraticForm.rationalAxisPair_zero_left`, `TauCeti.BinaryQuadraticForm.extractReprCoords`, `TauCeti.BinaryQuadraticForm.extractReprCoords_def`, `TauCeti.BinaryQuadraticForm.extractReprCoords_zero`, `TauCeti.BinaryQuadraticForm.eval_extractReprCoords`, `TauCeti.BinaryQuadraticForm.isCoprime_extractReprCoords_of_squarefree`

**Literature-linked results**

- *theorem, close match* — Cox's representation theorem bridging proper form classes and invertible integral ideals, plus constructive coordinate recovery. (4 declarations; Cox 2013)

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Characteristic-Free Polarization, Module Equivalences, and Matrix Actions

`PaperLib.NumberTheory.BinaryQuadraticForm.Polarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BinaryQuadraticForm/Polarization.lean) · 104 public theorems · 18 definitions · 1,100 lines

This module develops characteristic-free polarization, canonical linear equivalences with quadratic forms and bivariate degree-`2` homogeneous polynomials, doubled Gram (Hessian) and half-Gram matrices, the covariant adjugate action of `M₂(R)`, untwisted and determinant-twisted actions of `GL₂(R)`, and improper (`GL₂(ℤ)`) equivalence on `TauCeti.BinaryQuadraticForm R`.

**Main declarations**

- `TauCeti.BinaryQuadraticForm.polarForm`, `TauCeti.BinaryQuadraticForm.polarFormLinearMap`, `TauCeti.BinaryQuadraticForm.polarForm_symm`, `TauCeti.BinaryQuadraticForm.polarFormLinearMap_injective_iff`: the characteristic-free symmetric polar bilinear form on `Fin 2 → R` and the exact `2`-torsion-free criterion for injectivity of `f ↦ B_f`, together with witnesses over `ZMod 2` and `ℤ`.
- `TauCeti.BinaryQuadraticForm.toQuadraticForm`, `TauCeti.BinaryQuadraticForm.ofQuadraticForm`, `TauCeti.BinaryQuadraticForm.quadraticFormLinearEquiv`: the characteristic-free `R`-linear isomorphism `BinaryQuadraticForm R ≃ₗ[R] QuadraticForm R (Fin 2 → R)` and polar laws.
- `TauCeti.BinaryQuadraticForm.hessianMatrix`, `TauCeti.BinaryQuadraticForm.halfGramMatrix`, `TauCeti.BinaryQuadraticForm.det_hessianMatrix`, `TauCeti.BinaryQuadraticForm.det_halfGramMatrix`: the symmetric doubled Gram matrix `!![2a, b; b, 2c]` of determinant `-f.discrim` and, when `2` is invertible, the half-Gram matrix `(⅟2) • f.hessianMatrix`.
- `TauCeti.BinaryQuadraticForm.toHomogeneousPoly`, `TauCeti.BinaryQuadraticForm.ofHomogeneousPoly`, `TauCeti.BinaryQuadraticForm.homogeneousPolyLinearEquiv`, `TauCeti.BinaryQuadraticForm.eval_toHomogeneousPoly`: the `R`-linear isomorphism `BinaryQuadraticForm R ≃ₗ[R] MvPolynomial.homogeneousSubmodule (Fin 2) R 2` and compatibility with polynomial evaluation.
- `TauCeti.BinaryQuadraticForm.adjAct`, `TauCeti.BinaryQuadraticForm.adjActLinearMap`, `TauCeti.BinaryQuadraticForm.hessianMatrix_adjAct`, `TauCeti.BinaryQuadraticForm.discrim_adjAct`, `TauCeti.BinaryQuadraticForm.adjAct_coe_specialLinearGroup`: the covariant left monoid action of `Matrix (Fin 2) (Fin 2) R` by adjugate precomposition, its Hessian congruence law, discriminant scaling by `(det M)²`, and specialization to `SL(2, R)`.
- `TauCeti.BinaryQuadraticForm.glUntwistedAct`, `TauCeti.BinaryQuadraticForm.glUntwistedLinearEquiv`, `TauCeti.BinaryQuadraticForm.glTwistedAct`, `TauCeti.BinaryQuadraticForm.glTwistedLinearEquiv`, `TauCeti.BinaryQuadraticForm.discrim_glTwistedAct`, `TauCeti.BinaryQuadraticForm.reflGL`: untwisted and `(det g)⁻¹`-twisted `GL (Fin 2) R` actions and action of `diag(1, -1)`.
- `TauCeti.BinaryQuadraticForm.IsImproperlyEquiv`, `TauCeti.BinaryQuadraticForm.isImproperlyEquiv_iff_orbit_or_reflected`: improper equivalence of integral binary quadratic forms under `GL (Fin 2) ℤ`, invariance of discriminant, content, primitivity, and positive definiteness, orbit decomposition into `SL(2, ℤ)`-orbits of `f` and `f.reflected`, and separating witnesses at discriminant `-23`.

**Literature-linked results**

- *theorem, close match* — Symmetry of polarization, preservation of primitivity under improper equivalence, and separation of proper from improper equivalence. (4 declarations; Buell 1989)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


