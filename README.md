# CMRI — Climate Migration Risk Index for Pakistan's 160 Districts

This repository documents the construction of a district-level Climate Migration
Risk Index (CMRI) for Pakistan's 160 Admin-2 districts, built from hazard,
exposure and vulnerability indicators.

## Contents

- `v1/` — Initial data (2026-07 / 08): QGIS project, raw GeoTIFF rasters
  (cropland, drought, flood, slope, temperature), processed outputs.
- `v2/` — LaTeX manuscript (2026-08 / 10): `main.tex`, compiled paper PDF,
  `build_charts.py` / `build_maps.py`, processed CSVs, figure PNGs.
- `v3/` — Final version (2026-10): 160-district `Processed.csv`,
  `CMRI_Analysis_data.gpkg` / `.qgz` GeoPackage, 15 figures at 300 dpi,
  manuscript PDFs, and `Figure_generation_summary.md` with all recomputed
  checks.

## Key results (from `v3/Processed.csv`)

- CMRI mean = 0.476, median = 0.466 (across 160 districts)
- Risk classes: Very Low 4, Low 16, Moderate 64, High 52, Very High 24
- Highest-risk districts: Jaffarabad, Jacobabad, Kashmore, Vehari, Sohbatpur,
  Chiniot, Hafizabad, Mandi Bahauddin, Nankana Sahib, Sargodha, Tando Muhammad
  Khan, Mianwali, Pakpattan, Lodhran, Nasirabad
- Boundaries: Pakistan Admin-2 polygons (OCHA/HDX), CRS EPSG:4326, mapped in
  EPSG:32642 (UTM 42N)

## Reproducing the figures

Statistical charts (11 PNGs), from `v3/`:

```bash
python build_charts.py Processed.csv --output-dir figures --overwrite
```

Requirements: `pandas>=2.0`, `numpy>=1.24`, `matplotlib>=3.6` (plus optional
`seaborn`, `scipy`).

Maps (4 choropleth PNGs) are generated in QGIS 3.44 via `v3/build_maps.py`
(run inside the QGIS Python console, or with `qgis_process`).

## Repository notes

- Commit history is ordered chronologically (v1 → v2 → v3) to reflect the
  project's evolution.
- Large binary inputs (raw rasters, geodatabase, compiled PDFs) are kept in the
  repo for full reproducibility; total size is about 550 MB. Use Git LFS if you
  need a slimmer clone.
