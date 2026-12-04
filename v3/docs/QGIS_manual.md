# QGIS manual: the four manuscript maps

## Inputs and the district join
1. Use QGIS 3.44. Keep `Processed.csv` and the Admin-2 polygons available locally. The executed run used the project polygon source `CMRI_Results.gpkg` (160 districts, source CRS EPSG:4326), not its old indicator attributes. All displayed values were re-read from Processed.csv.
2. For a fresh boundary file, download/extract Admin-2 polygons from https://data.humdata.org/dataset/pakistan-administrative-level-0-1-2-and-3-boundary-polygons-lines-and-central-places. Do not select Admin-0/1, lines, or central points.
3. Use Layer > Add Layer > Add Vector Layer for the polygons. Use Layer > Add Layer > Add Delimited Text Layer for the CSV: check first row as field names, numeric detection, and select No geometry (attribute only table).
4. Open polygon Layer Properties > Joins > +. Join layer = Processed; Join field = `adm2_name_x`; Target field = `ADM2_EN` (or `adm2_name_x` for the existing project GeoPackage); prefix = `csv_`. Apply. This is an attribute join, not a spatial join.
5. Verify all 160 districts have non-NULL CMRI, Hazard, Exposure, Vulnerability and Risk_Class. Stop for duplicated names or unmatched rows; reconcile using official district codes rather than a guessed fuzzy join.

## Symbology dialogs: screenshots in words
CMRI: Layer Properties > Symbology. Renderer at the top reads Categorized; Value = `csv_Risk_Class`. Press Classify. Keep five entries ordered Very Low, Low, Moderate, High, Very High. Assign a sequential YlOrRd ramp (light to dark), not a red-green ramp. Each polygon has a 0.10 mm grey outline. The legend title is Risk Class.

Components: the renderer reads Graduated; Value = `csv_Hazard` for Hazard, `csv_Exposure` for Exposure, or `csv_Vulnerability` for Vulnerability. Color ramp is YlOrRd, YlGnBu, or PuRd, respectively. Choose Equal Interval, five classes, then edit numeric boundaries to fixed [0, 0.2, 0.4, 0.6, 0.8, 1.0]. The class table has five rows labeled 0.0–0.2 through 0.8–1.0; outlines are grey 0.10 mm. These fixed component limits, rather than fresh Jenks ranges for each map, ensure 0–1 legends are comparable.

## Layout (repeat for CMRI, Hazard, Exposure, Vulnerability)
1. Project > New Print Layout. Name it CMRI manuscript figure, Hazard manuscript figure, Exposure manuscript figure or Vulnerability manuscript figure. Page size: custom 228.6 × 217.36 mm, approximately 9 × 8.56 inches. Use DejaVu Serif throughout.
2. Add Map. Set map CRS EPSG:32642 (UTM 42N) for undistorted cartographic display; source data stays EPSG:4326. Set map box x=7, y=24, width=177, height≈155.36 mm. Zoom to the district extent with only 1.5% padding. Lock the layer set and layer styles to this map's subject layer.
3. Add Label at x=7, y=3, width=214.6, height=19 mm with 11 pt bold title. Exact titles:
   - District-Level Climate Migration Risk Index (CMRI), Pakistan
   - District-Level Hazard Component of the CMRI, Pakistan
   - District-Level Exposure Component of the CMRI, Pakistan
   - District-Level Vulnerability Component of the CMRI, Pakistan
4. Add Legend at x=188, y=63 mm, linked to the map; disable automatic updates and retain only the subject layer. Title it Risk Class, Hazard, Exposure or Vulnerability. Class labels are 8 pt.
5. Add North Arrow at x=197, y=27, width=16, height=28 mm. Use QGIS' SVG `arrows/NorthArrow_02.svg`, synchronized with the map item. Add Scale Bar at x=11, y≈168.36 mm; link to map, Single Box style, km units, two 100 km segments, no left segments. This is a native map-linked scale bar, not text.
6. Add label at x=186, y=115 mm: `Data CRS: EPSG:4326` and `Map: UTM 42N` on separate lines. Add framed disclaimer at x=7, y≈184.36, width=214, height=12 mm, 7 pt: “Map lines delineate study areas and do not necessarily depict accepted national boundaries.”
7. Add footer at x=7, y≈198.36 mm, 7 pt: “Data sources: author compilation from Processed.csv; boundaries from OCHA/HDX.” No author identity is included.
8. Layout > Export as Image. Select PNG, 300 dpi. Exact map names are `Figure5_CMRI_Map.png`, `Figure7_Hazard_Map.png`, `Figure8_Exposure_Map.png`, `Figure9_Vulnerability_Map.png`. These final manuscript exception names override the earlier underscored map filenames in the prompt.
9. Inspect the export: title/disclaimer not clipped; north arrow, scale bar, legend and CRS label all visible. The executed maps are 2700 × 2567 pixels.

## Re-run scripts
- Statistical figures: `python -m pip install -r requirements.txt`, then `python build_charts.py /path/Processed.csv --output-dir /path/new_figures`.
- Maps: edit defaults in build_maps.py, or pass `--csv`, `--boundaries`, `--boundary-key` and `--output-dir`. Inside QGIS Console run `import runpy; runpy.run_path('/path/build_maps.py', run_name='__main__')` after editing defaults. Use a fresh output directory; existing PNGs are refused unless `--overwrite` is explicitly selected.
- Arbitrary Python files cannot be run directly by qgis_process; use the QGIS console or QGIS Python environment. qgis_process supports the native “Export print layout as image” Processing algorithm after layouts are available in a project, rather than executing this Python script as an algorithm.

QGIS 3.44 north-arrow reference: https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/layout_items/layout_image.html#layout-northarrow-item
QGIS 3.44 Processing export reference: https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/cartography.html#qgisprintlayouttoimage
