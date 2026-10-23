# Pakistan Poverty/Wealth Data Acquisition - Metadata

## 1. UNDP/Multi-Dimensional Poverty Index (MPI)

### Dataset: UNDP GeoHub National_MPI_data
- Publisher: United Nations Development Programme (UNDP) via GeoHub
- Official source URL: https://geohub.data.undp.org/data/09096725d87ec0ec53d72ea356b619d8
- Publication year: 2024 (dataset created 2024-02-19)
- Geographic level: National (with Admin 1 and Admin 2 granularity)
- Spatial resolution: Not applicable (aggregate index)
- Pakistan coverage: Yes - included in dataset
- District coverage: Not available at district level (national/subnational only)
- Variables available: 
  - Expected Years of Schooling (eys)
  - Mean Years of Schooling
  - Child Mortality
  - Nutrition
  - Child Development
  - Sanitation
  - Drinking Water
  - Electricity
  - Housing
  - Assets
- Unit/scale: Composite index (0-1 or similar, higher = more poverty)
- Methodology: Alkire-Foster methodology
- License: Other (Open)
- File format: pmtiles/MBTile format (vector tile dataset)
- Original filename: mpi_select.pmtiles
- Suitability for GIS join: Limited - national/subnational only, not district-level
- Limitations: Only national and provincial level data; no district-level MPI values

### Dataset: HDX Pakistan Human Development Indicators
- Publisher: UNDP Human Development Reports Office
- Official source URL: https://data.humdata.org/dataset/hdro-data-for-pakistan
- Publication year: 2020 (dataset published 2020-04-29)
- Geographic level: National
- Spatial resolution: Not applicable
- Pakistan coverage: Yes
- District coverage: No
- Variables: HDI, GDI, GII indicators (not MPI at district level)
- Suitability: Not suitable for district-level poverty/wealth analysis

## 2. Pakistan Bureau of Statistics (PBS) - PSLM

### Dataset: PSLM District Level Survey 2019-20
- Publisher: Pakistan Bureau of Statistics (PBS)
- Official source URL: https://www.pbs.gov.pk/pslm-3/ and https://opendata.com.pk/dataset/pslm-district-level-survey-2019-20
- Publication year: 2019-2020
- Geographic level: District-level (primary strength)
- Spatial resolution: Survey-based (household-level)
- Pakistan coverage: Yes - all provinces
- District coverage: 176,790 households across 5,893 blocks; covers most districts
  - Note: 5 Balochistan districts completely dropped (Zhob, Panjgur, JhalMagsi, Chagai, Musa Khel)
  - 4 districts have incomplete urban coverage (Kalat, Khuzdar, Killa Saifullah, Shaheed Sikandarabad)
- Variables available (from microdata):
  - Household consumption/expenditure
  - Wealth-related assets
  - Housing characteristics
  - Education
  - Basic services (water, sanitation, electricity)
  - Employment
  - Demographics
  - MPI-related indicators (21 SDG indicators)
- Unit/scale: Household-level; can be aggregated to district level
- Methodology: Survey sampling with weighting
- License: No license provided (open data but restricted)
- File format: Stata (.dta), SPSS (.sav), ZIP packages
- Original filenames: 
  - stata_data_pslm_2019_20.zip
  - spss_data_pslm_2019_20.zip
- Suitability for GIS join: Good - provides district-level data; requires aggregation from household-level
- Limitations: 
  - 9 Balochistan districts have incomplete coverage
  - Requires statistical aggregation from household data
  - No pre-computed MPI at district level in downloaded resources

### PSLM Key Finding Report 2019-20
- Publisher: PBS
- URL: https://www.pbs.gov.pk/wp-content/uploads/2020/07/Key_Finding_Report_of_PSLM_District_Level_Survey_2019-20.pdf
- Confirms PSLM is the main source for MPI estimation at district level
- Notes 21 SDG indicators monitored through PSLM
- Notes district coverage limitations in Balochistan

## 3. World Bank - Relative Wealth Index (RWI)

### Dataset: PAK_relative_wealth_index.tif
- Publisher: World Bank / Meta (Facebook) AI for Good
- Official source URL: https://github.com/worldbank/RWI
- Publication year: 2020 data (clipped for Pakistan)
- Geographic level: Pixel-level (2.4km resolution)
- Spatial resolution: 2.4km (approximately 0.0225 decimal degrees at equator)
- Pakistan coverage: Yes - fully covered
- District coverage: Approximate - can be aggregated to district level via zonal statistics
- Variables available: 
  - Relative Wealth Index (continuous)
  - Predicted standard of living
- Unit/scale: Continuous index; higher values = greater wealth
- Methodology: Uses de-identified connectivity data, satellite imagery, and other non-traditional data sources
- License: Open (Meta dataset)
- File format: GeoTIFF
- Original filename: PAK_relative_wealth_index.tif
- Suitability for GIS join: Excellent - raster can be joined to district shapefile via zonal statistics
- Limitations:
  - Not directly measured poverty; modeled/predicted
  - 2.4km resolution may not perfectly align with district boundaries
  - Based on non-traditional data sources (connectivity, satellite)
  - May have different conceptual framework than MPI

## Data Selection Rationale

**Selected dataset: World Bank Relative Wealth Index (RWI)**

Rationale:
1. **District-level feasibility**: The RWI raster can be directly joined to Pakistan district shapefiles via zonal statistics, providing a continuous vulnerability surface at district resolution.
2. **Complete coverage**: Full Pakistan coverage without the gaps present in PBS PSLM data (particularly Balochistan).
3. **Normalized scale**: Already on a continuous scale that can be normalized to 0-1.
4. **Temporal consistency**: 2020 data aligns well with recent academic papers.
5. **GIS compatibility**: Raster format directly supports spatial analysis and mapping.

**Alternative: PBS PSLM district-level data**
- Strengths: Officially measured, survey-based, direct household data
- Weaknesses: Coverage gaps in Balochistan, requires aggregation from household-level, no pre-computed district MPI in downloaded resources, licensing restrictions

**Alternative: UNDP National MPI**
- Strengths: Authoritative, Alkire-Foster methodology
- Weaknesses: Not available at district level; only national/subnational

## Normalization Approach

For the RWI (where higher values = greater wealth):
1. Extract district-level mean RWI values via zonal statistics
2. Apply min-max normalization: Normalized_Poverty = (X - X_min) / (X_max - X_min)
3. Reverse for vulnerability: Vulnerability = 1 - Normalized_Wealth

For PBS PSLM (if chosen):
1. Aggregate household data to district level (weighted means)
2. Normalize the resulting district poverty scores
3. If wealth index: Vulnerability = 1 - Normalized_Wealth

## GIS Join Readiness

- **RWI**: Raster can be directly joined to district shapefiles using spatial overlay/zonal statistics. Requires:
  - Pakistan district shapefile (ADMIN 2 level)
  - Rasterio/gdal for zonal statistics
  - Result: District-level mean RWI values

- **PBS PSLM**: Requires aggregation step before join. Requires:
  - District shapefile
  - Microdata aggregation (Stata/SPSS to calculate district-level means)
  - Weighting considerations
  - Result: District-level poverty/wealth scores

## Recommendations

1. **Primary recommendation**: Use World Bank RWI raster for district-level vulnerability analysis due to:
   - Complete Pakistan coverage
   - Direct GIS compatibility
   - Normalized continuous scale
   - No district coverage gaps

2. **Secondary option**: Use PBS PSLM microdata for those requiring officially surveyed data and willing to perform household-level aggregation to district level.

3. **Not recommended**: UNDP National MPI for district-level analysis due to lack of district granularity.

## Citation

World Bank Relative Wealth Index (RWI) for Pakistan (2020 data).
GitHub repository: https://github.com/worldbank/RWI
Dataset: PAK_relative_wealth_index.tif (2.4km resolution, clipped for Pakistan GHS Pop)
License: Open access via Meta AI for Good dataset

PBS PSLM District Level Survey 2019-20.
Pakistan Bureau of Statistics.
https://www.pbs.gov.pk/pslm-3/
Coverage: 176,790 households across 5,893 blocks in Pakistan (with Balochistan coverage limitations).

UNDP Pakistan Multidimensional Poverty Index.
United Nations Development Programme.
https://geohub.data.undp.org/data/09096725d87ec0ec53d72ea356b619d8
National/subnational only, not district-level.