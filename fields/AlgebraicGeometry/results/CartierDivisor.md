# Cartier Divisor

Area `PaperLib.AlgebraicGeometry.CartierDivisor` of DeepMind's PaperLib: 3 modules, 203 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LinearSystem` | 83 | Global Sections, Complete Cartier Linear Systems, and Base-Point-Freeness |
| `OrderSupport` | 55 | Global Exactness, Effective Partial Order, Effective Ideals, and Support of Cartier Divisors |
| `TransitionCocycle` | 65 | Cartier Equation Families, Transition `1`-Cocycles, and Čech Cohomology Comparison |

### Global Sections, Complete Cartier Linear Systems, and Base-Point-Freeness

`PaperLib.AlgebraicGeometry.CartierDivisor.LinearSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CartierDivisor/LinearSystem.lean) · 83 public theorems · 11 definitions · 943 lines

On an integral scheme $X$, every nonzero global section $s \in \Gamma(X, \mathcal{O}_X(D)) \setminus \{0\}$ of $\mathcal{O}_X(D)$ determines a rational unit $q_s \in K(X)^\times$ (`sectionRationalUnit`) and an effective Cartier divisor of zeros $\mathrm{div}_D(s) = D + \mathrm{div}(q_s)$ (`divOfSection`). We prove:

1. **Zero-divisor duality with nonvanishing loci**: $U_{\mathrm{triv}}(\mathrm{div}_D(s)) = X_s$, $\mathrm{Supp}(\mathrm{div}_D(s)) = X \setminus X_s$, $\mathrm{div}_D(s) = 0 \iff X_s = X$, $\mathrm{div}_{D+E}(s \cdot t) = \mathrm{div}_D(s) + \mathrm{div}_E(t)$, and unique global-unit scaling for equal zero divisors.
2. **Complete linear system bijections**: $(\Gamma(X, \mathcal{O}_X(D)) \setminus \{0\}) / \Gamma(X, \mathcal{O}_X)^\times \simeq \lvert D \rvert$, specializing to $\mathbb{P}_k(\Gamma(X, \mathcal{O}_X(D))) \simeq \lvert D \rvert$ when $k \xrightarrow{\sim} \Gamma(X, \mathcal{O}_X)$.
3. **Base locus and global generation**: $x \notin \mathrm{Bs}\lvert D \rvert \iff \exists s \in \Gamma(X, \mathcal{O}_X(D)),\, x \in X_s$, so $\lvert D \rvert$ is base-point-free iff $\mathcal{O}_X(D)$ is globally generated; plus `[Nontrivial]` witnesses on $\mathrm{Spec}\,\mathbb{Z}$ and $\mathbb{P}^1_K$ ($\mathbb{P}^1_{\mathbb{Q}}$).

**Main declarations**

- `Scheme.CartierDivisor.sectionRationalUnit`, `Scheme.CartierDivisor.divOfSection`, `Scheme.CartierDivisor.trivialOpen_divOfSection`, `Scheme.CartierDivisor.support_divOfSection`, `Scheme.CartierDivisor.divOfSection_eq_zero_iff`, `Scheme.CartierDivisor.divOfSection_sectionsMul`, `Scheme.CartierDivisor.divOfSection_eq_iff`, `Scheme.CartierDivisor.existsUnique_unit_smul_of_divOfSection_eq`.
- `Scheme.CartierDivisor.completeLinearSystem`, `Scheme.CartierDivisor.globalUnitOrbitSetoid`, `Scheme.CartierDivisor.sectionQuotientEquivCompleteLinearSystem`, `Scheme.CartierDivisor.nonempty_completeLinearSystem_iff`, `Scheme.CartierDivisor.projectivizationEquivCompleteLinearSystem`, `Scheme.CartierDivisor.projectivizationEquivCompleteLinearSystemOfOver`.
- `Scheme.CartierDivisor.baseLocus`, `Scheme.CartierDivisor.IsBasePointFree`, `Scheme.CartierDivisor.notMem_baseLocus_iff`, `Scheme.CartierDivisor.isBasePointFree_iff_isGloballyGenerated`, `Scheme.CartierDivisor.isBasePointFree_cartierDivTwoSpecInt`, `Scheme.CartierDivisor.negOneCartierDivProjectiveLine`, `Scheme.CartierDivisor.not_isBasePointFree_negOneCartierDivProjectiveLine`.

**Literature-linked results**

- *theorem, close match* — Zero-divisor duality with nonvanishing loci, complete linear system bijections modulo global regular units, and additive permanence of base-point-freeness. (8 declarations; Grothendieck 1964; Hartshorne 1977; Kleiman 1966; Kollár 1993)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Kleiman 1966](https://doi.org/10.2307/1970447), *Toward a Numerical Theory of Ampleness*; [Kollár 1993](https://doi.org/10.1007/bf01445123), *Effective base point freeness*


### Global Exactness, Effective Partial Order, Effective Ideals, and Support of Cartier Divisors

`PaperLib.AlgebraicGeometry.CartierDivisor.OrderSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CartierDivisor/OrderSupport.lean) · 55 public theorems · 12 definitions · 702 lines

On an integral scheme $X$, we prove:

1. **Global exactness**: injectivity of $\Gamma(U, \mathcal{O}_X)^\times \to K(X)^\times$, $\mathrm{div}(f) = 0 \iff f \in \mathrm{im}(\Gamma(X, \mathcal{O}_X)^\times \to K(X)^\times)$, and $K(X)^\times / \Gamma(X, \mathcal{O}_X)^\times \simeq \mathrm{CaDiv}_{\mathrm{prin}}(X)$.
2. **Ordered group and subsheaf order-reflection**: ordered abelian group structure on $\mathrm{CaDiv}(X)$, monomorphisms $\mathcal{O}_X(D) \hookrightarrow \mathcal{O}_X(E)$, and $(\forall U,\, \Gamma(U, \mathcal{O}_X(D)) \subseteq \Gamma(U, \mathcal{O}_X(E))) \iff D \le E$.
3. **Effective Cartier ideal equivalence**: the monoid isomorphism between `IdealSheafData.effectiveCartierSubmonoid X` (imported from `PaperLib.AlgebraicGeometry.EffectiveCartierDivisor.Comparison`) and `CartierDivisor.effectiveSubmonoid X`.
4. **Triviality open and closed support**: dense open $U_{\mathrm{triv}}(D) \ni \eta$ with $D|_{U_{\mathrm{triv}}(D)} = 0$, closed support $\mathrm{Supp}(D) = V(\mathcal{I}_D)$, and witnesses on $\mathrm{Spec}\,\mathbb{Z}$.

**Main declarations**

- `Scheme.regularUnitToFunctionField_injective`, `Scheme.principalCartierDivisor_eq_zero_iff`, `Scheme.CartierDivisor.quotientRegularUnitsAddEquivPrincipalSubgroup`.
- `Scheme.CartierDivisor.instPartialOrderCartierDivisor`, `Scheme.CartierDivisor.sheafHomOfLE`, `Scheme.CartierDivisor.sections_le_iff_le`, `Scheme.CartierDivisor.sections_eq_iff`.
- `Scheme.CartierDivisor.effectiveCartierSubmonoidMulEquiv`, `Scheme.CartierDivisor.effectiveCartierSubmonoidAddEquiv`.
- `Scheme.CartierDivisor.trivialOpen`, `Scheme.CartierDivisor.support`, `Scheme.CartierDivisor.IsEffective.support_eq_idealSheaf_support`, `Scheme.CartierDivisor.cartierDivTwoSpecInt`, `Scheme.CartierDivisor.cartierDivThreeSpecInt`.

**Literature-linked results**

- *theorem, close match* — Exactness of global regular units into K(X)^x, closedness and subadditivity of Cartier divisor support, and agreement with ideal-sheaf support for effective divisors. (8 declarations; Grothendieck 1964; Hartshorne 1977; Liu 2002)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Cartier Equation Families, Transition `1`-Cocycles, and Čech Cohomology Comparison

`PaperLib.AlgebraicGeometry.CartierDivisor.TransitionCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/CartierDivisor/TransitionCocycle.lean) · 65 public theorems · 12 definitions · 1,053 lines

On an integral scheme `X` with rational-function sheaf `𝒦_X` and regular-unit sheaf `𝒪_X^×`, this module develops compatible Cartier equation families `f_i ∈ Γ(U_i, 𝒦_X^×)` and unique cover gluing, constructs the multiplicative transition `1`-cocycle `g(D, f) ∈ Ž¹(U, 𝒪_X^×)` and cover Čech class `δ_U(D) ∈ Ȟ¹_mult(U, 𝒪_X^×)`, proves the canonical isomorphism `𝓛_{g(D, f)} ≅ 𝒪_X(D)`, and establishes the surjective global connecting homomorphism `δ : CaDiv(X) →+ Ȟ¹(X, 𝒪_X^×)` with kernel `CaDiv_prin(X)` and concrete witnesses on `ℙ¹_ℚ`.

**Main declarations**

- `AlgebraicGeometry.Scheme.IsCartierEquationFamily`: compatibility predicate for rational-unit sections `f_i ∈ Γ(U_i, 𝒦_X^×)` differing on overlaps by regular units.
- `AlgebraicGeometry.Scheme.CartierDivisor.HasCoverEquations`, `AlgebraicGeometry.Scheme.CartierDivisor.HasFunctionFieldEquations`: representation of `D` by rational-unit sections or function-field units on `U`.
- `AlgebraicGeometry.Scheme.CartierDivisor.ofEquationFamily`: unique Cartier divisor glued from a compatible Cartier equation family on an open cover `U`.
- `AlgebraicGeometry.Scheme.CartierDivisor.transitionCocycle`, `AlgebraicGeometry.Scheme.CartierDivisor.coverCechClass`: multiplicative transition `1`-cocycle `g(D, f) : UnitOneCocycle U` and cover Čech class `CoverUnitCechH1 U`.
- `AlgebraicGeometry.Scheme.CartierDivisor.sheafToGluedModule`, `AlgebraicGeometry.Scheme.CartierDivisor.gluedModuleIsoSheaf`, `AlgebraicGeometry.Scheme.CartierDivisor.gluedInvertibleSheafIso`, `AlgebraicGeometry.Scheme.CartierDivisor.coverUnitCechH1ToPic_coverCechClass`: canonical `𝒪_X`-module and `InvertibleSheaf X` isomorphisms `𝓛_{g(D, f)} ≅ 𝒪_X(D)` and compatibility with `coverUnitCechH1ToPic`.
- `AlgebraicGeometry.Scheme.CartierDivisor.toCechCohomologyOne`, `AlgebraicGeometry.Scheme.CartierDivisor.classGroupAddEquivCechCohomologyOne`: surjective global connecting homomorphism `CaDiv(X) →+ Ȟ¹(X, 𝒪_X^×)` with kernel `principalSubgroup X` and induced Cartier class group isomorphism `CaCl(X) ≃+ Ȟ¹(X, 𝒪_X^×)`.
- `AlgebraicGeometry.Scheme.CartierDivisor.exists_projectiveLine_toCechCohomologyOne_witnesses`: concrete non-principal and nonzero principal Cartier divisor witnesses on `projectiveLine ℚ`.

**Literature-linked results**

- *theorem, close match* — Surjectivity and principal-divisor kernel of CaDiv(X) -> H^1(X, O_X^x) on integral schemes and compatibility with Pic(X). (8 declarations; Grothendieck 1964; Serre 1955; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


