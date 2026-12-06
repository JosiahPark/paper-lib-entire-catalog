# Virasoro Module

Area `PaperLib.RepresentationTheory.VirasoroModule` of DeepMind's PaperLib: 12 modules, 262 public theorems, 118 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 38 | The Virasoro Lie Algebra and Its Center |
| `Classification` | 8 | Classification of Simple Virasoro Modules Locally Finite over a Positive Part |
| `DixmierSchur` | 5 | Countable Dixmier–Schur Lemma and Central Characters of Irreducible Lie Modules |
| `HighestWeight` | 11 | Positive-Mode Annihilation and Simple Highest-Weight Modules |
| `InducedModule` | 41 | Induced Virasoro Modules, Relative PBW Coordinates, and the Principal Monomial Order |
| `LocalFiniteness` | 9 | Positive-Tail Annihilators, Weight-Bounded Submodules, and Eigenvalue Span Bounds |
| `PositiveInduction` | 27 | Positive-Part Induction, PBW Straightening, and Induced Module Irreducibility |
| `Subalgebra` | 33 | Triangular Subalgebras, Positive Tails, and Truncated Quotients of the Virasoro Algebra |
| `VermaModule` | 23 | Virasoro Verma Modules and Simple Highest-Weight Modules |
| `WhittakerModule` | 16 | Simplicity of Generalized, Lü–Guo–Zhao, and Ondrus–Wiesner Whittaker Modules |
| `WhittakerPBW` | 33 | Positive-Part Whittaker Modules and Relative PBW Coordinates |
| `WhittakerPair` | 18 | Whittaker Pairs, Quotient Local-Finiteness Propagation, and Virasoro Positive Subalgebras |

### The Virasoro Lie Algebra and Its Center

`PaperLib.RepresentationTheory.VirasoroModule.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/Algebra.lean) · 38 public theorems · 9 definitions · 538 lines

Over a characteristic-zero field `K`, this module constructs the Virasoro Lie algebra `VirasoroAlgebra K` with explicit basis `{c} ∪ {l_i : i ∈ ℤ}` and commutation relation `⁅l_i, l_j⁆ = (j - i) • l_{i+j} + δ_{i,-j} ((i^3 - i) / 12) • c` (`c` central). Rather than verifying the Jacobi identity by multi-branch index casework, we embed `VirasoroAlgebra K` injectively into the formal Laurent Gelfand–Fuks central extension `VirasoroLieAlgebra K` and pull back the Lie ring axioms, then prove that the center of `VirasoroAlgebra K` is spanned by `c`.

**Main declarations**

- `VirasoroAlgebra`, `VirasoroAlgebra.basis`, `VirasoroAlgebra.central`, `VirasoroAlgebra.gen`: the Virasoro Lie algebra carrier over `[Field K] [CharZero K]` with its standard `Option ℤ` basis `{c} ∪ {l_i : i ∈ ℤ}`.
- `VirasoroAlgebra.instLieRing`, `VirasoroAlgebra.instLieAlgebra`, `VirasoroAlgebra.lie_gen_gen`, `VirasoroAlgebra.lie_central_left`, `VirasoroAlgebra.lie_central_right`: Lie algebra structure and defining mode brackets.
- `VirasoroAlgebra.toVirasoroLieAlgebra`, `VirasoroAlgebra.toVirasoroLieAlgebra_injective`: injective Lie algebra embedding into `VirasoroLieAlgebra K`.
- `VirasoroAlgebra.center_toSubmodule_eq_span_central`: one-dimensionality of the center `K c`.

**Literature-linked results**

- *theorem, exact match* — Lie algebra axioms via central extension of Witt derivations, explicit commutation relations [l_i, l_j] = (j - i) l_{i+j} + delta_{i,-j}((i^3 - i)/12) c, and identification of the center with K * c. (45 declarations; Iohara & Koga 2010; Kac, Raina & Rozhkovskaya 2013; Kac 1990)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Classification of Simple Virasoro Modules Locally Finite over a Positive Part

`PaperLib.RepresentationTheory.VirasoroModule.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/Classification.lean) · 8 public theorems · 8 definitions · 953 lines

This file establishes the equivalence between modewise and subalgebra local finiteness on simple Virasoro modules, positive-tail annihilator recovery, and the classification of simple Virasoro modules locally finite over a positive part:

- `finite_lieSpan_posTail_of_eigenvalue`, `isLocallyFinite_posTail_iff_forall_virasoroModeSpan`, and `isLocallyFinite_posTail_iff_forall_gen`: over an algebraically closed field `K` of characteristic zero, an irreducible `VirasoroAlgebra K`-module is locally finite over `posTailSubalgebra K k` iff it is locally finite over every individual mode `l_i` (`i > k`).
- `exists_posTail_annihilator_of_forall_gen_nilpotent`: if every mode `l_i` (`i > k`) acts locally nilpotently on a nontrivial `posTailSubalgebra K k`-module `V`, then `V` contains a nonzero vector killed by all `l_i` (`i > k`).
- `inducedCentralPosTailAnnihilatorEquiv`: for minimal `k ≥ 1` such that `posTailAnnihilator K k L` is nontrivial on an irreducible `VirasoroAlgebra K`-module `L` of central charge `θ`, `posTailAnnihilator K k L` (`N`) is an irreducible `nonnegSubalgebra K`-module on which `l_k` acts injectively, and `InducedCentral K θ N ≃ₗ⁅K,VirasoroAlgebra K⁆ L`.

**Main declarations**

- `VirasoroAlgebra.virasoroModeSpan`: 1-dimensional Lie subalgebra spanned by `gen K i`.
- `VirasoroAlgebra.finite_lieSpan_posTail_of_eigenvalue`, `VirasoroAlgebra.isLocallyFinite_posTail_iff_forall_virasoroModeSpan`, and `VirasoroAlgebra.isLocallyFinite_posTail_iff_forall_gen`: equivalence between modewise and subalgebra local finiteness over `posTailSubalgebra K k`.
- `VirasoroAlgebra.exists_posTail_annihilator_of_forall_gen_nilpotent`: existence of a nonzero positive-tail annihilator vector under modewise local nilpotency.
- `VirasoroAlgebra.inducedCentralPosTailAnnihilatorEquiv` and `VirasoroAlgebra.isIrreducible_and_injective_posTailAnnihilator`: canonical isomorphism `InducedCentral K θ (posTailAnnihilator K k L) ≃ₗ⁅K,VirasoroAlgebra K⁆ L`.
- `VirasoroAlgebra.locallyFinite_posTail_tfae`: three-way classification of simple Virasoro modules locally finite over a positive part.

**Literature-linked results**

- *theorem, close match* — Equivalence of modewise and subalgebra local finiteness on simple Virasoro modules, positive-tail annihilator recovery, and dichotomy between simple highest-weight modules and positive-part induced modules. (7 declarations; Mazorchuk & Zhao 2011; Batra & Mazorchuk 2010; Ondrus & Wiesner 2013; Lü, Guo & Zhao 2011)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Batra & Mazorchuk 2010](https://doi.org/10.1016/j.jpaa.2010.09.010), *Blocks and modules for Whittaker pairs*; [Ondrus & Wiesner 2013](https://doi.org/10.1080/00927872.2012.693557), *Whittaker Categories for the Virasoro Algebra*; [Mazorchuk & Zhao 2011](https://doi.org/10.4153/cmb-2011-199-5), *Characterization of Simple Highest Weight Modules*; [Lü, Guo & Zhao 2011](https://doi.org/10.4171/dm/349), *Irreducible modules over the Virasoro algebra*


### Countable Dixmier–Schur Lemma and Central Characters of Irreducible Lie Modules

`PaperLib.RepresentationTheory.VirasoroModule.DixmierSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/DixmierSchur.lean) · 5 public theorems · 0 definitions · 266 lines

Over an uncountable algebraically closed field `K` (such as `ℂ`), if an associative `K`-algebra `A` admits a countable `K`-spanning set, then every `A`-linear endomorphism of a simple `A`-module `M` is a `K`-scalar multiple of the identity, so every central element of `A` acts by a unique scalar on `M`. Applied to `UniversalEnvelopingAlgebra K L` for any countably spanned `K`-Lie algebra `L`, every element of `LieAlgebra.center K L` (in particular `VirasoroAlgebra.central K`) acts by a unique central charge on every irreducible module.

**Main declarations**

- `Module.End.eq_smul_id_of_isSimpleModule_of_countable_span`
- `Subalgebra.existsUnique_center_smul_eq_of_isSimpleModule`
- `UniversalEnvelopingAlgebra.countable_span_top`
- `LieModule.existsUnique_central_lie_eq_smul_of_isIrreducible`
- `VirasoroAlgebra.existsUnique_central_lie_eq_smul_of_isIrreducible`

**Literature-linked results**

- *theorem, exact match* — Dixmier's countable-span Schur lemma End_A(M) = K * id, countable dimension of U(g) for countable-dimensional g, and existence of a unique central charge scalar on every irreducible Virasoro module. (5 declarations; Dixmier 1996; Iohara & Koga 2010; Kac, Raina & Rozhkovskaya 2013)

**Sources**: [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*


### Positive-Mode Annihilation and Simple Highest-Weight Modules

`PaperLib.RepresentationTheory.VirasoroModule.HighestWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/HighestWeight.lean) · 11 public theorems · 4 definitions · 1,075 lines

This file proves `isSimpleHighestWeightModule_of_posTail_zero_annihilator`: over an algebraically closed field $K$ of characteristic zero with scalar central action, every irreducible Virasoro module $L$ possessing a nonzero vector annihilated by $\mathfrak{V}_+^{(0)} = \bigoplus_{i \ge 1} K\mathtt{l}_i$ is a simple highest-weight module $L(h, c)$.

**Main declarations**

- `VirasoroAlgebra.PolyZeroMod`: free $K[\mathtt{l}_0]$-module killed by $\mathfrak{V}_+^{(0)}$.
- `VirasoroAlgebra.exists_poly_zero_mode_annihilator`: any simple Virasoro module with central charge $\theta$ and nonzero $\mathfrak{V}_+^{(0)}$-annihilated vector $v_0$ satisfies $P(\mathtt{l}_0) v_0 = 0$ for some $P \neq 0$.
- `VirasoroAlgebra.isSimpleHighestWeightModule_of_posTail_zero_annihilator`: every simple Virasoro module over an uncountable algebraically closed field `K` of characteristic zero possessing a nonzero $\mathfrak{V}_+^{(0)}$-annihilated vector is a simple highest-weight module.

**Literature-linked results**

- *theorem, exact match* — Proof that over an algebraically closed field of characteristic zero with scalar central charge, any simple Virasoro module containing a nonzero V_+^{(0)}-annihilated vector has an l_0-eigenvector and is a simple highest-weight module. (16 declarations; Mazorchuk & Zhao 2011; Kac & Kazhdan 1979; Iohara & Koga 2010; Kac, Raina & Rozhkovskaya 2013)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Mazorchuk & Zhao 2011](https://doi.org/10.4153/cmb-2011-199-5), *Characterization of Simple Highest Weight Modules*; [Kac & Kazhdan 1979](https://doi.org/10.1016/0001-8708(79)90066-5), *Structure of representations with highest weight of infinite-dimensional Lie algebras*


### Induced Virasoro Modules, Relative PBW Coordinates, and the Principal Monomial Order

`PaperLib.RepresentationTheory.VirasoroModule.InducedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/InducedModule.lean) · 41 public theorems · 23 definitions · 1,047 lines

For a `VirasoroAlgebra.nonnegSubalgebra K`-module `N` and central scalar `θ : K`, this module constructs:

1. **Negative-mode exponent vectors and the principal order**: on `NegModeExp := {z : ℤ // z < 0} →₀ ℕ`, we define total degree `deg`, Virasoro weight `wt`, reverse lexicographic order `RevLexLt`, and the principal strict linear order `PrincipalLt` (`wt`, then `deg`, then `RevLexLt`), together with its linear-order type synonym `PrincipalExp` and well-foundedness `wellFounded_principalLt`.
2. **Relative PBW decomposition for induced Lie modules**: for any complementary pair of free Lie subalgebras `A, B : LieSubalgebra R L` (`IsCompl A B`), `B.incl.Induced N` is `R`-linearly isomorphic to `UniversalEnvelopingAlgebra R A ⊗[R] N` (`LieSubalgebra.inducedMulEquiv`), and for an ordered basis `bA` of `A`, to `(ιA →₀ ℕ) →₀ N` (`LieSubalgebra.inducedPBWFinsuppEquiv`).
3. **Central-charge induced Virasoro modules `InducedCentral K θ N`**: matching `M(N)` and `Ind_θ(N) = M(N) / (c - θ) M(N)` verbatim, we prove Frobenius reciprocity (`inducedCentralLift`) and establish the PBW coordinate `K`-linear isomorphism `inducedCentralPBWEquiv : InducedCentral K θ N ≃ₗ[K] (NegModeExp →₀ N)`.

**Main declarations**

- `VirasoroAlgebra.NegModeExp`, `VirasoroAlgebra.NegModeExp.deg`, `VirasoroAlgebra.NegModeExp.wt`, `VirasoroAlgebra.NegModeExp.RevLexLt`, `VirasoroAlgebra.NegModeExp.PrincipalLt`, `VirasoroAlgebra.NegModeExp.wellFounded_principalLt`, `VirasoroAlgebra.NegModeExp.minPosMode`.
- `LieSubalgebra.inducedMulEquiv`, `LieSubalgebra.inducedPBWFinsuppEquiv`.
- `VirasoroAlgebra.Induced`, `VirasoroAlgebra.centralChargeSubmodule`, `VirasoroAlgebra.InducedCentral`, `VirasoroAlgebra.includeInducedCentral`, `VirasoroAlgebra.inducedCentralLift`, `VirasoroAlgebra.inducedCentralPBWEquiv`.

**Literature-linked results**

- *theorem, close match* — Strict linear order and additivity of PrinLt on negative-mode monomials, free K-basis coordinates indPBWEquiv on Ind_theta(N), and universal mapping property of central-charge induced modules. (46 declarations; Dixmier 1996; Iohara & Koga 2010; Ondrus & Wiesner 2009; Lü, Guo & Zhao 2011)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Ondrus & Wiesner 2009](https://doi.org/10.1142/s0219498809003370), *Whittaker modules for the Virasoro algebra*; [Lü, Guo & Zhao 2011](https://doi.org/10.4171/dm/349), *Irreducible modules over the Virasoro algebra*


### Positive-Tail Annihilators, Weight-Bounded Submodules, and Eigenvalue Span Bounds

`PaperLib.RepresentationTheory.VirasoroModule.LocalFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/LocalFiniteness.lean) · 9 public theorems · 8 definitions · 666 lines

This file develops positive-tail annihilator submodules, weight-bounded local nilpotency and local finiteness on irreducible Virasoro modules, and finite-dimensionality of positive-tail images of eigenvectors:

- `posTailGen`, `posTailModeSpan`: mode generators `l_i` (`k < i`) inside `posTailSubalgebra K k` and their 1-dimensional Lie spans.
- `posTailAnnihilator`: for any `VirasoroAlgebra K`-module `M`, the subspace `{v ∈ M : ∀ i > k, l_i v = 0}` is a `nonnegSubalgebra K`-submodule of `M`.
- `isLocallyNilpotent_and_isLocallyFinite_of_posTail_annihilator`: any irreducible `VirasoroAlgebra K`-module possessing a nonzero vector killed by `posTailSubalgebra K n` is both `IsLocallyNilpotent` and `IsLocallyFinite` over `posTailSubalgebra K n`.

**Main declarations**

- `VirasoroAlgebra.posTailGen`, `VirasoroAlgebra.posTailModeSpan`.
- `VirasoroAlgebra.posTailAnnihilator`: positive-tail annihilator `nonnegSubalgebra K`-submodule.
- `VirasoroAlgebra.isLocallyNilpotent_and_isLocallyFinite_of_posTail_annihilator`.
- `VirasoroAlgebra.exists_finset_span_posTail_of_eigenvalue` and `VirasoroAlgebra.finite_posTail_range_of_eigenvalue`: if `V` is a `posTailSubalgebra K k`-module on which `l_{k+1}` acts locally finitely and `l_{k+1} v = μ • v`, then `posTailSubalgebra K k · v` is finite-dimensional over `K`.

**Literature-linked results**

- *theorem, close match* — Submodule stability of Ann_M(V_+^{(k)}) under nonnegSubalgebra, local nilpotency under upper weight bounds, and finite-dimensionality of U(V_+^{(n)}) v for eigenvectors of a positive mode. (9 declarations; Batra & Mazorchuk 2010; Ondrus & Wiesner 2013; Mazorchuk & Zhao 2011; Iohara & Koga 2010)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Batra & Mazorchuk 2010](https://doi.org/10.1016/j.jpaa.2010.09.010), *Blocks and modules for Whittaker pairs*; [Ondrus & Wiesner 2013](https://doi.org/10.1080/00927872.2012.693557), *Whittaker Categories for the Virasoro Algebra*; [Mazorchuk & Zhao 2011](https://doi.org/10.4153/cmb-2011-199-5), *Characterization of Simple Highest Weight Modules*


### Positive-Part Induction, PBW Straightening, and Induced Module Irreducibility

`PaperLib.RepresentationTheory.VirasoroModule.PositiveInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/PositiveInduction.lean) · 27 public theorems · 8 definitions · 1,080 lines

For a module `N` over `VirasoroAlgebra.nonnegSubalgebra K` annihilated by all modes `l_i` (`i > k`, `k ≥ 1`) on which `l_k` acts injectively, this module develops the negative-mode word calculus and PBW straightening formula on `InducedCentral K θ N`, establishing:

1. **Injectivity of canonical lifts (`inducedCentralLift_injective`)**: for any `VirasoroAlgebra K`-module `M` of central charge `θ` and injective `nonnegSubalgebra K`-map `f : N →ₗ[K] M`, `inducedCentralLift K hθ f hf` is injective.
2. **Simplicity transfer (`isIrreducible_of_isIrreducible_inducedCentral`)**: if `InducedCentral K θ N` is irreducible over `VirasoroAlgebra K`, then `N` is irreducible over `nonnegSubalgebra K`.
3. **Positive-Part Induction Simplicity (`isIrreducible_inducedCentral`)**: when `N` is an irreducible `nonnegSubalgebra K`-module satisfying `(a)` injectivity of `l_k` (`k ≥ 1`) and `(b)` `l_i N = 0` for all `i > k`, `InducedCentral K θ N` is an irreducible `VirasoroAlgebra K`-module for every central charge `θ : K`.

**Main declarations**

- `VirasoroAlgebra.NegIdx`, `VirasoroAlgebra.wordWt`, `VirasoroAlgebra.negWord`, `VirasoroAlgebra.sortedWord`, `VirasoroAlgebra.actNegWord`, `VirasoroAlgebra.lie_zero_actNegWord`.
- `VirasoroAlgebra.includeInducedCentral_injective`.
- `VirasoroAlgebra.inducedCentralLift_injective`, `VirasoroAlgebra.inducedCentralLift_bijective`.
- `VirasoroAlgebra.isIrreducible_of_isIrreducible_inducedCentral`.
- `VirasoroAlgebra.isIrreducible_inducedCentral`.

**Literature-linked results**

- *theorem, close match* — Leading-term PBW straightening under positive-mode action l_{m+k}, recovery of N as the exact V_+^{(k)}-annihilator of Ind_theta(N), and simplicity of Ind_theta(N) when N is simple with injective l_k. (28 declarations; Lü, Guo & Zhao 2011; Ondrus & Wiesner 2009; Ondrus & Wiesner 2013)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Lü, Guo & Zhao 2011](https://doi.org/10.4171/dm/349), *Irreducible modules over the Virasoro algebra*; [Ondrus & Wiesner 2009](https://doi.org/10.1142/s0219498809003370), *Whittaker modules for the Virasoro algebra*; [Ondrus & Wiesner 2013](https://doi.org/10.1080/00927872.2012.693557), *Whittaker Categories for the Virasoro Algebra*


### Triangular Subalgebras, Positive Tails, and Truncated Quotients of the Virasoro Algebra

`PaperLib.RepresentationTheory.VirasoroModule.Subalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/Subalgebra.lean) · 33 public theorems · 14 definitions · 814 lines

This module develops the triangular decomposition and positive-mode filtration of `VirasoroAlgebra K` over a characteristic-zero field `K`:

- `cartanSubalgebra` (`𝔙_0 = K c ⊕ K l_0`), `negSubalgebra` (`𝔙_- = ⨁_{i < 0} K l_i`), `nonnegSubalgebra` (`𝔙_+ = ⨁_{i ≥ 0} K l_i`), and `nonnegCentralSubalgebra` (`𝔙_+ ⊕ K c`), together with `isCompl_neg_nonnegCentral : IsCompl 𝔙_- (𝔙_+ ⊕ K c)` and the adapted ordered bases `negBasis` (indexed by `{z : ℤ // z < 0}` with `-3 < -2 < -1`) and `nonnegCentralBasis`.
- `posTailSubalgebra K n` (`𝔙_+^{(n)} = ⨁_{i > n} K l_i`), its finite generation as a Lie subalgebra by `{l_{n+1}, …, l_{2n+3}}` (`posTailSubalgebra_eq_lieSpan_Icc`), and its ideal structure `posTailIdeal K n` inside `𝔙_+`.
- `TruncatedPosVirasoro K n` (`𝔞_n = 𝔙_+ / 𝔙_+^{(n)}`), its `(n + 1)`-element basis `{l_0, …, l_n}`, dimension `n + 1`, abelianity at `n = 0`, and solvability for all `n : ℕ`.

**Main declarations**

- `VirasoroAlgebra.cartanSubalgebra`, `VirasoroAlgebra.negSubalgebra`, `VirasoroAlgebra.nonnegSubalgebra`, `VirasoroAlgebra.nonnegCentralSubalgebra`, `VirasoroAlgebra.isCompl_neg_nonnegCentral`, `VirasoroAlgebra.negBasis`, `VirasoroAlgebra.nonnegCentralBasis`.
- `VirasoroAlgebra.posTailSubalgebra`, `VirasoroAlgebra.posTailSubalgebra_eq_lieSpan_Icc`, `VirasoroAlgebra.posTailIdeal`.
- `TruncatedPosVirasoro`, `TruncatedPosVirasoro.basis`, `TruncatedPosVirasoro.finrank_eq`, `TruncatedPosVirasoro.lie_gen`, `TruncatedPosVirasoro.instIsLieAbelianZero`, `TruncatedPosVirasoro.instIsSolvable`.

**Literature-linked results**

- *theorem, exact match* — Abelianity of cartanSubalgebra, vector-space triangular decomposition, Lie-ideal nesting of positive tails inside nonnegSubalgebra, and finite dimensionality k + 1 of V_+ / V_+^{(k)}. (38 declarations; Iohara & Koga 2010; Kac, Raina & Rozhkovskaya 2013; Batra & Mazorchuk 2010)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Ondrus & Wiesner 2009](https://doi.org/10.1142/s0219498809003370), *Whittaker modules for the Virasoro algebra*; [Batra & Mazorchuk 2010](https://doi.org/10.1016/j.jpaa.2010.09.010), *Blocks and modules for Whittaker pairs*


### Virasoro Verma Modules and Simple Highest-Weight Modules

`PaperLib.RepresentationTheory.VirasoroModule.VermaModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/VermaModule.lean) · 23 public theorems · 11 definitions · 664 lines

This file constructs the Virasoro Verma module `VermaModule K h c` ($M(h, c)$) of conformal weight $h \in K$ and central charge $c \in K$ by inducing the one-dimensional `nonnegSubalgebra K`-module `HighestWeightChar K h` ($\mathtt{l}_0 \mapsto h$, $\mathtt{l}_i \mapsto 0$ for $i \ge 1$), proves via distinct $\mathtt{l}_0$-weight homogeneity that `VermaModule K h c` has a unique maximal proper submodule `vermaMaxSubmodule K h c`, and defines the simple highest-weight module `SimpleHighestWeightModule K h c` ($L(h, c)$).

**Main declarations**

- `VirasoroAlgebra.HighestWeightChar`: 1-dimensional $\mathfrak{V}_+$-module $K_h$.
- `VirasoroAlgebra.VermaModule`: Verma module $M(h, c) = \mathrm{Ind}_c(K_h)$.
- `VirasoroAlgebra.vermaMaxSubmodule`: unique maximal proper submodule of $M(h, c)$, with `vermaMaxSubmodule_isCoatom`.
- `VirasoroAlgebra.SimpleHighestWeightModule`: simple quotient $L(h, c)$ of $M(h, c)$.
- `VirasoroAlgebra.not_isIrreducible_verma_zero_zero`: $M(0, 0)$ is reducible.
- `VirasoroAlgebra.IsSimpleHighestWeightModule` and `isSimpleHighestWeightModule_iff`: intrinsic highest-weight vector characterization of $L(h, c)$.

**Literature-linked results**

- *theorem, exact match* — Free PBW basis and l_0-weight grading on M(h, c), uniqueness of the maximal proper submodule, irreducibility of L(h, c), and isomorphism classification L(h_1, c_1) ~= L(h_2, c_2) iff (h_1, c_1) = (h_2, c_2). (30 declarations; Kac & Kazhdan 1979; Feigin & Fuchs 1984; Iohara & Koga 2010; Kac, Raina & Rozhkovskaya 2013)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Kac, Raina & Rozhkovskaya 2013](https://doi.org/10.1142/8882), *Bombay Lectures on Highest Weight Representations of Infinite Dimensional Lie Algebras*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Kac & Kazhdan 1979](https://doi.org/10.1016/0001-8708(79)90066-5), *Structure of representations with highest weight of infinite-dimensional Lie algebras*; [Feigin & Fuchs 1984](https://doi.org/10.1007/bfb0099939), *Verma modules over the Virasoro algebra*


### Simplicity of Generalized, Lü–Guo–Zhao, and Ondrus–Wiesner Whittaker Modules

`PaperLib.RepresentationTheory.VirasoroModule.WhittakerModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/WhittakerModule.lean) · 16 public theorems · 5 definitions · 843 lines

Building on the relative PBW basis `whittakerPosPBWEquiv` of `WhittakerPosModule K k S lam`, this file proves top-mode injectivity and irreducibility for generalized positive-part Whittaker modules and their induced Virasoro modules:

**Main declarations**

- `lie_top_whittakerPosMonomial` and `injective_toEnd_top_whittakerPosModule`: under `IsWhittakerCharCompatible` and `IsWhittakerNonzeroTop`, `l_k` acts injectively on `WhittakerPosModule K k S lam`.
- `isIrreducible_whittakerPosModule` and `isIrreducible_inducedCentral_whittakerPosModule`: under `IsWhittakerCharCompatible`, `IsWhittakerNonzeroTop`, and `IsWhittakerPaired`, `Q_{S, lam}` is irreducible over `nonnegSubalgebra K` and `InducedCentral K θ Q_{S, lam}` is irreducible over `VirasoroAlgebra K`.
- `LGZWhittakerModule`, `OndrusWiesnerModule`, `isIrreducible_inducedCentral_whittaker_five_245`, and `isIrreducible_inducedCentral_whittaker_eight_34678`: half-interval, degree-2, and sparse paired Whittaker families.

**Literature-linked results**

- *theorem, exact match* — Injectivity of the top mode l_k and irreducibility of generalized WhittakerPosModule, Lu--Guo--Zhao induced Virasoro modules, and classical Ondrus--Wiesner Virasoro Whittaker modules for (lam_1, lam_2) != (0, 0). (16 declarations; Ondrus & Wiesner 2009; Lü, Guo & Zhao 2011; Ondrus & Wiesner 2013; Kostant 1978)

**Sources**: [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Ondrus & Wiesner 2009](https://doi.org/10.1142/s0219498809003370), *Whittaker modules for the Virasoro algebra*; [Lü, Guo & Zhao 2011](https://doi.org/10.4171/dm/349), *Irreducible modules over the Virasoro algebra*; [Ondrus & Wiesner 2013](https://doi.org/10.1080/00927872.2012.693557), *Whittaker Categories for the Virasoro Algebra*; [Kostant 1978](https://doi.org/10.1007/bf01390249), *On Whittaker vectors and representation theory*


### Positive-Part Whittaker Modules and Relative PBW Coordinates

`PaperLib.RepresentationTheory.VirasoroModule.WhittakerPBW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/WhittakerPBW.lean) · 33 public theorems · 21 definitions · 967 lines

For `k : ℕ`, a finite subset `S ⊆ {1, ..., k}`, and mode scalars `lam : ℕ → K`, this file defines the cyclic `nonnegSubalgebra K`-module `Q_{S, lam} = U(nonnegSubalgebra K) / I`, where `I` is the left ideal generated by `{l_i - lam i | i ∈ S} ∪ {l_m | k < m}`, establishes its relative Poincaré–Birkhoff–Witt basis over the free modes `FreeIdx k S = {r ≤ k // r ∉ S}` under character compatibility `IsWhittakerCharCompatible k S lam`, and proves the PBW monomial factorization and commutation identities:

**Main declarations**

- `nonnegBasis`, `lie_nonnegGen`: standard `ℕ`-indexed basis `{l_n}_{n ∈ ℕ}` and Lie bracket law of `nonnegSubalgebra K`.
- `IsWhittakerCharCompatible`, `IsWhittakerNonzeroTop`, `IsWhittakerPaired`.
- `whittakerLeftIdeal`, `WhittakerPosModule`, `whittakerPosMk`, `whittakerPosGen`, and `whittakerPosLift`.
- `FreeIdx`, `FreeExp`, `whittakerPosMonomial`, `whittakerPosPBWEquiv`, and `nontrivial_whittakerPosModule`.

**Literature-linked results**

- *theorem, close match* — Lie-character construction on V_+^{(m)} preventing unit collapse 1 notin I and linear isomorphism between Q_{S, lam} and the free polynomial/monomial space on {0, ..., k} \ S. (33 declarations; Ondrus & Wiesner 2009; Lü, Guo & Zhao 2011; Dixmier 1996)

**Sources**: [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Ondrus & Wiesner 2009](https://doi.org/10.1142/s0219498809003370), *Whittaker modules for the Virasoro algebra*; [Lü, Guo & Zhao 2011](https://doi.org/10.4171/dm/349), *Irreducible modules over the Virasoro algebra*


### Whittaker Pairs, Quotient Local-Finiteness Propagation, and Virasoro Positive Subalgebras

`PaperLib.RepresentationTheory.VirasoroModule.WhittakerPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/VirasoroModule/WhittakerPair.lean) · 18 public theorems · 7 definitions · 774 lines

This module formalizes `LieModule.IsLocallyFinite`, `LieModule.IsLocallyNilpotent`, `LieAlgebra.IsQuasiNilpotent`, `LieModule.InWhittakerCat` (`𝔚_𝔫`), `LieModule.IsLocallyInWhittakerCat` (`𝔚_𝔫^𝔤`), `LieSubalgebra.IsWhittakerPair`, and quotient local-finiteness propagation: when `𝔤 / 𝔫` is `𝔫`-locally finite, the `𝔫`-locally finite vectors in any `𝔤`-module form a `𝔤`-submodule, so any irreducible `𝔤`-module containing a nonzero finite-dimensional `𝔫`-submodule is `𝔫`-locally finite.

**Main declarations**

- `LieModule.IsLocallyFinite`, `LieModule.IsLocallyNilpotent`, `LieAlgebra.IsQuasiNilpotent`, `LieModule.InWhittakerCat`, `LieModule.IsLocallyInWhittakerCat`, `LieSubalgebra.IsWhittakerPair`.
- `LieSubalgebra.locallyFiniteSubmodule`, `LieModule.isLocallyFinite_of_exists_finite_submodule`, `VirasoroAlgebra.isLocallyFinite_posTail_of_exists_finite_submodule`.
- `VirasoroAlgebra.exists_posTail_le_of_finite_codim_ideal`, `VirasoroAlgebra.inWhittakerCat_iff_finite`, `VirasoroAlgebra.isWhittakerPair_of_posTail_le`.

**Literature-linked results**

- *theorem, exact match* — Submodule closure of locallyFiniteSubmodule when g/n is n-locally nilpotent, propagation of n-local finiteness across irreducible g-modules, and verification that (VirasoroAlgebra K, posTailSubalgebra K n) is a Whittaker pair. (18 declarations; Batra & Mazorchuk 2010; Ondrus & Wiesner 2013; Iohara & Koga 2010)

**Sources**: [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Iohara & Koga 2010](https://doi.org/10.1007/978-0-85729-160-8), *Representation Theory of the Virasoro Algebra*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Batra & Mazorchuk 2010](https://doi.org/10.1016/j.jpaa.2010.09.010), *Blocks and modules for Whittaker pairs*; [Kostant 1978](https://doi.org/10.1007/bf01390249), *On Whittaker vectors and representation theory*; [Ondrus & Wiesner 2013](https://doi.org/10.1080/00927872.2012.693557), *Whittaker Categories for the Virasoro Algebra*


