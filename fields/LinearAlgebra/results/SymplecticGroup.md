# Symplectic Group

Area `PaperLib.LinearAlgebra.SymplecticGroup` of DeepMind's PaperLib: 14 modules, 334 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryOrthogonal/Basic` | 39 | Binary Vectors, Parity, and Binary Orthogonal Groups over $\mathbb{F}_2$ |
| `BinaryOrthogonal/HouseholderGen` | 18 | Generation of Binary Orthogonal Groups by Householder Reflections |
| `BinaryOrthogonal/JordanWigner` | 18 | Jordan–Wigner Conjugation and Symplectic Embedding of $\mathrm{O}(2n, \mathbb{F}_2)$ |
| `BinaryOrthogonal/Orbits` | 5 | Quotient Action and Vector Orbits of Binary Orthogonal Groups |
| `BinaryOrthogonal/SymplecticQuotient` | 30 | Symplectic Quotient and Exact Order of Binary Orthogonal Groups |
| `Card` | 18 | Cardinality of Finite Symplectic Groups |
| `ElementaryTransvection` | 38 | Elementary Symplectic Transvections, Steinberg Relations, and the Split-Coordinate Bridge |
| `EuclideanGeneration` | 6 | Kopeiko's Euclidean Generation Lemma for Symplectic Groups |
| `FormPreserving` | 30 | Bilinear Form-Preserving Subgroups, Congruence Subgroups, and the Symplectic Bridge |
| `MinkowskiGcd` | 12 | Silverberg–Minkowski GCD Theorem for Finite Symplectic Groups |
| `PairOrbits` | 10 | Orbits of Finite Symplectic Groups on Vectors and Pairs over $\mathbb{F}_2$ |
| `PrimePowerCard` | 23 | Prime-Power and Chinese Remainder Cardinality of Symplectic Groups over `ZMod d` |
| `RelativeElementary` | 54 | Relative Elementary Symplectic Subgroups and Head-Tail Block Stabilization |
| `TransvectionGen` | 33 | Generation of Symplectic Groups by Symplectic Transvections |

### Binary Vectors, Parity, and Binary Orthogonal Groups over $\mathbb{F}_2$

`PaperLib.LinearAlgebra.SymplecticGroup.BinaryOrthogonal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/BinaryOrthogonal/Basic.lean) · 39 public theorems · 7 definitions · 376 lines

This module establishes the foundations for binary vector spaces $\mathbb{F}_2^N$ and binary orthogonal groups $\mathrm{O}(N, \mathbb{F}_2) = \mathrm{Matrix.orthogonalGroup}\;(\mathrm{Fin}\;N)\; (\mathrm{ZMod}\;2)$:

1. The all-ones vector $\mathbf{1}_N$, vector complementation $v^c = v + \mathbf{1}_N$, the parity functional $p(v) = v \cdot v = v \cdot \mathbf{1}_N$, and Hamming weight $\mathrm{wt}(v)$.
2. The even-parity hyperplane $E_N = \{v \in \mathbb{F}_2^N \mid p(v) = 0\}$ of dimension $N - 1$ and cardinality $2^{N-1}$, together with the odd-parity coset $\mathbb{F}_2^{N,-}$ of size $2^{N-1}$ for $N \ge 1$.
3. Matrix invariants of $\mathrm{O}(N, \mathbb{F}_2)$: every binary orthogonal matrix fixes $\mathbf{1}_N$, preserves parity, has transpose inverse, and embeds into $\mathrm{GL}_N(\mathbb{F}_2)$.

**Main declarations**

- `Matrix.SymplecticGroup.allOnes`, `Matrix.SymplecticGroup.vecComplement`, `Matrix.SymplecticGroup.parity`, `Matrix.SymplecticGroup.hammingWeight`: binary vectors, complementation, parity, and Hamming weight.
- `Matrix.SymplecticGroup.evenParitySubmodule`, `Matrix.SymplecticGroup.finrank_evenParitySubmodule`, `Matrix.SymplecticGroup.card_evenParitySubmodule`, `Matrix.SymplecticGroup.oddParitySet`, `Matrix.SymplecticGroup.natCard_oddParitySet`: parity subspaces and exact cardinalities.
- `Matrix.SymplecticGroup.mulVec_allOnes_eq_of_mem_orthogonalGroup`, `Matrix.SymplecticGroup.parity_mulVec_of_mem_orthogonalGroup`, `Matrix.SymplecticGroup.orthogonalGroup_inv_eq_transpose`, `Matrix.SymplecticGroup.orthogonalGroupToGL`, `Matrix.SymplecticGroup.orthogonalGroupToGL_injective`: invariants and general-linear embedding of $\mathrm{O}(N, \mathbb{F}_2)$.

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*


### Generation of Binary Orthogonal Groups by Householder Reflections

`PaperLib.LinearAlgebra.SymplecticGroup.BinaryOrthogonal.HouseholderGen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/BinaryOrthogonal/HouseholderGen.lean) · 18 public theorems · 2 definitions · 771 lines

This module develops binary Householder reflections $h_a = I_N + a a^{\mathsf{T}}$ over $\mathbb{F}_2$ and proves that even-parity reflections generate the binary orthogonal group $\mathrm{O}(N, \mathbb{F}_2)$:

1. Elementary properties of `householderBinMat a` and `householderBin a ha` in `Matrix.orthogonalGroup (Fin N) (ZMod 2)`: symmetry, involutivity, conjugation action, and action on vectors.
2. **Two-Householder transitivity**: any two vectors $v, w \in \mathbb{F}_2^N \setminus \{0, \mathbf{1}_N\}$ of equal parity are mapped to one another by a product of at most two commuting even-parity Householder reflections.
3. **Generation of $\mathrm{O}(N, \mathbb{F}_2)$**: even-parity Householder reflections generate $\mathrm{O}(N, \mathbb{F}_2)$ for all $N \in \mathbb{N}$, and in even dimension $N = 2n$ the reflections of Hamming weight $2$ or $4$ already generate $\mathrm{O}(2n, \mathbb{F}_2)$.
4. **Dimension-$2$ base-case witnesses**: for $N = 2$, excluding $a = \mathbf{1}_2$ leaves an empty generating set (`⊥ ≠ ⊤`), whereas $h_{\mathbf{1}_2} \ne 1$.

**Main declarations**

- `Matrix.SymplecticGroup.householderBinMat`, `Matrix.SymplecticGroup.householderBin`: rank-one binary Householder reflections on $\mathbb{F}_2^N$ and in $\mathrm{O}(N, \mathbb{F}_2)$.
- `Matrix.SymplecticGroup.exists_two_householderBin_mulVec_eq`: two-Householder transitivity on vectors of equal parity in $\mathbb{F}_2^N \setminus \{0, \mathbf{1}_N\}$.
- `Matrix.SymplecticGroup.closure_householderBin_eq_top`: generation of $\mathrm{O}(N, \mathbb{F}_2)$ by all even-parity binary Householder reflections.
- `Matrix.SymplecticGroup.closure_householderBin_weight_two_four_eq_top`: generation of $\mathrm{O}(2n, \mathbb{F}_2)$ by binary Householder reflections of Hamming weight $2$ or $4$.
- `Matrix.SymplecticGroup.allOnes_two_householderBin_ne_one`, `Matrix.SymplecticGroup.not_closure_householderBin_weight_two_four_ne_allOnes_two`: sharp dimension-$2$ witnesses showing necessity of the $a = \mathbf{1}_2$ reflection.

**Sources**: [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Jordan–Wigner Conjugation and Symplectic Embedding of $\mathrm{O}(2n, \mathbb{F}_2)$

`PaperLib.LinearAlgebra.SymplecticGroup.BinaryOrthogonal.JordanWigner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/BinaryOrthogonal/JordanWigner.lean) · 18 public theorems · 7 definitions · 428 lines

This module develops the strictly triangular and alternating matrices $\omega_L$, $\omega_U$, and $\omega_N = \omega_L + \omega_U = \mathbf{1}_N \mathbf{1}_N^{\mathsf{T}} + I_N$ over $\mathbb{F}_2$, the binary Jordan–Wigner conjugation matrix $W_{2n}$, and the canonical injective group homomorphism embedding $\mathrm{O}(2n, \mathbb{F}_2)$ into the binary symplectic group $\mathrm{Sp}_{2n}(\mathbb{F}_2)$:

1. Triangular decomposition $\omega_N = \omega_L + \omega_U$, symmetry, alternation ($v \cdot (\omega_N v) = 0$), rank-one decomposition $\omega_N = \mathbf{1}_N \mathbf{1}_N^{\mathsf{T}} + I_N$, involutivity $\omega_{2n}^2 = I_{2n}$ in even dimension, and invariance under $\mathrm{O}(N, \mathbb{F}_2)$.
2. The binary Jordan–Wigner matrix $W_{2n} = I_{2n} + B_{2n}$, where $B_{2n}$ has entries $1$ iff $\lfloor i / 2 \rfloor < \lfloor j / 2 \rfloor$, proving $W_{2n}^2 = I_{2n}$ and the normal-form conjugation identity $W_{2n}^{\mathsf{T}} \eta_{2n} W_{2n} = \omega_{2n}$ via the block-constant factorization $B_{2n}^2 = B_{2n}^{\mathsf{T}} B_{2n} = 0$.
3. The injective group homomorphism `Matrix.SymplecticGroup.orthogonalToSymplecticHom` sending $A \in \mathrm{O}(2n, \mathbb{F}_2)$ to the block-reindexed matrix $W_{2n} A W_{2n}$ in `Matrix.symplecticGroup (Fin n) (ZMod 2)`.

**Main declarations**

- `Matrix.SymplecticGroup.omegaLower`, `Matrix.SymplecticGroup.omegaUpper`, `Matrix.SymplecticGroup.omegaMat`: strictly triangular parts and alternating form $\omega_N$ over $\mathbb{F}_2$.
- `Matrix.SymplecticGroup.isSymm_omegaMat`, `Matrix.SymplecticGroup.dotProduct_omegaMat_mulVec_self`, `Matrix.SymplecticGroup.omegaMat_eq_vecMulVec_add_one`, `Matrix.SymplecticGroup.omegaMat_mul_self`, `Matrix.SymplecticGroup.transpose_mul_omegaMat_mul_of_mem_orthogonalGroup`: algebraic and invariance properties of $\omega_N$.
- `Matrix.SymplecticGroup.jordanWignerBin`, `Matrix.SymplecticGroup.jordanWignerBin_mul_self`, `Matrix.SymplecticGroup.jordanWignerBin_transpose_mul_blockHyperbolic_mul`: binary Jordan–Wigner involution conjugating `Matrix.blockHyperbolic (ZMod 2) n` to `omegaMat (2 * n)`.
- `Matrix.SymplecticGroup.mem_symplecticGroup_reindex_of_mem_orthogonalGroup`, `Matrix.SymplecticGroup.orthogonalToSymplecticHom`, `Matrix.SymplecticGroup.coe_orthogonalToSymplecticHom`, `Matrix.SymplecticGroup.orthogonalToSymplecticHom_injective`: injective embedding $\mathrm{O}(2n, \mathbb{F}_2) \hookrightarrow \mathrm{Sp}_{2n}(\mathbb{F}_2)$.

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Batista & Ortíz 2001](https://doi.org/10.1103/physrevlett.86.1082), *Generalized Jordan-Wigner Transformations*


### Quotient Action and Vector Orbits of Binary Orthogonal Groups

`PaperLib.LinearAlgebra.SymplecticGroup.BinaryOrthogonal.Orbits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/BinaryOrthogonal/Orbits.lean) · 5 public theorems · 5 definitions · 425 lines

This module classifies the quotient action of $\mathrm{O}(2n + 2, \mathbb{F}_2)$ on the symplectic reduction $E_{2n+2} / \langle \mathbf{1}_{2n+2} \rangle$ and the vector orbits of $\mathrm{O}(N, \mathbb{F}_2)$ on $\mathbb{F}_2^N$ under standard Lean axioms:

1. **Quotient action compatibility**: `Matrix.SymplecticGroup.evenParityQuotientSympEquiv` realizes the linear equivalence $E_{2n+2} / \langle \mathbf{1}_{2n+2} \rangle \simeq_{\mathbb{F}_2} \mathbb{F}_2^{2n}$, and `Matrix.SymplecticGroup.evenParityQuotientSympEquiv_mulVec` proves equivariance with respect to `Matrix.SymplecticGroup.orthogonalEvenQuotientHom`.
2. **Orbit classification**: `Matrix.SymplecticGroup.exists_mem_orthogonalGroup_mulVec_eq_iff` characterizes $\mathrm{O}(N, \mathbb{F}_2)$-orbits on $\mathbb{F}_2^N$ by the invariants $v = 0$, $v = \mathbf{1}_N$, and $\mathrm{parity}(v)$, and `Matrix.SymplecticGroup.natCard_orbits_orthogonalGroup_two_mul` proves that in even dimension $2n$ there are $1$ orbit for $n = 0$, $3$ orbits for $n = 1$, and $4$ orbits for $n \ge 2$.

**Main declarations**

- `Matrix.SymplecticGroup.evenParityQuotientSympEquiv`, `Matrix.SymplecticGroup.evenParityQuotientSympEquiv_mk`, `Matrix.SymplecticGroup.evenParityQuotientSympEquiv_mulVec`: linear equivalence and equivariant symplectic action on $E_{2n+2} / \langle \mathbf{1}_{2n+2} \rangle$.
- `Matrix.SymplecticGroup.orthogonalGroup_smul_eq_mulVec`, `Matrix.SymplecticGroup.exists_mem_orthogonalGroup_mulVec_eq_iff`, `Matrix.SymplecticGroup.natCard_orbits_orthogonalGroup_two_mul`: orbit invariants and exact orbit counts for $\mathrm{O}(2n, \mathbb{F}_2)$ on $\mathbb{F}_2^{2n}$.

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*


### Symplectic Quotient and Exact Order of Binary Orthogonal Groups

`PaperLib.LinearAlgebra.SymplecticGroup.BinaryOrthogonal.SymplecticQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/BinaryOrthogonal/SymplecticQuotient.lean) · 30 public theorems · 14 definitions · 1,336 lines

This module connects binary orthogonal groups $\mathrm{O}(N, \mathbb{F}_2)$ with finite binary symplectic groups $\mathrm{Sp}_{2n}(\mathbb{F}_2)$ and computes the exact group order of $\mathrm{O}(N, \mathbb{F}_2)$ for all $N \in \mathbb{N}$ under standard Lean axioms:

1. **Binary orthogonal order formula**: `Matrix.SymplecticGroup.binaryOrthogonalOrder N`, giving $2^{n^2} \prod_{i=1}^{n-1} (4^i - 1)$ for $N = 2n$ and $|\mathrm{Sp}_{2n}(\mathbb{F}_2)|$ for $N = 2n + 1$.
2. **Prefix-sum symplectic hyperplane basis**: `Matrix.SymplecticGroup.sympHyperplaneRow n N i`, an explicit family of $2n$ even-parity rows for $2n < N$ whose Gram matrix is `Matrix.blockHyperbolic (ZMod 2) n`, together with the even-dimension projection and dual matrices `evenSympProjMatrix` and `evenSympDualMatrix`.
3. **Odd-dimensional isomorphism**: `Matrix.SymplecticGroup.orthogonalOddEquivSymplectic :` $\mathrm{O}(2n + 1, \mathbb{F}_2) \simeq^* \mathrm{Sp}_{2n}(\mathbb{F}_2)$ and exact order `Matrix.SymplecticGroup.natCard_orthogonalGroup_odd`.
4. **Even-dimensional quotient and splitting**: the surjective homomorphism `Matrix.SymplecticGroup.orthogonalEvenQuotientHom :` $\mathrm{O}(2n + 2, \mathbb{F}_2) \to^* \mathrm{Sp}_{2n}(\mathbb{F}_2)$ with section `Matrix.SymplecticGroup.symplecticToOrthogonalEvenHom`, exact fiber cardinality $2^{2n+1}$, and even-dimensional group order `Matrix.SymplecticGroup.natCard_orthogonalGroup_even`.

**Main declarations**

- `Matrix.SymplecticGroup.binaryOrthogonalOrder`: order formula for $\mathrm{O}(N, \mathbb{F}_2)$.
- `Matrix.SymplecticGroup.sympHyperplaneRow`, `Matrix.SymplecticGroup.evenSympProjMatrix`, `Matrix.SymplecticGroup.evenSympDualMatrix`: explicit prefix-sum symplectic rows and dual.
- `Matrix.SymplecticGroup.oddSympProjMatrix`, `Matrix.SymplecticGroup.oddSympAugMatrix`, `Matrix.SymplecticGroup.orthogonalOddEquivSymplectic`, `Matrix.SymplecticGroup.natCard_orthogonalGroup_odd`: odd-dimensional isomorphism and order.
- `Matrix.SymplecticGroup.orthogonalEvenQuotientHom`, `Matrix.SymplecticGroup.coe_orthogonalEvenQuotientHom`, `Matrix.SymplecticGroup.symplecticToOrthogonalEvenHom`, `Matrix.SymplecticGroup.natCard_fiber_orthogonalEvenQuotientHom`, `Matrix.SymplecticGroup.natCard_orthogonalGroup_even`, `Matrix.SymplecticGroup.natCard_orthogonalGroup_even_mul_sub`: even-dimensional quotient, splitting, fiber size, and order.

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*


### Cardinality of Finite Symplectic Groups

`PaperLib.LinearAlgebra.SymplecticGroup.Card` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/Card.lean) · 18 public theorems · 4 definitions · 517 lines

This module computes the cardinality of the matrix symplectic group `Matrix.symplecticGroup (Fin g) K` (and the coordinate-paired realization `TauCeti.GLSymplecticFin g K`) over any finite field `K` via the transitive action on hyperbolic pairs and the block-inclusion stabilizer isomorphism. All proofs hold under standard Lean axioms.

**Main definitions**

- `PaperLib.Matrix.SymplecticGroup.symplecticGroupOrder`: the closed-form order formula $q^{g^2} \prod_{k=1}^{g} (q^{2k} - 1)$ for $\mathrm{Sp}_{2g}(\mathbb{F}_q)$.
- `PaperLib.Matrix.SymplecticGroup.stdSympForm`: the canonical symplectic bilinear pairing $u \cdot (J v)$ on `(Fin g ⊕ Fin g) → K`.

**Main results**

- `PaperLib.Matrix.SymplecticGroup.symplecticGroupOrder_def`, `PaperLib.Matrix.SymplecticGroup.symplecticGroupOrder_zero`, `PaperLib.Matrix.SymplecticGroup.symplecticGroupOrder_succ`, `PaperLib.Matrix.SymplecticGroup.symplecticGroupOrder_pos`, `PaperLib.Matrix.SymplecticGroup.symplecticGroupOrder_eq_prod_range`: base, inductive step, positivity, and zero-indexed product representation $\prod_{j=0}^{g-1} (q^{2j+2} - 1) q^{2j+1}$ for `symplecticGroupOrder`.
- `PaperLib.Matrix.SymplecticGroup.stdSympForm_def`, `PaperLib.Matrix.SymplecticGroup.stdSympForm_mulVec`, `PaperLib.Matrix.SymplecticGroup.stdSympForm_self`, `PaperLib.Matrix.SymplecticGroup.stdSympForm_antisymm`: symplectic invariance, alternation, and skew-symmetry of `stdSympForm`.
- `PaperLib.Matrix.SymplecticGroup.natCard_eq`, `PaperLib.Matrix.SymplecticGroup.natCard_GLSymplecticFin`, `PaperLib.Matrix.SymplecticGroup.natCard_zmod_prime`, `PaperLib.Matrix.SymplecticGroup.natCard_zmod_prime_eq_order`, `PaperLib.Matrix.SymplecticGroup.natCard_zero`, `PaperLib.Matrix.SymplecticGroup.natCard_one`, `PaperLib.Matrix.SymplecticGroup.natCard_two`, `PaperLib.Matrix.SymplecticGroup.natCard_zmod_three_one`, `PaperLib.Matrix.SymplecticGroup.natCard_zmod_three_two`: exact cardinality of `Matrix.symplecticGroup (Fin g) K` and `TauCeti.GLSymplecticFin g K` over any finite field `K`, prime-field specializations over `ZMod q`, low-genus formulas, and nontrivial evaluations over `ZMod 3`.

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Dalla Piazza & van Geemen 2009](https://doi.org/10.4310/atmp.2009.v13.n6.a4), *Siegel modular forms and finite symplectic groups*


### Elementary Symplectic Transvections, Steinberg Relations, and the Split-Coordinate Bridge

`PaperLib.LinearAlgebra.SymplecticGroup.ElementaryTransvection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/ElementaryTransvection.lean) · 38 public theorems · 5 definitions · 1,008 lines

This module develops the block-diagonal elementary symplectic transvections on `Fin (2 * m)` over any commutative ring `R`, proving their preservation of `Matrix.symplecticBlockDiag m R`, the three rank-two Steinberg commutator identities, and the exact subgroup isomorphism identifying `Matrix.GeneralLinearGroup.symplecticElemSubgroup m R` with `TauCeti.GLSymplecticFin.symplecticElementarySubgroup m R` under standard Lean axioms.

**Main declarations**

- `Matrix.symplecticPairFlip`, `Matrix.symplecticSign`, `Matrix.symplecticElemMatrix`, and `Matrix.symplecticBlockDiag_apply_eq_ite`.
- `Matrix.GeneralLinearGroup.symplecticElemUnit` and its functoriality, preservation, and flip-symmetry API (`symplecticElemUnit_mem_stdSymplecticSubgroup`, `symplecticElemUnit_symm_flip`).
- `Matrix.GeneralLinearGroup.commutator_symplecticElemUnit_long_short`, `commutator_symplecticElemUnit_short_short`, `commutator_symplecticElemUnit_short_long`.
- `Matrix.GeneralLinearGroup.symplecticElemSubgroup`, `map_symplecticElemSubgroup_stdSymplecticEquivGLSymplecticFin`, `symplecticElemSubgroup_eq_stdSymplecticSubgroup_of_isLocalRing`, and integral witnesses.

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Kopeĭko 1978](https://doi.org/10.1070/sm1978v034n05abeh001337), *The stabilization of symplectic groups over a polynomial ring*; [Vaseršteĭn 1970](https://doi.org/10.1070/sm1970v010n03abeh001673), *Stabilization of unitary and orthogonal groups over a ring with involution*


### Kopeiko's Euclidean Generation Lemma for Symplectic Groups

`PaperLib.LinearAlgebra.SymplecticGroup.EuclideanGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/EuclideanGeneration.lean) · 6 public theorems · 1 definitions · 781 lines

Over any commutative Euclidean domain `R` and any rank `m : ℕ`, every block-diagonal symplectic matrix in `Matrix.GeneralLinearGroup.stdSymplecticSubgroup m R` is a product of elementary symplectic transvections, i.e., `Matrix.GeneralLinearGroup.stdSymplecticSubgroup m R = symplecticElemSubgroup m R`, proved under standard Lean axioms by induction on `m` via Euclidean clearing of odd coordinates, hyperbolic lifting of Euclidean row reduction on even coordinates, and head-tail block stabilization `I₂ ⊥ h`.

**Main declarations**

- `Matrix.GeneralLinearGroup.stdSymplecticSubgroup_eq_symplecticElemSubgroup_of_euclideanDomain`, `Matrix.GeneralLinearGroup.symplecticElemSubgroup_eq_stdSymplecticSubgroup_of_euclideanDomain`, `Matrix.GeneralLinearGroup.mem_stdSymplecticSubgroup_iff_mem_symplecticElemSubgroup`: Kopeiko's equality `stdSymplecticSubgroup m R = symplecticElemSubgroup m R` over any Euclidean domain `R` and any rank `m : ℕ`.
- `Matrix.GeneralLinearGroup.exists_mem_symplecticElemSubgroup_rat_poly_ne_one`, `Matrix.GeneralLinearGroup.exists_mem_symplecticElemSubgroup_int_of_stdSymplectic`, `Matrix.GeneralLinearGroup.exists_not_mem_symplecticElemSubgroup_rat_poly`: positive witnesses over `Polynomial ℚ` and `ℤ`, and a negative witness over `Polynomial ℚ`.

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kopeĭko 1978](https://doi.org/10.1070/sm1978v034n05abeh001337), *The stabilization of symplectic groups over a polynomial ring*; [Vaseršteĭn 1970](https://doi.org/10.1070/sm1970v010n03abeh001673), *Stabilization of unitary and orthogonal groups over a ring with involution*


### Bilinear Form-Preserving Subgroups, Congruence Subgroups, and the Symplectic Bridge

`PaperLib.LinearAlgebra.SymplecticGroup.FormPreserving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/FormPreserving.lean) · 30 public theorems · 6 definitions · 486 lines

Over a commutative ring `R`, any square matrix `φ : Matrix ι ι R` defines the bilinear form-preserving subgroup `Matrix.GeneralLinearGroup.formPreservingSubgroup φ ≤ GL ι R` of matrices `g` satisfying `gᵀ * φ * g = φ`, and its principal level-`I` congruence subgroup `Matrix.GeneralLinearGroup.formCongruenceSubgroup φ I`, which is normal in `formPreservingSubgroup φ` and invariant under matrix congruence `φ ↦ hᵀ * φ * h` via conjugation in `GL ι R`. Specializing to `Matrix.symplecticBlockDiag m R` yields `Matrix.GeneralLinearGroup.stdSymplecticSubgroup m R`, identified with `TauCeti.GLSymplecticFin m R` via `Matrix.symplecticInterleaveEquiv m`, giving determinant `1` and concrete `ℤ` / `ℚ` witnesses.

**Main declarations**

- `Matrix.GeneralLinearGroup.formPreservingSubgroup`, `formCongruenceSubgroup`, and their API (`mem_formPreservingSubgroup_iff`, `formPreservingSubgroup_mul_transpose`, `formPreservingSubgroupMapHom`, `mem_formCongruenceSubgroup_iff`, `_top`, `_bot`, `_mono`, `formCongruenceSubgroup_normal`, and congruence conjugation invariance).
- `Matrix.symplecticInterleaveEquiv`, `Matrix.reindex_symplecticInterleaveEquiv_J`, `Matrix.symplecticBlockDiag_mul_self`, `Matrix.GeneralLinearGroup.stdSymplecticSubgroup`, `stdSymplecticEquivGLSymplecticFin`, `mem_stdSymplecticSubgroup_det_eq_one`, `mem_formPreservingSubgroup_det_eq_one_of_congr`, and integral/rational witnesses.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*


### Silverberg–Minkowski GCD Theorem for Finite Symplectic Groups

`PaperLib.LinearAlgebra.SymplecticGroup.MinkowskiGcd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/MinkowskiGcd.lean) · 12 public theorems · 1 definitions · 508 lines

This module proves the Silverberg–Minkowski greatest-common-divisor theorem for the orders of finite symplectic groups over odd prime fields: for every genus $g \in \mathbb{N}$, $$\gcd\bigl\{\lvert \mathrm{Sp}_{2g}(\mathbb{F}_q) \rvert : q \ge 3\text{ prime}\bigr\} = M(2g),$$ where $M(2g) = \mathrm{PaperLib.Nat.minkowskiNumber}(2g)$ is the even-index Minkowski number.

**Main declarations**

- `Matrix.SymplecticGroup.minkowskiNumber_two_mul_dvd_natCard_zmod`: universal divisibility $M(2g) \mid \lvert \mathrm{Sp}_{2g}(\mathbb{F}_q) \rvert$ for every odd prime $q \ge 3$.
- `Matrix.SymplecticGroup.padicValNat_two_natCard_zmod_three`: exact realization of the $2$-adic valuation at $q = 3$: $v_2(\lvert \mathrm{Sp}_{2g}(\mathbb{F}_3) \rvert) = v_2(M(2g))$.
- `Matrix.SymplecticGroup.exists_prime_ge_three_padicValNat_natCard_zmod_eq`: exact realization of the $p$-adic valuation for every odd prime $p$ via a primitive root modulo $p^2$ and Dirichlet's theorem on primes in arithmetic progressions.
- `Matrix.SymplecticGroup.oddPrimeSymplecticCardSet`, `Matrix.SymplecticGroup.oddPrimeSymplecticCardSet_def`, `Matrix.SymplecticGroup.mem_oddPrimeSymplecticCardSet_iff`: the set $\{\lvert \mathrm{Sp}_{2g}(\mathbb{F}_q) \rvert : q \ge 3\text{ prime}\}$ with its API.
- `Matrix.SymplecticGroup.isSetGcd_oddPrimeSymplecticCardSet`, `Matrix.SymplecticGroup.setGcd_oddPrimeSymplecticCardSet`, `Matrix.SymplecticGroup.dvd_minkowskiNumber_two_mul_of_forall_dvd_natCard_zmod`: the Silverberg–Minkowski GCD theorem and its universal common-divisor corollary, together with concrete genus-$0$ and genus-$1$ witnesses.

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Silverberg 1992](https://doi.org/10.1016/0022-4049(92)90141-2), *Fields of definition for homomorphisms of abelian varieties*; [Minkowski 1887](https://doi.org/10.1515/crll.1887.101.196), *Zur Theorie der positiven quadratischen Formen*; [Serre 2010](https://doi.org/10.48550/arxiv.1011.0346), *Bounds for the orders of the finite subgroups of G(k)*


### Orbits of Finite Symplectic Groups on Vectors and Pairs over $\mathbb{F}_2$

`PaperLib.LinearAlgebra.SymplecticGroup.PairOrbits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/PairOrbits.lean) · 10 public theorems · 2 definitions · 666 lines

This module classifies the orbits of the matrix symplectic group `Matrix.symplecticGroup` on vectors and ordered pairs of vectors over the binary field `ZMod 2`, and applies Burnside's lemma to evaluate the first and second moments of fixed-point counts.

**Main declarations**

- `Matrix.SymplecticGroup.symplecticGroup_smul_eq_mulVec`: identification of the canonical submonoid action of `Matrix.symplecticGroup (Fin n) K` on `(Fin n ⊕ Fin n) → K` with `mulVec`.
- `Matrix.SymplecticGroup.exists_symplecticGroup_mulVec_eq_iff`: orbit equivalence for single vectors over any field `K` (`u` and `v` lie in the same orbit iff `u = 0 ↔ v = 0`).
- `Matrix.SymplecticGroup.exists_symplecticGroup_mulVec_prod_eq_iff`: orbit equivalence for ordered pairs `(u₁, v₁)` and `(u₂, v₂)` over `ZMod 2` in terms of the four invariants `u = 0`, `v = 0`, `u = v`, and `stdSympForm n (ZMod 2) u v`.
- `Matrix.SymplecticGroup.natCard_orbits_symplecticGroup_zmodTwo`: exact count of orbits on `(Fin n ⊕ Fin n) → ZMod 2` (`1` if `n = 0`, else `2`).
- `Matrix.SymplecticGroup.natCard_orbits_symplecticGroup_zmodTwo_prod`: exact count of orbits on `((Fin n ⊕ Fin n) → ZMod 2) × ((Fin n ⊕ Fin n) → ZMod 2)` (`1` if `n = 0`, `5` if `n = 1`, else `6`).
- `Matrix.SymplecticGroup.sum_card_fixedBy_symplecticGroup_zmodTwo`, `Matrix.SymplecticGroup.sum_card_fixedBy_sq_symplecticGroup_zmodTwo`: first and second moments of fixed-point cardinalities over `Matrix.symplecticGroup (Fin n) (ZMod 2)` via Burnside's lemma.

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*


### Prime-Power and Chinese Remainder Cardinality of Symplectic Groups over `ZMod d`

`PaperLib.LinearAlgebra.SymplecticGroup.PrimePowerCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/PrimePowerCard.lean) · 23 public theorems · 7 definitions · 661 lines

This module develops functoriality of `Matrix.symplecticGroup l R` in the commutative base ring `R`, proves Hensel-type surjectivity of the reduction map `Matrix.symplecticGroup l (ZMod (p ^ (m + 1))) →* Matrix.symplecticGroup l (ZMod (p ^ m))` for every `p : ℕ` and `1 ≤ m` (in particular every prime `p`, including `p = 2`), identifies its congruence kernel for prime `p` with triples `(X, Y, Z)` of `l × l` matrices over `ZMod p` with `Y, Z` symmetric, and computes `Nat.card (Matrix.symplecticGroup (Fin n) (ZMod d))` for all `d ≠ 0` via the Chinese Remainder Theorem.

**Main declarations**

- `Matrix.SymplecticGroup.mapHom`, `Matrix.SymplecticGroup.mapHom_def`, `Matrix.SymplecticGroup.coe_mapHom`, `Matrix.SymplecticGroup.mapHom_id`, `Matrix.SymplecticGroup.mapHom_comp`: functoriality of `Matrix.symplecticGroup l` along ring homomorphisms.
- `Matrix.SymplecticGroup.mapEquiv`, `Matrix.SymplecticGroup.mapEquiv_def`, `Matrix.SymplecticGroup.coe_mapEquiv`, `Matrix.SymplecticGroup.coe_mapEquiv_symm`, `Matrix.SymplecticGroup.piEquiv`, `Matrix.SymplecticGroup.piEquiv_def`, `Matrix.SymplecticGroup.coe_piEquiv`, `Matrix.SymplecticGroup.coe_piEquiv_symm`, `Matrix.SymplecticGroup.zmodEquivPiPrimePow`, `Matrix.SymplecticGroup.zmodEquivPiPrimePow_def`, `Matrix.SymplecticGroup.zmodEquivPiPrimePow_apply`, `Matrix.SymplecticGroup.coe_zmodEquivPiPrimePow`: ring-equivalence transfer, product compatibility, and the Chinese Remainder Theorem product decomposition for `Matrix.symplecticGroup l (ZMod d)`.
- `Matrix.SymplecticGroup.mapHom_zmodCastHom_surjective`: Hensel-type surjectivity of reduction modulo `p ^ m` from `ZMod (p ^ (m + 1))` for all `p` and `1 ≤ m`.
- `Matrix.SymplecticGroup.kerMapHomZModCastHomEquiv`, `Matrix.SymplecticGroup.coe_kerMapHomZModCastHomEquiv_symm`, `Matrix.SymplecticGroup.natCard_ker_mapHom_zmodCastHom`: block parametrization and exact cardinality `p ^ (2 * |l| ^ 2 + |l|)` of the congruence kernel.
- `Matrix.SymplecticGroup.natCard_zmod_prime_pow`, `Matrix.SymplecticGroup.natCard_zmod_prime_pow_pos`, `Matrix.SymplecticGroup.natCard_zmod_eq_prod_primeFactors`, `Matrix.SymplecticGroup.natCard_zmod`, `Matrix.SymplecticGroup.natCard_zmod_pos`, `Matrix.SymplecticGroup.natCard_zmod_four_one`, `Matrix.SymplecticGroup.natCard_zmod_six_one`: closed-form orders over `ZMod (p ^ m)` and `ZMod d` (`d ≠ 0`), positivity, and concrete evaluations over `ZMod 4` and `ZMod 6`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dalla Piazza & van Geemen 2009](https://doi.org/10.4310/atmp.2009.v13.n6.a4), *Siegel modular forms and finite symplectic groups*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Relative Elementary Symplectic Subgroups and Head-Tail Block Stabilization

`PaperLib.LinearAlgebra.SymplecticGroup.RelativeElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/RelativeElementary.lean) · 54 public theorems · 4 definitions · 1,261 lines

This module develops the principal and relative elementary symplectic subgroups on `Fin (2 * m)` over any commutative ring `R`, unconditional single-generator relative normal-closure generation, and head-tail `I₂ ⊥ g` block stabilization under standard Lean axioms:

1. **Principal and relative elementary symplectic subgroups (`Matrix.GeneralLinearGroup.symplecticElemIdealSubgroup`, `Matrix.GeneralLinearGroup.relSymplecticElemSubgroup`)**: for an ideal `I : Ideal R`, `symplecticElemIdealSubgroup m I` is generated by elementary symplectic units `symplecticElemUnit hij x` with `x ∈ I`, and `relSymplecticElemSubgroup m R I` is its relative normal closure inside `symplecticElemSubgroup m R`, contained in `formCongruenceSubgroup (Matrix.symplecticBlockDiag m R) I`. Every element of `relSymplecticElemSubgroup m R I` is a `List.prod` of `symplecticElemSubgroup m R`-conjugates of `I`-elementary symplectic units.
2. **Unconditional single-transvection normal-closure generation**: for `1 ≤ m`, `relSymplecticElemSubgroup m R I` equals the relative normal closure in `symplecticElemSubgroup m R` of the single root subgroup `{symplecticElemUnit h10 x | x ∈ I}` over every commutative ring `R`, without requiring `IsUnit (2 : R)`.
3. **Head-tail `I₂ ⊥ g` block stabilization (`Matrix.symplecticBlockTwoLeft`, `Matrix.GeneralLinearGroup.blockTwoLeftGL`)**: embedding `2 * m × 2 * m` matrices into `2 * (m + 1) × 2 * (m + 1)` matrices via iterated `Matrix.blockOneLeft`, preserving `Matrix.symplecticBlockDiag`, congruence subgroups, and all elementary and relative elementary symplectic subgroups.
4. **Integral witnesses**: nontriviality and strict inclusion witnesses for `relSymplecticElemSubgroup 2 ℤ (Ideal.span {2})`.

**Main declarations**

- `Matrix.GeneralLinearGroup.symplecticElemIdealSubgroup`, `_def`, `symplecticElemUnit_mem_symplecticElemIdealSubgroup`, `symplecticElemIdealSubgroup_le_iff`, `symplecticElemIdealSubgroup_le_symplecticElemSubgroup`, `symplecticElemIdealSubgroup_mono`, `symplecticElemIdealSubgroup_top`, `symplecticElemIdealSubgroup_bot`, `map_symplecticElemIdealSubgroup_le`.
- `Matrix.GeneralLinearGroup.relSymplecticElemSubgroup`, `_def`, `relSymplecticElemSubgroup_le_symplecticElemSubgroup`, `symplecticElemIdealSubgroup_le_relSymplecticElemSubgroup`, `symplecticElemUnit_mem_relSymplecticElemSubgroup`, `relSymplecticElemSubgroup_conj_mem`, `relSymplecticElemSubgroup_normal`, `relSymplecticElemSubgroup_mono`, `relSymplecticElemSubgroup_top`, `relSymplecticElemSubgroup_bot`, `relSymplecticElemSubgroup_eq_closure_gen_conj`, `map_relSymplecticElemSubgroup_le`, `relSymplecticElemSubgroup_le_formCongruenceSubgroup`, `exists_list_prod_conj_eq_of_mem_relSymplecticElemSubgroup`.
- `Matrix.GeneralLinearGroup.relSymplecticElemSubgroup_eq_normalClosureIn_single`, `Matrix.GeneralLinearGroup.relSymplecticElemSubgroup_eq_closure_single_conj`.
- `Matrix.symplecticBlockTwoLeft`, `Matrix.GeneralLinearGroup.blockTwoLeftGL`, `blockTwoLeftGL_injective`, `blockTwoLeftGL_symplecticElemUnit`, `blockTwoLeftGL_mem_stdSymplecticSubgroup`, `blockTwoLeftGL_mem_formCongruenceSubgroup`, `blockTwoLeftGL_mem_symplecticElemSubgroup`, `blockTwoLeftGL_mem_symplecticElemIdealSubgroup`, `blockTwoLeftGL_mem_relSymplecticElemSubgroup`.
- `Matrix.GeneralLinearGroup.exists_mem_relSymplecticElemSubgroup_int_ne_one`, `Matrix.GeneralLinearGroup.exists_not_mem_relSymplecticElemSubgroup_int`.

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Bak 1982](https://doi.org/10.1007/bfb0061897), *Subgroups of the general linear group normalized by relative elementary groups*; [Habdank 1995](https://doi.org/10.1006/aima.1995.1008), *A Classification of Subgroups of Λ-Quadratic Groups Normalized by Relative Elementary Groups*; [You 2011](https://doi.org/10.1016/j.jpaa.2011.12.003), *Subgroups of classical groups normalized by relative elementary groups*


### Generation of Symplectic Groups by Symplectic Transvections

`PaperLib.LinearAlgebra.SymplecticGroup.TransvectionGen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymplecticGroup/TransvectionGen.lean) · 33 public theorems · 2 definitions · 681 lines

This module proves that for every genus `g : ℕ` and every field `K` (including characteristic `2`), `Matrix.symplecticGroup (Fin g) K` is generated by symplectic transvections `Matrix.symplecticTransvection`.

**Main declarations**

- `Matrix.SymplecticGroup.symplecticTransvectionElem`, `symplecticTransvectionElem_def`, `coe_symplecticTransvectionElem`, `symplecticTransvectionElem_pow`, `conj_symplecticTransvectionElem`, `transvectionSubgroup`, `transvectionSubgroup_def`, `symplecticTransvectionElem_mem_transvectionSubgroup`, `mem_transvectionSubgroup_of_isSymplecticTransvection`, `conj_mem_transvectionSubgroup`, `conj_mem_transvectionSubgroup_iff`: bundled transvections and their normal subgroup.
- `Matrix.SymplecticGroup.stdSympForm_single_neg_J_mulVec`, `eq_zero_of_forall_stdSympForm_eq_zero`, `symplecticTransvection_sub_inv_mulVec`: direct `Matrix.J` nondegeneracy and one-transvection transport for non-orthogonal vectors.
- `Matrix.SymplecticGroup.exists_apply_ne_zero_or_ker_eq`, `exists_mem_transvectionSubgroup_mulVec_eq`, `exists_mem_transvectionSubgroup_mulVec_eq_of_stdSympForm_eq_one`: hyperplane-union avoidance, characteristic-free transitivity on nonzero vectors, and hyperbolic-partner transitivity fixing the first vector.
- `Matrix.SymplecticGroup.sumBlockSucc_symplecticTransvection`, `symplecticBlockSucc_symplecticTransvectionElem`, `symplecticBlockSucc_mem_transvectionSubgroup`, `transvectionSubgroup_eq_top`, `mem_transvectionSubgroup`, `mem_transvectionSubgroup_iff_exists_factorization`, `exists_hasSymplecticTransvectionFactorization_of_mem_symplecticGroup`: block-inclusion compatibility, `transvectionSubgroup g K = ⊤`, and finite factorizations.
- `Matrix.SymplecticGroup.transvectionSubgroup_closure_eq_top_of_transitive`: prime-field transitivity criterion over `ZMod p`, with witnesses over `ZMod 2`, `ZMod 3`, `ℚ`.

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*


