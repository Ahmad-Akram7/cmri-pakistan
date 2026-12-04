# Figure generation summary

## Deliverable and sources
- Output folder: `/media/ghost/New Volume/Professional/PAPERS/CMRI Paper/CMRI PAPER v2/3.Project`.
- Single attribute source: `/media/ghost/New Volume/Professional/PAPERS/CMRI Paper/v3/Processed.csv`; 160 districts. No values from the old CMRI_Results attribute fields were used for maps.
- Boundary geometry: existing project CMRI_Results.gpkg, 160 Admin-2 polygons with matching names. The user-specified OCHA/HDX source attribution was retained; no fresh HDX download was required. Boundary licence and provenance were not independently reverified. Layer metadata shows valid_on 2022-09-09, version v01.
- QGIS 3.44.15 generated four choropleth layers/layouts; Matplotlib/Pandas/NumPy generated the eleven statistical PNGs. DejaVu Serif is the manuscript serif equivalent. Existing project layers/layouts were not edited.
- Maps are displayed in EPSG:32642; source CRS EPSG:4326 is explicitly noted. This avoids treating longitude/latitude degrees as a metric scale.
- The prompt contains conflicting map filenames. The final LaTeX exception names without an underscore after Figure were used. Statistical charts retain the exact detailed names from their figure-by-figure specifications.

## Figures
| Figure | Filename | Source columns | Tool | Discrepancy / check |
|---|---|---|---|---|
| 1 | `Figure_1.png` | CMRI | Python | Mean 0.476381; median 0.466454, not stated 0.487. |
| 2 | `Figure_2.png` | Risk_Class | Python | CSV-derived; original figure not reused. |
| 3 | `Figure_3.png` | CMRI; adm1_name_x | Python | National mean rounds to 0.476, not 0.477; SD is sample SD (ddof=1); Islamabad has n=1. |
| 4 | `Figure_4.png` | CMRI; adm1_name_x | Python | National mean rounds to 0.476, not 0.477; SD is sample SD (ddof=1); Islamabad has n=1. |
| 5 | `Figure5_CMRI_Map.png` | Risk_Class; CMRI; adm2_name_x + geometry | QGIS | 160/160 name join; 0 unmatched. Native north arrow, scale, legend; disclaimer, source footer and both CRS labels included. |
| 6 | `Figure_6_Component_Contributions_Province.png` | Hazard; Exposure; Vulnerability; adm1_name_x | Python | Fixed component colors; province colors repeated on province tick labels because bar fills encode components. |
| 7 | `Figure7_Hazard_Map.png` | Hazard; adm2_name_x + geometry | QGIS | 160/160 name join; 0 unmatched. Native north arrow, scale, legend; disclaimer, source footer and both CRS labels included. |
| 8 | `Figure8_Exposure_Map.png` | Exposure; adm2_name_x + geometry | QGIS | 160/160 name join; 0 unmatched. Native north arrow, scale, legend; disclaimer, source footer and both CRS labels included. |
| 9 | `Figure9_Vulnerability_Map.png` | Vulnerability; adm2_name_x + geometry | QGIS | 160/160 name join; 0 unmatched. Native north arrow, scale, legend; disclaimer, source footer and both CRS labels included. |
| 10 | `Figure_10_Top15_Components_Stacked.png` | CMRI; adm2_name_x; Hazard; Exposure; Vulnerability | Python | Identical CSV-sorted top-15 districts, highest CMRI at top. |
| 11 | `Figure_11_Hazard_Subcomponents_Top15.png` | CMRI; adm2_name_x; flood_mean_norm; drought_mean_norm; temp_mean_norm | Python | Identical CSV-sorted top-15 districts, highest CMRI at top. |
| 12 | `Figure_12_Exposure_Subcomponents_Top15.png` | CMRI; adm2_name_x; crop_mean_norm; pop_mean_norm | Python | Identical CSV-sorted top-15 districts, highest CMRI at top. |
| 13 | `Figure_13_Scatter_Hazard_vs_Vuln.png` | Hazard; Vulnerability; CMRI; adm2_name_x | Python | Exactly the same top 15 are annotated; label-column order follows vulnerability to prevent overlap. Viridis replaces red-green ramp; Muzaffarabad not included. |
| 14 | `Figure_14_Correlation_Heatmap.png` | Hazard; Exposure; Vulnerability; CMRI; all five normalized indicators | Python | Full Pearson matrix recomputed; all nine stated checks match to two decimals. |
| 15 | `Figure_15_CMRI_vs_Components.png` | CMRI; Hazard; Exposure; Vulnerability | Python | Pearson r recomputed; OLS fit uses all 160 rows; components use Figure 6/10 colors. |

## Computed checks
- CMRI mean = 0.476381; median = 0.466454. Both caption values should be corrected to the actual CSV values (0.476 and 0.466 to three decimals).
- Class counts: Very Low 4, Low 16, Moderate 64, High 52, Very High 24.
- Top 15: Jaffarabad, Jacobabad, Kashmore, Vehari, Sohbatpur, Chiniot, Hafizabad, Mandi Bahauddin, Nankana Sahib, Sargodha, Tando Muhammad Khan, Mianwali, Pakpattan, Lodhran, Nasirabad.
- Bottom 15 (verified, not plotted): East Karachi, West Karachi, Central Karachi, Korangi Karachi, Islamabad, Chaman, South Karachi, Quetta, Chagai, Malir Karachi, Sudhnoti, Poonch, Ghizer, Kotli, Haveli.
- Maximum |Hazard + Exposure + Vulnerability - 3×CMRI| = 2.22e-15.

| Pair | Recomputed r | Expected r (two decimals) | Result |
|---|---|---|---|
| Exposure / CMRI | 0.728282 | 0.73 | Matches at 2 decimals |
| Vulnerability / CMRI | 0.515334 | 0.52 | Matches at 2 decimals |
| Hazard / CMRI | 0.294300 | 0.29 | Matches at 2 decimals |
| Exposure / Vulnerability | -0.038067 | -0.04 | Matches at 2 decimals |
| crop_mean_norm / CMRI | 0.803872 | 0.80 | Matches at 2 decimals |
| pop_mean_norm / CMRI | -0.265778 | -0.27 | Matches at 2 decimals |
| drought_mean_norm / Hazard | 0.700698 | 0.70 | Matches at 2 decimals |
| temp_mean_norm / Hazard | 0.597337 | 0.60 | Matches at 2 decimals |
| flood_mean_norm / Hazard | 0.297182 | 0.30 | Matches at 2 decimals |

## Verification checklist
- [x] All 15 files exist with the selected exact manuscript filenames listed above.
- [x] All exported at nominal 300 dpi and width ≥1063 px. PNG metadata reads 299.9994 dpi, the nearest PNG pixels-per-metre encoding of 300 dpi. Width range: 2367–2700 px (all above the 2244 px full-page minimum).
- [x] Figures 10–12 use the same CSV-verified 15 districts in the same descending order.
- [x] Figure 13 annotations are the same set as Figure 10, with nonoverlapping text labels.
- [x] Figure 14 correlations recomputed from Processed.csv; all specified expected correlations agree at two decimals.
- [x] Figures 5, 7, 8, 9 include the full jurisdictional disclaimer.
- [x] Figures 5, 7, 8, 9 contain native north arrow, map-linked scale bar, genuine legend, and CRS note.
- [x] Province colors match in Figures 3/4 and Figure 6 tick labels.
- [x] Component colors are identical across Figures 6, 10, 15.
- [x] Figure 1 uses red/blue dashed mean/median reference lines.
- [x] Observed numeric values come only from the CSV; class breaks and quadrant lines are specified styling, not invented observations.
- [x] Both standalone scripts pass Python syntax parsing. Individual plotting/layout workflows were executed; the newly written standalone script entry points were not separately re-run into the existing output folder (they refuse overwrites by default).

## Limitations and manuscript follow-up
- The supplied source CSV was not scientifically revalidated; raw indicator units and the component construction methodology were not reconstructed. Data were plotted as given.
- No manuscript LaTeX or compiled PDF was available for inspection. Figures 7, 9, 15 were created, but reinclusion in the compiled manuscript was not tested.
- Supplied narrative captions were not saved into PNG metadata; figures are self-contained with titles/axes/legends. Update the Figure 1 caption to the recomputed mean/median.
- Statistical runtime used Pandas/NumPy Pearson correlation and native Matplotlib heatmap because seaborn was absent and SciPy stats could not load under this execution environment. requirements.txt lists the requested normal local Python dependencies.
- The chart script uses 300 dpi; maps match the current 9-inch page. Save the QGIS project to retain the four new layouts and manuscript map layers.

## PNG verification
| Filename | Width px | Height px | DPI |
|---|---|---|---|
| `Figure_1.png` | 2367 | 1645 | 300 nominal |
| `Figure_2.png` | 2367 | 1645 | 300 nominal |
| `Figure_3.png` | 2668 | 1705 | 300 nominal |
| `Figure_4.png` | 2668 | 1705 | 300 nominal |
| `Figure5_CMRI_Map.png` | 2700 | 2567 | 300 nominal |
| `Figure_6_Component_Contributions_Province.png` | 2667 | 1705 | 300 nominal |
| `Figure7_Hazard_Map.png` | 2700 | 2567 | 300 nominal |
| `Figure8_Exposure_Map.png` | 2700 | 2567 | 300 nominal |
| `Figure9_Vulnerability_Map.png` | 2700 | 2567 | 300 nominal |
| `Figure_10_Top15_Components_Stacked.png` | 2666 | 2136 | 300 nominal |
| `Figure_11_Hazard_Subcomponents_Top15.png` | 2666 | 2137 | 300 nominal |
| `Figure_12_Exposure_Subcomponents_Top15.png` | 2666 | 2137 | 300 nominal |
| `Figure_13_Scatter_Hazard_vs_Vuln.png` | 2613 | 1673 | 300 nominal |
| `Figure_14_Correlation_Heatmap.png` | 2544 | 2210 | 300 nominal |
| `Figure_15_CMRI_vs_Components.png` | 2663 | 1418 | 300 nominal |