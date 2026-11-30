# Climate Migration Risk Index for Pakistan (CMRI)

This repository contains successive versions of a district-level Climate Migration Risk Index (CMRI) for Pakistan. The analysis combines hazard, exposure and vulnerability indicators to produce a composite score for 160 Admin-2 districts.

The repository preserves the project history and working files. **The published index should be treated as an exploratory, indicator-based assessment.** The current repository does not contain a complete, independently verified reconstruction of every raw indicator and every modelling decision.

## Repository structure

| Directory | Contents |
|---|---|
| `v1/` | Early GIS project files, source data and initial processed outputs. |
| `v2/` | Expanded raw-data archive, metadata and source notes, processed datasets, project files, figures and manuscript materials. |
| `v3/` | Current 160-district dataset, QGIS project and GeoPackage, 15 manuscript figures, figure-generation scripts, audit notes and manuscript PDFs. |

For the current analysis, start with the [v3 guide](v3/README.md).

## Current v3 results

The values below are calculated from `v3/Processed.csv` and recorded in the figure-generation audit:

- Districts: 160
- Mean CMRI: 0.476381
- Median CMRI: 0.466454
- Risk classes: Very Low 4, Low 16, Moderate 64, High 52, Very High 24
- Highest-scoring districts include Jaffarabad, Jacobabad, Kashmore, Vehari and Sohbatpur.

The index is a relative composite score. It should not be interpreted as a measured probability of migration, a forecast of future displacement, or proof that migration has occurred.

## Reproducing v3 figures

The v3 directory contains two separate workflows:

1. **Statistical charts:** Python, Pandas, NumPy and Matplotlib. See [v3/README.md](v3/README.md#statistical-figures).
2. **Choropleth maps:** PyQGIS with QGIS 3.44. See [v3/QGIS_manual.md](v3/QGIS_manual.md).

The map script is a PyQGIS script. It cannot be executed as an arbitrary script through `qgis_process`. Run it from the QGIS Python console or the QGIS Python environment.

## Important research limitations

The figure-generation audit documents checks on the 160-row dataset, district joins, component arithmetic, correlations and figure exports. It also records limitations that remain open:

- The v3 CSV values were plotted as supplied; the raw indicator units and the full construction of the composite index were not independently reconstructed during figure generation.
- The boundary source attribution is recorded as OCHA/HDX, but its licence and provenance were not independently reverified for the v3 map run.
- The compiled manuscript PDFs were not checked against every final figure during the figure-generation pass.

Read the audit before using the results: [v3/Figure_generation_summary.md](v3/Figure_generation_summary.md).

## Data and attribution

Consult the metadata and source notes in `v2/1.Raw/Metadata/` and the source files in `v2/1.Raw/` before reusing the indicators or boundary data. Retain the original data-provider attribution and comply with each source's licence and terms. The presence of a file in this repository does not itself establish permission for unrestricted redistribution.

## Citation and contact

If you use the dataset, scripts or figures, cite the associated research manuscript and identify the repository version and access date. The manuscript files currently stored in `v3/` are working research outputs; check for a formally published version before citing them as a publication.
