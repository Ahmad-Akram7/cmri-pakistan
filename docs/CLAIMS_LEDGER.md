# CMRI-Pakistan claims ledger — v4 overhaul

**Status:** Phase 1 seed ledger. This is not a completed claim-by-claim adjudication. Claims below are based on the supplied audit specification and repository files inspected at the v4 branch baseline. Exact source-line references and primary-source verification remain outstanding.

| ID | Claim | Location | Evidence | Verdict | Action |
|---|---|---|---|---|---|
| CL-001 | CMRI covers 160 Admin-2 districts | v2/main.tex; README; v3/data/Processed.csv | v3 CSV is documented as 160 rows; repository tree contains OCHA Admin-2 files. | CONFIRMED (legacy dataset scope only) | Re-verify exact 2022 boundary snapshot and 160/160 dual-key join in Phase 2. |
| CL-002 | Seven indicators are used | v2/main.tex abstract and methods | v3 CSV exposes five raw raster indicator columns; RWI is not retained as a raw column. Supplied forensic baseline identifies six indicators, not seven. | CONTRADICTED | Rebuild the indicator inventory and rewrite all descriptions. |
| CL-003 | Five underlying indicators are represented in the heatmap | v2/main.tex figure caption | v3 has five normalized raster indicator columns, but RWI is absent from the final CSV. | CONTRADICTED / INCOMPLETE | Regenerate heatmap and caption from v4 indicator schema. |
| CL-004 | RWI is a World Bank product | v2/1.Raw/Metadata/Pakistan_Vulnerability_Citation_Methodology.md | Original RWI paper attributes the product to Meta AI for Good / UC Berkeley; World Bank GitHub is a distribution mirror. | CONTRADICTED | Correct attribution and licence; cite Chi et al. (2022), DOI 10.1073/pnas.2113658119. |
| CL-005 | RWI paper metadata is PNAS 119(17), e2119126119 | v2 metadata | Supplied verified citation: PNAS 119(3), e2113658119. | CONTRADICTED | Replace incorrect volume/issue/article number and DOI throughout. |
| CL-006 | RWI inputs include Facebook Social Connectedness Index | v2 metadata | Supplied source audit identifies de-identified Facebook connectivity data, not the Social Connectedness Index. | CONTRADICTED | Correct the description to match Chi et al. (2022). |
| CL-007 | RWI covers all 160 districts with no missing values | v2 metadata | v3 vulnerability is near-constant across AJK; raw RWI and pixel-coverage/error fields are absent. | UNVERIFIABLE | Re-extract raw RWI, quantify valid-pixel coverage and uncertainty per district. |
| CL-008 | rasterstats citation is Leitner et al. (2023) | v2 metadata | Supplied audit identifies Matthew Perry as rasterstats author. | CONTRADICTED | Correct software citation and version. |
| CL-009 | Mean CMRI is 0.477 | v2/main.tex abstract; README | Legacy CSV mean = 0.476381 (0.476 to three decimals). | CONTRADICTED (rounding) | Generate manuscript numbers from versioned result files. |
| CL-010 | Median CMRI is 0.487 | v2/main.tex abstract | Legacy CSV median = 0.466454. | CONTRADICTED | Replace only after v4 rebuild; legacy value is not a v4 result. |
| CL-011 | Vulnerability is the dominant correlated component (r=0.851) | v2/main.tex abstract | Legacy recomputation: r(V,CMRI)=0.5153. | CONTRADICTED | Regenerate correlation outputs from v4. |
| CL-012 | Hazard–CMRI correlation is 0.612 | v2/main.tex abstract | Legacy recomputation: r(H,CMRI)=0.2943. | CONTRADICTED | Regenerate correlation outputs from v4. |
| CL-013 | Exposure–CMRI correlation is 0.487 | v2/main.tex abstract | Legacy recomputation: r(E,CMRI)=0.7283. | CONTRADICTED | Regenerate correlation outputs from v4. |
| CL-014 | Exposure–vulnerability correlation is 0.12 | v2/main.tex abstract | Legacy recomputation: r(E,V)=-0.0381. | CONTRADICTED | Regenerate correlation outputs from v4. |
| CL-015 | Distribution has slight left skew | v2/main.tex | Legacy mean exceeds median; supplied baseline expects right skew. | CONTRADICTED | Compute skewness from v4 outputs and report its sign. |
| CL-016 | Risk classes use quantile breaks | v2/main.tex | Legacy breaks are custom percentile proportions 2.5/10/40/32.5/15, not standard quantile classes. | CONTRADICTED | Select and justify a reproducible classification scheme in Phase 3. |
| CL-017 | Central Karachi has maximum vulnerability | v2/main.tex | Legacy CSV reports Central Karachi vulnerability = 0.0, the minimum. | CONTRADICTED | Remove and regenerate all district-level narrative. |
| CL-018 | Karachi exposure is approximately 0.00–0.05 | v2/main.tex | Legacy CSV range supplied as approximately 0.17–0.50. | CONTRADICTED | Recompute from rebuilt exposure indicators. |
| CL-019 | Drought dominates hazard in all but two top districts | v2/main.tex | Supplied legacy values show temperature dominates for Jaffarabad and Jacobabad. | CONTRADICTED | Rebuild hazard indicators and derive comparisons programmatically. |
| CL-020 | No validation data exist | v2/main.tex | IOM DTM, NDMA situation reports, IDMC GRID and other potential sources are identified in the supplied audit specification. | CONTRADICTED | Verify availability, geographic grain, dates and definitions; design independent validation. |
| CL-021 | Moran's I validates the poverty proxy | v2/main.tex | Spatial autocorrelation describes spatial clustering; it does not establish construct validity. | CONTRADICTED (methodological inference) | Remove this argument; validate wealth against independent survey or census measures. |
| CL-022 | 2022 flood displacement and affected-population values are exact observations | v2/main.tex | PDNA figures are estimates/reported values; one-third inundation is a government estimate with differing satellite assessments. | CONTRADICTED if stated as exact | Attribute and hedge as estimates; verify source passages. |
| CL-023 | Boundary source and licence are fully verified | README; figure-generation summary | Figure audit explicitly states boundary licence and provenance were not independently reverified. | CONTRADICTED | Pin the 2022-09-09 v01 OCHA FISS snapshot and document CC BY-IGO terms. |
| CL-024 | v3 manuscript PDF is current with generated figures | README; v3/docs/Figure_generation_summary.md | Figure audit says PDF/LaTeX reinclusion was not tested. | UNVERIFIABLE | Rebuild manuscript from source and verify figure references. |
| CL-025 | v3 Processed.qmd is a Quarto document | v3/README.md; v3/qgis/Processed.qmd | v3 README says the file is QGIS project XML with a misleading .qmd extension. | CONTRADICTED | Rename to an appropriate XML extension or remove if redundant; preserve history. |
| CL-026 | Exposure is reliable in the legacy release | v3/data/Processed.csv | Negative population means are present; supplied audit identifies nodata contamination. | CONTRADICTED | Rebuild population density with nodata masking and census cross-check. |
| CL-027 | Temperature indicator represents absolute warming trend | v2/main.tex methods; legacy raster metadata | Supplied audit reports all district means negative and no verified sign/units/source; absolute value was not applied. | UNVERIFIABLE | Rebuild signed trend from documented monthly temperature data. |
| CL-028 | Drought indicator is climatologically plausible | v3/data/Processed.csv | Supplied audit reports Bagh mean 37.8 versus Gwadar 6.3. | CONTRADICTED (face-validity check) | Rebuild from documented SPEI/SPI and report aridity nuance. |
| CL-029 | Flood indicator measures flood recurrence | v3/data/Processed.csv | Supplied audit reports high values in reservoir/coastal-water districts; permanent-water confounding is plausible but not yet proven. | UNVERIFIABLE | Rebuild with permanent-water exclusion or a documented flood-hazard layer. |
| CL-030 | All v3 numeric claims describe a scientifically validated index | README; v2/main.tex | Figure audit explicitly states raw indicators and full construction were not independently reconstructed. | CONTRADICTED | Label v3 statistics legacy/descriptive only; publish v4 only after gates pass. |

## Required ledger completion

1. Parse every factual and numeric claim in the full manuscript, abstract, README, metadata, figure captions and supplementary material.
2. Attach exact file/line or table references and a reproducible result path.
3. Verify external citations against primary sources, recording DOI/URL and access date.
4. Add every claim to this ledger; do not mark a claim confirmed solely because it appears in repository metadata.
5. Link every unresolved raw input to a Phase 2 rebuild decision.
