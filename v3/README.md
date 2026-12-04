# CMRI Paper — v3

District-level Climate Migration Risk Index (CMRI) for Pakistan, 160 districts.

## Key figures

| CMRI score distribution | CMRI choropleth map | Correlation heatmap |
|---|---|---|
| ![Figure 1: District CMRI score distribution](figures/Figure_1.png) | ![Figure 5: CMRI choropleth map](figures/Figure5_CMRI_Map.png) | ![Figure 14: Pearson correlation heatmap](figures/Figure_14_Correlation_Heatmap.png) |
| Risk class counts | Provincial mean CMRI | CMRI vs components |
| ![Figure 2: Risk class distribution](figures/Figure_2.png) | ![Figure 3: Provincial mean CMRI](figures/Figure_3.png) | ![Figure 15: CMRI vs components](figures/Figure_15_CMRI_vs_Components.png) |

All 15 figures live in `figures/` at 300 dpi; see `docs/Figure_generation_summary.md` for the full inventory and verification checks.

## Layout

- `data/Processed.csv` — 160-district attribute source (CMRI, Hazard, Exposure, Vulnerability, risk class, province/district names)
- `data/CMRI_Analysis_data.gpkg` — GeoPackage project data
- `figures/` — 15 manuscript figures at 300 dpi (PNG): Figures 1–6 and 10–15 (Python charts), Figures 5, 7, 8, 9 (QGIS maps)
- `scripts/build_charts.py` — statistical charts: `python scripts/build_charts.py data/Processed.csv --output-dir figures`
- `scripts/build_maps.py` — QGIS 3.44 PyQGIS choropleth maps (run in the QGIS Python console; path defaults now point at this repo)
- `docs/QGIS_manual.md` — district join, symbology and layout procedure for the four maps
- `docs/Figure_generation_summary.md` — per-figure generation notes and verification checks
- `qgis/CMRI_Analysis.qgz` — QGIS 3.44 project
- `qgis/Processed.qmd` — QGIS project XML skeleton (`.qmd` extension is a mislabel; contains QGIS XML, not Quarto)
- `output/manuscript.pdf`, `output/main.pdf`, `output/titlepage.pdf` — compiled PDFs
- `requirements.txt` — Python dependencies for `build_charts.py`

## Regenerate

Charts: `python -m pip install -r requirements.txt`, then `python scripts/build_charts.py data/Processed.csv --output-dir figures` (refuses to overwrite existing PNGs; add `--overwrite`).

Maps: open `qgis/CMRI_Analysis.qgz` in QGIS 3.44, or run `scripts/build_maps.py` from the QGIS Python console after checking the path defaults. The boundary layer must carry 160 Admin-2 polygons keyed by district name.
