# Idempotents

Area `PaperLib.RingTheory.Idempotents` of DeepMind's PaperLib: 26 modules, 1,280 public theorems, 183 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adjoin` | 25 | Adjoining Idempotents to a Subring |
| `Baer` | 62 | Baer, p.p., p.q.-Baer, Semicentral Idempotent, and Property `(a.c.)` Rings |
| `BaerRickartRing` | 23 | Projective Characterizations of Baer and Rickart (p.p.) Rings, Lambek's Criterion, and Small's |
| `BaerWitnesses` | 14 | Concrete Baer, p.p., p.q.-Baer, and Property `(a.c.)` Ring Witnesses |
| `CentralBoolean` | 98 | Peirce Shears, Abelian Rings, Central Boolean Algebras, and Block Decompositions |
| `CleanExchange` | 64 | Clean Elements, Nicholson Exchange Rings, and Universal Idempotent Lifting |
| `EndomorphismBaer` | 35 | Endomorphism Annihilators, Baer/Rickart Modules, and Prime Modules |
| `Equivalence` | 87 | Kaplansky--von Neumann Equivalence, Unit Conjugacy, and Kato's Intertwiner |
| `InvolutionClean` | 41 | Involution Elements and Rings with the Involution Property |
| `Levitzki` | 10 | Levitzki's Nilpotent-Element-to-Matrix-Unit Corner Theorem |
| `NonDedekindFinite` | 19 | Matrix Corners in Non-Dedekind-Finite Rings |
| `Peirce` | 64 | Two-Sided Peirce Matrix Decompositions and Matrix Ring Reconstruction |
| `Polynomial` | 7 | Idempotents and Reversibility in Polynomial, Power Series, and Laurent Polynomial Rings |
| `Reflexive` | 74 | Reflexive and Idempotent Reflexive Left Ideals and Semirings |
| `ReflexiveMatrix` | 18 | Reflexive Rings, Matrix Invariance, Upper-Triangular Subrings, and Hierarchy Separations |
| `RickartStar/Basic` | 111 | Bundled Star Projections and Rickart $*$-Rings |
| `RickartStar/ProjectionLattice` | 87 | Projection Lattices, Regularity, and Baer $*$-Rings |
| `RickartStar/StarOrders` | 89 | Classical Star, Sharp, and Core Partial Orders on Rickart $*$-Rings |
| `Semicentral` | 80 | Semicentral Idempotents, Left Minimal Idempotents, MELT Rings, and Left Quasi-Duo Rings |
| `Semipotent` | 45 | Potent Rings, Semipotent Permanence, Regularity Bridges, Levitzki's Lemma, and Clean Corners |
| `UniquelyClean` | 44 | Uniquely Clean Rings and Trivial Square-Zero Extensions |
| `UniquelyClean/Basic` | 23 | Boolean and Uniquely Nil-Clean Rings |
| `UniquelyClean/UnipotentUnits` | 23 | Rings with Unipotent Units and Connell's Nil Augmentation Ideal Theorem |
| `VonNeumannRegular/Basic` | 44 | Strongly Regular, Unit-Regular, $\pi$-Regular, and Semiregular Rings |
| `VonNeumannRegular/Levitzki` | 28 | Levitzki's Matrix-Unit Lemma and $2 \times 2$ Matrix Corners in Non-Reduced Rings |
| `WeaklyClean` | 65 | Weakly Clean, Semiclean, Almost Clean, and Exchange Rings |

### Adjoining Idempotents to a Subring

`PaperLib.RingTheory.Idempotents.Adjoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Adjoin.lean) · 25 public theorems · 3 definitions · 433 lines

This module develops the subring $A[S] \le B$ generated over a subring $A \le B$ by a subset $S \subseteq B$ (`Subring.adjoinIdempotents A S`) and its specialization $A[E(B)]$ to the set $E(B) = \{e \in B \mid e^2 = e\}$ of all idempotents of $B$ (`Subring.adjoinAllIdempotents A`):

1. **Basic closure and lattice API**: containment `A ≤ A[S]`, `S ⊆ A[S]`, monotonicity in both arguments, fixed-point characterizations (`A[S] = A ↔ S ⊆ A`, `A[E(B)] = A ↔ E(B) ⊆ A`), idempotence of `adjoinIdempotents` and `adjoinAllIdempotents`, and stability when $B$ has no zero divisors.
2. **Orthogonal idempotent partition decomposition**: over a commutative ring $B$, if $S \subseteq E(B)$, every element $x \in A[S]$ is a finite orthogonal idempotent sum $x = \sum_{i=1}^n a_i f_i$ with $a_i \in A$ and pairwise orthogonal idempotents $f_i \in A[S]$ summing to $1$ (`Subring.mem_adjoinIdempotents_iff_exists_orthogonal_sum`), and $A[E(B)] = \{\sum_{i=1}^n a_i e_i \mid n \in \mathbb{N},\; a_i \in A,\; e_i \in E(B)\}$ (`Subring.mem_adjoinAllIdempotents_iff`).
3. **Concrete non-Baer example on $\mathbb{Z} \times \mathbb{Z}$**: the parity subring $P = \{(m, n) \in \mathbb{Z} \times \mathbb{Z} \mid 2 \mid m - n\}$ (`Subring.intProdParity`) is proper (`P ≠ ⊤`) and non-Baer (`¬ PaperLib.CommRing.IsBaer P`), yet adjoining all idempotents of $\mathbb{Z} \times \mathbb{Z}$ yields `Subring.adjoinAllIdempotents intProdParity = ⊤`, strictly enlarging $P$ to $\mathbb{Z} \times \mathbb{Z}$.

**Main declarations**

- `Subring.adjoinIdempotents`, `Subring.adjoinIdempotents_def`, `Subring.adjoinAllIdempotents`, `Subring.adjoinAllIdempotents_def`.
- `Subring.le_adjoinIdempotents`, `Subring.subset_adjoinIdempotents`, `Subring.le_adjoinAllIdempotents`, `Subring.isIdempotentElem_mem_adjoinAllIdempotents`, `Subring.adjoinIdempotents_mono_left`, `Subring.adjoinIdempotents_mono_right`, `Subring.adjoinAllIdempotents_mono`, `Subring.adjoinIdempotents_eq_self`, `Subring.adjoinIdempotents_eq_self_iff`, `Subring.adjoinIdempotents_adjoinIdempotents`, `Subring.adjoinAllIdempotents_eq_self`, `Subring.adjoinAllIdempotents_eq_self_iff`, `Subring.adjoinAllIdempotents_adjoinAllIdempotents`, `Subring.adjoinAllIdempotents_top`, `Subring.adjoinAllIdempotents_eq_self_of_noZeroDivisors`.
- `Subring.mem_adjoinIdempotents_iff_exists_orthogonal_sum`, `Subring.mem_adjoinAllIdempotents_iff`.
- `Subring.intProdParity`, `Subring.intProdParity_def`, `Subring.mem_intProdParity_iff`, `Subring.intProdParity_ne_top`, `Subring.not_isBaer_intProdParity`, `Subring.adjoinAllIdempotents_intProdParity`, `Subring.lt_adjoinAllIdempotents_intProdParity`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Adjoin` covering subrings generated by adjoining families or all idempotents of an associative ring, with non-Baer separation witnesses. (25 declarations; Lam 1999; Berberian 1972)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*


### Baer, p.p., p.q.-Baer, Semicentral Idempotent, and Property `(a.c.)` Rings

`PaperLib.RingTheory.Idempotents.Baer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Baer.lean) · 62 public theorems · 9 definitions · 988 lines

This module develops reusable noncommutative ring-theoretic infrastructure for left and right semicentral idempotents, Baer rings, right and left p.p. (Rickart) rings, right and left principally quasi-Baer (p.q.-Baer) rings, and Hong--Kim--Lee--Nielsen Property `(a.c.)` (see `PaperLib.RingTheory.Idempotents.BaerWitnesses` for concrete matrix, modular, and subring witnesses):

- **Left and right semicentral idempotents**: `Ring.IsLeftSemicentral` (`e² = e` and `∀ r, r * e = e * r * e`) and `Ring.IsRightSemicentral` (`e² = e` and `∀ r, e * r = e * r * e`), opposite-ring duality (`Ring.op_isLeftSemicentral_iff`, `Ring.op_isRightSemicentral_iff`), centrality bridges (`Ring.IsLeftSemicentral.of_mem_center`, `Ring.IsRightSemicentral.of_mem_center`, `Ring.isLeftSemicentral_iff_isIdempotentElem`, `Ring.isRightSemicentral_iff_isIdempotentElem`), and Birkenmeier--Kim--Park multiplicative closure and principal ideal intersection laws (`Ring.IsLeftSemicentral.mul`, `Ring.IsLeftSemicentral.span_op_inf`, `Ring.IsLeftSemicentral.list_prod`, `Ring.IsLeftSemicentral.iInf_span_op_list`, and right-sided duals).
- **Baer, p.p., and p.q.-Baer rings**: `Ring.IsBaer`, `Ring.IsRightPP`, `Ring.IsLeftPP`, `Ring.IsRightPQBaer`, and `Ring.IsLeftPQBaer`; Kaplansky's left--right symmetry for Baer rings (`Ring.isBaer_mulOpposite_iff`, `Ring.IsBaer.exists_isIdempotentElem_leftAnnihilator`) and opposite dualities for p.p. and p.q.-Baer rings; semicentral idempotent generators for p.q.-Baer rings (`Ring.IsRightPQBaer.exists_isLeftSemicentral`, `Ring.IsLeftPQBaer.exists_isRightSemicentral`); hierarchy implications and abelian p.p.-to-p.q.-Baer bridges (`Ring.IsRightPP.toIsRightPQBaer_of_isIdempotentCentral`, `Ring.IsLeftPP.toIsLeftPQBaer_of_isIdempotentCentral`); and `IsDomain` instances.
- **Property `(a.c.)` and Malki--Louzari criteria**: `Ring.HasRightAnnihilatorCondition` and `Ring.HasLeftAnnihilatorCondition`, element-multiple characterizations (`Ring.hasRightAnnihilatorCondition_iff_mul_right`, `Ring.hasLeftAnnihilatorCondition_iff_mul_left`), opposite duality, Malki--Louzari (2024) Propositions 2.1 and 2.3 (`Ring.IsRightPQBaer.toHasRightAnnihilatorCondition`, `Ring.IsLeftPQBaer.toHasLeftAnnihilatorCondition`, `Ring.IsRightPP.toHasRightAnnihilatorCondition_of_isIdempotentCentral`, `Ring.IsLeftPP.toHasLeftAnnihilatorCondition_of_isIdempotentCentral`), and `RingEquiv` invariance across all seven ring classes.

**Main declarations**

- `Ring.mem_span_singleton_op_iff_mul_eq_self`, `Ring.IsLeftSemicentral`, `Ring.IsRightSemicentral`, `Ring.isLeftSemicentral_def`, `Ring.isLeftSemicentral_iff`, `Ring.isRightSemicentral_def`, `Ring.isRightSemicentral_iff`, `Ring.op_isLeftSemicentral_iff`, `Ring.op_isRightSemicentral_iff`, `Ring.IsLeftSemicentral.of_mem_center`, `Ring.IsRightSemicentral.of_mem_center`, `Ring.isLeftSemicentral_iff_isIdempotentElem`, `Ring.isRightSemicentral_iff_isIdempotentElem`, `Ring.IsLeftSemicentral.mul`, `Ring.IsRightSemicentral.mul`, `Ring.IsLeftSemicentral.span_op_inf`, `Ring.IsRightSemicentral.span_inf`, `Ring.IsLeftSemicentral.list_prod`, `Ring.IsLeftSemicentral.iInf_span_op_list`, `Ring.IsRightSemicentral.list_prod`, `Ring.IsRightSemicentral.iInf_span_list`.
- `Ring.IsBaer`, `Ring.IsRightPP`, `Ring.IsLeftPP`, `Ring.IsRightPQBaer`, `Ring.IsLeftPQBaer`, `Ring.isBaer_iff`, `Ring.isRightPP_iff`, `Ring.isLeftPP_iff`, `Ring.isRightPQBaer_iff`, `Ring.isLeftPQBaer_iff`, `Ring.IsBaer.exists_isIdempotentElem_rightAnnihilator_all`, `Ring.isBaer_mulOpposite_iff`, `Ring.IsBaer.exists_isIdempotentElem_leftAnnihilator`, `Ring.isLeftPP_iff_isRightPP_mulOpposite`, `Ring.isLeftPQBaer_iff_isRightPQBaer_mulOpposite`, `Ring.IsRightPQBaer.exists_isLeftSemicentral`, `Ring.IsLeftPQBaer.exists_isRightSemicentral`, `Ring.IsBaer.toIsRightPQBaer`, `Ring.IsBaer.toIsLeftPQBaer`, `Ring.IsBaer.toIsRightPP`, `Ring.IsBaer.toIsLeftPP`, `Ring.IsRightPP.toIsRightPQBaer_of_isIdempotentCentral`, `Ring.IsLeftPP.toIsLeftPQBaer_of_isIdempotentCentral`, `Ring.IsBaer.of_isDomain`, `Ring.IsRightPP.of_isDomain`, `Ring.IsLeftPP.of_isDomain`, `Ring.HasRightAnnihilatorCondition`, `Ring.HasLeftAnnihilatorCondition`, `Ring.hasRightAnnihilatorCondition_iff`, `Ring.hasLeftAnnihilatorCondition_iff`, `Ring.hasRightAnnihilatorCondition_iff_mul_right`, `Ring.hasLeftAnnihilatorCondition_iff_mul_left`, `Ring.hasLeftAnnihilatorCondition_iff_hasRightAnnihilatorCondition_mulOpposite`, `Ring.IsRightPQBaer.toHasRightAnnihilatorCondition`, `Ring.IsLeftPQBaer.toHasLeftAnnihilatorCondition`, `Ring.IsBaer.toHasRightAnnihilatorCondition`, `Ring.IsBaer.toHasLeftAnnihilatorCondition`, `Ring.IsRightPP.toHasRightAnnihilatorCondition_of_isIdempotentCentral`, `Ring.IsLeftPP.toHasLeftAnnihilatorCondition_of_isIdempotentCentral`, `RingEquiv.isBaer_iff`, `RingEquiv.isRightPP_iff`, `RingEquiv.isLeftPP_iff`, `RingEquiv.isRightPQBaer_iff`, `RingEquiv.isLeftPQBaer_iff`, `RingEquiv.hasRightAnnihilatorCondition_iff`, `RingEquiv.hasLeftAnnihilatorCondition_iff`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Baer` covering left/right semicentral idempotents, Baer rings, Rickart (p.p.) rings, principally quasi-Baer (p.q.-Baer) rings, and Hong–Kim–Lee–Nielsen Property (a.c.). (62 declarations; Berberian 1972; Kaplansky 1956; Birkenmeier, Kim & Park 2001; Hong, Kim, Lee & Nielsen 2009)

**Sources**: [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*; [Kaplansky 1956](https://openalex.org/W1533684288), *Rings of operators*; [Birkenmeier, Kim & Park 2001](https://doi.org/10.1081/agb-100001530), *Principally Quasi-baer Rings*; [Hong, Kim, Lee & Nielsen 2009](https://doi.org/10.1016/j.jpaa.2009.01.005), *The minimal prime spectrum of rings with annihilator conditions*; [Malki & Louzari 2023](https://doi.org/10.13069/jacodesmath.v11i2.260), *Rings with annihilator condition and their extensions*


### Projective Characterizations of Baer and Rickart (p.p.) Rings, Lambek's Criterion, and Small's

`PaperLib.RingTheory.Idempotents.BaerRickartRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/BaerRickartRing.lean) · 23 public theorems · 0 definitions · 802 lines

Theorem

**Main results**

- Idempotent annihilators & complements: `Ring.leftAnnihilator_singleton_idempotent`, `Ring.rightAnnihilator_singleton_idempotent`, `IsIdempotentElem.isCompl_span_one_sub`, `IsIdempotentElem.isCompl_span_mulOpposite_one_sub`, `Ring.isRightPP_iff_isLeftPP_mulOpposite`.
- Projective characterization & semilocal collapse: `Ring.isLeftPP_iff_forall_projective_principal`, `Ring.isRightPP_iff_forall_projective_principal`, `Ring.IsSemihereditary.toIsLeftPP`, `Ring.IsSemihereditary.isRightPP_of_mulOpposite`, `Ring.IsRightPP.exists_isIdempotentElem_inf`, `IsSemilocalRing.not_exists_isOrthogonalIdempotentSeq`, `Ring.exists_isOrthogonalIdempotentSeq_of_strictAnti_idempotent_right_chain`, `IsSemilocalRing.isBaer_of_isRightPP`, `IsSemilocalRing.isLeftPP_of_isRightPP`.
- Flatness, injectivity, Small's Corollary 2, & witnesses: `Module.isFlat_of_injective_characterModule`, `Module.Injective.of_surjective_of_isHereditary`, `Ring.IsLeftPerfect.isSemiprimaryRing_of_isRightPP`, `Ring.IsLeftPerfect.isHereditary_of_isHereditary_mulOpposite`, `Ring.isBaer_of_noZeroDivisors`, `Ring.isRightPP_int`, `Ring.isLeftPP_int`, `Ring.not_isRightPP_zmod_four`, `Ring.not_isLeftPP_zmod_four`, `Ring.not_isBaer_zmod_four`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.BaerRickartRing` covering projective characterizations of Baer and Rickart (p.p.) rings, Lambek's character-module flatness criterion, and Small's theorems on semilocal and left-perfect p.p. rings. (23 declarations; Lam 1999; Small 1966; Lambek 1964; Kaplansky 1956)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Small 1966](https://doi.org/10.1016/0021-8693(66)90047-0), *Orders in Artinian rings*; [Lambek 1964](https://doi.org/10.4153/cmb-1964-021-9), *A Module is Flat if and Only if its Character Module is Injective*; [Kaplansky 1956](https://openalex.org/W1533684288), *Rings of operators*


### Concrete Baer, p.p., p.q.-Baer, and Property `(a.c.)` Ring Witnesses

`PaperLib.RingTheory.Idempotents.BaerWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/BaerWitnesses.lean) · 14 public theorems · 8 definitions · 523 lines

This module supplies nontrivial witnesses and sharpness counterexamples for the annihilator-idempotent ring classes defined in `PaperLib.RingTheory.Idempotents.Baer`:

- **Commutative domain and Artinian witnesses**: `ℤ` is Baer and satisfies both right and left Property `(a.c.)` (`Ring.isBaer_int`, `Ring.hasRightAnnihilatorCondition_int`, `Ring.hasLeftAnnihilatorCondition_int`). By contrast, `ZMod 4` is not right p.q.-Baer (`Ring.not_isRightPQBaer_zmod_four`) because the right annihilator `{0, 2}` of `2` is not generated by an idempotent, yet `ZMod 4` satisfies both right and left Property `(a.c.)` (`Ring.hasRightAnnihilatorCondition_zmod_four`, `Ring.hasLeftAnnihilatorCondition_zmod_four`).
- **Full matrix rings over fields**: `Matrix.instIsBaer` proves that `Matrix n n K` is a Baer ring for every field `K` and finite decidable index type `n` by realizing the right annihilator of `S` via a linear projection onto `⨅ A ∈ S, ker (toLin' A)`. In particular, `Matrix (Fin 2) (Fin 2) ℚ` is a non-abelian Baer ring (`Matrix.isBaer_fin_two_rat`, `Matrix.isBaer_and_not_isIdempotentCentral_fin_two_rat`, reusing `Matrix.not_isIdempotentCentral_fin_two_rat` from `PaperLib.RingTheory.Jacobson.Semiregular`).
- **Sharpness of centrality in `Ring.IsRightPP.toIsRightPQBaer_of_isIdempotentCentral`**: the subring `Ring.EventuallyDiagBlockSubring` of `ℕ → Matrix (Fin 3) (Fin 3) ℚ` consisting of `(2 + 1) × (2 + 1)` block-diagonal sequences that are eventually `diag(x, y, x)` is a nontrivial non-abelian right and left p.p. ring (`Ring.nontrivial_eventuallyDiagBlockSubring`, `Ring.not_isIdempotentCentral_eventuallyDiagBlockSubring`, `Ring.isRightPP_eventuallyDiagBlockSubring`, `Ring.isLeftPP_eventuallyDiagBlockSubring`) that is neither right nor left p.q.-Baer (`Ring.not_isRightPQBaer_eventuallyDiagBlockSubring`, `Ring.not_isLeftPQBaer_eventuallyDiagBlockSubring`).

**Main declarations**

- `Ring.isBaer_int`, `Ring.hasRightAnnihilatorCondition_int`, `Ring.hasLeftAnnihilatorCondition_int`.
- `Ring.not_isRightPQBaer_zmod_four`, `Ring.hasRightAnnihilatorCondition_zmod_four`, `Ring.hasLeftAnnihilatorCondition_zmod_four`.
- `Matrix.instIsBaer`, `Matrix.isBaer_fin_two_rat`, `Matrix.isBaer_and_not_isIdempotentCentral_fin_two_rat`.
- `Ring.EventuallyDiagBlockSubring`, `Ring.mem_eventuallyDiagBlockSubring_iff`, `Ring.nontrivial_eventuallyDiagBlockSubring`, `Ring.not_isIdempotentCentral_eventuallyDiagBlockSubring`, `Ring.isRightPP_eventuallyDiagBlockSubring`, `Ring.isLeftPP_eventuallyDiagBlockSubring`, `Ring.not_isRightPQBaer_eventuallyDiagBlockSubring`, `Ring.not_isLeftPQBaer_eventuallyDiagBlockSubring`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.BaerWitnesses` covering concrete separating witnesses among Baer, p.q.-Baer, p.p., Property (a.c.), and abelian rings via 2×2 matrices and eventually diagonal sequence subrings. (14 declarations; Birkenmeier, Kim & Park 2001; Lam 1999; Hong, Kim, Lee & Nielsen 2009; Berberian 1972)

**Sources**: [Birkenmeier, Kim & Park 2001](https://doi.org/10.1081/agb-100001530), *Principally Quasi-baer Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Hong, Kim, Lee & Nielsen 2009](https://doi.org/10.1016/j.jpaa.2009.01.005), *The minimal prime spectrum of rings with annihilator conditions*; [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*


### Peirce Shears, Abelian Rings, Central Boolean Algebras, and Block Decompositions

`PaperLib.RingTheory.Idempotents.CentralBoolean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/CentralBoolean.lean) · 98 public theorems · 11 definitions · 1,131 lines

Absorption order and Peirce shears, five-way characterization of abelian rings, the Boolean algebra `TauCeti.centralIdempotents R`, block idempotents, and Noetherian finite block decomposition.

**Main declarations**

- `IsIdempotentElem.absorption_tfae`, `ZMod.isIdempotentElem_sub_not_mul_eq`, `IsIdempotentElem.leftShear`, `IsIdempotentElem.rightShear`, `IsIdempotentElem.leftShearUnit`, `IsIdempotentElem.rightShearUnit`, `IsIdempotentElem.leftShearUnit_inv_mul_mul`, `IsIdempotentElem.rightShearUnit_mul_mul_inv`, `IsIdempotentElem.span_singleton_rightShear`, `IsIdempotentElem.span_singleton_op_leftShear`.
- `Ring.IsIdempotentCentral`, `Ring.isIdempotentCentral_iff`, `Ring.isIdempotentCentral_tfae`, `Ring.IsIdempotentCentral.isDedekindFiniteMonoid`, `Ring.isIdempotentCentral_int_prod`, `Matrix.not_isIdempotentCentral_blockTriangular_fin_two_int`.
- `TauCeti.instBooleanAlgebraCentralIdempotents`, `TauCeti.centralIdempotentsOrderIsoCenterIdempotents`, `RingEquiv.centralIdempotentsOrderIso`, `TauCeti.centralIdempotentsIdealOrderEmbedding`, `Ring.IsBlockIdempotent`, `Ring.isBlockIdempotent_tfae`, `TauCeti.IsPrimitiveIdempotent.isBlockIdempotent_of_mem_center`, `Matrix.isBlockIdempotent_one_and_not_isPrimitiveIdempotent_fin_two_rat`.
- `CompleteOrthogonalIdempotents.injective_of_isBlockIdempotent`, `CompleteOrthogonalIdempotents.setOf_isBlockIdempotent_eq_range`, `TauCeti.centralIdempotentsOrderIsoFinset`, `CompleteOrthogonalIdempotents.card_centralIdempotents_of_isBlockIdempotent`, `TauCeti.finite_centralIdempotents_of_isNoetherianRing`, `Ring.exists_completeOrthogonalIdempotents_isBlockIdempotent`, `Ring.exists_ringEquiv_pi_corner_of_isNoetherianRing`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.CentralBoolean` covering central idempotents Boolean algebra, Peirce shear units, abelian rings (`IsIdempotentCentral`), block idempotents, and finite central decomposition of Noetherian rings. (98 declarations; Lam 1999; Lam 2001; Eisenbud 1995; Jacobson 1956)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*


### Clean Elements, Nicholson Exchange Rings, and Universal Idempotent Lifting

`PaperLib.RingTheory.Idempotents.CleanExchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/CleanExchange.lean) · 64 public theorems · 7 definitions · 1,011 lines

This module develops clean (`Ring.IsCleanElem`, `Ring.IsCleanRing`), strongly clean (`Ring.IsStronglyCleanElem`, `Ring.IsStronglyCleanRing`), and Nicholson exchange (`Ring.IsExchangeElem`, `Ring.IsExchangeRing`) elements and rings over arbitrary associative unital rings: elementwise and ringwise implications and abelian equivalence, separation witnesses in `Matrix (Fin 2) (Fin 2) ℤ` and `ℤ`, corner hereditariness of exchange rings, universal lifting of idempotents and finite (complete) orthogonal idempotent families modulo *every* two-sided ideal, Jacobson-radical quotient characterizations, and structure of local, Boolean, product, semisimple, semiperfect, and modular (`ZMod n`) rings.

**Main declarations**

- `Ring.IsCleanElem`, `Ring.IsStronglyCleanElem`, `Ring.IsExchangeElem`, `Ring.IsCleanRing`, `Ring.IsStronglyCleanRing`, `Ring.IsExchangeRing`.
- `Ring.isStronglyCleanElem_of_isUnit`, `IsIdempotentElem.isStronglyCleanElem`, `IsNilpotent.isStronglyCleanElem`, `Ring.isStronglyCleanElem_of_mem_jacobson`, `Ring.IsStronglyCleanElem.isCleanElem`, `Ring.IsCleanElem.isExchangeElem`, `Ring.isExchangeElem_tfae`, `Ring.isExchangeRing_tfae`.
- `Matrix.intCleanNotStronglyCleanWitness`, `Matrix.isCleanElem_intCleanNotStronglyCleanWitness`, `Matrix.not_isStronglyCleanElem_intCleanNotStronglyCleanWitness`, `Int.isStronglyCleanElem_two`, `Int.not_isExchangeElem_neg_two`, `Int.not_isExchangeElem_three`, `Int.not_isExchangeRing`.
- `Ring.IsExchangeElem.exists_isIdempotentElem_sub_mem_span`, `IsIdempotentElem.isExchangeRing_corner`, `Ring.IsExchangeRing.exists_isIdempotentElem_eq_of_surjective`, `Ring.IsExchangeRing.lift_orthogonalIdempotents_of_surjective`, `Ring.IsExchangeRing.lift_completeOrthogonalIdempotents_of_surjective`, `Ring.IsExchangeRing.exists_isIdempotentElem_mk_eq`, `Ring.IsExchangeRing.lift_orthogonalIdempotents_quotient`, `Ring.IsExchangeRing.lift_completeOrthogonalIdempotents_quotient`.
- `Ring.isCleanRing_iff_quotient_of_le_jacobson`, `Ring.isExchangeRing_iff_quotient_of_le_jacobson`, `Ring.isLocalRing_iff_isCleanRing_and_idempotent_eq_zero_or_one`, `IsLocalRing.isStronglyCleanRing`, `BooleanRing.isStronglyCleanRing`, `IsSemisimpleRing.isExchangeRing`, `TauCeti.IsSemiperfectRing.isExchangeRing`, `ZMod.isStronglyCleanRing`, `ZMod.not_isExchangeRing_zero`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.CleanExchange` covering clean, strongly clean, and Nicholson exchange elements and rings, universal lifting of orthogonal idempotents modulo nil and Jacobson ideals, and M₂(ℤ) clean non-strongly-clean witness. (64 declarations; Nicholson 1977; Han & Nicholson 2001; Camillo & Yu 1994; Lam 1999)

**Sources**: [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*; [Han & Nicholson 2001](https://doi.org/10.1081/agb-100002409), *Extensions of clean rings*; [Camillo & Yu 1994](https://doi.org/10.1080/00927879408825098), *Exchange rings, units and idempotents*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Endomorphism Annihilators, Baer/Rickart Modules, and Prime Modules

`PaperLib.RingTheory.Idempotents.EndomorphismBaer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/EndomorphismBaer.lean) · 35 public theorems · 16 definitions · 762 lines

This module develops endomorphism-ring annihilators and structural module classes governed by idempotent and prime endomorphism conditions:

1. **Endomorphism annihilators**: `Module.endLeftAnnihilator` (the left ideal of `Module.End R M` annihilating a submodule `N : Submodule R M`, which is two-sided whenever `N` is fully invariant) and `Module.subRightAnnihilator` (the submodule of `M` annihilated by a subset of `Module.End R M`, which is fully invariant for any two-sided ideal of `Module.End R M`).
2. **Baer, quasi-Baer, principally quasi-Baer, Rickart, retractable, and semi-projective modules**: `Module.IsBaer`, `Module.IsQuasiBaer`, `Module.IsPrincipallyQuasiBaer`, `Module.IsRickart`, `Module.IsRetractable`, `Module.IsSemiProjective`, the hierarchy `Module.IsBaer → Module.IsQuasiBaer → Module.IsPrincipallyQuasiBaer`, Haghany–Vedadi's finite right uniform dimension theorem (`Module.IsSemiProjective.hasFiniteGoldieDim_end`), and Dana–Moussavi's ACC characterization of quasi-Baer modules (`Module.IsQuasiBaer.of_isRightSUnital_endLeftAnnihilator_of_wellFoundedGT`).
3. **Reduced, rigid, symmetric, and semicommutative endomorphisms**: `Module.IsReducedEndo`, `Module.IsRigidEndo`, `Module.IsSymmetricEndo`, `Module.IsSemicommutativeEndo`, their unconditional implications into `Ring.IsIdempotentCentral (Module.End R M)`, and Agayev–Halıcıoğlu–Harmancı's 5-way equivalence `Module.IsRickart.endomorphism_tfae` for Rickart modules.
4. **Prime and semiprime submodules and modules**: `Module.IsPrimeSubmodule`, `Module.IsSemiprimeSubmodule`, `Module.IsPrimeModule`, `Module.IsSemiprimeModule`, and Sanh–Vu–Ahmed–Asawasamrit–Thao's theorem `Module.IsSemiprimeModule.toIsSemiprimeRing_end` that the endomorphism ring of a semiprime module is semiprime.

**Main declarations**

- `Module.endLeftAnnihilator`, `Module.subRightAnnihilator`.
- `Module.IsBaer`, `Module.IsQuasiBaer`, `Module.IsPrincipallyQuasiBaer`, `Module.IsRickart`, `Module.IsRetractable`, `Module.IsSemiProjective`.
- `Module.IsSemiProjective.hasFiniteGoldieDim_end`, `Module.IsQuasiBaer.of_isRightSUnital_endLeftAnnihilator_of_wellFoundedGT`.
- `Module.IsReducedEndo`, `Module.IsRigidEndo`, `Module.IsSymmetricEndo`, `Module.IsSemicommutativeEndo`, `Module.IsRickart.endomorphism_tfae`.
- `Module.IsPrimeSubmodule`, `Module.IsSemiprimeSubmodule`, `Module.IsPrimeModule`, `Module.IsSemiprimeModule`, `Module.IsSemiprimeModule.toIsSemiprimeRing_end`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.EndomorphismBaer` covering baer, quasi-Baer, p.q.-Baer, and Rickart modules over noncommutative rings, reduced/rigid/symmetric endomorphism conditions, and prime-module characterizations. (35 declarations; Rizvi & Roman 2004; Birkenmeier, Kara & Tercan 2017; Birkenmeier, Kim & Park 2001)

**Sources**: [Rizvi & Roman 2004](https://doi.org/10.1081/agb-120027854), *Baer and Quasi-Baer Modules*; [Birkenmeier, Kara & Tercan 2017](https://doi.org/10.1142/s0219498818500299), *π-Baer rings*; [Birkenmeier, Kim & Park 2001](https://doi.org/10.1081/agb-100001530), *Principally Quasi-baer Rings*


### Kaplansky--von Neumann Equivalence, Unit Conjugacy, and Kato's Intertwiner

`PaperLib.RingTheory.Idempotents.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Equivalence.lean) · 87 public theorems · 15 definitions · 1,016 lines

Let `R` be an associative ring or semiring with identity `1`. Two elements `e, f : R` are *Kaplansky--von Neumann equivalent* (`Ring.IsKaplanskyEquiv e f`) when there exist `a ∈ e R f` and `b ∈ f R e` with `a * b = e` and `b * a = f`, and *unit-conjugate* (`Ring.AreUnitConjugate e f`) when `(u : R) * e * ↑u⁻¹ = f` for some `u : Rˣ`. Over a ring `R`, the *Kato--Koliha intertwiner* `Ring.katoIntertwiner e f` is `e * f + (1 - e) * (1 - f)`.

**Main declarations**

- `Ring.IsKaplanskyEquiv`, `Ring.AreUnitConjugate`, `Ring.katoIntertwiner`
- `IsIdempotentElem.cornerRingEquivOfMul`, `Ring.IsKaplanskyEquiv.cornerRingEquiv`, `Ring.prodMatrixRatCornerRingEquiv`, `Ring.not_isKaplanskyEquiv_prodMatrixRat`
- `IsIdempotentElem.isKaplanskyEquiv_tfae`, `IsIdempotentElem.areUnitConjugate_tfae`, `IsIdempotentElem.areUnitConjugate_iff_isKaplanskyEquiv`
- `Ring.isKaplanskyEquiv_one_iff`, `Ring.natFinsuppRightShift`, `Ring.natFinsuppLeftShift`, `Ring.natFinsuppShiftProj`
- `IsIdempotentElem.katoIntertwiner_mul_swap`, `IsIdempotentElem.katoUnit`, `IsIdempotentElem.areUnitConjugate_of_isUnit_one_sub_sq`, `IsIdempotentElem.areUnitConjugate_of_isNilpotent_sub`, `IsIdempotentElem.areUnitConjugate_of_sub_mem_jacobson`
- `Ideal.Quotient.isUnit_mk_iff_of_le_jacobson`, `IsIdempotentElem.areUnitConjugate_quotient_mk_iff`, `IsIdempotentElem.isKaplanskyEquiv_quotient_mk_iff`

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Equivalence` covering kaplansky–von Neumann equivalence of idempotents `e ~ f`, unit conjugacy, corner ring isomorphisms `eRe ≃ fRf`, and Kato's intertwiner criterion modulo the Jacobson radical. (87 declarations; Lam 1999; Kaplansky 1956; Berberian 1972; Lam 2001)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Kaplansky 1956](https://openalex.org/W1533684288), *Rings of operators*; [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Involution Elements and Rings with the Involution Property

`PaperLib.RingTheory.Idempotents.InvolutionClean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/InvolutionClean.lean) · 41 public theorems · 3 definitions · 471 lines

This module defines ring-theoretic involution elements (`Ring.IsInvolutionElem v`, `v ^ 2 = 1`), involution decompositions (`Ring.HasInvolutionDecomp x`, `x = u + v` with `IsUnit u` and `IsInvolutionElem v`), and rings with the involution property (`Ring.HasInvolutionProperty R`), alongside transfer results under ring homomorphisms, equivalences, opposite rings, and products, the positive criterion for division rings with `2 ≠ 0` (including `ℚ` and `ZMod p` for odd primes `p`), and counterexamples showing that `ZMod 2` and `ℤ` fail the involution property.

**Main declarations**

- `Ring.IsInvolutionElem`, `Ring.isInvolutionElem_def`, `Ring.isInvolutionElem_iff`, `Ring.IsInvolutionElem.isUnit`, `Ring.IsInvolutionElem.inv_eq`, `Ring.isInvolutionElem_iff_eq_one_or_eq_neg_one`.
- `Ring.HasInvolutionDecomp`, `Ring.hasInvolutionDecomp_def`, `Ring.hasInvolutionDecomp_iff`, `Ring.hasInvolutionDecomp_iff_exists_isUnit_isUnit`, `Ring.hasInvolutionDecomp_iff_isUnit_sub`.
- `Ring.HasInvolutionProperty`, `Ring.hasInvolutionProperty_iff`, `Ring.HasInvolutionProperty.of_surjective`, `RingEquiv.hasInvolutionProperty_iff`, `Ring.instHasInvolutionPropertyProd`, `Ring.instHasInvolutionPropertyPi`, `Ring.instHasInvolutionPropertyMulOpposite`.
- `Ring.hasInvolutionProperty_of_two_ne_zero`, `Ring.hasInvolutionProperty_of_ringChar_ne_two`.
- `ZMod.hasInvolutionProperty_of_odd_prime`, `ZMod.not_hasInvolutionDecomp_one_two`, `ZMod.not_hasInvolutionProperty_two`, `Int.not_hasInvolutionDecomp_one`, `Int.not_hasInvolutionProperty`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.InvolutionClean` covering ring involution elements `v² = 1`, sums-of-two-involutions decompositions (`HasInvolutionProperty`), and parity obstructions in ℤ and ℤ/2ℤ. (41 declarations; Tang, Zhou & Su 2017; Ahmad, AL-Neima, Ali & Mahmood 2022; Lam 2001)

**Sources**: [Tang, Zhou & Su 2017](https://doi.org/10.1080/03081087.2017.1417969), *Matrices over a commutative ring as sums of three idempotents or three involutions*; [Ahmad, AL-Neima, Ali & Mahmood 2022](https://doi.org/10.29020/nybg.ejpam.v15i4.4530), *Involution t–Clean Rings with Applications*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Levitzki's Nilpotent-Element-to-Matrix-Unit Corner Theorem

`PaperLib.RingTheory.Idempotents.Levitzki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Levitzki.lean) · 10 public theorems · 7 definitions · 524 lines

We formalize Levitzki's nilpotent-element-to-matrix-unit corner extraction theorem for rings with zero Jacobson radical whose nonzero right ideals contain nonzero idempotents, proved under standard Lean axioms:

1. **Right-ideal idempotent extraction (`PaperLib.Ring.exists_isIdempotentElem_rightIdeal_iff`)**: a semiring `R` has a nonzero idempotent in every nonzero right ideal (`Ideal Rᵐᵒᵖ`) if and only if every nonzero `x : R` admits `r : R` such that `x * r` is a nonzero idempotent (`PaperLib.Ring.exists_isIdempotentElem_mul_ne_zero`). Over a ring `R`, this right-ideal condition forces `Ring.jacobson R = ⊥` (`PaperLib.Ring.jacobson_eq_bot_of_exists_isIdempotentElem_rightIdeal`), and conversely under `Ring.jacobson R = ⊥` it follows from every non-nil right ideal containing a nonzero idempotent (`PaperLib.Ring.exists_isIdempotentElem_rightIdeal_of_nonNil`).
2. **Levitzki's matrix-unit corner extraction (`PaperLib.Ring.exists_isMatrixUnits_corner_of_isNilpotent`, `PaperLib.Ring.exists_corner_ringEquiv_matrix_of_isNilpotent`)**: given `hJ : Ring.jacobson R = ⊥`, `hRight`, `n ≥ 2`, and `a : R` with `a ^ n = 0` and `a ^ (n - 1) ≠ 0`, we extract nonzero idempotents `e₀, e : R` with `e ∈ TwoSidedIdeal.span {a}`, a system of `n × n` matrix units `E : Fin n → Fin n → he.Corner`, an isomorphism `(hE.isIdempotentElem_diag i₀).Corner ≃+* he₀.Corner` via `IsIdempotentElem.cornerRingEquivOfMul`, and an isomorphism `he.Corner ≃+* Matrix (Fin n) (Fin n) he₀.Corner` via `Ring.IsMatrixUnits.ringEquivMatrixCorner` composed with `RingEquiv.mapMatrix`.
3. **Finite matrix rings over division rings**: `PaperLib.Ring.exists_isIdempotentElem_rightIdeal_matrix` establishes the right-ideal idempotent property for `Matrix ι ι D` over any division ring `D` and finite `ι`.

**Main definitions**

- `PaperLib.IsIdempotentElem.nestedCornerRingEquiv`: canonical ring isomorphism between a nested corner inside `he.Corner` and the ambient corner inside `R`.

**Main results**

- `PaperLib.Ring.exists_isIdempotentElem_mul_ne_zero`, `PaperLib.Ring.exists_isIdempotentElem_rightIdeal_iff`, `PaperLib.Ring.jacobson_eq_bot_of_exists_isIdempotentElem_rightIdeal`, `PaperLib.Ring.exists_isIdempotentElem_rightIdeal_of_nonNil`.
- `PaperLib.IsIdempotentElem.nestedCornerRingEquiv_def`, `PaperLib.IsIdempotentElem.val_nestedCornerRingEquiv_apply`, `PaperLib.IsIdempotentElem.val_nestedCornerRingEquiv_symm_apply`.
- `PaperLib.Ring.exists_isMatrixUnits_corner_of_isNilpotent`, `PaperLib.Ring.exists_corner_ringEquiv_matrix_of_isNilpotent`, `PaperLib.Ring.exists_isIdempotentElem_rightIdeal_matrix`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Levitzki` covering existence of idempotents in non-nil right ideals and Levitzki's nilpotent-element-to-2×2 matrix-unit corner extraction theorem. (10 declarations; Lam 1999; Lam 2001; Jacobson 1956; Nicholson 1977)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*


### Matrix Corners in Non-Dedekind-Finite Rings

`PaperLib.RingTheory.Idempotents.NonDedekindFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/NonDedekindFinite.lean) · 19 public theorems · 4 definitions · 424 lines

Let `R` be an associative unital ring. If `R` is not Dedekind-finite—that is, there exist `a, b : R` with `a * b = 1` and `b * a ≠ 1`—then for every positive integer `n`, the elements $$e_{i, j} := b^i (1 - b a) a^j \qquad (0 \le i, j &lt; n)$$ satisfy the matrix-unit relations $e_{i, j} e_{m, l} = \delta_{j, m} e_{i, l}$ with nonzero diagonal idempotents summing to an idempotent $E_n := \sum_{i = 0}^{n - 1} e_{i, i} \neq 0$. Applying Lam's matrix ring reconstruction theorem inside the corner $E_n R E_n$ exhibits an explicit ring isomorphism $$E_n R E_n \simeq M_n\bigl((1 - b a) R (1 - b a)\bigr)$$ over the nontrivial base ring $(1 - b a) R (1 - b a)$. Equivalently, any ring whose nonzero idempotent corners fail to admit $2 \times 2$ (or $n \times n$) matrix corners over nontrivial rings is automatically Dedekind-finite.

**Main declarations**

- `PaperLib.Ring.nonDedekindMatrixUnit`, `PaperLib.Ring.nonDedekindMatrixUnit_def`, `PaperLib.Ring.nonDedekindMatrixUnit_zero_zero`, `PaperLib.Ring.nonDedekindMatrixUnit_mul_same`, `PaperLib.Ring.nonDedekindMatrixUnit_mul_of_ne`, `PaperLib.Ring.nonDedekindMatrixUnit_mul_eq`: explicit matrix units $b^i (1 - b a) a^j$ built from a one-sided inverse pair $a b = 1$.
- `PaperLib.Ring.nonDedekindSumIdempotent`, `PaperLib.Ring.nonDedekindSumIdempotent_def`, `PaperLib.Ring.isIdempotentElem_nonDedekindSumIdempotent`, `PaperLib.Ring.nonDedekindSumIdempotent_ne_zero`, `PaperLib.Ring.nonDedekindCornerMatrixUnit`, `PaperLib.Ring.val_nonDedekindCornerMatrixUnit`, `PaperLib.Ring.isMatrixUnits_nonDedekindCornerMatrixUnit`: diagonal sum idempotent $E_n$ and corner matrix-unit system inside `E_n R E_n`.
- `PaperLib.Ring.isIdempotentElem_one_sub_mul`, `PaperLib.Ring.nontrivial_one_sub_mul_corner`, `PaperLib.Ring.nonDedekindCornerRingEquiv`, `PaperLib.Ring.val_nonDedekindCornerRingEquiv_apply`, `PaperLib.Ring.val_nonDedekindCornerRingEquiv_symm_apply`: canonical ring isomorphism $E_n R E_n \simeq+* M_n((1 - b a) R (1 - b a))$ and nontriviality of the base corner when $b a \neq 1$.
- `PaperLib.Ring.exists_isIdempotentElem_corner_ringEquiv_matrix_of_mul_eq_one_ne`, `PaperLib.Ring.exists_isIdempotentElem_corner_ringEquiv_matrix_of_not_isDedekindFiniteMonoid`, `PaperLib.Ring.isDedekindFiniteMonoid_of_forall_isIdempotentElem_corner_not_matrix`: general matrix-corner obstruction theorems for non-Dedekind-finite rings.
- `PaperLib.Ring.not_isDedekindFiniteMonoid_end_finsupp_nat_rat`, `PaperLib.Ring.exists_corner_ringEquiv_matrix_end_finsupp_nat_rat`: concrete witnesses in `Module.End ℚ (ℕ →₀ ℚ)` via the unilateral shifts `Ring.natFinsuppLeftShift` and `Ring.natFinsuppRightShift`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.NonDedekindFinite` covering matrix-unit extraction of arbitrary size M_n(S) in corners of non-Dedekind-finite rings following Jacobson (1950) and Lam. (19 declarations; Jacobson 1950; Lam 1999; Lam 2001)

**Sources**: [Jacobson 1950](https://doi.org/10.1090/s0002-9939-1950-0036223-1), *Some remarks on one-sided inverses*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Two-Sided Peirce Matrix Decompositions and Matrix Ring Reconstruction

`PaperLib.RingTheory.Idempotents.Peirce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Peirce.lean) · 64 public theorems · 11 definitions · 965 lines

Let `k` be a semiring and `A` be a semiring or ring with a compatible `k`-module action (`[SMulCommClass k A A] [IsScalarTower k A A]`). Building on `TauCeti.cornerSubmodule`, `IsIdempotentElem.Corner`, and `TauCeti.cornerToSpanSingletonHom`, this module develops bilinear multiplication of Peirce corners, corner bimodules, two-sided Peirce direct-sum decompositions, triangularity and centrality criteria, matrix units, and Lam's matrix ring reconstruction theorem.

**Main declarations**

- `IsIdempotentElem.mul_eq_zero_of_mul_eq_zero`, `OrthogonalIdempotents.mul_eq_zero_of_ne`, `IsIdempotentElem.mul_mem_cornerSubmodule`, `OrthogonalIdempotents.mul_mem_cornerSubmodule`, `IsIdempotentElem.cornerSubmoduleMul`, `OrthogonalIdempotents.cornerSubmoduleMul`
- `IsIdempotentElem.instModuleCornerCornerSubmodule`, `IsIdempotentElem.instModuleCornerOpCornerSubmodule`, `IsIdempotentElem.instSMulCommClassCornerCornerOp`
- `CompleteOrthogonalIdempotents.sum_sum_mul_mul`, `CompleteOrthogonalIdempotents.mul_mul_mul_eq_sum`, `CompleteOrthogonalIdempotents.peirceLinearEquiv`, `CompleteOrthogonalIdempotents.peirceProdLinearEquiv`, `CompleteOrthogonalIdempotents.isInternal_cornerSubmodule`, `CompleteOrthogonalIdempotents.finrank_eq_sum_sum_finrank_cornerSubmodule`
- `IsIdempotentElem.peirceFourLinearEquiv`, `IsIdempotentElem.isTwoSided_span_singleton_iff_cornerSubmodule_eq_bot`, `IsIdempotentElem.mem_center_iff_cornerSubmodule_eq_bot`, `Matrix.upperTriFin2DiagSnd`, `Matrix.isTwoSided_span_upperTriFin2DiagSnd`, `Matrix.upperTriFin2DiagSnd_notMem_center`
- `Ring.IsMatrixUnits`, `Matrix.isMatrixUnits_single`, `Matrix.not_isMatrixUnits_zero`, `Matrix.not_isMatrixUnits_const_one`, `Ring.IsMatrixUnits.ringEquivMatrixCorner`, `Ring.IsMatrixUnits.algEquivMatrixCorner`, `CompleteOrthogonalIdempotents.exists_isMatrixUnits_iff`

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Peirce` covering two-sided Peirce decompositions for orthogonal idempotents `eᵢReⱼ`, upper-triangular Peirce corners, and matrix-unit reconstruction `R ≃ M_n(e₁₁Re₁₁)`. (64 declarations; Lam 1999; Lam 2001; Lang 2002; Jacobson 1956)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; Jacobson 1989, *Basic algebra. II*


### Idempotents and Reversibility in Polynomial, Power Series, and Laurent Polynomial Rings

`PaperLib.RingTheory.Idempotents.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Polynomial.lean) · 7 public theorems · 5 definitions · 643 lines

For an arbitrary associative unital ring `R` (without assuming commutativity), we develop the shifted formal power series embedding `LaurentPolynomial R →+* PowerSeries R` sending `T ↦ 1 + X`, the Kanwar–Leroy–Matczuk six-way characterization of abelian (`Ring.IsIdempotentCentral`) rings via units and idempotents in `PowerSeries R`, `LaurentPolynomial R`, and `R[X]`, the Kim–Lee reversibility transfer between `R`, `R[X]`, and `LaurentPolynomial R`, and concrete `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `PowerSeries.invOneAddX`, `PowerSeries.invOneAddX_def`, `PowerSeries.coeff_invOneAddX`, `PowerSeries.one_add_X_mul_invOneAddX`, `PowerSeries.invOneAddX_mul_one_add_X`, `PowerSeries.unitOneAddX`, `PowerSeries.val_unitOneAddX`, `PowerSeries.val_inv_unitOneAddX`, `PowerSeries.commute_C_unitOneAddX`.
- `LaurentPolynomial.toPowerSeriesShift`, `LaurentPolynomial.toPowerSeriesShift_def`, `LaurentPolynomial.toPowerSeriesShift_C`, `LaurentPolynomial.toPowerSeriesShift_T`, `LaurentPolynomial.toPowerSeriesShift_T_one`, `LaurentPolynomial.toPowerSeriesShift_toLaurent`, `LaurentPolynomial.exists_T_mul_eq_toLaurent`, `LaurentPolynomial.toPowerSeriesShift_injective`, `LaurentPolynomial.toPowerSeriesShift_eq_zero_iff`.
- `Ring.isIdempotentCentral_tfae_polynomial`, `Ring.isIdempotentCentral_iff_idempotent_commute_unit`, `Ring.isIdempotentCentral_iff_powerSeries_idempotent`, `Ring.isIdempotentCentral_iff_laurentPolynomial_idempotent`, `Ring.isIdempotentCentral_iff_polynomial_idempotent`, `Ring.isIdempotentCentral_iff_exists_no_idempotent_natDegree`, `PowerSeries.isIdempotentCentral_iff`, `LaurentPolynomial.isIdempotentCentral_iff`, `Polynomial.isIdempotentCentral_iff`, `PowerSeries.idempotent_eq_zero_or_one_of_idempotent_eq_zero_or_one`, `LaurentPolynomial.idempotent_eq_zero_or_one_of_idempotent_eq_zero_or_one`, `Polynomial.idempotent_eq_zero_or_one_of_idempotent_eq_zero_or_one`.
- `LaurentPolynomial.isReversible_iff_polynomial`, `Polynomial.isReversible_of_isArmendariz`, `LaurentPolynomial.isReversible_of_isArmendariz`.
- `Polynomial.idempotent_eq_zero_or_one_int`, `Matrix.exists_isIdempotentElem_natDegree_eq_upperTriangular_two_int`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Polynomial` covering kanwar–Leroy–Matczuk six-way characterization of abelian rings via idempotents and units in `R[[X]]`, `R[X, X⁻¹]`, and `R[X]`, plus Armendariz/reversibility transfer. (32 declarations; Kanwar, Leroy & Matczuk 2013; Kim & Lee 2003; Marks 2002)

**Sources**: [Kanwar, Leroy & Matczuk 2013](https://doi.org/10.1016/j.jalgebra.2013.05.010), *Idempotents in ring extensions*; [Kim & Lee 2003](https://doi.org/10.1016/s0022-4049(03)00109-9), *Extensions of reversible rings*; [Marks 2002](https://doi.org/10.1016/s0022-4049(02)00070-1), *Reversible and symmetric rings*


### Reflexive and Idempotent Reflexive Left Ideals and Semirings

`PaperLib.RingTheory.Idempotents.Reflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Reflexive.lean) · 74 public theorems · 6 definitions · 1,376 lines

We formalize Mason's (1981) reflexive left ideals and reflexive semirings together with the Kim–Baek (2005) and Kwak–Lee (2012) theory of idempotent reflexive left ideals and left, right, and two-sided idempotent reflexive semirings and rings:

1. **Reflexive and idempotent reflexive left ideals (`Ideal.IsReflexive`, `Ideal.IsIdempotentReflexive`)**: unital single-product simplifications (`Ideal.isReflexive_iff_mul_mem`, `Ideal.isIdempotentReflexive_iff_mul_mem`), Mason's left-ideal product criteria (`Ideal.isReflexive_iff_mul_le`, `Ideal.isIdempotentReflexive_iff_mul_span_le`), intersection closure, and semiprime ideal implication `Ideal.instIsReflexiveOfIsTwoSidedSemiprime`.
2. **Reflexive and left/right/two-sided idempotent reflexive semirings (`Ring.IsReflexive`, `Ring.IsRightIdempotentReflexive`, `Ring.IsLeftIdempotentReflexive`, `Ring.IsIdempotentReflexive`)**: zero-ideal bridges (`Ideal.isReflexive_bot_iff`, `Ideal.isIdempotentReflexive_bot_iff`), `Ring.leftAnnihilator` / `Ring.rightAnnihilator` characterizations, hierarchy instances from `Ring.IsReversible`, `IsSemiprimeRing`, and `Ring.IsIdempotentCentral` (with `Ring.isIdempotentReflexive_of_isSemicommutative`), quotient criteria (`Ring.isReflexive_quotient_iff`, `Ring.isRightIdempotentReflexive_quotient_iff_of_lifts`), opposite-ring duality exchanging left and right idempotent reflexivity, `RingEquiv` invariance, and binary/indexed product closure.
3. **Constant-diagonal triangular matrix subrings and `[Nontrivial]` separation witnesses**: explicit classification of idempotents in `Matrix.constDiagUpperTriangularSubring n R` over any abelian ring `R` (`Matrix.isIdempotentElem_constDiagUpperTriangularSubring_iff`), abelianity of `D_n(R)` and `V_n(R)` (`Matrix.instIsIdempotentCentralConstDiagUpperTriangularSubring`, `Matrix.instIsIdempotentCentralUpperToeplitzSubring`), Kim's (2005, Example 5) witness `Matrix.constDiagUpperTriangularSubring 3 ℤ` separating semicommutative/abelian/idempotent reflexive rings from reflexive rings, `Matrix (Fin 2) (Fin 2) ℚ` separating semiprime/reflexive rings from abelian rings, and `Matrix.upperTriangularSubring (Fin 2) ℤ` refuting both left and right idempotent reflexivity.

**Main declarations**

- `Ideal.IsReflexive`, `Ideal.isReflexive_def`, `Ideal.isReflexive_iff`, `Ideal.isReflexive_iff_mul_mem`, `Ideal.isReflexive_iff_mul_le`, `Ideal.IsIdempotentReflexive`, `Ideal.isIdempotentReflexive_def`, `Ideal.isIdempotentReflexive_iff`, `Ideal.isIdempotentReflexive_iff_mul_mem`, `Ideal.isIdempotentReflexive_iff_mul_span_le`.
- `Ring.IsReflexive`, `Ring.isReflexive_def`, `Ring.isReflexive_iff`, `Ring.isReflexive_iff_mul_eq_zero`, `Ideal.isReflexive_bot_iff`, `Ring.IsRightIdempotentReflexive`, `Ring.isRightIdempotentReflexive_def`, `Ring.isRightIdempotentReflexive_iff`, `Ring.isRightIdempotentReflexive_iff_mul_eq_zero`, `Ideal.isIdempotentReflexive_bot_iff`, `Ring.IsLeftIdempotentReflexive`, `Ring.isLeftIdempotentReflexive_def`, `Ring.isLeftIdempotentReflexive_iff`, `Ring.isLeftIdempotentReflexive_iff_mul_eq_zero`, `Ring.IsIdempotentReflexive`, `Ring.isIdempotentReflexive_def`, `Ring.isIdempotentReflexive_iff`, `Ring.isIdempotentReflexive_iff_forall_iff`.
- `Ring.mem_leftAnnihilator_span_singleton`, `Ring.mem_rightAnnihilator_span_singleton`, `Ring.isReflexive_iff_leftAnnihilator_span_singleton`, `Ring.isReflexive_iff_rightAnnihilator_span_singleton`, `Ring.isReflexive_iff_ideal_mul_eq_bot`, `Ring.isRightIdempotentReflexive_iff_leftAnnihilator`, `Ring.isRightIdempotentReflexive_iff_rightAnnihilator`, `Ring.isLeftIdempotentReflexive_iff_leftAnnihilator`, `Ring.isLeftIdempotentReflexive_iff_rightAnnihilator`, `Ring.isIdempotentReflexive_iff_leftAnnihilator`.
- `Ideal.instIsIdempotentReflexiveOfIsReflexive`, `Ideal.instIsReflexiveOfIsTwoSidedSemiprime`, `Ring.instIsIdempotentReflexiveOfIsReflexive`, `Ring.instIsReflexiveOfIsReversible`, `Ring.instIsReflexiveOfIsSemiprime`, `Ring.instIsIdempotentReflexiveOfIsIdempotentCentral`, `Ring.isIdempotentReflexive_of_isSemicommutative`, `Ring.isReflexive_quotient_iff`, `Ring.isRightIdempotentReflexive_quotient_iff_of_lifts`, `MulOpposite.isReflexive_iff`, `MulOpposite.isLeftIdempotentReflexive_iff`, `MulOpposite.isRightIdempotentReflexive_iff`, `MulOpposite.isIdempotentReflexive_iff`.
- `Matrix.isIdempotentElem_constDiagUpperTriangularSubring_iff`, `Matrix.isIdempotentElem_constDiagUpperTriangularSubring_iff_diag_zero`, `Matrix.instIsIdempotentCentralConstDiagUpperTriangularSubring`, `Matrix.isIdempotentCentral_constDiagUpperTriangularSubring_iff`, `Matrix.instIsIdempotentCentralUpperToeplitzSubring`, `Matrix.isSemicommutative_constDiagUpperTriangularSubring_three`, `Matrix.not_isReflexive_constDiagUpperTriangularSubring_three_int`, `Matrix.isIdempotentReflexive_and_not_isReflexive_constDiag_three_int`, `Matrix.isReflexive_and_not_isIdempotentCentral_fin_two_rat`, `Matrix.not_isRightIdempotentReflexive_upperTriangularSubring_two_int`, `Matrix.not_isLeftIdempotentReflexive_upperTriangularSubring_two_int`, `Matrix.not_isIdempotentReflexive_upperTriangularSubring_two_int`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Reflexive` covering mason's reflexive left ideals and rings together with Kim–Baek and Kwak–Lee idempotent reflexive rings, annihilator criteria, and upper-triangular matrix counterexamples. (74 declarations; Mason 1981; Kwak & Lee 2012; Kwak & Lee 2013; Kim & Baik 2006)

**Sources**: [Mason 1981](https://doi.org/10.1080/00927878108822678), *Reflexive ideals*; [Kwak & Lee 2012](https://doi.org/10.1080/00927872.2011.554474), *Reflexive Property of Rings*; [Kwak & Lee 2013](https://doi.org/10.4134/bkms.2013.50.6.1957), *Reflexive Property on Idempotents*; [Kim & Baik 2006](https://openalex.org/W297604522), *On Idempotent Reflexive Rings*


### Reflexive Rings, Matrix Invariance, Upper-Triangular Subrings, and Hierarchy Separations

`PaperLib.RingTheory.Idempotents.ReflexiveMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/ReflexiveMatrix.lean) · 18 public theorems · 2 definitions · 894 lines

We develop subset and permanence criteria for Mason–Kwak–Lee reflexive rings (`Ring.IsReflexive` from `PaperLib.RingTheory.Idempotents.Reflexive`), Kwak–Lee's Morita invariance theorem for full matrix rings, shift criteria for `Matrix.upperToeplitzSubring` (`V_n(R)`) and non-reflexivity of `U_2(ℤ)` (using the canonical subrings from `PaperLib.LinearAlgebra.Matrix.TriangularSubring`), Kim–Lee's reversibility theorem for `V_n(R)` and `D_2(R)` over reduced rings, and strict separation witnesses separating semicommutative rings from reversible rings (`D_3(ℤ)`) and reversible rings from symmetric rings (`QuaternionAlgebra (ZMod 4) (-1) 0 (-1)`).

**Main results**

- `PaperLib.Ring.isReflexive_iff_subset`, `PaperLib.Ring.IsReflexive.forall_mul_mul_eq_zero_of_subset`, `PaperLib.Ring.instIsReflexiveOfCommSemigroup`, `PaperLib.MulEquiv.isReflexive_iff`: subset and semigroup/equivalence criteria for reflexive rings.
- `PaperLib.IsSemiprimeRing.toIsReflexive`, `PaperLib.Ring.IsVonNeumannRegular.isSemiprimeRing`, `PaperLib.Ring.IsVonNeumannRegular.isReflexive`, `PaperLib.Ring.IsReversible.isReflexive`: implications from semiprime, von Neumann regular, and reversible rings to reflexive rings.
- `PaperLib.Ring.instIsReflexiveMatrix`, `PaperLib.Matrix.isReflexive_iff`: Kwak–Lee matrix invariance theorem.
- `PaperLib.Matrix.mem_upperToeplitzSubring_iff_shift_add_two_lt`, `PaperLib.Matrix.mem_upperToeplitzSubring_iff_shift`, `PaperLib.Matrix.upperToeplitzSubring_two_eq`, `PaperLib.Matrix.not_isReflexive_upperTriangularSubring_two_int`: shift criterion and `n = 2` collapse for `V_n(R)` and non-reflexivity of `U_2(ℤ)`.
- `PaperLib.Matrix.instIsReversibleUpperToeplitzSubring`, `PaperLib.Matrix.instIsReversibleConstDiagUpperTriangularSubringTwo`: Kim–Lee reversibility of `V_n(R)` and `D_2(R)` over reduced rings.
- `PaperLib.Matrix.isSemicommutative_constDiagUpperTriangularSubring_three_of_isDomain`, `PaperLib.Matrix.not_isReversible_constDiagUpperTriangularSubring_three`, `PaperLib.Matrix.isSemicommutative_and_not_isReversible_constDiag_three_int`, `PaperLib.QuaternionAlgebra.isReversible_zmod_four`, `PaperLib.QuaternionAlgebra.not_isSymmetric_zmod_four`, `PaperLib.QuaternionAlgebra.isReversible_and_not_isSymmetric_zmod_four`: strict hierarchy separation witnesses on `D_3(R)`, `D_3(ℤ)`, and `QuaternionAlgebra (ZMod 4) (-1) 0 (-1)`.

**Literature-linked results**

- *theorem, exact match* — Mason's reflexive ideal condition aRb = 0 -> bRa = 0 and reflexivity of semiprime and von Neumann regular rings (3 declarations; Mason 1981)
- *theorem, exact match* — Kwak–Lee characterization of reflexive rings: reversibility implies reflexivity, Morita invariance M_n(R) reflexive iff R reflexive, and failure on T₂(ℤ) (3 declarations; Kwak & Lee 2012)
- *theorem, exact match* — Kim–Lee matrix subring and modular quaternion counterexamples separating symmetric, reversible, and semicommutative rings (2 declarations; Kim & Lee 2003)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Mason 1981](https://doi.org/10.1080/00927878108822678), *Reflexive ideals*; [Kwak & Lee 2012](https://doi.org/10.1080/00927872.2011.554474), *Reflexive Property of Rings*; [Kim & Lee 2003](https://doi.org/10.1016/s0022-4049(03)00109-9), *Extensions of reversible rings*


### Bundled Star Projections and Rickart $*$-Rings

`PaperLib.RingTheory.Idempotents.RickartStar.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/RickartStar/Basic.lean) · 111 public theorems · 8 definitions · 1,017 lines

This module introduces bundled $*$-projections (`PaperLib.StarRing.StarProjection`) with their canonical partial order ($p \le q \iff p q = p$), bounded order, orthocomplementation ($p^{\mathrm{c}} = 1 - p$), orthogonal sums, and relative differences; defines Rickart $*$-rings (`PaperLib.StarRing.IsRickartStarRing`) and left/right projections (`PaperLib.StarRing.leftProj`, `PaperLib.StarRing.rightProj`); develops the Berberian projection calculus, properness of the involution, and permanence properties; and proves annihilation, semi-invariance, and commutativity preservation under `IsLUB` and `IsGLB` in `PaperLib.StarRing.StarProjection A`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.StarRing.StarProjection`, `PaperLib.StarRing.StarProjection.instPartialOrder`, `PaperLib.StarRing.StarProjection.instBoundedOrder`, `PaperLib.StarRing.StarProjection.instCompl`, `PaperLib.StarRing.StarProjection.complOrderIso`, `PaperLib.StarRing.StarProjection.orthAdd`, `PaperLib.StarRing.StarProjection.sdiffOfLE`, `PaperLib.StarRingEquiv.starProjectionOrderIso`: bundled $*$-projections, bounded orthocomplemented poset structure, orthogonal sums, relative differences, and $*$-ring equivalence order isomorphisms.
- `PaperLib.StarRing.IsRickartStarRing`, `PaperLib.StarRing.leftProj`, `PaperLib.StarRing.rightProj`: Rickart $*$-ring class and chosen left/right projections $\mathrm{LP}(a)$ and $\mathrm{RP}(a)$.

**Main results**

- `PaperLib.StarRing.isRickartStarRing_iff_rightAnnihilator`, `PaperLib.StarRing.existsUnique_leftProj`, `PaperLib.StarRing.existsUnique_rightProj`: left–right symmetry of the Rickart $*$-ring axiom and uniqueness of $\mathrm{LP}(a)$ and $\mathrm{RP}(a)$.
- `PaperLib.StarRing.mul_rightProj`, `PaperLib.StarRing.leftProj_mul`, `PaperLib.StarRing.rightProj_star`, `PaperLib.StarRing.leftProj_star`, `PaperLib.StarRing.mul_coe_eq_self_iff_rightProj_le`, `PaperLib.StarRing.coe_mul_eq_self_iff_leftProj_le`, `PaperLib.StarRing.mul_coe_eq_zero_iff_le_compl_rightProj`, `PaperLib.StarRing.coe_mul_eq_zero_iff_le_compl_leftProj`, `PaperLib.StarRing.rightProj_mul_of_le`, `PaperLib.StarRing.leftProj_mul_of_le`, `PaperLib.StarRing.star_mul_self_eq_iff_eq_leftProj_mul`, `PaperLib.StarRing.mul_star_self_eq_iff_eq_mul_rightProj`: core Berberian projection calculus.
- `PaperLib.StarRing.IsRickartStarRing.toIsProperStar`, `PaperLib.StarRingEquiv.isRickartStarRing_iff`, `PaperLib.Prod.instIsRickartStarRing`, `PaperLib.Pi.instIsRickartStarRing`, `PaperLib.StarRing.IsRickartStarRing.of_noZeroDivisors`, `PaperLib.Int.instIsRickartStarRing`, `PaperLib.ZMod.not_isRickartStarRing_four`: properness, permanence, and the $\mathbb{Z}/4\mathbb{Z}$ separation witness.
- `PaperLib.StarRing.StarProjection.mul_coe_eq_zero_of_isLUB`, `PaperLib.StarRing.StarProjection.coe_mul_eq_zero_of_isLUB`, `PaperLib.StarRing.StarProjection.mul_self_eq_mul_right_of_isLUB`, `PaperLib.StarRing.StarProjection.mul_self_eq_mul_left_of_isLUB`, `PaperLib.StarRing.StarProjection.commute_of_isLUB`, `PaperLib.StarRing.StarProjection.isLUB_image_compl_of_isGLB`, `PaperLib.StarRing.StarProjection.mul_self_eq_mul_right_of_isGLB`, `PaperLib.StarRing.StarProjection.mul_self_eq_mul_left_of_isGLB`, `PaperLib.StarRing.StarProjection.commute_of_isGLB`: annihilation, semi-invariance, and commutativity under `IsLUB` and `IsGLB`.

**Sources**: [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*; [Kaplansky 1956](https://openalex.org/W1533684288), *Rings of operators*


### Projection Lattices, Regularity, and Baer $*$-Rings

`PaperLib.RingTheory.Idempotents.RickartStar.ProjectionLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/RickartStar/ProjectionLattice.lean) · 87 public theorems · 7 definitions · 1,086 lines

This module establishes Berberian's projection lattice theorem on `PaperLib.StarRing.StarProjection A` for any Rickart $*$-ring $A$, characterizes von Neumann regular elements via Moore–Penrose, $\{1,3\}$-, and $\{1,4\}$-invertibility together with explicit left/right projection formulas for Penrose and core inverses, proves the converse that every von Neumann regular $*$-ring with proper involution is a Rickart $*$-ring, introduces Baer $*$-rings (`PaperLib.StarRing.IsBaerStarRing`), and proves Berberian's completeness theorem and the left Artinian proper $*$-ring theorem with concrete matrix and domain archetypes. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.StarRing.StarProjection.supProj`, `PaperLib.StarRing.StarProjection.infProj`, `PaperLib.StarRing.StarProjection.instLattice`: Berberian's explicit join $q + \mathrm{RP}(p(1 - q))$, meet, and bounded orthomodular `Lattice` structure on `PaperLib.StarRing.StarProjection A`.
- `PaperLib.StarRing.moorePenroseLeftProj`, `PaperLib.StarRing.moorePenroseRightProj`: bundled Moore–Penrose $*$-projections $a a^\dagger$ and $a^\dagger a$ in a regular Rickart $*$-ring.
- `PaperLib.StarRing.IsBaerStarRing`, `PaperLib.StarRing.StarProjection.sSupProj`, `PaperLib.StarRing.StarProjection.sInfProj`, `PaperLib.StarRing.StarProjection.instCompleteLattice`: Baer $*$-ring class and the induced `CompleteLattice` structure on `PaperLib.StarRing.StarProjection A`.

**Main results**

- `PaperLib.StarRing.StarProjection.coe_sup`, `PaperLib.StarRing.StarProjection.coe_sup'`, `PaperLib.StarRing.StarProjection.coe_inf`, `PaperLib.StarRing.StarProjection.compl_sup`, `PaperLib.StarRing.StarProjection.compl_inf`, `PaperLib.StarRing.StarProjection.inf_eq_compl_sup_compl`, `PaperLib.StarRing.StarProjection.inf_compl_eq_sdiffOfLE`, `PaperLib.StarRing.StarProjection.sup_inf_compl_of_le`, `PaperLib.StarRing.StarProjection.mul_sup_eq_zero`, `PaperLib.StarRing.StarProjection.sup_mul_eq_zero`, `PaperLib.StarRing.StarProjection.sup_mul_self_eq_mul_right`, `PaperLib.StarRing.StarProjection.sup_mul_self_eq_mul_left`, `PaperLib.StarRing.StarProjection.inf_mul_self_eq_mul_right`, `PaperLib.StarRing.StarProjection.inf_mul_self_eq_mul_left`, `PaperLib.StarRing.StarProjection.commute_sup`, `PaperLib.StarRing.StarProjection.commute_inf`: Berberian's lattice formulas, De Morgan and orthomodular laws, and binary semi-invariance and commutativity corollaries.
- `PaperLib.IsInnerInverse.moorePenroseInverse_eq_rightProj_mul_leftProj`, `PaperLib.IsVonNeumannRegularElem.span_right_eq_span_leftProj`, `PaperLib.IsVonNeumannRegularElem.span_left_eq_span_rightProj`, `PaperLib.StarRing.isVonNeumannRegularElem_iff_isMoorePenroseInvertible`, `PaperLib.StarRing.isOneThreeInvertible_iff_isVonNeumannRegularElem`, `PaperLib.StarRing.isOneFourInvertible_iff_isVonNeumannRegularElem`, `PaperLib.StarRing.isVonNeumannRegularElem_rickart_tfae`, `PaperLib.StarRing.IsMoorePenroseInvertible.mul_moorePenroseInverse_eq_leftProj`, `PaperLib.StarRing.IsMoorePenroseInvertible.moorePenroseInverse_mul_eq_rightProj`, `PaperLib.IsVonNeumannRegularElem.mul_moorePenroseInverse_eq_leftProj`, `PaperLib.IsVonNeumannRegularElem.moorePenroseInverse_mul_eq_rightProj`, `PaperLib.StarRing.IsCoreInvertible.mul_coreInverse_eq_leftProj`, `PaperLib.StarRing.IsDualCoreInvertible.dualCoreInverse_mul_eq_rightProj`, `PaperLib.StarRing.isMoorePenroseInvertible`, `PaperLib.StarRing.mul_moorePenroseInverse`, `PaperLib.StarRing.moorePenroseInverse_mul`, `PaperLib.StarRing.StarProjection.coe_sup_of_isVonNeumannRegular`, `PaperLib.StarRing.StarProjection.coe_inf_of_isVonNeumannRegular`, `PaperLib.StarRing.isRickartStarRing_of_forall_isMoorePenroseInvertible`, `PaperLib.StarRing.isMoorePenroseInvertible_of_isVonNeumannRegular_of_isProperStar`, `PaperLib.StarRing.isRickartStarRing_of_isVonNeumannRegular_of_isProperStar`: von Neumann regularity, Moore–Penrose invertibility, core/dual-core projection formulas, and the proper-involution converse.
- `PaperLib.StarRing.isBaerStarRing_iff_leftAnnihilator`, `PaperLib.StarRing.IsBaerStarRing.toIsRickartStarRing`, `PaperLib.StarRing.isBaerStarRing_iff_isRickartStarRing_and_forall_exists_isLUB`, `PaperLib.StarRing.rightAnnihilator_eq_span_one_sub_iSup_rightProj`, `PaperLib.StarRing.leftAnnihilator_eq_span_one_sub_iSup_leftProj`, `PaperLib.StarRing.isBaerStarRing_of_isArtinianRing_of_isProperStar`, `PaperLib.Matrix.isProperStar_fin_two_zmod_three`, `PaperLib.Matrix.isVonNeumannRegular_fin_two_zmod_three`, `PaperLib.Matrix.isBaerStarRing_fin_two_zmod_three`, `PaperLib.Matrix.isVonNeumannRegular_of_field`, `PaperLib.Matrix.instIsBaerStarRingOfIsVeryProperStar`, `PaperLib.StarRing.IsBaerStarRing.of_noZeroDivisors`, `PaperLib.Int.instIsBaerStarRing`, `PaperLib.Int.isBaerStarRing_and_not_isVonNeumannRegular`: Berberian's completeness theorem, left Artinian proper $*$-rings, and concrete matrix and domain witnesses.

**Sources**: [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*; [Kaplansky 1956](https://openalex.org/W1533684288), *Rings of operators*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*


### Classical Star, Sharp, and Core Partial Orders on Rickart $*$-Rings

`PaperLib.RingTheory.Idempotents.RickartStar.StarOrders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/RickartStar/StarOrders.lean) · 89 public theorems · 21 definitions · 1,477 lines

This module develops Drazin's star partial order (`PaperLib.StarRing.starLE`), Cīrulis's right and left one-sided star partial orders (`PaperLib.StarRing.rightStarLE`, `PaperLib.StarRing.leftStarLE`), Mitra's sharp and one-sided sharp partial orders (`PaperLib.Ring.sharpLE`, `PaperLib.Ring.leftSharpLE`, `PaperLib.Ring.rightSharpLE`) on group-invertible elements, and Baksalary–Trenkler's core and dual core partial orders (`PaperLib.StarRing.coreLE`, `PaperLib.StarRing.dualCoreLE`) on core- and dual-core-invertible elements, together with Cīrulis's poset structure, principal down-set order isomorphisms, and projection formulas for suprema and nonempty infima in Rickart and Baer $*$-rings. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Ring.sharpLE`, `PaperLib.Ring.leftSharpLE`, `PaperLib.Ring.rightSharpLE`, `PaperLib.StarRing.starLE`, `PaperLib.StarRing.coreLE`, `PaperLib.StarRing.dualCoreLE`, `PaperLib.StarRing.rightStarLE`, `PaperLib.StarRing.leftStarLE`: classical sharp, one-sided sharp, star, core, dual core, and one-sided star relations (guarded on their respective invertibility domains).
- `PaperLib.Ring.WithSharpOrder`, `PaperLib.Ring.WithLeftSharpOrder`, `PaperLib.Ring.WithRightSharpOrder`, `PaperLib.StarRing.WithCoreOrder`, `PaperLib.StarRing.WithDualCoreOrder`, `PaperLib.StarRing.WithStarOrder`, `PaperLib.StarRing.WithRightStarOrder`, `PaperLib.StarRing.WithLeftStarOrder`: poset carriers carrying canonical `PartialOrder` (and `OrderBot` on `A`) instances.
- `PaperLib.StarRing.leftStarToRightStarOrderIso`, `PaperLib.StarRing.starOrderIsoStar`, `PaperLib.StarRing.rightStarDownSetOrderIso`, `PaperLib.StarRing.leftStarDownSetOrderIso`, `PaperLib.StarRing.starDownSetOrderIso`: involution dualities and Cīrulis's principal down-set order isomorphisms.

**Main results**

- `PaperLib.Ring.sharpLE_iff_sq_eq`, `PaperLib.Ring.leftSharpLE_iff_sq_eq`, `PaperLib.Ring.rightSharpLE_iff_sq_eq`, `PaperLib.Ring.sharpLE_iff_leftSharpLE_and_rightSharpLE`, `PaperLib.StarRing.IsMoorePenroseInvertible.starLE_iff_moorePenroseInverse`, `PaperLib.StarRing.starLE_iff_leftProj_and_rightProj`, `PaperLib.StarRing.IsCoreInvertible.coreInverse_mul_eq_iff`, `PaperLib.StarRing.IsCoreInvertible.mul_coreInverse_eq_iff`, `PaperLib.StarRing.IsDualCoreInvertible.dualCoreInverse_mul_eq_iff`, `PaperLib.StarRing.IsDualCoreInvertible.mul_dualCoreInverse_eq_iff`: equivalent projection, generalized-inverse, and square characterizations.
- `PaperLib.StarRing.starLE_iff_leftStarLE_and_rightStarLE`, `PaperLib.StarRing.isLUB_rightStar_of_isLUB`, `PaperLib.StarRing.isGLB_rightStar_of_isGLB`, `PaperLib.StarRing.isLUB_leftStar_of_isLUB`, `PaperLib.StarRing.isGLB_leftStar_of_isGLB`, `PaperLib.StarRing.isLUB_star_of_isLUB`, `PaperLib.StarRing.isGLB_star_of_isGLB`: Cīrulis's decomposition and `IsLUB`/`IsGLB` theorems.

**Sources**: [Drazin 1978](https://doi.org/10.1090/s0002-9904-1978-14442-5), *Natural structures on semigroups with involution*; [Mitra 1987](https://doi.org/10.1016/0024-3795(87)90248-5), *On group inverses and the sharp order*; [Baksalary & Trenkler 2009](https://doi.org/10.1080/03081080902778222), *Core inverse of matrices*; [Cīrulis 2014](https://doi.org/10.1080/03081087.2013.866670), *Star, left-star, and right-star partial orders in Rickart ∗-rings*; [Berberian 1972](https://doi.org/10.1007/978-3-642-15071-5), *Baer ∗-Rings*; [Kaplansky 1956](https://openalex.org/W1533684288), *Rings of operators*


### Semicentral Idempotents, Left Minimal Idempotents, MELT Rings, and Left Quasi-Duo Rings

`PaperLib.RingTheory.Idempotents.Semicentral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Semicentral.lean) · 80 public theorems · 11 definitions · 1,166 lines

We develop left and right semicentral elements and idempotents, Birkenmeier's TFAE and corner ring quotients, left minimal idempotents and the Schur--Brauer corner division-ring theorem, and the Wei--Meng characterization of Lam--Dugas left quasi-duo rings via MELT and left min-abel rings, together with sharp `[Nontrivial]` separation witnesses on `U_2(ℚ)`, `Matrix (Fin 2) (Fin 2) ℚ`, and `Quaternion ℤ`.

**Main definitions**

- `PaperLib.Ring.IsLeftSemicentralElem`, `PaperLib.Ring.IsRightSemicentralElem`: left (`r * e = e * r * e`) and right (`e * r = e * r * e`) semicentral elements in a multiplicative structure.
- `PaperLib.IsIdempotentElem.leftSemicentralCornerHom`: Birkenmeier's surjective compression ring homomorphism `R →+* he.Corner` for a left semicentral idempotent `e`.
- `PaperLib.Ring.IsLeftMinimalIdempotent`, `PaperLib.Ring.leftMinimalIdempotents`: left minimal idempotents (idempotents generating atomic principal left ideals).
- `PaperLib.Ring.IsLeftMinAbel`, `PaperLib.Ring.IsMELT`: left min-abel rings and MELT rings (every essential maximal left ideal is two-sided).
- `PaperLib.Matrix.upperTriIntRatDiagSnd`, `PaperLib.Matrix.upperTriIntRatDiagSndCornerRingEquiv`: the diagonal idempotent `E_{2,2}` in `U_2(ℚ)` and its corner ring isomorphism to `ℚ`.

**Main results**

- `PaperLib.Ring.isLeftSemicentralElem_op_iff`, `PaperLib.MulEquiv.isLeftSemicentralElem_iff`, `PaperLib.RingEquiv.isLeftSemicentralElem_iff`, `PaperLib.Prod.isLeftSemicentralElem_iff`, `PaperLib.Pi.isLeftSemicentralElem_iff`, `PaperLib.Ring.isLeftSemicentralElem_iff_isRightSemicentralElem_one_sub`: permanence and complement duality for semicentral elements.
- `PaperLib.IsIdempotentElem.isLeftSemicentralElem_tfae`, `PaperLib.IsIdempotentElem.corner_mul_compress_eq_iff`, `PaperLib.IsIdempotentElem.mem_center_iff_isLeftSemicentralElem_and_isRightSemicentralElem`: Birkenmeier's five-way characterization and centrality criterion.
- `PaperLib.Ring.IsLeftMinimalIdempotent.nontrivial_and_forall_isUnit_corner`, `PaperLib.Ring.IsLeftMinimalIdempotent.isPrimitiveIdempotent`, `PaperLib.Ring.IsLeftMinimalIdempotent.isMaximal_span_one_sub`, `PaperLib.IsIdempotentElem.isLeftMinimalIdempotent_iff_of_isLeftSemicentralElem`, `PaperLib.Matrix.not_isAtom_span_upperTriIntRatDiagSnd`: Schur--Brauer corner division-ring theorem, semicentral converse, and `U_2(ℚ)` sharpness witness.
- `PaperLib.RingEquiv.isLeftMinAbel_iff`, `PaperLib.RingEquiv.isMELT_iff`, `PaperLib.Ring.isLeftQuasiDuo_iff_isMELT_and_isLeftMinAbel`: ring-isomorphism invariance and the Wei--Meng characterization of left quasi-duo rings.
- `PaperLib.Ring.isLeftQuasiDuo_blockTriangular_fin_two_rat`, `PaperLib.Ring.not_isIdempotentCentral_blockTriangular_fin_two_rat`, `PaperLib.Ring.isMELT_matrix_fin_two_rat`, `PaperLib.Ring.not_isLeftMinAbel_matrix_fin_two_rat`, `PaperLib.Ring.not_isLeftQuasiDuo_matrix_fin_two_rat`, `PaperLib.Ring.isLeftMinAbel_quaternion_int`, `PaperLib.Ring.not_isMELT_quaternion_int`, `PaperLib.Ring.not_isLeftQuasiDuo_quaternion_int`: separation witnesses on `U_2(ℚ)`, `Matrix (Fin 2) (Fin 2) ℚ`, and `Quaternion ℤ`.

**Literature-linked results**

- *theorem, exact match* — Characterizations of left semicentral idempotents via two-sidedness of R(1-e) and corner ring projections eRe (4 declarations; Birkenmeier 1983)
- *theorem, close match* — Decomposition of left quasi-duo rings into MELT and left min-abel conditions via complement maximal left ideals R(1-e) (3 declarations; Yu 1995)
- *theorem, close match* — Structural properties and noncommutative counterexamples for left and right quasi-duo rings (2 declarations; Lam & Dugas 2004)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Birkenmeier 1983](https://doi.org/10.1080/00927878308822865), *Idempotents and completely semiprime ideals*; [Yu 1995](https://doi.org/10.1017/s0017089500030342), *On quasi-duo rings*; [Lam & Dugas 2004](https://doi.org/10.1016/j.jpaa.2004.08.011), *Quasi-duo rings and stable range descent*


### Potent Rings, Semipotent Permanence, Regularity Bridges, Levitzki's Lemma, and Clean Corners

`PaperLib.RingTheory.Idempotents.Semipotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/Semipotent.lean) · 45 public theorems · 3 definitions · 872 lines

This module builds on the canonical semipotent ($I_0$) ring predicate `PaperLib.IsSemipotentRing` from `PaperLib.RingTheory.LocalRing.Semilocal.Semipotent`, together with the canonical regularity classes in `PaperLib.RingTheory.Idempotents.VonNeumannRegular.Basic` (`PaperLib.Ring.IsStronglyRegular`, `PaperLib.Ring.IsUnitRegular`, `PaperLib.Ring.IsPiRegular`, `PaperLib.Ring.IsSemiRegular`) and the clean/exchange hierarchy in `PaperLib.RingTheory.Idempotents.CleanExchange`, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Semipotent permanence and potent rings (`\label{subsec:idem-semipotent-classes}`)**: `Ring.IsPotentRing` (extending `IsSemipotentRing`), Jacobson-quotient and corner permanence for `IsSemipotentRing`, `MulOpposite`/`Prod` instances and equivalences for `IsSemipotentRing` and `Ring.IsPotentRing`, and `RingEquiv` invariance of `Ring.IsPotentRing`.
2. **Regularity, exchange, local, and Jacobson bridges (`\label{subsec:idem-semipotent-bridges}`)**: Nicholson's `Ring.isSemiRegular_iff_exists_sub_mem_jacobson`, `MulOpposite`/`Prod` permanence for `PaperLib.Ring.IsSemiRegular`, `Ring.IsExchangeRing.toIsPotentRing`, `Ring.IsStronglyRegular.toIsStronglyCleanRing`, `IsLocalRing.toIsSemiRegular`, and Jacobson's $x^k = x$ theorem.
3. **Levitzki's matrix-units theorem (`\label{subsec:idem-semipotent-levitzki}`)** and **Han--Nicholson and Camillo--Yu (`\label{subsec:idem-semipotent-clean-corners}`)**: $2 \times 2$ matrix-corner extraction for semipotent semiprimitive rings, corner cleanness, and cleanness of semiperfect, semiprimary, and left Artinian rings.
4. **Concrete positive and separation witnesses (`\label{subsec:idem-semipotent-witnesses}`)**: `ℤ`, `ZMod n`, `Matrix (Fin 2) (Fin 2) ℚ`, `Module.End ℚ (ℕ →₀ ℚ)`, and `FormalTriangular ℚ ℚ ℚ`.

**Main declarations**

- `Ring.IsPotentRing`, `Ring.isPotentRing_iff`.
- `Ring.isSemipotentRing_quotient_jacobson`, `Ring.isSemipotentRing_mulOpposite`, `Ring.isSemipotentRing_prod`, `Ring.instIsPotentRingMulOpposite`, `Ring.instIsPotentRingProd`, `IsIdempotentElem.isSemipotentRing_corner`, `RingEquiv.isPotentRing_iff`, `MulOpposite.isPotentRing_iff`, `Prod.isSemipotentRing_iff`, `Prod.isPotentRing_iff`.
- `MulOpposite.isSemiRegular_iff`, `Prod.isSemiRegular_iff`, `Ring.isSemiRegular_iff_exists_sub_mem_jacobson`, `Ring.mem_jacobson_iff_forall_exists_mul_one_sub`, `Ring.IsExchangeRing.toIsPotentRing`, `Ring.IsStronglyRegular.toIsStronglyCleanRing`, `Ring.IsStronglyRegular.toIsCleanRing`, `Ring.isStronglyRegular_iff_isVonNeumannRegular_of_commRing`, `Ring.isStronglyRegular_of_forall_pow_eq_self`, `Ring.isCleanRing_of_forall_pow_eq_self`, `IsLocalRing.toIsSemiRegular`.
- `Ring.exists_isIdempotentElem_corner_ringEquiv_matrix_two`, `Ring.isReduced_of_isSemipotentRing_of_jacobson_eq_bot_of_not_matrix_two`, `Ring.isReduced_of_isSemipotentRing_of_isIdempotentCentral_of_jacobson_eq_bot`.
- `Ring.IsCleanRing.of_isCleanRing_corner`, `Ring.IsCleanRing.of_completeOrthogonalIdempotents`, `Ring.IsCleanRing.of_isSemiperfectRing`, `Ring.IsCleanRing.of_isSemiprimaryRing`, `Ring.IsCleanRing.of_isArtinianRing`.
- `Int.not_isPotentRing`, `ZMod.isSemiRegular`, `ZMod.isPotentRing`, `ZMod.isSemipotentRing`, `ZMod.isCleanRing_four`, `Matrix.isCleanRing_fin_two_rat`, `Module.End.isVonNeumannRegular_of_divisionRing`, `Module.End.isVonNeumannRegular_finsupp_rat`, `Module.End.not_isUnitRegular_finsupp_rat`, `FormalTriangular.jacobson_rat_eq_offDiagIdeal`, `FormalTriangular.isSemiprimaryRing_rat`, `FormalTriangular.isStronglyCleanRing_rat`, `FormalTriangular.isCleanRing_rat`, `FormalTriangular.isSemiRegular_rat`, `FormalTriangular.isPotentRing_rat`, `FormalTriangular.isSemipotentRing_rat`, `FormalTriangular.not_isIdempotentCentral_rat`, `FormalTriangular.not_isVonNeumannRegular_rat`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.Semipotent` covering potent (I₀) and semipotent rings, semiregularity bridges, Han–Nicholson corner cleanness and Camillo–Yu theorem for semiperfect rings, and Jacobson's x^k = x theorem. (45 declarations; Nicholson 1977; Han & Nicholson 2001; Camillo & Yu 1994; Lam 1999)

**Sources**: [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*; [Han & Nicholson 2001](https://doi.org/10.1081/agb-100002409), *Extensions of clean rings*; [Camillo & Yu 1994](https://doi.org/10.1080/00927879408825098), *Exchange rings, units and idempotents*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*


### Uniquely Clean Rings and Trivial Square-Zero Extensions

`PaperLib.RingTheory.Idempotents.UniquelyClean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/UniquelyClean.lean) · 44 public theorems · 4 definitions · 925 lines

This module develops the theory of uniquely clean elements (`Ring.IsUniquelyCleanElem`) and uniquely clean rings (`Ring.IsUniquelyCleanRing`) following Nicholson and Zhou (2004). An element `x` of an associative unital ring `R` is *uniquely clean* if there is a unique idempotent `e : R` such that `x - e` is a unit (equivalently, a unique pair `(e, u)` with `e² = e` and `u ∈ Rˣ` satisfying `e + u = x`), and `R` is *uniquely clean* if every element of `R` is uniquely clean.

**Main declarations**

- `Ring.IsUniquelyCleanElem`, `Ring.isUniquelyCleanElem_def`, `Ring.isUniquelyCleanElem_iff`, `Ring.isUniquelyCleanElem_iff_existsUnique_pair`, `Ring.IsUniquelyCleanElem.isCleanElem`, `Ring.IsUniquelyCleanElem.one_sub`.
- `Ring.IsUniquelyCleanRing`, `Ring.isUniquelyCleanRing_iff`, `Ring.IsUniquelyCleanRing.isIdempotentCentral`, `Ring.IsUniquelyCleanRing.toIsStronglyCleanRing`, `RingEquiv.isUniquelyCleanRing_iff`, `Prod.isUniquelyCleanRing_iff`, `Pi.isUniquelyCleanRing_iff`.
- `Ring.IsUniquelyCleanRing.sub_one_mem_jacobson_of_isUnit`, `Ring.two_mem_jacobson_of_isUniquelyCleanRing`.
- `BooleanRing.ofIsIdempotentElem`, `BooleanRing.jacobson_eq_bot`, `BooleanRing.toIsUniquelyCleanRing`, `Ring.isUniquelyCleanRing_and_jacobson_eq_bot_iff_forall_isIdempotentElem`.
- `Ring.isUniquelyCleanRing_iff_isIdempotentCentral_and_existsUnique_sub_mem_jacobson`, `Ring.isUniquelyCleanRing_iff_isIdempotentCentral_and_exists_sub_mem_jacobson`.
- `TrivSqZeroExt.isUniquelyCleanRing_iff`, `TrivSqZeroExt.isUniquelyCleanRing_self`, `TrivSqZeroExt.isUniquelyCleanRing_of_idempotent_eq_zero_or_one`, `TrivSqZeroExt.isUniquelyCleanRing_base_of_trivSqZeroExt`, `TrivSqZeroExt.SkewZModTwo`, `TrivSqZeroExt.not_isUniquelyCleanRing_skewZModTwo`.
- `ZMod.isUniquelyCleanRing_two`, `ZMod.isUniquelyCleanRing_four`, `DualNumber.isUniquelyCleanRing_zmod_two`, `ZMod.not_isUniquelyCleanRing_three`, `Matrix.not_isUniquelyCleanRing_fin_two_zmod_two`, `Int.not_isUniquelyCleanRing`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.UniquelyClean` covering nicholson–Zhou uniquely clean elements and rings, centrality of idempotents, `R/J(R)` Boolean characterization, and trivial square-zero extensions. (44 declarations; Nicholson & Zhou 2004; Chen 2010; Aghajani & Tarizadeh 2020)

**Sources**: [Nicholson & Zhou 2004](https://doi.org/10.1017/s0017089504001727), *Rings in Which Elements Are Uniquely the Sum of an Idempotent and a Unit*; [Chen 2010](https://doi.org/10.1080/00927870903451959), *On Uniquely Clean Rings*; [Aghajani & Tarizadeh 2020](https://doi.org/10.1007/s00025-020-01252-x), *Characterizations of Gelfand Rings Specially Clean Rings and their Dual Rings*


### Boolean and Uniquely Nil-Clean Rings

`PaperLib.RingTheory.Idempotents.UniquelyClean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/UniquelyClean/Basic.lean) · 23 public theorems · 4 definitions · 713 lines

This module develops Boolean semirings and rings (`PaperLib.Ring.IsBoolean`) and Diesl's theory of uniquely nil-clean elements and rings (`PaperLib.Ring.IsUniquelyNilCleanElement`, `PaperLib.Ring.IsUniquelyNilCleanRing`) over arbitrary associative unital rings, building on `PaperLib.RingTheory.Idempotents.UniquelyClean` and `PaperLib.RingTheory.LocalRing.Semilocal.Semipotent` under standard Lean axioms:

- **Boolean rings and clean–semipotent hierarchy**: characteristic-$2$, commutativity, trivial-unit (`u = 1`), and reduced (`q = 0`) properties of Boolean rings; uniqueness of clean and nil-clean decompositions in Boolean rings; and the ring-class chain `PaperLib.Ring.IsNilCleanRing → Ring.IsCleanRing → Ring.IsExchangeRing → IsSemipotentRing`.
- **Peirce shear centrality and Diesl's structure theorem**: centrality characterization of uniquely nil-clean idempotents (`PaperLib.IsIdempotentElem.isUniquelyNilCleanElement_iff_mem_center`), abelianity and strong nil-cleanness of uniquely nil-clean rings, idempotent lifting modulo nil two-sided ideals (`PaperLib.Ideal.exists_isIdempotentElem_mk_eq_of_isNil`), Diesl's three-way equivalence `PaperLib.Ring.isUniquelyNilCleanRing_tfae_abelian`, and the implication from uniquely nil-clean to uniquely clean (`PaperLib.Ring.IsUniquelyNilCleanRing.toIsUniquelyCleanRing`).
- **Concrete separation witnesses**: `ZMod 2`, `ZMod 4`, `(ZMod 2)⟦X⟧`, `Matrix (Fin 2) (Fin 2) (ZMod 2)`, and `ℤ`.

**Main definitions**

- `PaperLib.Ring.IsBoolean`, `PaperLib.Ring.IsBoolean.toBooleanRing`: Boolean semiring/ring predicate and its bundled `BooleanRing` constructor.
- `PaperLib.Ring.IsUniquelyNilCleanElement`, `PaperLib.Ring.IsUniquelyNilCleanRing`: Diesl's uniquely nil-clean elements and rings.

**Main results**

- `PaperLib.Ring.isBoolean_iff`, `PaperLib.BooleanRing.instIsBoolean`, `PaperLib.Ring.instIsBooleanOfSubsingleton`, `PaperLib.Ring.IsBoolean.of_surjective`, `PaperLib.RingEquiv.isBoolean_iff`, `PaperLib.RingCon.Quotient.instIsBoolean`, `PaperLib.Ideal.Quotient.instIsBoolean`: basic permanence and quotient closure for Boolean semirings and rings.
- `PaperLib.Ring.isUniquelyNilCleanElement_def`, `PaperLib.Ring.isUniquelyNilCleanElement_iff`, `PaperLib.Ring.isUniquelyNilCleanElement_iff_isNilCleanElement_and_unique`, `PaperLib.Ring.IsUniquelyNilCleanElement.isNilCleanElement`, `PaperLib.RingEquiv.isUniquelyNilCleanElement_iff`, `PaperLib.Ring.isUniquelyNilCleanRing_iff`, `PaperLib.Ring.IsUniquelyNilCleanRing.toIsNilCleanRing`, `PaperLib.Ring.instIsUniquelyNilCleanRingOfSubsingleton`, `PaperLib.RingEquiv.isUniquelyNilCleanRing_iff`, `PaperLib.Ring.IsNilCleanRing.toIsCleanRing`.
- `PaperLib.Ring.IsBoolean.two_eq_zero`, `PaperLib.Ring.IsBoolean.neg_eq_self`, `PaperLib.Ring.IsBoolean.mul_comm`, `PaperLib.Ring.IsBoolean.eq_one_of_isUnit`, `PaperLib.Ring.IsBoolean.eq_zero_of_isNilpotent`, `PaperLib.Ring.IsBoolean.instIsIdempotentCentral`, `PaperLib.Ring.IsBoolean.instIsUniquelyCleanRing`, `PaperLib.Ring.IsBoolean.instIsUniquelyNilCleanRing`.
- `PaperLib.IsIdempotentElem.isUniquelyNilCleanElement_iff_mem_center`, `PaperLib.IsIdempotentElem.isUniquelyNilCleanElement_iff_commute`, `PaperLib.Ring.IsUniquelyNilCleanRing.toIsIdempotentCentral`, `PaperLib.Ring.IsUniquelyNilCleanRing.toIsStronglyNilCleanRing`, `PaperLib.Ideal.exists_isIdempotentElem_mk_eq_of_isNil`, `PaperLib.Ring.isUniquelyNilCleanRing_tfae_abelian`, `PaperLib.Ring.IsUniquelyNilCleanRing.toIsUniquelyCleanRing`.
- `PaperLib.ZMod.instIsBooleanTwo`, `PaperLib.ZMod.isUniquelyNilCleanRing_and_not_isBoolean_four`, `PaperLib.PowerSeries.isUniquelyCleanRing_and_not_isUniquelyNilCleanRing_zmod_two`, `PaperLib.Matrix.isSemipotentRing_and_not_isUniquelyCleanRing_two_zmod_two`, `PaperLib.Int.not_isSemipotentRing`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Diesl 2013](https://doi.org/10.1016/j.jalgebra.2013.02.020), *Nil clean rings*; [Nicholson & Zhou 2004](https://doi.org/10.1017/s0017089504001727), *Rings in Which Elements Are Uniquely the Sum of an Idempotent and a Unit*; [Chen 2010](https://doi.org/10.1080/00927870903451959), *On Uniquely Clean Rings*


### Rings with Unipotent Units and Connell's Nil Augmentation Ideal Theorem

`PaperLib.RingTheory.Idempotents.UniquelyClean.UnipotentUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/UniquelyClean/UnipotentUnits.lean) · 23 public theorems · 1 definitions · 984 lines

This module develops Danchev–Lam's theory of $UU$-rings (unital associative rings in which every unit is unipotent, i.e. $R^\times = 1 + \mathrm{nil}(R)$) together with Connell's nil augmentation ideal theorem for group algebras of locally finite $p$-groups:

- `PaperLib.Ring.IsUURing`, `PaperLib.Ring.isUURing_iff`, `PaperLib.Ring.isUURing_iff_forall_isUnipotentElement`, `PaperLib.Ring.isUURing_iff_setOf_isUnit_eq`: the class of $UU$-rings and its elementwise and setwise characterizations.
- `PaperLib.Ring.IsUURing.isNilpotent_two`, `PaperLib.Ring.IsUURing.two_mem_jacobson`, `PaperLib.Ring.isUURing_quotient_iff_of_isNil`, `PaperLib.Ring.isUURing_iff_jacobson_isNil_and_quotient`: nilpotency and Jacobson-radical membership of $2$, invariance under quotients by nil two-sided ideals, and the Jacobson-radical characterization.
- `PaperLib.Ring.IsIdempotentCentral.of_nonUnitalRingHom_injective`, `PaperLib.Ring.IsUURing.of_nonUnitalRingHom_injective`, `PaperLib.Subring.instIsUURing`, `PaperLib.IsIdempotentElem.instIsUURingCorner`, `PaperLib.Prod.isUURing_iff`, `PaperLib.Pi.forall_isUURing_of_isUURing`, `PaperLib.Pi.isUURing_iff`: inheritance of abelianity and the $UU$-property along injective non-unital ring homomorphisms (even when the identity maps to a proper idempotent), unital subrings, idempotent corners, and products.
- `PaperLib.PowerSeries.isUURing_iff_subsingleton`, `PaperLib.PowerSeries.not_isUURing`, `PaperLib.Polynomial.isUURing_iff`, `PaperLib.Matrix.isUURing_upperTriangularSubring_iff`: formal power series, commutative polynomial extensions, and upper-triangular matrix subrings.
- `PaperLib.MonoidAlgebra.isNilpotent_mem_ker_augmentation_of_isLocallyFinite_of_isPGroup`, `PaperLib.MonoidAlgebra.isUURing_of_isLocallyFinite_of_isPGroup_two`: Connell's nil augmentation ideal theorem over locally finite $p$-groups and its $UU$ consequence for locally finite $2$-groups.
- `PaperLib.ZMod.instIsUURingTwoPow`, `PaperLib.ZMod.not_isUURing_pi_two_pow_succ`, `PaperLib.Matrix.isUURing_and_not_isIdempotentCentral_upperTriangular_two_zmod_two`, `PaperLib.MonoidAlgebra.exists_not_isNilpotent_mem_ker_augmentation_zmod_two_zmod_three`: concrete nontrivial witnesses and hypothesis-sharpness counterexamples.

**Main definitions**

- `PaperLib.Ring.IsUURing`: typeclass of unital associative rings in which `u - 1` is nilpotent for every unit `u`.

**Main results**

- `PaperLib.Ring.isUURing_iff`, `PaperLib.Ring.isUURing_iff_forall_isUnipotentElement`, `PaperLib.Ring.isUURing_iff_setOf_isUnit_eq`, `PaperLib.Ring.IsUURing.isUnipotentElement_of_isUnit`, `PaperLib.Ring.instIsUURingOfSubsingleton`, `PaperLib.RingEquiv.isUURing_iff`.
- `PaperLib.Ring.IsUURing.isNilpotent_two`, `PaperLib.Ring.IsUURing.two_mem_jacobson`, `PaperLib.Ring.isUURing_quotient_iff_of_isNil`, `PaperLib.Ring.isUURing_iff_jacobson_isNil_and_quotient`.
- `PaperLib.Ring.IsIdempotentCentral.of_nonUnitalRingHom_injective`, `PaperLib.Ring.IsUURing.of_nonUnitalRingHom_injective`, `PaperLib.Subring.instIsUURing`, `PaperLib.IsIdempotentElem.instIsUURingCorner`, `PaperLib.Prod.instIsUURing`, `PaperLib.Prod.isUURing_iff`, `PaperLib.Pi.forall_isUURing_of_isUURing`, `PaperLib.Pi.instIsUURing`, `PaperLib.Pi.isUURing_iff`.
- `PaperLib.PowerSeries.isUURing_iff_subsingleton`, `PaperLib.PowerSeries.not_isUURing`, `PaperLib.Polynomial.instIsUURing`, `PaperLib.Polynomial.isUURing_iff`, `PaperLib.Matrix.instIsUURingUpperTriangularSubring`, `PaperLib.Matrix.isUURing_upperTriangularSubring_iff`.
- `PaperLib.MonoidAlgebra.isNilpotent_mem_ker_augmentation_of_isLocallyFinite_of_isPGroup`, `PaperLib.MonoidAlgebra.isUURing_of_isLocallyFinite_of_isPGroup_two`.
- `PaperLib.ZMod.instIsUURingTwoPow`, `PaperLib.ZMod.not_isUURing_pi_two_pow_succ`, `PaperLib.Matrix.isUURing_and_not_isIdempotentCentral_upperTriangular_two_zmod_two`, `PaperLib.MonoidAlgebra.exists_not_isNilpotent_mem_ker_augmentation_zmod_two_zmod_three`.

**Sources**: [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Danchev & Lam 2016](https://doi.org/10.5486/pmd.2016.7405), *Rings with unipotent units*; [Connell 1963](https://doi.org/10.4153/cjm-1963-067-0), *On the Group Ring*; [Diesl 2013](https://doi.org/10.1016/j.jalgebra.2013.02.020), *Nil clean rings*


### Strongly Regular, Unit-Regular, $\pi$-Regular, and Semiregular Rings

`PaperLib.RingTheory.Idempotents.VonNeumannRegular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/VonNeumannRegular/Basic.lean) · 44 public theorems · 4 definitions · 1,096 lines

Building on `Ring.IsVonNeumannRegular` (`PaperLib.Topology.Separation.PSpace`, re-exported in `PaperLib.RingTheory.Semisimple.Homological`), Peirce shears and Nicholson exchange rings (`PaperLib.RingTheory.Idempotents.{CentralBoolean,CleanExchange}`), strongly $\pi$-regular rings (`PaperLib.RingTheory.Artinian.StronglyPiRegular`), and the noncommutative reduced hierarchy (`PaperLib.RingTheory.Nilpotent.ReducedHierarchy`), this module develops the four classical generalizations and refinements of von Neumann regularity over arbitrary associative unital rings:

1. **Strongly regular rings (`PaperLib.Ring.IsStronglyRegular`)**: Forsythe–McCoy and Arens–Kaplansky characterizations (`PaperLib.Ring.IsStronglyRegular.toIsReduced`, `PaperLib.Ring.IsStronglyRegular.toIsVonNeumannRegular`, `PaperLib.Ring.isStronglyRegular_tfae`), commuting generalized inverses (`PaperLib.Ring.IsStronglyRegular.exists_commute_mul_self`), and division-ring and Boolean-ring instances.
2. **Unit-regular rings (`PaperLib.Ring.IsUnitRegular`)**: Ehrlich's unit-times-idempotent factorization (`PaperLib.Ring.isUnitRegular_iff_exists_isUnit_mul_isIdempotentElem`, `PaperLib.Ring.isUnitRegular_iff_exists_isIdempotentElem_mul_isUnit`), Dedekind finiteness, strong-to-unit subsumption (`PaperLib.Ring.IsStronglyRegular.toIsUnitRegular`), and unit-regularity of finite-dimensional vector-space endomorphism rings (`PaperLib.Ring.instIsUnitRegularModuleEnd`), matrix rings over division rings (`PaperLib.Matrix.instIsUnitRegular`), and arbitrary semisimple rings (`PaperLib.IsSemisimpleRing.isUnitRegular`).
3. **$\pi$-regular rings (`PaperLib.Ring.IsPiRegular`)**: positive-exponent guard `1 ≤ n`, subsumption of von Neumann regular and strongly $\pi$-regular rings (`PaperLib.Ring.IsVonNeumannRegular.toIsPiRegular`, `PaperLib.IsStronglyPiRegular.toIsPiRegular`), strong $\pi$-regularity of strongly regular rings (`PaperLib.Ring.IsStronglyRegular.toIsStronglyPiRegular`), and collapse of reduced $\pi$-regular rings to strongly regular rings (`PaperLib.Ring.IsPiRegular.toIsStronglyRegular_of_isReduced`, `PaperLib.Ring.isStronglyRegular_tfae_of_isReduced`).
4. **Von Neumann regular exchange property and Nicholson semiregular rings (`PaperLib.Ring.IsSemiRegular`)**: the right Peirce-shear exchange theorem (`PaperLib.Ring.IsVonNeumannRegular.toIsExchangeRing`), semiregular rings (`PaperLib.Ring.IsSemiRegular`, `PaperLib.Ring.isSemiRegular_iff`), subsumption of von Neumann regular and semiperfect rings (`PaperLib.Ring.IsVonNeumannRegular.toIsSemiRegular`, `PaperLib.IsSemiperfectRing.toIsSemiRegular`), and the semiregular-to-exchange implication (`PaperLib.Ring.IsSemiRegular.toIsExchangeRing`).
5. **Permanence and separating nontrivial witnesses**: isomorphism, opposite-ring, direct-product, quotient, and idempotent-corner permanence across the hierarchy, together with concrete separations on `Matrix (Fin 2) (Fin 2) ℚ`, `ZMod 4`, `ℕ → ℚ`, and `ℤ`.

**Main definitions**

- `PaperLib.Ring.IsStronglyRegular`, `PaperLib.Ring.isStronglyRegular_iff`: strongly regular rings (`∀ a : R, ∃ x : R, a = a ^ 2 * x`).
- `PaperLib.Ring.IsUnitRegular`, `PaperLib.Ring.isUnitRegular_iff`: unit-regular rings (`∀ a : R, ∃ u : Rˣ, a * u * a = a`).
- `PaperLib.Ring.IsPiRegular`, `PaperLib.Ring.isPiRegular_iff`: $\pi$-regular rings (`∀ a : R, ∃ n ≥ 1, ∃ x : R, a ^ n * x * a ^ n = a ^ n`).
- `PaperLib.Ring.IsSemiRegular`, `PaperLib.Ring.isSemiRegular_iff`: semiregular rings (von Neumann regular quotient `R ⧸ Ring.jacobson R` with idempotent lifting).

**Main results**

- `PaperLib.Ring.IsStronglyRegular.toIsReduced`, `PaperLib.Ring.IsStronglyRegular.toIsVonNeumannRegular`, `PaperLib.Ring.isStronglyRegular_tfae`, `PaperLib.Ring.isStronglyRegular_iff_isVonNeumannRegular_and_isReduced`, `PaperLib.Ring.isStronglyRegular_iff_isVonNeumannRegular_and_isIdempotentCentral`, `PaperLib.Ring.IsStronglyRegular.exists_commute_mul_self`, `PaperLib.DivisionRing.instIsStronglyRegular`, `PaperLib.BooleanRing.instIsStronglyRegular`.
- `PaperLib.Ring.IsUnitRegular.toIsVonNeumannRegular`, `PaperLib.Ring.IsUnitRegular.isDedekindFiniteMonoid`, `PaperLib.Ring.isUnitRegular_iff_exists_isUnit_mul_isIdempotentElem`, `PaperLib.Ring.isUnitRegular_iff_exists_isIdempotentElem_mul_isUnit`, `PaperLib.Ring.IsStronglyRegular.toIsUnitRegular`, `PaperLib.Ring.instIsUnitRegularModuleEnd`, `PaperLib.Matrix.instIsUnitRegular`, `PaperLib.IsSemisimpleRing.isUnitRegular`.
- `PaperLib.Ring.IsVonNeumannRegular.toIsPiRegular`, `PaperLib.IsStronglyPiRegular.toIsPiRegular`, `PaperLib.Ring.IsStronglyRegular.toIsStronglyPiRegular`, `PaperLib.Ring.IsPiRegular.toIsStronglyRegular_of_isReduced`, `PaperLib.Ring.isStronglyRegular_tfae_of_isReduced`.
- `PaperLib.Ring.IsVonNeumannRegular.toIsExchangeRing`, `PaperLib.Ring.IsVonNeumannRegular.toIsSemiRegular`, `PaperLib.IsSemiperfectRing.toIsSemiRegular`, `PaperLib.Ring.IsSemiRegular.toIsExchangeRing`.
- `PaperLib.RingEquiv.isStronglyRegular_iff`, `PaperLib.RingEquiv.isUnitRegular_iff`, `PaperLib.RingEquiv.isPiRegular_iff`, `PaperLib.RingEquiv.isSemiRegular_iff`, `PaperLib.Ring.IsVonNeumannRegular.of_surjective`, `PaperLib.Ring.IsStronglyRegular.of_surjective`, `PaperLib.Ring.IsPiRegular.of_surjective`, `PaperLib.MulOpposite.isVonNeumannRegular_iff`, `PaperLib.MulOpposite.isStronglyRegular_iff`, `PaperLib.MulOpposite.isUnitRegular_iff`, `PaperLib.MulOpposite.isPiRegular_iff`, `PaperLib.Prod.isVonNeumannRegular_iff`, `PaperLib.Prod.isStronglyRegular_iff`, `PaperLib.Prod.isUnitRegular_iff`, `PaperLib.Pi.isVonNeumannRegular_iff`, `PaperLib.Pi.isStronglyRegular_iff`, `PaperLib.Pi.isUnitRegular_iff`, `PaperLib.IsIdempotentElem.isVonNeumannRegular_corner`, `PaperLib.IsIdempotentElem.isStronglyRegular_corner`, `PaperLib.IsIdempotentElem.isPiRegular_corner`.
- `PaperLib.Matrix.isUnitRegular_fin_two_rat`, `PaperLib.Matrix.not_isStronglyRegular_fin_two_rat`, `PaperLib.Matrix.isUnitRegular_and_not_isStronglyRegular_fin_two_rat`, `PaperLib.Ring.isSemiRegular_zmod_four`, `PaperLib.Ring.isSemiRegular_and_not_isVonNeumannRegular_zmod_four`, `PaperLib.Ring.isPiRegular_zmod_four`, `PaperLib.Ring.isPiRegular_and_not_isVonNeumannRegular_zmod_four`, `PaperLib.Ring.not_isSemiperfectRing_nat_fun_rat_vnr`, `PaperLib.Ring.isSemiRegular_and_not_isSemiperfectRing_nat_fun_rat_vnr`, `PaperLib.Int.not_isSemiRegular`, `PaperLib.Int.not_isPiRegular`, `PaperLib.Int.not_isUnitRegular`, `PaperLib.Int.not_isStronglyRegular`.

**Literature-linked results**

- *theorem, exact match* — Predicates for strongly regular, unit-regular, π-regular, and semiregular rings, plus matrix unit-regularity instance. (5 declarations; Goodearl 1979; Lam 1999; Nicholson 1977; Zhou 2000)
- *theorem, exact match* — Characterizations of strongly regular rings (reduced VNR, central idempotents), unit-regularity via u·e and Dedekind-finiteness, surjective permanence, and separating witnesses. (8 declarations; Goodearl 1979; Lam 1999; Nicholson 1977; Zhou 2000)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*; [Zhou 2000](https://doi.org/10.1007/s10011-000-0305-9), *Generalizations of Perfect, Semiperfect, and Semiregular Rings*; [Koh 1974](https://doi.org/10.4153/cmb-1974-055-1), *On Von Neumann Regular Rings*


### Levitzki's Matrix-Unit Lemma and $2 \times 2$ Matrix Corners in Non-Reduced Rings

`PaperLib.RingTheory.Idempotents.VonNeumannRegular.Levitzki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/VonNeumannRegular/Levitzki.lean) · 28 public theorems · 5 definitions · 615 lines

This module formalizes Levitzki's classical matrix-unit construction (Levitzki 1945; Goodearl, *Von Neumann Regular Rings*, Lemma 7.1) over arbitrary associative unital rings under standard Lean axioms:

1. **Nested idempotent corners and corner nontriviality**:
- Reusing `IsIdempotentElem.nontrivial_corner_iff` (`PaperLib.RingTheory.Nilpotent.NilpotencyClass`), `PaperLib.IsIdempotentElem.nontrivial_corner` states that the corner ring `he.Corner` of a nonzero idempotent `e : A` is nontrivial.
- `PaperLib.IsIdempotentElem.cornerCornerRingEquiv`: canonical ring isomorphism identifying an iterated corner `he'.Corner` inside `hf.Corner` (`e'.1 = e`) with the ambient corner `he.Corner`.
2. **Levitzki's explicit $2 \times 2$ matrix units (`PaperLib.Ring.levitzkiMatrixUnit`, `PaperLib.Ring.levitzkiIdempotent`)**:
- From `a, x : R` with `ha2 : a * a = 0` and `hx : IsIdempotentElem (a * x)`, setting `e = a * x`, `e₀₀ = e`, `e₀₁ = e * a`, `e₁₀ = (1 - e) * x * e`, `e₁₁ = e₁₀ * e₀₁`, and `f = e₀₀ + e₁₁`, the elements `eᵢⱼ` satisfy the $2 \times 2$ matrix-unit identities `eᵢⱼ * eₖₗ = δⱼₖ eᵢₗ`, `f` is idempotent, every `eᵢⱼ` and `f` belong to `TwoSidedIdeal.span {a}` and to `hf.Corner`, and `(eᵢⱼ)` forms a system of matrix units (`Ring.IsMatrixUnits`) inside `hf.Corner`.
- Applying Lam's matrix ring reconstruction (`Ring.IsMatrixUnits.ringEquivMatrixCorner`) and `PaperLib.IsIdempotentElem.cornerCornerRingEquiv` yields the explicit ring isomorphism `PaperLib.Ring.levitzkiCornerRingEquiv : hf.Corner ≃+* Matrix (Fin 2) (Fin 2) hx.Corner` and the existential theorem `PaperLib.Ring.exists_isIdempotentElem_corner_ringEquiv_matrix_fin_two` (with `Nontrivial hx.Corner`, `Nonempty (hf.Corner ≃+* Matrix (Fin 2) (Fin 2) hx.Corner)`, and `f ∈ TwoSidedIdeal.span {a}` when `a * x ≠ 0`).
3. **Right-ideal Levitzki theorem, Kaplansky–Levitzki regular corollary, and $M_2(\mathbb{Z}/2)$ witness**:
- `PaperLib.Ring.exists_isIdempotentElem_corner_ringEquiv_matrix_fin_two_of_not_isReduced`: any non-reduced ring in which every nonzero right ideal (`Ideal Rᵐᵒᵖ`) contains a nonzero idempotent admits a nonzero square-zero element `a` and idempotents `e, f` with `Nontrivial he.Corner`, `Nonempty (hf.Corner ≃+* Matrix (Fin 2) (Fin 2) he.Corner)`, and `f ∈ TwoSidedIdeal.span {a}`.
- Specialization to non-reduced von Neumann regular rings and the contrapositive criterion for strong regularity (`PaperLib.Ring.IsVonNeumannRegular.exists_corner_ringEquiv_matrix_fin_two`, `PaperLib.Ring.IsVonNeumannRegular.isStronglyRegular_of_forall_corner`), together with explicit matrix-unit recovery and non-vacuity witnesses on `Matrix (Fin 2) (Fin 2) (ZMod 2)`.

**Main definitions**

- `PaperLib.IsIdempotentElem.cornerCornerRingEquiv`: canonical ring isomorphism between an iterated corner `he'.Corner` inside `hf.Corner` and the ambient corner `he.Corner`.
- `PaperLib.Ring.levitzkiMatrixUnit`: explicit $2 \times 2$ matrix-unit family associated to `a, x : R`.
- `PaperLib.Ring.levitzkiIdempotent`: diagonal sum `e₀₀ + e₁₁` of Levitzki's $2 \times 2$ family.
- `PaperLib.Ring.levitzkiCornerMatrixUnit`: Levitzki's matrix units viewed inside `hf.Corner`.
- `PaperLib.Ring.levitzkiCornerRingEquiv`: explicit ring isomorphism `hf.Corner ≃+* Matrix (Fin 2) (Fin 2) hx.Corner`.

**Main results**

- `PaperLib.IsIdempotentElem.nontrivial_corner`, `PaperLib.IsIdempotentElem.val_cornerCornerRingEquiv_apply`, `PaperLib.IsIdempotentElem.val_cornerCornerRingEquiv_symm_apply`.
- `PaperLib.Ring.levitzkiMatrixUnit_mul_same`, `PaperLib.Ring.levitzkiMatrixUnit_mul_of_ne`, `PaperLib.Ring.isIdempotentElem_levitzkiIdempotent`, `PaperLib.Ring.levitzkiMatrixUnit_mem_twoSidedIdeal_span`, `PaperLib.Ring.levitzkiIdempotent_mem_twoSidedIdeal_span`, `PaperLib.Ring.levitzkiMatrixUnit_mem_corner`, `PaperLib.Ring.isMatrixUnits_levitzkiCornerMatrixUnit`, `PaperLib.Ring.val_levitzkiCornerRingEquiv_apply`.
- `PaperLib.Ring.exists_isIdempotentElem_corner_ringEquiv_matrix_fin_two`, `PaperLib.Ring.exists_isIdempotentElem_corner_ringEquiv_matrix_fin_two_of_not_isReduced`, `PaperLib.Ring.IsVonNeumannRegular.exists_isIdempotentElem_of_rightIdeal_ne_bot`, `PaperLib.Ring.IsVonNeumannRegular.exists_corner_ringEquiv_matrix_fin_two`, `PaperLib.Ring.IsVonNeumannRegular.isStronglyRegular_of_forall_corner`.
- `PaperLib.Matrix.levitzkiMatrixUnit_single_zmod_two`, `PaperLib.Matrix.levitzkiIdempotent_single_zmod_two`, `PaperLib.Matrix.not_isReduced_fin_two_zmod_two`, `PaperLib.Matrix.exists_isIdempotentElem_of_rightIdeal_ne_bot_fin_two_zmod_two`, `PaperLib.Matrix.levitzki_witness_fin_two_zmod_two`.

**Literature-linked results**

- *theorem, exact match* — Nested idempotent corner isomorphism, Levitzki's 2 × 2 matrix units eᵢⱼ, idempotent f = e₀₀ + e₁₁, and corner isomorphism with M₂(e₀₀Re₀₀). (5 declarations; Goodearl 1979; Lam 1999)
- *theorem, exact match* — Matrix-unit identities, existence of 2 × 2 matrix corners in non-reduced regular rings, and strong-regularity criterion. (6 declarations; Goodearl 1979; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*


### Weakly Clean, Semiclean, Almost Clean, and Exchange Rings

`PaperLib.RingTheory.Idempotents.WeaklyClean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Idempotents/WeaklyClean.lean) · 65 public theorems · 8 definitions · 875 lines

This module develops generalizations of clean rings over associative unital semirings and rings: weakly clean elements and rings (`Ring.IsWeaklyCleanElem`, `Ring.IsWeaklyCleanRing`, Ahn–Anderson), periodic elements (`Ring.IsPeriodicElem`), semiclean elements and rings (`Ring.IsSemicleanElem`, `Ring.IsSemicleanRing`, Ye), and almost clean elements and rings (`Ring.IsAlmostCleanElem`, `Ring.IsAlmostCleanRing`, McGovern).

**Main declarations**

- `Ring.IsWeaklyCleanElem`, `Ring.IsWeaklyCleanRing`, `Ring.IsPeriodicElem`, `Ring.isPeriodicElem_iff_lt`, `Ring.IsSemicleanElem`, `Ring.IsSemicleanRing`, `Ring.IsAlmostCleanElem`, `Ring.IsAlmostCleanRing`.
- `Ring.IsWeaklyCleanElem.map`, `Ring.IsPeriodicElem.map`, `Ring.IsSemicleanElem.map`, `Ring.IsWeaklyCleanRing.of_surjective`, `Ring.IsSemicleanRing.of_surjective`.
- `Ring.IsCleanElem.isWeaklyCleanElem`, `Ring.IsCleanRing.toIsWeaklyCleanRing`, `IsIdempotentElem.neg_isPeriodicElem`, `Ring.IsWeaklyCleanElem.isSemicleanElem`, `Ring.IsWeaklyCleanRing.toIsSemicleanRing`, `Ring.IsCleanElem.isAlmostCleanElem`, `Ring.IsCleanRing.toIsAlmostCleanRing`, `Ring.isAlmostCleanRing_of_noZeroDivisors`.
- `Ring.isCleanElem_of_exists_mul_self`, `Ring.IsVonNeumannRegular.isCleanRing`, `Ring.isCleanRing_continuousMap_onePointLindelof`, `Ring.isExchangeElem_iff_monk`, `Real.eq_zero_or_one_or_neg_one_of_isPeriodicElem`.
- `Int.isAlmostCleanRing`, `Int.not_isSemicleanElem_three`, `Int.not_isSemicleanRing`, `Int.not_isWeaklyCleanRing`, `Int.isPeriodicElem_neg_one`, `Int.not_isIdempotentElem_neg_one`, `Int.isWeaklyCleanElem_neg_two`, `ZMod.isWeaklyCleanRing`, `ZMod.isSemicleanRing`, `ZMod.isAlmostCleanRing`, `Ring.exists_isWeaklyCleanRing_not_isCleanRing`, `Ring.exists_isSemicleanRing_not_isWeaklyCleanRing`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Idempotents.WeaklyClean` covering weakly clean (Ahn–Anderson), periodic, semiclean (Ye), and almost clean (McGovern) elements and rings, hierarchy implications, and separation examples. (65 declarations; Ahn & Anderson 2006; Ye 2003; McGovern 2003; Nicholson 1977)

**Sources**: [Ahn & Anderson 2006](https://doi.org/10.1216/rmjm/1181069429), *Weakly Clean Rings and Almost Clean Rings*; [Ye 2003](https://doi.org/10.1081/agb-120023977), *Semiclean Rings*; [McGovern 2003](https://doi.org/10.1081/agb-120022226), *Clean Semiprime f-Rings with Bounded Inversion*; [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*


