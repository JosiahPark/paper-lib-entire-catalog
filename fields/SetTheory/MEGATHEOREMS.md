# Megatheorems in PaperLib/SetTheory

[← All fields](../../README.md)

A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. There are **2** in `PaperLib/SetTheory`, with **26** tagged corollaries across 4 modules. Because the statements are unproved, a misformulation would not be caught by Lean.


## Banach Biorthogonal Consistency

- **Todorčević's `MM` Nonseparable Banach Space Biorthogonal Theorem** — `NormedSpace.todorcevic_exists_omega_one_isBiorthogonal_of_mm` in [`PaperLib.SetTheory.BanachBiorthogonalConsistency.ForcingSeparations`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BanachBiorthogonalConsistency/ForcingSeparations.lean). Sources: [Todorčević 2006](https://doi.org/10.1007/s00208-006-0762-7); [Hájek, Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9); [Foreman, Magidor & Shelah 1988](https://doi.org/10.2307/1971415)

## Cardinal

- **Shelah's PCF Covering Bound at Countable Cofinality under $\mathrm{SSH}$** — `shelah_cof_countableSubsetPoset_le_succ_of_ssh` in [`PaperLib.SetTheory.Cardinal.PcfCovering`](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Cardinal/PcfCovering.lean). Sources: [Shelah 1994](https://doi.org/10.1093/oso/9780198537854.001.0001)
