# Large Cardinal

Area `PaperLib.SetTheory.LargeCardinal` of DeepMind's PaperLib: 1 modules, 90 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InaccessibleMeasurableScott/MeasurableUltrapower` | 90 | Inaccessible Cardinals, Measurable Cardinals, Normal Measures, Scott Ultrapowers, and Rowbottom's |

### Inaccessible Cardinals, Measurable Cardinals, Normal Measures, Scott Ultrapowers, and Rowbottom's

`PaperLib.SetTheory.LargeCardinal.InaccessibleMeasurableScott.MeasurableUltrapower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/LargeCardinal/InaccessibleMeasurableScott/MeasurableUltrapower.lean) · 90 public theorems · 10 definitions · 1,304 lines

Partition Theorem

**Main declarations**

- `SetTheory.WadgeMeasurablePcfGen.IsWeaklyInaccessibleCardinal`, `SetTheory.WadgeMeasurablePcfGen.IsStronglyInaccessibleCardinal`, `SetTheory.WadgeMeasurablePcfGen.IsMeasurableCardinal`, `SetTheory.WadgeMeasurablePcfGen.IsNormalMeasure`
- `SetTheory.WadgeMeasurablePcfGen.isNormalMeasure_iff_fodor_regressive`, `SetTheory.WadgeMeasurablePcfGen.measurableCardinal_isStronglyInaccessible`, `SetTheory.WadgeMeasurablePcfGen.exists_normalMeasure_of_isMeasurableCardinal`
- `SetTheory.WadgeMeasurablePcfGen.vonNeumann_ord_rankModel_of_isStronglyInaccessible`, `SetTheory.WadgeMeasurablePcfGen.measurableCardinal_vonNeumann_ord_rankModel`
- `SetTheory.WadgeMeasurablePcfGen.IsMahloCardinal`, `SetTheory.WadgeMeasurablePcfGen.IsAlphaMahloCardinal`, `SetTheory.WadgeMeasurablePcfGen.mahloStage`, `SetTheory.WadgeMeasurablePcfGen.IsKappaMahloCardinal`, `SetTheory.WadgeMeasurablePcfGen.normalMeasure_reflects_stationary`, `SetTheory.WadgeMeasurablePcfGen.measurableCardinal_isMahlo`, `SetTheory.WadgeMeasurablePcfGen.measurableCardinal_isKappaMahlo`
- `SetTheory.WadgeMeasurablePcfGen.normalMeasure_scottUltrapower_hasCriticalPoint`, `SetTheory.WadgeMeasurablePcfGen.isMeasurableCardinal_iff_exists_criticalPoint`, `SetTheory.WadgeMeasurablePcfGen.measurableCardinal_constructibleClass_ne_univ`
- `SetTheory.WadgeMeasurablePcfGen.normalMeasure_rowbottom_ramseyPartition`, `SetTheory.WadgeMeasurablePcfGen.normalMeasure_rowbottom_allExponents`, `SetTheory.WadgeMeasurablePcfGen.normalMeasure_rowbottom_finsetPartition`, `SetTheory.WadgeMeasurablePcfGen.normalMeasure_rowbottom_familyPartition`, `SetTheory.WadgeMeasurablePcfGen.normalMeasure_rowbottom_bounded_countableImage`

**Literature-linked results**

- *theorem, exact match* — Characterizations of weakly and strongly inaccessible cardinals, the Ulam--Hanf--Tarski theorem that measurable cardinals are strongly inaccessible, and ZFC rank-model closure of V_kappa. (34 declarations; Ulam 1930; Keisler & Tarski 1964; Kanamori 1997; Jech 2003)
- *theorem, exact match* — Equivalence of diagonal-intersection normality and Fodor's regressive pressing-down property, club containment, and existence of normal measures on measurable cardinals. (20 declarations; Scott 2003; Keisler & Tarski 1964; Kanamori 1997; Jech 2003)
- *theorem, exact match* — Transfinite alpha-Mahlo and kappa-Mahlo hierarchy, stationary reflection under normal measures, and proof that every measurable cardinal is kappa-Mahlo with stationary kappa-Mahlo reflection. (27 declarations; Keisler & Tarski 1964; Kanamori & Magidor 1978; Kanamori 1997)
- *theorem, exact match* — Dana Scott's ultrapower elementary-embedding characterization of measurable cardinals via critical points and Scott's theorem that a measurable cardinal implies V != L. (4 declarations; Scott 2003; Kanamori 1997; Jech 2003)
- *theorem, exact match* — Rowbottom's partition theorem for normal measures: &lt; kappa-color Ramsey homogeneity on strictly increasing n-tuples, simultaneous all-exponent finset colorings, and countable-image bounds. (5 declarations; Rowbottom 1971; Kanamori 1997; Jech 2003)

**Sources**: [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kanamori & Magidor 1978](https://doi.org/10.1007/bfb0103104), *The evolution of large cardinal axioms in set theory*; [Ulam 1930](https://doi.org/10.4064/fm-16-1-140-150), *Zur Masstheorie in der allgemeinen Mengenlehre*; [Keisler & Tarski 1964](https://doi.org/10.4064/fm-53-3-225-308), *From accessible to inaccessible cardinals*; [Scott 2003](https://doi.org/10.1142/9789812564894_0020), *Measurable Cardinals and Constructible Sets*; [Rowbottom 1971](https://doi.org/10.1016/0003-4843(71)90009-x), *Some strong axioms of infinity incompatible with the axiom of constructibility*


