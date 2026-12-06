# Semialgebraic Function

Area `PaperLib.Geometry.SemialgebraicFunction` of DeepMind's PaperLib: 6 modules, 134 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 73 | Algebras of Semialgebraic Functions and Intermediate Semialgebraic Algebras |
| `KrullDimension` | 6 | Krull Dimension of Bounded Semialgebraic Functions |
| `Lojasiewicz` | 5 | Łojasiewicz Inequality for Bounded Continuous Semialgebraic Functions |
| `MaximalSpectrum` | 29 | Localization Presentation, Semialgebraic Stone--Čech Compactification, and Maximal Spectrum |
| `TietzeExtension` | 17 | Semialgebraic Tietze–Urysohn Extension and Maximal Spectrum Restriction |
| `TranscendenceDegree` | 4 | Transcendence Degree and Krull Dimension Upper Bounds for Bounded Semialgebraic Functions |

### Algebras of Semialgebraic Functions and Intermediate Semialgebraic Algebras

`PaperLib.Geometry.SemialgebraicFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SemialgebraicFunction/Basic.lean) · 73 public theorems · 14 definitions · 1,445 lines

This module develops basic semialgebraic function operations, the $\mathbb{R}$-algebras $\mathcal{S}(X)$ and $\mathcal{S}^*(X)$ of continuous and bounded continuous semialgebraic functions on a semialgebraic set $X \subseteq \mathbb{R}^\sigma$, and intermediate $\mathbb{R}$-algebras $\mathcal{S}^*(X) \subseteq A \subseteq \mathcal{S}(X)$:

1. **Semialgebraic function operations (`TauCeti`)**: closure of `TauCeti.IsSemialgebraicOn` under pointwise `abs`, `sup`, `inf`, `sqrt`, `inv`, and zero-extended division `div₀`.
2. **Semialgebraic algebras and intermediate algebras**: `TauCeti.semialgebraicSubalgebra`, `TauCeti.boundedSemialgebraicSubalgebra`, polynomial and rational bounded generators, and the typeclass `TauCeti.IsIntermediateSemialgebraicAlgebra`.
3. **Absolute convexity, lattice order, prime chains, and Gelfand property**: absolute convexity and $\sqrt{\cdot}$-closure of intermediate algebras, canonical `DistribLattice` and `IsOrderedAddMonoid` instances, factorization $|f| \le |g| \implies f^2 = u g$ in $\mathcal{S}^*(X)$, absolute convexity of radical and prime ideals, prime-extension chains, and `Ring.IsGelfandRing` / `T2Space (MaximalSpectrum A)`.
4. **Archimedean residue fields, unit ball homeomorphism, compactness, and fixed ideals**: the residue isomorphism $\mathcal{S}^*(X)/\mathfrak{m} \simeq_{\mathbb{R}} \mathbb{R}$, semialgebraic unit-ball homeomorphism, the compactness criterion $\mathcal{S}^*(X) = \mathcal{S}(X) \iff \mathrm{IsCompact}(X)$, and fixed maximal ideals.

**Main declarations**

- `TauCeti.IsSemialgebraicOn.abs`, `TauCeti.IsSemialgebraicOn.sup`, `TauCeti.IsSemialgebraicOn.inf`, `TauCeti.IsSemialgebraicOn.sqrt`, `TauCeti.IsSemialgebraicOn.inv`, `TauCeti.IsSemialgebraicOn.div₀`.
- `Semialgebraic.semialgebraicSubalgebra`, `Semialgebraic.boundedSemialgebraicSubalgebra`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.boundedInclusion`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.semialgebraicInclusion`.
- `Semialgebraic.IsIntermediateSemialgebraicAlgebra.mem_of_forall_abs_le`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.instDistribLattice`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.instIsOrderedAddMonoid`, `Semialgebraic.exists_mul_eq_sq_of_forall_abs_le`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.isAbsolutelyConvex_of_isRadical`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.isAbsolutelyConvex_of_isPrime`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.prime_chain_of_le`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.instIsGelfandRing`, `Semialgebraic.IsIntermediateSemialgebraicAlgebra.instT2SpaceMaximalSpectrum`.
- `Semialgebraic.surjective_algebraMap_quotient_boundedSemialgebraicSubalgebra`, `Semialgebraic.boundedResidueEquivReal`, `Semialgebraic.boundedResidueEval`, `Semialgebraic.unitBallHomeomorph`, `Semialgebraic.semialgebraicEquivOfUnitBall`, `Semialgebraic.boundedSemialgebraicEquivOfUnitBall`, `Semialgebraic.boundedSemialgebraicSubalgebra_eq_semialgebraicSubalgebra_iff_isCompact`, `Semialgebraic.fixedMaximalIdeal`, `Semialgebraic.IsFixedSemialgIdeal`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.Basic (Algebras of Semialgebraic Functions and Intermediate Semialgebraic Algebras). (15 declarations; Carral & Coste 1983; Delfs & Knebusch 1981; Delfs & Knebusch 1981; Gillman & Jerison 1960)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.Basic (Algebras of Semialgebraic Functions and Intermediate Semialgebraic Algebras). (15 declarations; Carral & Coste 1983; Delfs & Knebusch 1981; Delfs & Knebusch 1981; Gillman & Jerison 1960)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.Basic (Algebras of Semialgebraic Functions and Intermediate Semialgebraic Algebras). (15 declarations; Carral & Coste 1983; Delfs & Knebusch 1981; Delfs & Knebusch 1981; Gillman & Jerison 1960)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.Basic (Algebras of Semialgebraic Functions and Intermediate Semialgebraic Algebras). (15 declarations; Carral & Coste 1983; Delfs & Knebusch 1981; Delfs & Knebusch 1981; Gillman & Jerison 1960)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.Basic (Algebras of Semialgebraic Functions and Intermediate Semialgebraic Algebras). (13 declarations; Carral & Coste 1983; Delfs & Knebusch 1981; Delfs & Knebusch 1981; Gillman & Jerison 1960)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Carral & Coste 1983](https://doi.org/10.1016/0022-4049(83)90058-0), *Normal spectral spaces and their dimensions*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01262039), *Semialgebraic topology over a real closed field II: Basic theory of semialgebraic spaces*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01214342), *Semialgebraic topology over a real closed field I: Paths and components in the set of rational points of an algebraic variety*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*


### Krull Dimension of Bounded Semialgebraic Functions

`PaperLib.Geometry.SemialgebraicFunction.KrullDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SemialgebraicFunction/KrullDimension.lean) · 6 public theorems · 4 definitions · 1,046 lines

This module establishes the Krull dimension equality $\dim_{\mathrm{Krull}}(\mathcal{S}^*(X)) = \dim(X)$ for the $\mathbb{R}$-algebra $\mathcal{S}^*(X)$ of bounded continuous semialgebraic functions on a semialgebraic subset $X \subseteq \mathbb{R}^n$ (`Fernando--Gamboa 2015`, Rev. Mat. Iberoam., Thms. 1.1–1.2; `Bochnak--Coste--Roy 1998`, Prop. 2.8.12), building on the upper bounds in `PaperLib.Geometry.SemialgebraicFunction.TranscendenceDegree`:

1. **Iterated orthant-germ prime chains on Euclidean closed balls** (`Fernando--Gamboa 2015`, Thm. 1.2): for any Euclidean closed ball $B = \overline{B}_2(y_0, r) \subseteq \mathbb{R}^d$ with $r > 0$, iterated one-sided coordinate limits along the flag $\{y_0\} \subset \dots \subset B$ produce a strictly increasing chain of $d + 1$ prime ideals $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_d = \mathfrak{m}_{y_0}$ in $\mathcal{S}^*(B)$ terminating at the fixed maximal ideal of $y_0$.
2. **Cylindrical algebraic cell pullback and Krull dimension equality** (`Bochnak--Coste--Roy 1998`, Prop. 2.8.12; `Fernando--Gamboa 2015`, Thms. 1.1 & 1.2): every nonempty semialgebraic set $X \subseteq \mathbb{R}^n$ of dimension $d$ contains a locally closed cylindrical algebraic decomposition cell $E$ mapped homeomorphically onto an open subset of $\mathbb{R}^d$ by a coordinate projection. Pulling back a closed-ball prime chain along the surjective Delfs--Knebusch restriction homomorphism $\mathcal{S}^*(X) \twoheadrightarrow \mathcal{S}^*(K)$ yields a strictly increasing prime chain of length $d$ in $\mathcal{S}^*(X)$ terminating at a fixed maximal ideal, proving $\dim_{\mathrm{Krull}}(\mathcal{S}^*(X)) = \dim(X)$.
3. **Domain-authentic witnesses**: evaluation on the real line $\dim_{\mathrm{Krull}}(\mathcal{S}^*(\mathbb{R}^1)) = 1$ and on a singleton $\dim_{\mathrm{Krull}}(\mathcal{S}^*(\{0\})) = 0$.

**Main declarations**

- `Semialgebraic.exists_strictMono_prime_chain_closedBall`
- `Semialgebraic.exists_strictMono_prime_chain_boundedSemialgebraicSubalgebra`
- `Semialgebraic.ringKrullDim_boundedSemialgebraicSubalgebra_eq`
- `Semialgebraic.ringKrullDim_boundedSemialgebraicSubalgebra_univ`
- `Semialgebraic.ringKrullDim_boundedSemialgebraicSubalgebra_univ_finOne`
- `Semialgebraic.ringKrullDim_boundedSemialgebraicSubalgebra_singleton`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.KrullDimension (Krull Dimension of Bounded Semialgebraic Functions). (6 declarations; Carral & Coste 1983; Delfs & Knebusch 1981; Delfs & Knebusch 1981; Gillman & Jerison 1960)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Carral & Coste 1983](https://doi.org/10.1016/0022-4049(83)90058-0), *Normal spectral spaces and their dimensions*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01262039), *Semialgebraic topology over a real closed field II: Basic theory of semialgebraic spaces*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01214342), *Semialgebraic topology over a real closed field I: Paths and components in the set of rational points of an algebraic variety*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*


### Łojasiewicz Inequality for Bounded Continuous Semialgebraic Functions

`PaperLib.Geometry.SemialgebraicFunction.Lojasiewicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SemialgebraicFunction/Lojasiewicz.lean) · 5 public theorems · 5 definitions · 929 lines

This module establishes the bivariate polynomial root growth bound near zero and the uniform and algebraic Łojasiewicz inequalities for the $\mathbb{R}$-algebra $\mathcal{S}^*(X)$ of bounded continuous semialgebraic real-valued functions on a semialgebraic subset $X \subseteq \mathbb{R}^n$:

1. **Bivariate polynomial root growth bound near zero (`Semialgebraic.exists_pow_le_of_isPolynomialRoot_near_zero`)**:
- If $P \in \mathbb{R}[X_0, X_1]$ is a nonzero bivariate polynomial and $\Phi : \mathbb{R} \to \mathbb{R}$ satisfies $0 \le \Phi(t)$, $P(t, \Phi(t)) = 0$ on $(0, \eta)$, and $\lim_{t \to 0^+} \Phi(t) = 0$, then $\Phi(t)^N \le t$ on $(0, \delta)$ for $N = \deg P + 1$ and some $\delta \in (0, \eta]$.
2. **Uniform Łojasiewicz exponent domination from compactification zero-locus inclusion (`Semialgebraic.exists_pow_le_mul_of_zeroLocus_subset`)**:
- For any semialgebraic set $X \subseteq \mathbb{R}^n$ and $f, g \in \mathcal{S}^*(X)$ whose maximal zero loci in $\mathrm{Max}(\mathcal{S}^*(X))$ satisfy $V_{\mathrm{max}}(f) \subseteq V_{\mathrm{max}}(g)$, there exist an integer $m \ge 1$ and a constant $C > 0$ such that $|g(x)|^m \le C |f(x)|$ for all $x \in X$.
3. **Algebraic Łojasiewicz inequality in $\mathcal{S}^*(X)$ (`Semialgebraic.exists_mul_eq_pow_of_zeroLocus_subset`)**:
- Under $V_{\mathrm{max}}(f) \subseteq V_{\mathrm{max}}(g)$ in $\mathrm{Max}(\mathcal{S}^*(X))$, there exist $h \in \mathcal{S}^*(X)$ and an integer $\ell \ge 1$ such that $g^\ell = f h$.
4. **Domain-authentic witnesses on $\mathbb{R}$**:
- On $X = \mathbb{R}$, $f(x) = x^2/(1 + x^2)$ and $g(x) = x/(1 + x^2)$ satisfy $V_{\mathrm{max}}(f) \subseteq V_{\mathrm{max}}(g)$ and $g^2 = f h$ with $h(x) = 1/(1 + x^2) \in \mathcal{S}^*(\mathbb{R})$, whereas no $h \in \mathcal{S}^*(\mathbb{R})$ satisfies $g = f h$.

**Main declarations**

- `Semialgebraic.exists_pow_le_of_isPolynomialRoot_near_zero`
- `Semialgebraic.exists_pow_le_mul_of_zeroLocus_subset`
- `Semialgebraic.exists_mul_eq_pow_of_zeroLocus_subset`
- `Semialgebraic.exists_lojasiewicz_factorization_ratSq_univ_finOne`
- `Semialgebraic.not_exists_linear_factorization_ratSq_univ_finOne`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.Lojasiewicz (Łojasiewicz Inequality for Bounded Continuous Semialgebraic Functions). (5 declarations; Solernó 1991; Delfs & Knebusch 1981; Carral & Coste 1983)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Solernó 1991](https://doi.org/10.1007/bf01810850), *Effective Łojasiewicz inequalities in semialgebraic geometry*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01262039), *Semialgebraic topology over a real closed field II: Basic theory of semialgebraic spaces*; [Carral & Coste 1983](https://doi.org/10.1016/0022-4049(83)90058-0), *Normal spectral spaces and their dimensions*


### Localization Presentation, Semialgebraic Stone--Čech Compactification, and Maximal Spectrum

`PaperLib.Geometry.SemialgebraicFunction.MaximalSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SemialgebraicFunction/MaximalSpectrum.lean) · 29 public theorems · 6 definitions · 1,054 lines

This module develops the localization presentation $\mathcal{S}(X) \cong \mathcal{S}^*(X)_{\mathcal{W}(X)}$, the semialgebraic Stone--Čech compactification $\beta_s^* X := \mathrm{Max}(\mathcal{S}^*(X))$, and the correspondence between maximal ideals of $\mathcal{S}(X)$ and $\mathcal{S}^*(X)$:

1. **Localization presentation (`Semialgebraic.nonVanishingBoundedSubmonoid`, `Semialgebraic.instIsLocalizationSemialgebraicSubalgebra`)**:
- The multiplicative submonoid $\mathcal{W}(X) \subseteq \mathcal{S}^*(X)$ of nowhere-vanishing bounded continuous semialgebraic functions maps into units of $\mathcal{S}(X)$, and every $f \in \mathcal{S}(X)$ satisfies $f \cdot (1 + f^2)^{-1} = f / (1 + f^2) \in \mathcal{S}^*(X)$ with $(1 + f^2)^{-1} \in \mathcal{W}(X)$, exhibiting $\mathcal{S}(X)$ as the localization $\mathcal{S}^*(X)_{\mathcal{W}(X)}$.
2. **Semialgebraic Stone--Čech compactification $\beta_s^* X := \mathrm{Max}(\mathcal{S}^*(X))$ (`Semialgebraic.boundedFixedMaximalMap`, `Semialgebraic.boundedResidueEvalC`)**:
- The canonical map $x \mapsto \mathfrak{m}_{\mathcal{S}^*(X), x}$ from $X$ to $\mathrm{Max}(\mathcal{S}^*(X))$ is continuous with dense range, and for finite $\sigma$ is a dense topological embedding into a compact Hausdorff space, hence a Hausdorff compactification (`TopologicalSpace.IsHausdorffCompactification`).
- Every $f \in \mathcal{S}^*(X)$ induces a continuous real-valued extension `boundedResidueEvalC X hX f` on $\mathrm{Max}(\mathcal{S}^*(X))$, and $\mathrm{Max}(\mathcal{S}^*(X))$ satisfies the universal property of semialgebraic completeness and minimality among Hausdorff compactifications of $X$.
3. **Maximal ideals of $\mathcal{S}(X)$ versus $\mathcal{S}^*(X)$ (`Semialgebraic.existsUnique_isMaximal_semialgebraic_comap_le`, `Semialgebraic.isFixedSemialgIdeal_semialgebraic_iff_comap_eq`, `Semialgebraic.isFixedSemialgIdeal_semialgebraic_iff_isFixedSemialgIdeal_bounded`)**:
- Every maximal ideal $\mathfrak{m}^* \in \mathrm{Max}(\mathcal{S}^*(X))$ dominates the contraction $\mathfrak{m} \cap \mathcal{S}^*(X)$ of a unique maximal ideal $\mathfrak{m} \in \mathrm{Max}(\mathcal{S}(X))$.
- For finite $\sigma$, $\mathfrak{m}$ is fixed iff $\mathfrak{m} \cap \mathcal{S}^*(X) = \mathfrak{m}^*$, and iff $\mathfrak{m}^*$ is fixed.
4. **Domain-authentic witnesses**:
- Positive compactness/homeomorphism witness on $[0, 1] \subseteq \mathbb{R}$, negative free-maximal-ideal witness on $\mathbb{R}$ exhibiting a point in the compactification remainder with strictly smaller contraction $\mathfrak{m} \cap \mathcal{S}^*(\mathbb{R}) \subsetneq \mathfrak{m}^*$, and boundary dimension drop on $(0, 1) \subseteq \mathbb{R}$.

**Main declarations**

- `Semialgebraic.nonVanishingBoundedSubmonoid`, `Semialgebraic.boundedToSemialgebraicAlgHom`, `Semialgebraic.instAlgebraBoundedSemialgebraic`, `Semialgebraic.instIsLocalizationSemialgebraicSubalgebra`.
- `Semialgebraic.boundedFixedMaximalMap`, `Semialgebraic.continuous_boundedFixedMaximalMap`, `Semialgebraic.denseRange_boundedFixedMaximalMap`, `Semialgebraic.injective_boundedFixedMaximalMap`, `Semialgebraic.isEmbedding_boundedFixedMaximalMap`, `Semialgebraic.isHausdorffCompactification_boundedFixedMaximalMap`, `Semialgebraic.continuous_boundedResidueEval`, `Semialgebraic.boundedResidueEvalC`, `Semialgebraic.boundedResidueEvalC_boundedFixedMaximalMap`, `Semialgebraic.existsUnique_continuous_comp_eq_boundedFixedMaximalMap`.
- `Semialgebraic.existsUnique_isMaximal_semialgebraic_comap_le`, `Semialgebraic.boundedToSemialgebraicMaximal`, `Semialgebraic.isFixedSemialgIdeal_semialgebraic_iff_comap_eq`, `Semialgebraic.isFixedSemialgIdeal_semialgebraic_iff_isFixedSemialgIdeal_bounded`.
- `Semialgebraic.unitIntervalFinOneHomeomorphBoundedMaximalSpectrum`, `Semialgebraic.isFixedSemialgIdeal_unitIntervalFinOne_correspondence`, `Semialgebraic.exists_free_maximal_bounded_and_semialgebraic_univ_finOne`, `Semialgebraic.semialgebraicDim_closure_sdiff_openUnitIntervalFinOne`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.MaximalSpectrum (Localization Presentation, Semialgebraic Stone--Čech Compactification, and Maximal Spectrum). (15 declarations; Delfs & Knebusch 1981; Carral & Coste 1983; Delfs & Knebusch 1985)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.MaximalSpectrum (Localization Presentation, Semialgebraic Stone--Čech Compactification, and Maximal Spectrum). (14 declarations; Delfs & Knebusch 1981; Carral & Coste 1983; Delfs & Knebusch 1985)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01262039), *Semialgebraic topology over a real closed field II: Basic theory of semialgebraic spaces*; [Carral & Coste 1983](https://doi.org/10.1016/0022-4049(83)90058-0), *Normal spectral spaces and their dimensions*; [Delfs & Knebusch 1985](https://doi.org/10.1007/bfb0074551), *Locally Semialgebraic Spaces*


### Semialgebraic Tietze–Urysohn Extension and Maximal Spectrum Restriction

`PaperLib.Geometry.SemialgebraicFunction.TietzeExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SemialgebraicFunction/TietzeExtension.lean) · 17 public theorems · 7 definitions · 995 lines

This module develops closed semialgebraic zero sets and separation, the Delfs–Knebusch semialgebraic Tietze–Urysohn extension theorem, and the induced closed topological embedding of maximal spectra for bounded continuous semialgebraic functions on a semialgebraic set $X \subseteq \mathbb{R}^\sigma$:

1. **Closed semialgebraic zero sets and separation** (`Bochnak--Coste--Roy 1998`, Prop. 2.2.8; `Fernando--Gamboa 2012`, Cor. 2.4): realization of any relatively closed semialgebraic subset $Z \subseteq X$ as the exact zero locus of a function $f \in \mathcal{S}^*(X)$ with $0 \le f \le 1$, and Urysohn separation of disjoint relatively closed semialgebraic subsets $C_1, C_2 \subseteq X$.
2. **Delfs–Knebusch semialgebraic Tietze–Urysohn extension theorem** (`Delfs--Knebusch 1984`; `Bochnak--Coste--Roy 1998`, Prop. 2.6.9): norm-preserving extension of any $g \in \mathcal{S}^*(Z)$ on a relatively closed semialgebraic subset $Z \subseteq X$ to $F \in \mathcal{S}^*(X)$, yielding surjectivity of the restriction $\mathbb{R}$-algebra homomorphism $\mathcal{S}^*(X) \to_{\mathbb{R}} \mathcal{S}^*(Z)$.
3. **Maximal spectrum closure homeomorphism** (`Fernando--Gamboa 2012`, 6.3–6.5): the contravariant contraction map $\mathrm{Max}(\mathcal{S}^*(Z)) \to \mathrm{Max}(\mathcal{S}^*(X))$ is a closed embedding identifying $\mathrm{Max}(\mathcal{S}^*(Z))$ homeomorphically with the Zariski closure of the image of $Z$ under fixed maximal ideals.
4. **Domain-authentic witnesses**: positive endpoint-interpolation witness on $[0, 1] \subseteq \mathbb{R}^1$ and negative witness showing that $x \mapsto 1/x$ on $(0, 1] \subseteq [0, 1]$ admits no continuous extension.

**Main declarations**

- `Semialgebraic.exists_mem_boundedSemialgebraicSubalgebra_zeroSet_eq`
- `Semialgebraic.exists_mem_boundedSemialgebraicSubalgebra_eq_zero_eq_one_of_disjoint`
- `Semialgebraic.exists_mem_boundedSemialgebraicSubalgebra_restrict_eq_of_abs_le`
- `Semialgebraic.exists_mem_boundedSemialgebraicSubalgebra_restrict_eq`
- `Semialgebraic.restrictBoundedSemialgebraicHom`
- `Semialgebraic.restrictBoundedSemialgebraic_surjective`
- `Semialgebraic.maximalSpectrumRestrictMap`
- `Semialgebraic.isClosedEmbedding_maximalSpectrumRestrictMap`
- `Semialgebraic.range_maximalSpectrumRestrictMap_eq_zeroLocus_ker`
- `Semialgebraic.range_maximalSpectrumRestrictMap_eq_closure`
- `Semialgebraic.denseRange_fixedMaximalIdeal_boundedSemialgebraicSubalgebra`
- `Semialgebraic.maximalSpectrumRestrictHomeomorphClosure`
- `Semialgebraic.exists_mem_boundedSemialgebraicSubalgebra_unitIntervalFinOne_eq_endpoints`
- `Semialgebraic.not_exists_continuous_extension_inv_halfOpenUnitIntervalFinOne`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.TietzeExtension (Semialgebraic Tietze–Urysohn Extension and Maximal Spectrum Restriction). (15 declarations; Delfs & Knebusch 1981; Carral & Coste 1983; Delfs & Knebusch 1985)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.TietzeExtension (Semialgebraic Tietze–Urysohn Extension and Maximal Spectrum Restriction). (2 declarations; Delfs & Knebusch 1981; Carral & Coste 1983; Delfs & Knebusch 1985)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01262039), *Semialgebraic topology over a real closed field II: Basic theory of semialgebraic spaces*; [Carral & Coste 1983](https://doi.org/10.1016/0022-4049(83)90058-0), *Normal spectral spaces and their dimensions*; [Delfs & Knebusch 1985](https://doi.org/10.1007/bfb0074551), *Locally Semialgebraic Spaces*


### Transcendence Degree and Krull Dimension Upper Bounds for Bounded Semialgebraic Functions

`PaperLib.Geometry.SemialgebraicFunction.TranscendenceDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SemialgebraicFunction/TranscendenceDegree.lean) · 4 public theorems · 0 definitions · 547 lines

This module establishes the transcendence degree and Krull dimension upper bounds for the $\mathbb{R}$-algebra $\mathcal{S}^*(X)$ of bounded continuous semialgebraic functions on a semialgebraic subset $X \subseteq \mathbb{R}^n$ (`Fernando--Gamboa 2015`, Rev. Mat. Iberoam., Thm. 1.3; `Bochnak--Coste--Roy 1998`, Prop. 2.8.12):

1. **Transcendence degree bound**: for every prime ideal $\mathfrak{q}$ of $\mathcal{S}^*(X)$, the residue fraction field $K_{\mathfrak{q}} = \mathrm{Frac}(\mathcal{S}^*(X)/\mathfrak{q})$ satisfies $\mathrm{trdeg}_{\mathbb{R}}(K_{\mathfrak{q}}) \le \dim(X) \le n$, obtained by homogenizing a nonzero polynomial relation on the conical image of $\mathbb{R} \times X$ in $\mathbb{R}^{d+2}$.
2. **Krull dimension upper bound**: combining the residue-field transcendence degree bound with Jaffard's valuative-dimension bound (`Ring.ringKrullDim_le_trdeg`) yields $\dim_{\mathrm{Krull}}(\mathcal{S}^*(X)) \le \dim(X) \le n$.

**Main declarations**

- `Semialgebraic.trdeg_fractionRing_quotient_boundedSemialgebraicSubalgebra_le`
- `Semialgebraic.trdeg_fractionRing_quotient_boundedSemialgebraicSubalgebra_le_natCast`
- `Semialgebraic.ringKrullDim_boundedSemialgebraicSubalgebra_le`
- `Semialgebraic.ringKrullDim_boundedSemialgebraicSubalgebra_le_natCast`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SemialgebraicFunction.TranscendenceDegree (Transcendence Degree and Krull Dimension Upper Bounds for Bounded Semialgebraic Functions). (4 declarations; Carral & Coste 1983; Delfs & Knebusch 1981; Delfs & Knebusch 1981; Gillman & Jerison 1960)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Carral & Coste 1983](https://doi.org/10.1016/0022-4049(83)90058-0), *Normal spectral spaces and their dimensions*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01262039), *Semialgebraic topology over a real closed field II: Basic theory of semialgebraic spaces*; [Delfs & Knebusch 1981](https://doi.org/10.1007/bf01214342), *Semialgebraic topology over a real closed field I: Paths and components in the set of rational points of an algebraic variety*; [Gillman & Jerison 1960](https://doi.org/10.1007/978-1-4615-7819-2), *Rings of Continuous Functions*


