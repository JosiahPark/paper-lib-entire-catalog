# Evolution Algebra

Area `PaperLib.Algebra.EvolutionAlgebra` of DeepMind's PaperLib: 16 modules, 499 public theorems, 128 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Automorphism` | 56 | Automorphism Groups, Derivations, and Natural-Basis Rigidity of Evolution Algebras |
| `Balance` | 32 | Digraph Balance, Component Decomposition of Diagonal Automorphisms, and Cyclic Extremality |
| `Basic` | 139 | Evolution Algebras: Foundations, Matrix Models, and Non-Associative Series |
| `Complete` | 7 | Classification of Complete Evolution Algebras |
| `Idempotent` | 24 | Idempotent Coordinate Ring, Upper Bound, and Existence of Nonzero Idempotents |
| `NaturalVector` | 30 | Natural Vectors, Rank Criterion, and Complete Evolution Algebras |
| `NilpotentComplete` | 21 | Annihilator Structure and Nilpotent Invariants of Complete Evolution Algebras |
| `NilpotentPath` | 2 | Completeness of Nilpotent Path Evolution Algebras and Zero Extensions |
| `NilpotentStructure` | 2 | Classification of Nilpotent Complete Evolution Algebras |
| `Operator` | 20 | Evolution Operator Matrices and Hadamard Characterizations |
| `QuadraticSystem` | 24 | Quadratic Idempotent Systems and the Solvability Conjecture |
| `Structure` | 21 | Structure Theory of Evolution Algebras: Simplicity, Fragmentation, and Nilpotency |
| `SubalgebraLattice` | 34 | Subalgebra Lattices, Semimodularity, and Basic Ideals of Evolution Algebras |
| `Support` | 54 | Basis Support, Orthogonality, and Coordinate Ideals of Evolution Algebras |
| `UniqueBasis` | 16 | Unique Natural Bases, Property (2LI), and Support-Rank Rigidity |
| `UpperAnnihilating` | 17 | Upper Annihilating Series, Type Invariants, and Derivations of Evolution Algebras |

### Automorphism Groups, Derivations, and Natural-Basis Rigidity of Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Automorphism.lean) · 56 public theorems · 17 definitions · 1,175 lines

Rigidity of natural bases, monomial automorphisms, the Elduque–Labra exact-sequence homomorphisms, the diagonal automorphism group (functorial over commutative rings), and the diagonal/abelian derivation Lie algebra (vanishing in characteristic `0` or `2`) for perfect finite-dimensional evolution algebras, together with explicit descriptions for diagonal and cyclic matrix evolution algebras.

**Main declarations**

- **Natural-basis uniqueness and digraph invariance** (`EvolutionAlgebra`): `linearIndependent_mul_self_of_isPerfect`, `exists_perm_units_of_isNaturalBasis_of_isPerfect`, `existsUnique_perm_units_of_isNaturalBasis_of_isPerfect`, `structureMatrix_eq_of_monomial_basis`, `assocDigraphIsoOfNaturalBasis`, `nonempty_iso_assocDigraph_of_isPerfect`
- **Monomial automorphisms and the Elduque–Labra homomorphisms** (`EvolutionAlgebra`): `monomialAut`, `exists_unique_monomial_of_aut`, `autToPerm`, `autScale`, `aut_basis_eq`, `aut_structureMatrix_eq`, `autToDigraphAut`, `toPermHom_autToDigraphAut`
- **Diagonal automorphism group and root-of-unity bounds** (`EvolutionAlgebra`): `diagAut`, `diagAutMap`, `diagAutCongr`, `diagAutToAut`, `diagAutEquivKer`, `diagAutEquivKerDigraph`, `exists_odd_pow_eq_one_diagAut_of_exists_in_adj`, `finite_diagAut_of_exists_in_adj`, `odd_natCard_diagAut_of_exists_in_adj`, `subsingleton_diagAut_of_no_odd_roots`, `finite_aut_of_isPerfect`, `odd_natCard_ker_autToPerm`, `injective_autToPerm_of_no_odd_roots`, `injective_autToPerm_of_isStrictOrderedRing`, `injective_autToPerm_real`, `injective_autToPerm_rat`
- **Derivations of perfect evolution algebras** (`EvolutionAlgebra`): `diagDerSubmodule`, `der_apply_basis_eq_smul_of_isPerfect`, `der_diag_edge_eq_of_isPerfect`, `derivationLieAlgebraEquivDiagDer`, `isLieAbelian_derivationLieAlgebra_of_isPerfect`, `subsingleton_derivationLieAlgebra_of_isPerfect`, `subsingleton_derivationLieAlgebra_of_isPerfect_charZero`, `subsingleton_derivationLieAlgebra_of_isPerfect_charTwo`, `derivationLieAlgebra_eq_bot_of_isPerfect`
- **Canonical diagonal and cyclic evolution algebra automorphisms** (`EvolutionAlgebra`): `isPerfect_ofMatrix_diagMatrix`, `diagMatrixPermAut`, `diagMatrixAutEquivPerm`, `isPerfect_ofMatrix_cyclicMatrix`, `diagAutCyclicEquivRootsOfUnity`, `natCard_aut_cyclicMatrix`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*; [Elduque & Labra 2019](https://doi.org/10.1080/03081087.2019.1598931), *Evolution algebras, automorphisms, and graphs*; [Cadavid, Rodiño Montoya & Rodriguez 2018](https://doi.org/10.1080/03081087.2018.1541962), *Characterization theorems for the spaces of derivations of evolution algebras associated to graphs*


### Digraph Balance, Component Decomposition of Diagonal Automorphisms, and Cyclic Extremality

`PaperLib.Algebra.EvolutionAlgebra.Balance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Balance.lean) · 32 public theorems · 13 definitions · 936 lines

This module develops the *balance* invariant of directed graphs (Alshatnawi–Costoya–Viruel) and the product decomposition of the diagonal automorphism group functor `diagAut D R` over weakly connected components (Elduque–Labra):

1. **Signed walk balances and digraph balance**: `Digraph.HasNetWeightWalk D u v n` inductively generates the net forward-minus-backward arc counts `n : ℤ` of undirected walks between `u` and `v` in `D`, and `Digraph.closedSignedBalances D` is the `AddSubgroup ℤ` generated by all closed signed-walk balances `{n : ℤ | ∃ u, D.HasNetWeightWalk u u n}`. Its unique nonnegative generator `Digraph.balance D : ℕ` equals the greatest common divisor of all closed signed-walk balances, satisfies `m ∣ D.balance ↔ D.HasModLabeling m` (`dvd_balance_iff_hasModLabeling`) via vertex potentials `c : ι → ZMod m` advancing by `+ 1` along arcs, is invariant under digraph isomorphisms (`balance_eq_of_iso`), and is independent of the choice of natural basis on finite perfect evolution algebras (`EvolutionAlgebra.balance_assocDigraph_eq_of_isPerfect`).
2. **Weak-component product decomposition of `diagAut`**: for any digraph `D` and commutative monoid `R`, `EvolutionAlgebra.diagAutPiEquiv` establishes the canonical multiplicative isomorphism `diagAut D R ≃* ∀ W : D.WCC, diagAut (D.induce W.carrier) R`.
3. **Weakly connected diagonal automorphisms as roots of unity**: when `D` is finite, weakly connected, nonempty, and every vertex has positive in-degree (`∀ v, ∃ u, D.Adj u v`), we prove `1 ≤ D.balance` (`balance_pos_of_exists_in_adj`), `D.balance ≤ Fintype.card ι` (`balance_le_card_of_exists_in_adj`), and construct the explicit group isomorphism `EvolutionAlgebra.diagAutPreconnectedEquivRootsOfUnity : diagAut D R ≃* rootsOfUnity (2 ^ D.balance - 1) R` over any commutative monoid `R`.
4. **Product decomposition and cyclic extremality for perfect evolution algebras**: `EvolutionAlgebra.diagAutEquivPiRootsOfUnity` decomposes `diagAut (assocDigraph b) R` as `∀ W : (assocDigraph b).WCC, rootsOfUnity (2 ^ ((assocDigraph b).induce W.carrier).balance - 1) R`, with componentwise bound `1 ≤ balance ≤ W.finset.card`, sum bound `∑ W, balance ≤ Fintype.card ι`, and exact characterization of equality `D.balance = Fintype.card ι` by isomorphism with the directed `n`-cycle (`Digraph.balance_eq_card_iff_nonempty_iso_cyclic`).

**Main declarations**

- `Digraph.HasModLabeling`, `Digraph.HasNetWeightWalk`, `Digraph.closedSignedBalances`, `Digraph.balance`, `Digraph.zmultiples_balance`, `Digraph.dvd_balance_iff_hasModLabeling`, `Digraph.balance_eq_of_iso`
- `Digraph.balance_pos_of_exists_in_adj`, `Digraph.balance_le_card_of_exists_in_adj`, `Digraph.balance_cyclicMatrix`, `Digraph.balance_eq_card_iff_nonempty_iso_cyclic`
- `EvolutionAlgebra.diagAutPiEquiv`, `EvolutionAlgebra.balance_assocDigraph_eq_of_isPerfect`, `EvolutionAlgebra.diagAutPreconnectedEquivRootsOfUnity`, `EvolutionAlgebra.diagAutEquivPiRootsOfUnity`, `EvolutionAlgebra.sum_balance_wcc_le_card`, `EvolutionAlgebra.MonomialAutGroup`, `EvolutionAlgebra.MonomialAutGroup.toDigraphAut`, `EvolutionAlgebra.MonomialAutGroup.diagAutEquivKer`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Elduque & Labra 2019](https://doi.org/10.1080/03081087.2019.1598931), *Evolution algebras, automorphisms, and graphs*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*; [Casas, Ladra, Omirov & Rozikov 2014](https://doi.org/10.1142/s1005386714000285), *On Evolution Algebras*


### Evolution Algebras: Foundations, Matrix Models, and Non-Associative Series

`PaperLib.Algebra.EvolutionAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Basic.lean) · 139 public theorems · 34 definitions · 1,187 lines

Foundational theory of non-unital automorphism groups (`NonUnitalAlgEquiv`), general non-associative algebra substructures and nilpotency/solvability series (`NonAssocAlgebra`), and evolution algebras with canonical matrix and digraph models (`EvolutionAlgebra`).

**Main declarations**

- **Automorphism group** (`NonUnitalAlgEquiv`): `aut`, `autCongr`
- **Non-associative substructures and series** (`NonAssocAlgebra`): `annihilator`, `mulSubmodule`, `squareSubmodule`, `IsPerfect`, `IsNonDegenerate`, `lowerPower`, `IsNilpotent`, `IsNilpotentOfIndex`, `rightPower`, `IsRightNilpotent`, `derivedSeries`, `IsSolvable`, `principalPow`, `plenaryPow`, `IsPrincipalNil`, `IsPlenaryNil`, `upperAnnihilatingSeries`, `idempotents`, `idempotentsEquiv`
- **Evolution algebras and canonical models** (`EvolutionAlgebra`): `IsNaturalBasis`, `IsEvolutionAlgebra`, `OfMatrix`, `ofMatrixEquiv`, `ofMatrixReindexEquiv`, `stdBasis`, `structureMatrix`, `equivOfMatrix`, `evolutionOp`, `assocDigraph`, `matrixDigraph`, `isNonDegenerate_iff_forall_mul_self_ne_zero`, `squareSubmodule_eq_span_mul_self`, `isPerfect_iff_isUnit_structureMatrix`, `isPerfect_ofMatrix_iff_det_ne_zero`, `IsPerfect.isNonDegenerate`, `IsPerfect.exists_out_adj`, `IsPerfect.exists_in_adj`, `mem_idempotents_ofMatrix_iff`, `isPerfect_baseChange_iff`, `matrixDigraph_map_eq`
- **Canonical matrix families and nontrivial witnesses** (`EvolutionAlgebra`): `diagMatrix`, `cyclicMatrix`, `nilpotentPathMatrix`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Casas, Ladra, Omirov & Rozikov 2014](https://doi.org/10.1142/s1005386714000285), *On Evolution Algebras*; [Tian & Vojtěchovský 2006](https://openalex.org/W6983385526), *Mathematical concepts of evolution algebras in non-Mendelian genetics*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*; [Cabrera Casado, Siles Molina & Velasco 2016](https://doi.org/10.1016/j.laa.2016.01.007), *Evolution algebras of arbitrary dimension and their decompositions*


### Classification of Complete Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.Complete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Complete.lean) · 7 public theorems · 0 definitions · 1,392 lines

Structure and classification theorems for finite-dimensional complete evolution algebras over an algebraically closed field `K`:

1. **Existence of nonzero proper subalgebras**:
- `EvolutionAlgebra.exists_proper_ne_bot_nonUnitalSubalgebra`: every finite-dimensional evolution algebra `E` of dimension at least `2` over an algebraically closed field `K` admits a nonzero proper non-unital `K`-subalgebra `S` (`S ≠ ⊥ ∧ S ≠ ⊤`).
2. **Non-completeness of higher-dimensional perfect evolution algebras**:
- `EvolutionAlgebra.not_isComplete_of_isPerfect`: no finite-dimensional perfect evolution algebra of dimension at least `2` over an algebraically closed field `K` is complete.
3. **Completeness of basic models and non-nilpotent complete classification**:
- `EvolutionAlgebra.isComplete_ofMatrix_one` and `EvolutionAlgebra.isComplete_ofMatrix_one_prod_zero` prove completeness of `OfMatrix (1 : Matrix (Fin 1) (Fin 1) K)` and its direct products with zero evolution algebras.
- `EvolutionAlgebra.exists_iso_idem_of_not_isNilpotent_of_isComplete` classifies every `n`-dimensional non-nilpotent complete evolution algebra over an algebraically closed field `K`.
4. **Full classification and pairwise non-isomorphism**:
- `EvolutionAlgebra.exists_iso_complete_classification` and `EvolutionAlgebra.pairwise_nonIso_complete_families` classify every `n`-dimensional (`1 ≤ n`) complete evolution algebra over an algebraically closed field into four pairwise non-isomorphic families, distinguished by `(IsNilpotent K E, finrank K (squareSubmodule K E))`.

**Main declarations**

- `EvolutionAlgebra.exists_proper_ne_bot_nonUnitalSubalgebra`
- `EvolutionAlgebra.not_isComplete_of_isPerfect`
- `EvolutionAlgebra.isComplete_ofMatrix_one`
- `EvolutionAlgebra.isComplete_ofMatrix_one_prod_zero`
- `EvolutionAlgebra.exists_iso_idem_of_not_isNilpotent_of_isComplete`
- `EvolutionAlgebra.exists_iso_complete_classification`
- `EvolutionAlgebra.pairwise_nonIso_complete_families`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Camacho, Khudoyberdiyev & Omirov 2019](https://doi.org/10.1007/s10468-018-9767-7), *On the Property of Subalgebras of Evolution Algebras*; [García‐Martínez & Pérez-Rodríguez 2026](https://doi.org/10.1007/s00013-026-02251-0), *A note on complete evolution algebras*


### Idempotent Coordinate Ring, Upper Bound, and Existence of Nonzero Idempotents

`PaperLib.Algebra.EvolutionAlgebra.Idempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Idempotent.lean) · 24 public theorems · 13 definitions · 880 lines

Commutative-algebraic theory of idempotents in finite-dimensional perfect evolution algebras over an arbitrary field `K` (valid in every characteristic, including characteristic `2`):

1. **Idempotent coordinate ring and exact dimension `2^n`**: for any `n × n` matrix `B` over `K`, `idempotentQuot B := MvPolynomial (Fin n) K ⧸ idempotentIdeal B` (modulo `X_i² = ∑_j B i j X_j`) has exact `K`-dimension `2^n`, proved via an explicit commuting family of linear operators on `Finset (Fin n) → K` (`idempotentQuotBasis`, `idempotentQuotEquiv`, `finrank_idempotentQuot`).
2. **Character bijection and universal `2^n` upper bound**: when `ω.det ≠ 0`, idempotents of `OfMatrix ω` correspond bijectively to `K`-algebra homomorphisms `idempotentQuot ω.transpose⁻¹ →ₐ[K] K` (`idempotentsEquivAlgHom`), giving finiteness and `#idempotents(A) ≤ 2^(dim A)` for every finite-dimensional perfect evolution algebra `A` (`finite_idempotents_of_isPerfect`, `natCard_idempotents_le_two_pow`, `ncard_idempotents_le_two_pow`).
3. **Splitting off the reduced origin and odd-degree residue fields**: when `ω.det ≠ 0`, the origin maximal ideal `𝔪` of `idempotentQuot ω.transpose⁻¹` satisfies `𝔪 = 𝔪²`; Nakayama's lemma splits off a `(2^n - 1)`-dimensional quotient whose `K`-characters correspond to nonzero idempotents. Combined with `exists_maximal_odd_finrank_of_odd_finrank`, this yields existence of a nonzero idempotent whenever `K` admits no odd-degree field extension of degree `1 < d ≤ 2^n - 1` (`exists_isNonzeroIdempotent_of_no_odd_extension`), and in particular over every real closed field (`exists_isNonzeroIdempotent_of_isRealClosed`, `two_le_ncard_idempotents_of_isRealClosed`) and every algebraically closed field (`exists_isNonzeroIdempotent_of_isAlgClosed`).

**Main declarations**

- **Coordinate ring and exact dimension `2^n`**: `idempotentIdeal`, `idempotentQuot`, `mk_X_sq`, `span_squarefree_eq_top`, `linearIndependent_squarefree`, `idempotentQuotBasis`, `idempotentQuotEquiv`, `finrank_idempotentQuot`
- **Character bijection and `2^n` upper bound**: `mem_idempotents_ofMatrix_iff_sq_eq`, `idempotentsEquivAlgHom`, `finite_idempotents_ofMatrix_of_det_ne_zero`, `natCard_idempotents_ofMatrix_le_two_pow`, `ncard_idempotents_ofMatrix_le_two_pow`, `finite_idempotents_of_isPerfect`, `natCard_idempotents_le_two_pow`, `ncard_idempotents_le_two_pow`
- **Odd-extension theorem and real/algebraically closed corollaries**: `exists_maximal_odd_finrank_of_odd_finrank`, `exists_isNonzeroIdempotent_of_no_odd_extension`, `exists_isNonzeroIdempotent_of_no_odd_extension'`, `not_exists_odd_extension_of_isRealClosed`, `exists_isNonzeroIdempotent_of_isRealClosed`, `two_le_ncard_idempotents_of_isRealClosed`, `exists_isNonzeroIdempotent_of_isAlgClosed`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*; [Cabrera Casado, Siles Molina & Velasco 2016](https://doi.org/10.1016/j.laa.2016.01.007), *Evolution algebras of arbitrary dimension and their decompositions*; [Casas, Ladra, Omirov & Rozikov 2014](https://doi.org/10.1142/s1005386714000285), *On Evolution Algebras*


### Natural Vectors, Rank Criterion, and Complete Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.NaturalVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/NaturalVector.lean) · 30 public theorems · 5 definitions · 1,374 lines

Theory of natural vectors and complete evolution algebras (Boudi–Cabrera Casado–Siles Molina):

1. **Natural vectors (`EvolutionAlgebra.IsNaturalVector`)**: An element `u : E` is a *natural vector* over `K` if it belongs to a natural `K`-basis of `E`. We establish the basic API (`isNaturalVector_def`, `isNaturalVector_iff`, `IsNaturalVector.of_basis`, `IsNaturalVector.exists_basis`, `IsNaturalVector.isEvolutionAlgebra`, `IsNaturalVector.ne_zero`, `isNaturalVector_congr`).
2. **Natural-vector rank criterion**: For any natural vector `u` in a finite-dimensional evolution algebra `E` over a field `K` with natural basis `b`, the squares `{b i * b i | i ∈ support b u}` span a subspace of dimension at most `1` (`finrank_span_mul_self_le_one_of_isNaturalVector`), forcing `(support b u).card ≤ 1` whenever those squares are linearly independent (`card_support_le_one_of_isNaturalVector_of_linearIndependent`). When `u` is a nonzero idempotent (`u * u = u ≠ 0`), this span has dimension `1` in every characteristic (`finrank_span_mul_self_eq_one_of_isNaturalVector_of_isNonzeroIdempotent`), and over any field with `char K ≠ 2` (`[NeZero (2 : K)]`), `u` is a natural vector if and only if that span has dimension `1` (`isNaturalVector_iff_finrank_span_mul_self_eq_one_of_isNonzeroIdempotent`).
3. **Complete evolution algebras (`EvolutionAlgebra.IsComplete`)**: An evolution algebra `E` is complete if every non-unital subalgebra `S` admits a natural basis that extends to a natural basis of `E`. In any complete evolution algebra over a field `K`, every nonzero element `u` satisfying `u * u = c • u` is a natural vector (`IsComplete.isNaturalVector_of_mul_self_eq`), and every square-zero element lies in `NonAssocAlgebra.annihilator K E` (`IsComplete.mem_annihilator_of_mul_self_eq_zero`). Over an algebraically closed field, the nonzero basis squares `{b i * b i | b i * b i ≠ 0}` are linearly independent (`IsComplete.linearIndependent_mul_self_of_ne_zero`). For any natural basis `b`, projecting onto `I := {i : ι // b i * b i ≠ 0}` yields a surjective non-unital algebra homomorphism `projAnnihilator b hb : E →ₙₐ[K] OfMatrix ωBar` with kernel `NonAssocAlgebra.annihilator K E` and complete quotient model `OfMatrix ωBar` (`IsComplete.quotient_annihilator`).
4. **Non-vacuity and sharpness witnesses**: Explicit witnesses on `ℚ`, `ℝ`, and `ZMod 2` demonstrating non-basis natural idempotents, failure of the rank-one idempotent converse in characteristic `2`, a 2-dimensional complete non-perfect real evolution algebra whose nonzero basis squares are linearly dependent (showing sharpness of `[IsAlgClosed K]`), and failure of completeness on `OfMatrix (nonEvolutionSubalgMatrix ℚ)`.

**Main declarations**

- `EvolutionAlgebra.IsNaturalVector`, `EvolutionAlgebra.isNaturalVector_def`, `EvolutionAlgebra.isNaturalVector_iff`, `EvolutionAlgebra.IsNaturalVector.of_basis`, `EvolutionAlgebra.IsNaturalVector.exists_basis`, `EvolutionAlgebra.IsNaturalVector.isEvolutionAlgebra`, `EvolutionAlgebra.IsNaturalVector.ne_zero`, `EvolutionAlgebra.isNaturalVector_congr`
- `EvolutionAlgebra.finrank_span_mul_self_le_one_of_isNaturalVector`, `EvolutionAlgebra.card_support_le_one_of_isNaturalVector_of_linearIndependent`, `EvolutionAlgebra.finrank_span_mul_self_eq_one_of_isNaturalVector_of_isNonzeroIdempotent`, `EvolutionAlgebra.isNaturalVector_iff_finrank_span_mul_self_eq_one_of_isNonzeroIdempotent`
- `EvolutionAlgebra.IsComplete`, `EvolutionAlgebra.isComplete_def`, `EvolutionAlgebra.isComplete_iff`, `EvolutionAlgebra.IsComplete.isEvolutionAlgebra`, `EvolutionAlgebra.IsComplete.exists_naturalBasis_extension`, `EvolutionAlgebra.isComplete_congr`, `EvolutionAlgebra.IsComplete.isNaturalVector_of_mul_self_eq`, `EvolutionAlgebra.IsComplete.mem_annihilator_of_mul_self_eq_zero`, `EvolutionAlgebra.IsComplete.linearIndependent_mul_self_of_ne_zero`, `EvolutionAlgebra.projAnnihilator`, `EvolutionAlgebra.projAnnihilator_def`, `EvolutionAlgebra.projAnnihilator_apply`, `EvolutionAlgebra.surjective_projAnnihilator`, `EvolutionAlgebra.IsComplete.ker_projAnnihilator`, `EvolutionAlgebra.isComplete_of_surjective_ker_eq_annihilator`, `EvolutionAlgebra.IsComplete.quotient_annihilator`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Boudi, Cabrera Casado & Siles Molina 2022](https://doi.org/10.5565/publmat6612206), *Natural families in evolution algebras*; [Camacho, Khudoyberdiyev & Omirov 2019](https://doi.org/10.1007/s10468-018-9767-7), *On the Property of Subalgebras of Evolution Algebras*


### Annihilator Structure and Nilpotent Invariants of Complete Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.NilpotentComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/NilpotentComplete.lean) · 21 public theorems · 4 definitions · 953 lines

Direct-product equivalences, annihilator characterization, pairwise square-sum obstruction, and maximal nilpotency index invariants for complete evolution algebras over a field `K`:

1. **Direct products and zero-algebra extensions**:
- `EvolutionAlgebra.prodAlgEquiv`, `EvolutionAlgebra.ofMatrixCastEquiv`, `EvolutionAlgebra.ofMatrixSumEquivProd`, `EvolutionAlgebra.mul_eq_zero_ofMatrix_zero`, `EvolutionAlgebra.isComplete_ofMatrix_zero`, `EvolutionAlgebra.squareSubmodule_ofMatrix_zero`, `EvolutionAlgebra.isNilpotent_ofMatrix_zero`, `EvolutionAlgebra.squareSubmodule_prod`, `EvolutionAlgebra.finrank_squareSubmodule_prod`, `EvolutionAlgebra.finrank_squareSubmodule_eq_of_equiv`, `EvolutionAlgebra.finrank_squareSubmodule_ofMatrix_one`, `EvolutionAlgebra.isNilpotent_prod`, `EvolutionAlgebra.not_isNilpotent_ofMatrix_one_prod`.
2. **Annihilator characterization and square-sum obstruction**:
- `EvolutionAlgebra.annihilator_eq_span_mul_self_eq_zero`: in any complete evolution algebra `E` with natural basis `b`, `NonAssocAlgebra.annihilator K E` equals the span of `{b i | b i * b i = 0}`.
- `EvolutionAlgebra.not_exists_pair_mul_self_mem_annihilator`: over an algebraically closed field `K`, no sum `b i₁ * b i₁ + b i₂ * b i₂` (`i₁ ≠ i₂`) of nonzero basis squares can lie in `NonAssocAlgebra.annihilator K E`.
3. **Maximal nilpotency index and square dimension**:
- `EvolutionAlgebra.isNilpotentOfIndex_of_strictlyUpperTriangular_superdiag`: every `s`-dimensional (`1 ≤ s`) evolution algebra `OfMatrix ω` whose structure matrix `ω` is strictly upper-triangular with nonzero superdiagonal entries is nilpotent of maximal index `2 ^ (s - 1) + 1`.
- `EvolutionAlgebra.finrank_squareSubmodule_eq_of_isNilpotentOfIndex`: every `s`-dimensional (`1 ≤ s`) evolution algebra of maximal nilpotency index `2 ^ (s - 1) + 1` satisfies `Module.finrank K (NonAssocAlgebra.squareSubmodule K E') = s - 1`.

**Main declarations**

- `EvolutionAlgebra.prodAlgEquiv`, `EvolutionAlgebra.ofMatrixCastEquiv`, `EvolutionAlgebra.ofMatrixSumEquivProd`
- `EvolutionAlgebra.isComplete_ofMatrix_zero`, `EvolutionAlgebra.isNilpotent_ofMatrix_zero`
- `EvolutionAlgebra.squareSubmodule_prod`, `EvolutionAlgebra.finrank_squareSubmodule_prod`, `EvolutionAlgebra.finrank_squareSubmodule_eq_of_equiv`, `EvolutionAlgebra.finrank_squareSubmodule_ofMatrix_one`
- `EvolutionAlgebra.isNilpotent_prod`, `EvolutionAlgebra.not_isNilpotent_ofMatrix_one_prod`
- `EvolutionAlgebra.annihilator_eq_span_mul_self_eq_zero`
- `EvolutionAlgebra.not_exists_pair_mul_self_mem_annihilator`
- `EvolutionAlgebra.isNilpotentOfIndex_of_strictlyUpperTriangular_superdiag`
- `EvolutionAlgebra.finrank_squareSubmodule_eq_of_isNilpotentOfIndex`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Cabrera Casado, Siles Molina & Velasco 2016](https://doi.org/10.1016/j.laa.2016.01.007), *Evolution algebras of arbitrary dimension and their decompositions*; [Camacho, Khudoyberdiyev & Omirov 2019](https://doi.org/10.1007/s10468-018-9767-7), *On the Property of Subalgebras of Evolution Algebras*; [García‐Martínez & Pérez-Rodríguez 2026](https://doi.org/10.1007/s00013-026-02251-0), *A note on complete evolution algebras*; [Hegazi & Abdelwahab 2015](https://doi.org/10.1016/j.laa.2015.07.041), *Nilpotent evolution algebras over arbitrary fields*


### Completeness of Nilpotent Path Evolution Algebras and Zero Extensions

`PaperLib.Algebra.EvolutionAlgebra.NilpotentPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/NilpotentPath.lean) · 2 public theorems · 0 definitions · 568 lines

Proof that every nilpotent path evolution algebra `OfMatrix (nilpotentPathMatrix s K)` over a field `K` is complete, and that taking a direct product with a zero-matrix evolution algebra preserves completeness:

1. **Nilpotent path algebras (`EvolutionAlgebra.isComplete_nilpotentPath`)**: Every finite-dimensional nilpotent path evolution algebra `OfMatrix (nilpotentPathMatrix s K)` over a field `K` is complete.
2. **Zero-algebra extensions (`EvolutionAlgebra.isComplete_prod_zero`)**: If `B` is a finite-dimensional complete evolution `K`-algebra and `ι` is a finite index type, then `B × OfMatrix (0 : Matrix ι ι K)` is complete.

**Main declarations**

- `EvolutionAlgebra.isComplete_nilpotentPath`
- `EvolutionAlgebra.isComplete_prod_zero`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Camacho, Khudoyberdiyev & Omirov 2019](https://doi.org/10.1007/s10468-018-9767-7), *On the Property of Subalgebras of Evolution Algebras*; [García‐Martínez & Pérez-Rodríguez 2026](https://doi.org/10.1007/s00013-026-02251-0), *A note on complete evolution algebras*


### Classification of Nilpotent Complete Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.NilpotentStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/NilpotentStructure.lean) · 2 public theorems · 3 definitions · 1,198 lines

Structural classification of finite-dimensional nilpotent complete evolution algebras over an algebraically closed field `K`:

1. **Superdiagonal nonvanishing (`EvolutionAlgebra.superdiag_ne_zero_of_isNilpotent_of_isComplete`)**: In any strictly upper-triangular natural basis of a finite-dimensional nilpotent complete evolution algebra over an algebraically closed field, adjacent nonzero-square basis vectors have nonzero transition coefficients.
2. **Nilpotent classification (`EvolutionAlgebra.exists_iso_zero_or_nilMax_of_isNilpotent_of_isComplete`)**: Every `n`-dimensional nilpotent complete evolution algebra over an algebraically closed field `K` is isomorphic either to the `n`-dimensional zero evolution algebra `OfMatrix 0` or to `OfMatrix ω × OfMatrix 0`, where `ω` is `s × s` (`2 ≤ s ≤ n`) and `OfMatrix ω` is nilpotent of maximal index `2 ^ (s - 1) + 1`.

**Main declarations**

- `EvolutionAlgebra.superdiag_ne_zero_of_isNilpotent_of_isComplete`
- `EvolutionAlgebra.exists_iso_zero_or_nilMax_of_isNilpotent_of_isComplete`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Camacho, Khudoyberdiyev & Omirov 2019](https://doi.org/10.1007/s10468-018-9767-7), *On the Property of Subalgebras of Evolution Algebras*; [García‐Martínez & Pérez-Rodríguez 2026](https://doi.org/10.1007/s00013-026-02251-0), *A note on complete evolution algebras*


### Evolution Operator Matrices and Hadamard Characterizations

`PaperLib.Algebra.EvolutionAlgebra.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Operator.lean) · 20 public theorems · 3 definitions · 595 lines

Additional entrywise-power lemmas (`Matrix.entrywisePow_succ`, `Matrix.entrywisePow_two`, `Matrix.entrywisePow_diagonal`, `Matrix.entrywisePow_eq_self_of_zero_or_one`), column-pair Hadamard products (`Matrix.colPairHadamard`), matrix representations of evolution operators (`EvolutionAlgebra.opMatrix`), coordinatewise Hadamard multiplication (`EvolutionAlgebra.hadamardMul`), and Hadamard matrix characterizations of algebra endomorphisms, natural-basis transitions, and algebra automorphisms (including integer-power orbits `G ^ n * A * G ^ (-n)`).

**Main declarations**

- **Matrix Hadamard operations** (`Matrix`): `entrywisePow_succ`, `entrywisePow_two`, `entrywisePow_diagonal`, `entrywisePow_eq_self_of_zero_or_one`, `colPairHadamard`, `colPairHadamard_def`, `colPairHadamard_apply`, `colPairHadamard_diagonal_self`, `card_lt_pairs_fin`
- **Evolution operator matrix and Hadamard characterizations** (`EvolutionAlgebra`): `opMatrix`, `opMatrix_def`, `opMatrix_apply`, `opMatrix_eq_structureMatrix_transpose`, `mul_self_eq_sum_opMatrix`, `opMatrix_stdBasis`, `hadamardMul`, `hadamardMul_def`, `repr_hadamardMul`, `evolutionOp_hadamardMul`, `repr_mul_eq_opMatrix_mulVec`, `col_repr_mul_eq_opMatrix_mul_hadamard`, `forall_map_mul_iff_opMatrix_hadamard`, `isNaturalBasis_iff_opMatrix_colPairHadamard`, `opMatrix_eq_inv_mul_opMatrix_mul_entrywisePow`, `toMatrix_evolutionOp_eq_opMatrix_mul_entrywisePow_mul_inv`, `evolutionOp_eq_iff_opMatrix_mul_eq_mul_entrywisePow`, `opMatrix_map_algEquiv`, `toMatrix_evolutionOp_map_algEquiv`, `evolutionOp_map_algEquiv_eq_iff`, `toMatrix_evolutionOp_map_algEquiv_zpow`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Casas, Ladra, Omirov & Rozikov 2014](https://doi.org/10.1142/s1005386714000285), *On Evolution Algebras*; [Cabrera Casado, Siles Molina & Velasco 2017](https://doi.org/10.1016/j.laa.2017.02.015), *Classification of three-dimensional evolution algebras*


### Quadratic Idempotent Systems and the Solvability Conjecture

`PaperLib.Algebra.EvolutionAlgebra.QuadraticSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/QuadraticSystem.lean) · 24 public theorems · 6 definitions · 1,061 lines

Flags: states conjecture(s)

This module analyzes the quadratic matrix equation $x_i^2 = \sum_{j=1}^n A_{ij} x_j$ over algebraically closed fields and applies it to idempotents and solvability in finite-dimensional evolution algebras:

1. **Quadratic matrix equations over algebraically closed fields**:
- `EvolutionAlgebra.exists_ne_zero_sq_eq_mulVec`: for every invertible $n \times n$ matrix $A$ ($n \ge 1$) over an algebraically closed field $K$, the system $x_i^2 = \sum_j A_{ij} x_j$ admits a nonzero solution $x \in K^n$.
- `EvolutionAlgebra.exists_card_support_ge_two_sq_eq_mulVec`: when $n \ge 2$ and $\det A \neq 0$, there exists a solution $x \in K^n$ with at least two nonzero coordinates (proved in arbitrary characteristic via the $2^n$-dimensional coordinate ring `idempotentQuot A`, Jacobian non-singularity at solutions of support size at most $1$, and Nakayama's lemma).
- `EvolutionAlgebra.exists_isNonzeroIdempotent_card_support_ge_two_ofMatrix` and `EvolutionAlgebra.exists_isNonzeroIdempotent_card_support_ge_two`: every finite-dimensional perfect evolution algebra of dimension $n \ge 2$ over an algebraically closed field admits a nonzero idempotent whose support relative to a natural basis has cardinality at least $2$.
2. **Sharpness counterexamples**:
- `EvolutionAlgebra.not_exists_card_support_ge_two_fin1_complex`: over $\mathbb{C}$ in dimension $1$, the identity matrix has nonzero determinant while every vector has support size at most $1$.
- `EvolutionAlgebra.realCounterexampleMatrix`, `EvolutionAlgebra.det_realCounterexampleMatrix`, and `EvolutionAlgebra.realCounterexampleMatrix_solutions`: over $\mathbb{R}$ in dimension $3$, an invertible matrix whose only real solutions are $(0, 0, 0)$ and $(1, 0, 0)$.
3. **Canonical open-conjecture predicate (`EvolutionAlgebra.SolvabilityConjecture`)**:
- Formulates the García-Martínez--Pérez-Rodríguez solvability conjecture for finite-dimensional complex evolution algebras (`solvabilityConjecture_def`, `solvabilityConjecture_iff`), proves the unconditional implications (`not_isSolvable_of_exists_isNonzeroIdempotent` and `nonzeroIdempotents_eq_empty_iff_eq_zero_of_mulVec_sq`), establishes the conjecture unconditionally in dimensions $1$ and $2$ (`solvabilityConjecture_of_finrank_eq_one`, `solvabilityConjecture_of_finrank_eq_two`), and records the two non-solvable $2$-dimensional complex test matrices `solvableTestMatrix₁` and `solvableTestMatrix₂`.

**Main declarations**

- **Quadratic systems over algebraically closed fields**: `exists_ne_zero_sq_eq_mulVec`, `exists_card_support_ge_two_sq_eq_mulVec`, `exists_isNonzeroIdempotent_card_support_ge_two_ofMatrix`, `exists_isNonzeroIdempotent_card_support_ge_two`
- **Sharpness counterexamples**: `not_exists_card_support_ge_two_fin1_complex`, `realCounterexampleMatrix`, `realCounterexampleMatrix_def`, `realCounterexampleMatrix_apply`, `det_realCounterexampleMatrix`, `realCounterexampleMatrix_solutions`, `forall_card_support_le_one_realCounterexampleMatrix`
- **Solvability conjecture and low-dimensional verification**: `SolvabilityConjecture`, `solvabilityConjecture_def`, `solvabilityConjecture_iff`, `not_isSolvable_of_exists_isNonzeroIdempotent`, `nonzeroIdempotents_eq_empty_iff_eq_zero_of_mulVec_sq`, `solvabilityConjecture_of_finrank_eq_one`, `solvabilityConjecture_of_finrank_eq_two`, `solvableTestMatrix₁`, `solvableTestMatrix₁_def`, `solvableTestMatrix₁_apply`, `stdBasis_zero_mem_nonzeroIdempotents_solvableTestMatrix₁`, `not_isSolvable_ofMatrix_solvableTestMatrix₁`, `solvableTestMatrix₂`, `solvableTestMatrix₂_def`, `solvableTestMatrix₂_apply`, `stdBasis_zero_mem_nonzeroIdempotents_solvableTestMatrix₂`, `not_isSolvable_ofMatrix_solvableTestMatrix₂`

**Literature-linked results**

- *conjecture, exact match* — Formulates the Garcia-Martinez-Perez-Rodriguez open solvability conjecture for finite-dimensional complex evolution algebras. (1 declaration; García‐Martínez & Pérez-Rodríguez 2026; Ladra, Páez-Guillán & Pérez-Rodríguez 2025)

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [García‐Martínez & Pérez-Rodríguez 2026](https://doi.org/10.1007/s00013-026-02251-0), *A note on complete evolution algebras*; [Ladra, Páez-Guillán & Pérez-Rodríguez 2025](https://doi.org/10.1007/s13398-025-01752-x), *On the subalgebra lattice of solvable evolution algebras*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*; [Casas, Ladra, Omirov & Rozikov 2014](https://doi.org/10.1142/s1005386714000285), *On Evolution Algebras*


### Structure Theory of Evolution Algebras: Simplicity, Fragmentation, and Nilpotency

`PaperLib.Algebra.EvolutionAlgebra.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Structure.lean) · 21 public theorems · 3 definitions · 879 lines

This module develops the structural classification theorems for finite-dimensional evolution algebras over an arbitrary field `K` with natural basis `b : Module.Basis ι K A`, together with specializations to the canonical matrix model `EvolutionAlgebra.OfMatrix ω`:

1. **Simplicity and absolute simplicity (`\label{thm:evo_simplicity}`)**: A finite-dimensional evolution `K`-algebra `A` is simple if and only if `Nonempty ι`, `A` is perfect (`A² = A`), and its associated digraph `assocDigraph b` is strongly connected. In the matrix model `OfMatrix ω`, simplicity is equivalent to `Nonempty ι ∧ ω.det ≠ 0 ∧ (matrixDigraph ω).IsStronglyConnected`, and is therefore invariant under arbitrary field extensions `K →+* L` (absolute simplicity).
2. **Connected-component fragmentation and indecomposability (`\label{thm:evo_fragmentation}`)**: The submodules `componentSubmodule b C := Submodule.span K (b '' C.carrier)` indexed by the weakly connected components `C : (assocDigraph b).WCC` are pairwise orthogonal two-sided ideals forming an internal direct sum decomposition `DirectSum.IsInternal (componentSubmodule b)`. For a non-degenerate evolution algebra with `Nonempty ι`, the inclusive underlying simple graph `(assocDigraph b).toSimpleGraphInclusive` is connected if and only if `A` is indecomposable as a direct sum of two proper nonzero two-sided ideals, and every nonzero indecomposable direct summand ideal coincides with a unique `componentSubmodule b C`.
3. **Nilpotency equivalences and the sharp `2^{n - 1} + 1` bound (`\label{thm:evo_nilpotency_tfae}`, `\label{thm:evo_nilpotency_bound}`)**: Over any field `K`, principal-nilness, right-nilpotency, nilpotency, directed acyclicity of `assocDigraph b`, and existence of a strictly upper-triangular relabeling of `structureMatrix b` are equivalent (`nilpotent_tfae`). Every nilpotent `n`-dimensional evolution algebra (`1 ≤ n`) satisfies `A^{2^{n - 1} + 1} = ⊥`, and this index is attained for every `n ≥ 1` by `OfMatrix (nilpotentPathMatrix n K)`.

**Main declarations**

- **Simplicity**: `isSimple_iff_nonempty_isPerfect_and_isStronglyConnected`, `isSimple_iff_isPerfect_and_isStronglyConnected`, `isSimple_ofMatrix_iff`, `isSimple_baseChange_iff`
- **Fragmentation & indecomposability**: `componentSubmodule`, `componentSubmodule_def`, `mem_componentSubmodule_iff`, `basis_mem_componentSubmodule`, `isTwoSidedIdealSubmodule_componentSubmodule`, `mul_eq_zero_of_ne_wcc`, `isInternal_componentSubmodule`, `isConnected_toSimpleGraphInclusive_iff_indecomposable`, `eq_componentSubmodule_of_indecomposable_directSum`
- **Nilpotency & sharp bound**: `nilpotent_tfae`, `isNilpotent_iff_isAcyclic`, `isNilpotent_iff_isPrincipalNil`, `isNilpotent_iff_isRightNilpotent`, `isNilpotent_iff_exists_strictlyUpperTriangular`, `lowerPower_eq_bot_of_isNilpotent`, `isNilpotentOfIndex_nilpotentPathMatrix`
- **Nontrivial witnesses**: `isSimple_ofMatrix_cyclic_fin2_rat`, `not_isSimple_ofMatrix_diag_fin2_rat`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Cabrera Casado, Siles Molina & Velasco 2016](https://doi.org/10.1016/j.laa.2016.01.007), *Evolution algebras of arbitrary dimension and their decompositions*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*; [Casas, Ladra, Omirov & Rozikov 2014](https://doi.org/10.1142/s1005386714000285), *On Evolution Algebras*; [Hegazi & Abdelwahab 2015](https://doi.org/10.1016/j.laa.2015.07.041), *Nilpotent evolution algebras over arbitrary fields*; [Elduque & Labra 2016](https://doi.org/10.1016/j.laa.2016.04.025), *On nilpotent evolution algebras*


### Subalgebra Lattices, Semimodularity, and Basic Ideals of Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.SubalgebraLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/SubalgebraLattice.lean) · 34 public theorems · 11 definitions · 1,424 lines

Theory of quotients of non-associative algebras by two-sided ideal submodules, the subalgebra lattice correspondence theorem, upper and lower semimodularity criteria for finite-dimensional solvable and supersolvable non-associative algebras (Towers, Anquela, Siciliano–Towers, Barnes), solvability indices, annihilator characterization, and basic (coordinate) ideals of evolution algebras and their quotients.

**Main declarations**

- **Quotients by two-sided ideals** (`NonAssocAlgebra`): `IdealQuotient`, `idealQuotientMk`, `idealQuotientMk_surjective`, `idealQuotientMk_eq_zero_iff`, `idealQuotientMk_eq_iff`, `toLinearMap_idealQuotientMk`, `ker_toLinearMap_idealQuotientMk`, `idealSubalgebra`, `subalgebraQuotientOrderIso`, `isUpperModular_subalgebra_idealQuotient_iff`, `IsUpperModularLattice.subalgebra_idealQuotient`
- **Semimodularity, modularity, and supersolvability** (`NonAssocAlgebra`): `IsQuasiIdeal`, `IsJAlgebra`, `IsSupersolvable`, `isModularLattice_subalgebra_tfae`, `isLowerModularLattice_subalgebra_iff_isJAlgebra`, `IsSupersolvable.isLowerModularLattice_subalgebra`
- **Solvability index and basic ideals** (`NonAssocAlgebra`, `EvolutionAlgebra`): `NonAssocAlgebra.IsSolvableOfIndex`, `EvolutionAlgebra.annihilator_eq_span_basis_mul_self_eq_zero`, `EvolutionAlgebra.IsBasicIdeal`, `EvolutionAlgebra.isTwoSidedIdealSubmodule_span_image_of_closed`, `EvolutionAlgebra.isBasicIdeal_span_image_of_closed`, `EvolutionAlgebra.isEvolutionAlgebra_idealQuotient`, `EvolutionAlgebra.quotientNaturalBasis`, `EvolutionAlgebra.isNaturalBasis_quotientNaturalBasis`, `EvolutionAlgebra.isBasicIdeal_quotient_iff`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; Birkhoff 1940, *Lattice Theory*; [Towers 1973](https://doi.org/10.1112/plms/s3-27.3.440), *A Frattini Theory for Algebras*; [Ladra, Páez-Guillán & Pérez-Rodríguez 2025](https://doi.org/10.1007/s13398-025-01752-x), *On the subalgebra lattice of solvable evolution algebras*; [Cabrera Casado, Kanuni & Siles Molina 2019](https://doi.org/10.1016/j.laa.2019.01.010), *Basic ideals in evolution algebras*


### Basis Support, Orthogonality, and Coordinate Ideals of Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.Support` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/Support.lean) · 54 public theorems · 9 definitions · 759 lines

Theory of coordinate support relative to a module basis (`EvolutionAlgebra.support`), characteristic-free disjoint-support multiplication in evolution algebras, the Elduque–Labra support-orthogonality criterion, and the coordinate-ideal theorem for finite-dimensional perfect evolution algebras over a field (Boudi–Cabrera Casado–Siles Molina), together with sharp three-dimensional counterexamples when perfection is dropped.

**Main declarations**

- **Basis support and coordinate spans** (`EvolutionAlgebra`): `support`, `support_def`, `mem_support_iff`, `support_zero`, `support_eq_empty_iff`, `support_nonempty_iff`, `support_basis`, `support_smul_subset`, `support_smul`, `support_add_subset`, `support_neg`, `support_sub_subset`, `sum_support_smul_basis`, `disjoint_support_iff`, `mem_span_image_iff_support_subset`, `mem_span_coe_finset_iff_support_subset`
- **Disjoint-support multiplication** (`EvolutionAlgebra`): `IsNaturalBasis.mul_eq_sum_support`, `IsNaturalBasis.mul_basis_eq_smul_mul_self`, `IsNaturalBasis.mul_eq_zero_of_disjoint_support`, `IsNaturalBasis.mul_self_add_of_disjoint_support`, `IsNaturalBasis.isTwoSidedIdealSubmodule_iff_isRightIdealSubmodule`
- **Support orthogonality for perfect evolution algebras** (`EvolutionAlgebra`): `mul_eq_zero_iff_disjoint_support`, `mul_self_eq_zero_iff`
- **Coordinate ideals of perfect evolution algebras** (`EvolutionAlgebra`): `submoduleSupport`, `submoduleSupport_def`, `mem_submoduleSupport_iff`, `eq_span_submoduleSupport_of_isRightIdealSubmodule`, `existsUnique_finset_eq_span_of_isRightIdealSubmodule`, `existsUnique_finset_eq_span_of_isTwoSidedIdealSubmodule`
- **Separating witnesses without perfection** (`EvolutionAlgebra`): `nonBasicIdealMatrix`, `finrank_ofMatrix_nonBasicIdealMatrix_rat`, `isNonDegenerate_ofMatrix_nonBasicIdealMatrix_rat`, `not_isPerfect_ofMatrix_nonBasicIdealMatrix_rat`, `exists_mul_eq_zero_and_not_disjoint_support_nonBasicIdealMatrix`, `nonBasicIdeal`, `isTwoSidedIdealSubmodule_nonBasicIdeal`, `not_exists_set_nonBasicIdeal_eq_span`, `not_exists_finset_nonBasicIdeal_eq_span`, `nonEvolutionSubalgMatrix`, `finrank_ofMatrix_nonEvolutionSubalgMatrix`, `not_isPerfect_ofMatrix_nonEvolutionSubalgMatrix`, `nonEvolutionGenU`, `nonEvolutionGenW`, `nonEvolutionSubalg`, `linearIndependent_nonEvolutionGen`, `nonEvolutionSubalgBasis`, `finrank_nonEvolutionSubalg`, `not_isNaturalBasis_nonEvolutionSubalg`, `not_isEvolutionAlgebra_nonEvolutionSubalg`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*; [Cabrera Casado, Siles Molina & Velasco 2016](https://doi.org/10.1016/j.laa.2016.01.007), *Evolution algebras of arbitrary dimension and their decompositions*; [Boudi, Cabrera Casado & Siles Molina 2022](https://doi.org/10.5565/publmat6612206), *Natural families in evolution algebras*; [Cabrera Casado, Kanuni & Siles Molina 2019](https://doi.org/10.1016/j.laa.2019.01.010), *Basic ideals in evolution algebras*


### Unique Natural Bases, Property (2LI), and Support-Rank Rigidity

`PaperLib.Algebra.EvolutionAlgebra.UniqueBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/UniqueBasis.lean) · 16 public theorems · 5 definitions · 990 lines

The Boudi--Cabrera Casado--Siles Molina support-rank theorem (`mul_self_eq_zero_of_mem_support`, `finrank_span_mul_self_support_eq_one`), Property (2LI) (`HasProperty2LI`), natural-basis uniqueness (`HasUniqueNaturalBasis`, `hasUniqueNaturalBasis_iff_hasProperty2LI`), degenerate non-uniqueness in dimension `≥ 2`, and the monomial automorphism semidirect-product embedding (`monomialAutHom`, `injective_monomialAutHom_of_hasProperty2LI`).

**Main declarations**

- **Boudi--Cabrera Casado--Siles Molina support-rank theorem** (`EvolutionAlgebra`): `mul_self_eq_zero_of_mem_support`, `finrank_span_mul_self_support_eq_one`
- **Monomial basis equivalence and unique natural bases** (`EvolutionAlgebra`): `IsMonomialBasisEquiv`, `isMonomialBasisEquiv_def`, `isMonomialBasisEquiv_iff`, `HasUniqueNaturalBasis`, `hasUniqueNaturalBasis_def`, `hasUniqueNaturalBasis_iff`, `hasUniqueNaturalBasis_iff_of_isNaturalBasis`, `IsNaturalBasis.isMonomialBasisEquiv_of_hasUniqueNaturalBasis`
- **Property (2LI) and characterization of unique natural bases** (`EvolutionAlgebra`): `HasProperty2LI`, `hasProperty2LI_def`, `hasProperty2LI_iff`, `hasProperty2LI_iff_forall_smul_eq_zero`, `hasProperty2LI_of_isMonomialBasisEquiv`, `HasUniqueNaturalBasis.of_hasProperty2LI`, `exists_naturalBasis_pair_of_mul_self_eq_smul`, `hasUniqueNaturalBasis_iff_hasProperty2LI`, `not_hasUniqueNaturalBasis_and_not_hasProperty2LI_of_not_isNonDegenerate`
- **Monomial automorphism embedding** (`EvolutionAlgebra`): `monomialSemidirectAction`, `monomialSemidirectAction_apply`, `monomialAutHom`, `monomialAutHom_apply_basis`, `injective_monomialAutHom_of_hasProperty2LI`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Boudi, Cabrera Casado & Siles Molina 2022](https://doi.org/10.5565/publmat6612206), *Natural families in evolution algebras*; [Elduque & Labra 2015](https://doi.org/10.1142/s0219498815501030), *Evolution algebras and graphs*


### Upper Annihilating Series, Type Invariants, and Derivations of Evolution Algebras

`PaperLib.Algebra.EvolutionAlgebra.UpperAnnihilating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/EvolutionAlgebra/UpperAnnihilating.lean) · 17 public theorems · 2 definitions · 441 lines

Basis characterizations, dimension formulas, stabilization, nilpotency criteria, isomorphism invariance of the annihilating type, and the natural-basis linear system characterizing derivations for evolution algebras.

**Main declarations**

- **Basis spans for annihilators** (`EvolutionAlgebra`): `mem_annihilator_basis_iff`, `annihilator_eq_span`, `mem_upperAnnihilatingSeries_succ_basis_iff`, `upperAnnihilatingSeries_succ_eq_span`, `upperAnnihilatingSeries_eq_span`, `upperAnnihilatingSeries_mono`
- **Dimension, stabilization, nilpotency, and type** (`EvolutionAlgebra`): `finrank_upperAnnihilatingSeries`, `finrank_annihilator`, `upperAnnihilatingSeries_eq_of_ge_finrank`, `upperAnnihilatingSeries_eq_of_ge_card`, `isNilpotent_iff_upperAnnihilatingSeries_card_eq_top`, `isNilpotent_iff_exists_upperAnnihilatingSeries_eq_top`, `annihilatingStep`, `annihilatingType`, `annihilatingStep_congr`, `annihilatingType_congr`
- **Derivations in a natural basis** (`EvolutionAlgebra`): `mem_derivationLieAlgebra_iff_repr`

**Sources**: [Tian 2008](https://doi.org/10.1007/978-3-540-74284-5), *Evolution Algebras and their Applications*; [Hegazi & Abdelwahab 2015](https://doi.org/10.1016/j.laa.2015.07.041), *Nilpotent evolution algebras over arbitrary fields*; [Elduque & Labra 2016](https://doi.org/10.1016/j.laa.2016.04.025), *On nilpotent evolution algebras*; [Cadavid, Rodiño Montoya & Rodriguez 2018](https://doi.org/10.1080/03081087.2018.1541962), *Characterization theorems for the spaces of derivations of evolution algebras associated to graphs*


