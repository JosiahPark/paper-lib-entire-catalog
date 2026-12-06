# Skein

Area `PaperLib.KnotTheory.Skein` of DeepMind's PaperLib: 1 modules, 114 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HOMFLYOcneanuKBSMSurf/OcneanuHomflySkein` | 114 | Ocneanu Markov Trace, HOMFLY-PT Skein Specializations, and Annular Kauffman Skein Algebra |

### Ocneanu Markov Trace, HOMFLY-PT Skein Specializations, and Annular Kauffman Skein Algebra

`PaperLib.KnotTheory.Skein.HOMFLYOcneanuKBSMSurf.OcneanuHomflySkein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Skein/HOMFLYOcneanuKBSMSurf/OcneanuHomflySkein.lean) · 114 public theorems · 41 definitions · 1,386 lines

Four skein-theoretic pillars under standard Lean axioms: (1) Jones–coset & Markov uniqueness (`ocneanuTrace_iwahoriHecke_uniqueMarkov`); (2) HOMFLY-PT `homflyptPoly` & specializations (`homflyptPoly_specializes_alexanderJones`); (3) Franks–Williams–Morton braid-index lower bound (`franksWilliamsMorton_braidIndex_lowerBound`); (4) `AnnulusSkein R A ≃ₐ[R] Polynomial R`, Chebyshev $S_n(z)$ basis & Jones–Wenzl closure (`kbsmAnnulus_chebyshevPolynomial_algIso`).

**Public declarations** (extracted from source; the module docstring lists none)

`heckeStageIncl`, `heckeStageIncl_def`, `coe_heckeStageIncl`, `heckeLastT`, `heckeLastT_def`, `coe_heckeLastT`, `heckeStageLeftSubmod`, `mem_heckeStageLeftSubmod_iff`, `heckeStageBimoduleSubmod`, `incl_mul_lastT_mul_incl_mem_heckeStageBimoduleSubmod`, `heckeCondExp`, `heckeCondExp_def`, `heckeCondExp_incl`, `heckeCondExp_incl_mul_lastT_mul_incl`, `heckeStage_disjoint`, `heckeStage_codisjoint`, `heckeStage_isCompl`, `heckeCondExp_incl_mul`, `heckeCondExp_mul_incl`, `ocneanuTrace_heckeCondExp`, `IsMarkovTraceTower`, `finiteOcneanuTrace`, `isMarkovTraceTower_iff`, `finiteOcneanuTrace_def`, `finiteOcneanuTrace_apply`, `isMarkovTraceTower_finiteOcneanuTrace`, `IsMarkovTraceTower.eq_finiteOcneanuTrace`, `existsUnique_isMarkovTraceTower`, `ocneanuTrace_iwahoriHecke_uniqueMarkov`, `isMarkovTrace_witnesses_int`, `homflyptUnknot`, `homflyptUnknot_def`, `invert_homflyUnknot`, `homflyptUnknot_ne_zero`, `homflyptPoly`, `homflyptPoly_def`, `invert_homflyptPoly`, `reducedHomfly_ne_zero`, `homflyptPoly_ne_zero`, `homflyptPoly_markovEquiv` …

**Literature-linked results**

- *theorem, exact match* — Jones–coset direct-sum decomposition H_{n+2}(q) = H_{n+1}(q) ⊕ H_{n+1}(q) T_n H_{n+1}(q) of the type-A Iwahori–Hecke algebra and uniqueness of Ocneanu's Markov trace. (2 declarations; Jones 1987; Freyd, Yetter, Hoste et al. 1985)
- *theorem, exact match* — HOMFLY-PT skein relation, realization via the Ocneanu trace on type-A Hecke algebras, and specializations to the Alexander–Conway and Jones polynomials. (3 declarations; Freyd, Yetter, Hoste et al. 1985; Jones 1987)
- *theorem, exact match* — Franks–Williams–Morton writhe-strand inequalities on v-exponents of the HOMFLY-PT polynomial and braid-index lower bound span_v(P)/2 + 1 ≤ b(L). (2 declarations; Franks & Williams 1987; Morton 1986)
- *theorem, exact match* — Chebyshev S_n(z) Clebsch–Gordan fusion rule, annular closures of Jones–Wenzl idempotents, and polynomial algebra isomorphism for KBSM(S¹ × I). (3 declarations; Turaev 1990; Kauffman & Lins 1994)

**Sources**: [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Freyd, Yetter, Hoste et al. 1985](https://doi.org/10.1090/s0273-0979-1985-15361-3), *A new polynomial invariant of knots and links*; [Franks & Williams 1987](https://doi.org/10.1090/s0002-9947-1987-0896009-2), *Braids and the Jones Polynomial*; [Morton 1986](https://doi.org/10.1017/s0305004100063982), *Seifert circles and knot polynomials*; [Turaev 1990](https://doi.org/10.1007/bf01099241), *Conway and Kauffman modules of a solid torus*; [Kauffman & Lins 1994](https://doi.org/10.1515/9781400882533), *Temperley-Lieb Recoupling Theory and Invariants of 3-Manifolds*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


