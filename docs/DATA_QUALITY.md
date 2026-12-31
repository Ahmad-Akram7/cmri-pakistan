# Data quality assessment — legacy v3

**Scope:** Static forensic assessment of repository artifacts and the supplied independent recomputation. This document describes the legacy release only; it does not certify the rebuilt v4 dataset.

## Critical defects

### Population density

The legacy `pop_mean` field contains negative district means, including Bhimber (-1112.7), Haveli (-4632.5) and Killa Abdullah (-5703.8), which are physically impossible for population density. The supplied audit reports that min–max back-calculation implies a district mean near -17,000. The likely causes include nodata contamination (suspected source nodata -99999) and/or resampling artefacts; the cause has not been confirmed from raster metadata in this pass.

**Required repair:** inspect source raster nodata, mask invalid cells before reprojection/zonal aggregation, calculate area-weighted means, assert non-negative values, inspect outliers, and compare district totals with PBS 2023 census data. Do not clip negative outputs to zero as a substitute for diagnosing the raster.

### Temperature trend

The legacy `PAK_temp_trend.tif` summary is reported as min -0.3796, max +0.3900, mean -0.0696, with 89.19% valid cells; all district means are negative. The documented method refers to an absolute trend, but the supplied audit says absolute value was not applied. Source, units, period and sign convention remain unverified.

**Required repair:** rebuild signed pixel-wise Theil–Sen slopes from a documented monthly temperature series (1981–2023), report °C/decade, verify national and regional diagnostics, and stop if the output does not pass independent plausibility checks. Retain absolute trend only as a clearly labelled sensitivity variant.

### Drought

The legacy drought surface fails a face-validity comparison: Bagh (humid AJK) is reported at 37.8, while Gwadar (hyper-arid) is 6.3. Units, source and exact construction are undocumented.

**Required repair:** rebuild drought frequency from SPEI or a documented SPI-12 workflow, specify the reference period and threshold, and distinguish meteorological drought occurrence from climatic aridity. Validate the interpretation in Gwadar, Chagai, Kharan and Tharparkar.

### Flood

The legacy flood indicator may conflate permanent surface water with flood recurrence. Reported high values include Mirpur (Mangla reservoir), Sujawal and Thatta. This is a diagnostic suspicion, not yet a proven cause.

**Required repair:** exclude permanent water using a documented JRC Global Surface Water rule or use a documented fluvial/coastal flood-hazard layer. Report the period and operational definition. Verify that reservoir extent does not create a high recurrence score and that flood-prone Indus/coastal districts remain represented.

### Relative Wealth Index

The raw `rwi_mean` field and pixel-level uncertainty/coverage fields are absent from the v3 output. The legacy metadata incorrectly attributes RWI to the World Bank and contains an incorrect PNAS citation and incorrect description of its input data. AJK vulnerability is near-constant (approximately 0.645–0.656), consistent with the documented concern about sparse training data, but this alone does not establish the cause.

**Required repair:** re-extract district means from the Meta RWI source, retain raw values and uncertainty/coverage fields, quantify valid-pixel coverage for each district, flag low-coverage AJK/GB districts and validate against independent survey/census wealth indicators where comparable data exist. Do not treat spatial autocorrelation as validation of the poverty proxy.

## Structural and documentation defects

- `test_flood` appears empty in the legacy CSV.
- Duplicate administrative-name columns (`adm2_name_x`, `adm2_name_y`, and variants) increase the risk of ambiguous joins.
- `join_id` exists, but its derivation and the authoritative pcode must be independently checked; v4 should retain both `join_id` and `adm2_pcode`.
- `v3/qgis/Processed.qmd` is QGIS XML, not Quarto source, despite its extension.
- Existing manuscript PDFs are not proven to correspond to the latest figures; the figure-generation summary explicitly says manuscript reinclusion was not tested.
- The repository contains large binary archives and GIS assets. GitHub tree metadata exposes Git blob SHA-1 values and sizes, not the required SHA-256 file hashes. A complete SHA-256 manifest requires hashing the actual file bytes in a local checkout or a verified artifact-processing environment.

## Legacy statistical checks

The supplied independent audit reports 160 districts; mean CMRI 0.476381; median 0.466454; class counts 4 / 16 / 64 / 52 / 24 (Very Low through Very High); and maximum arithmetic identity error 2.22e-15 for H + E + V = 3 × CMRI. These are legacy regression expectations only. They must not be represented as v4 results after indicator reconstruction.

## Disposition

The legacy v3 index is not suitable as the final empirical basis for a publication claiming validated district-level migration risk. It can be retained as a transparent historical baseline. Publication claims must be generated from the rebuilt dataset, with the index explicitly interpreted as a relative composite risk index rather than a migration probability, forecast or observation of realized displacement.
