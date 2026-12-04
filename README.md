# Climate Migration Risk Index for Pakistan (CMRI)

<p align="center">
  <img src="v3/figures/Figure5_CMRI_Map.png" alt="District-level Climate Migration Risk Index map of Pakistan" width="88%">
</p>

<p align="center">
  <strong>A district-level GIS assessment of climate-related migration risk across Pakistan</strong><br>
  <sub>160 Admin-2 districts · Hazard · Exposure · Vulnerability · QGIS & Python</sub>
</p>

---

## Overview

The **Climate Migration Risk Index (CMRI)** is an exploratory, indicator-based GIS project that combines **hazard, exposure and vulnerability** dimensions to examine the spatial distribution of relative climate-related migration risk across 160 districts of Pakistan.

The repository preserves the project's development across three versions. **Version 3 (v3) is the current analysis release**, containing the district-level dataset, QGIS project, GeoPackage, figure-generation workflows, 15 figures and supporting audit documentation.

> **Interpretation note:** CMRI is a relative composite index. It is not a measured probability of migration, a forecast of future displacement, or evidence that migration has occurred.

## v3 at a glance

| Indicator | Result |
|---|---:|
| Districts assessed | **160** |
| Mean CMRI | **0.476381** |
| Median CMRI | **0.466454** |
| Very Low risk | 4 districts |
| Low risk | 16 districts |
| Moderate risk | 64 districts |
| High risk | 52 districts |
| Very High risk | 24 districts |

The highest-scoring districts include **Jaffarabad, Jacobabad, Kashmore, Vehari and Sohbatpur**. Values above are calculated from `v3/Processed.csv` and documented in the figure-generation audit.

## Spatial results

### Composite climate migration risk

The map below presents the v3 district-level CMRI classification across Pakistan.

<p align="center">
  <img src="v3/figures/Figure5_CMRI_Map.png" alt="CMRI district-level risk classification map" width="88%">
</p>

### Index components

The three component maps show the spatial patterns represented by the hazard, exposure and vulnerability dimensions.

| Hazard | Exposure |
|:---:|:---:|
| <img src="v3/figures/Figure7_Hazard_Map.png" alt="District-level hazard map" width="100%"> | <img src="v3/figures/Figure8_Exposure_Map.png" alt="District-level exposure map" width="100%"> |

<p align="center">
  <img src="v3/figures/Figure9_Vulnerability_Map.png" alt="District-level vulnerability map" width="78%">
  <br><sub>District-level vulnerability component</sub>
</p>

### Statistical exploration

The v3 figures also include component relationships and correlation diagnostics.

<p align="center">
  <img src="v3/figures/Figure14_Correlation_Heatmap.png" alt="Correlation heatmap of CMRI indicators and components" width="78%">
</p>

*All figures are available in [v3/figures/](v3/figures/).*

## Method and reproducibility

The current release provides two figure-generation workflows:

1. **Statistical figures** — Python, Pandas, NumPy and Matplotlib. See the [v3 guide](v3/README.md).
2. **Choropleth maps** — PyQGIS with QGIS 3.44. See the [QGIS manual](v3/docs/QGIS_manual.md).

The map-generation script is designed for the QGIS Python environment. Run it from the QGIS Python console or an appropriate QGIS Python environment; it is not an arbitrary `qgis_process` script.

### Repository structure

| Directory | Contents |
|---|---|
| `v1/` | Early GIS project files, source data and initial processed outputs. |
| `v2/` | Expanded raw-data archive, metadata and source notes, processed datasets, project files, figures and manuscript materials. |
| `v3/` | Current 160-district dataset, QGIS project and GeoPackage, figures, generation scripts, audit notes and manuscript PDFs. |

**Start here:** [Version 3 guide](v3/README.md) · [QGIS manual](v3/docs/QGIS_manual.md) · [Figure-generation audit](v3/docs/Figure_generation_summary.md)

## Research limitations and responsible use

The figure-generation audit records checks on the 160-row dataset, district joins, component arithmetic, correlations and figure exports. Several limitations remain:

- The v3 CSV values were plotted as supplied; the raw indicator units and full construction of the composite index were not independently reconstructed during figure generation.
- The boundary source is attributed to OCHA/HDX, but its licence and provenance were not independently reverified for the v3 map run.
- The compiled manuscript PDFs were not checked against every final figure during the figure-generation pass.

Review the [figure-generation audit](v3/docs/Figure_generation_summary.md) before interpreting or reusing the results.

## Data, attribution and citation

Consult the metadata and source notes in `v2/1.Raw/Metadata/` and the source files in `v2/1.Raw/` before reusing indicators or boundary data. Preserve original provider attribution and comply with each source's licence and terms. A file being present in this repository does not itself grant permission for unrestricted redistribution.

If you use the dataset, scripts or figures, cite the associated research manuscript and identify the repository version and access date. Manuscript files in `v3/` are working research outputs; check for a formally published version before citing them as a publication.

---

<p align="center">
  <sub>Maintained by <a href="https://github.com/Ahmad-Akram7">Ahmad Akram</a> · GIS · Climate Risk · Spatial Analysis</sub>
</p>
