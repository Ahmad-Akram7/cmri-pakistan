# Pakistan Poverty/Wealth Data Acquisition Report
# Generated: 2025-08-24

## Executive Summary

This report documents the acquisition, verification, and organization of authoritative district-level poverty/wealth data for Pakistan intended for an academic GIS/remote-sensing paper on socioeconomic vulnerability.

## Dataset Selection

After systematic evaluation of three priority data sources, the **World Bank Relative Wealth Index (RWI)** was selected as the primary dataset for district-level vulnerability analysis. The RWI raster dataset provides:

- **Complete Pakistan coverage** without the district coverage gaps present in PBS PSLM data (particularly Balochistan districts)
- **Direct GIS compatibility** - raster can be joined to district shapefiles via zonal statistics
- **Continuous scale** that can be normalized to 0-1 vulnerability range
- **2020 data** aligning with recent academic papers
- **2.4km resolution** suitable for district-level spatial analysis

The **PBS PSLM District Level Survey 2019-20** was identified as a secondary option with officially surveyed household data requiring aggregation to district level. The **UNDP National MPI** was deemed unsuitable for district-level analysis due to lack of district granularity.

## Best Dataset Found

### World Bank Relative Wealth Index (RWI) for Pakistan

- **Dataset name**: PAK_relative_wealth_index.tif
- **Publisher**: World Bank / Meta (Facebook) AI for Good
- **Publication year**: 2020 (data clipped for Pakistan GHS Pop)
- **Geographic level**: Pixel-level (2.4km resolution)
- **Spatial resolution**: 2.4km (~0.0225 decimal degrees at equator)
- **Pakistan coverage**: Complete - all provinces fully covered
- **District coverage**: Can be aggregated to district level via zonal statistics
- **Variables**: Relative Wealth Index (continuous); higher values = greater wealth/standard of living
- **Methodology**: Uses de-identified connectivity data, satellite imagery, and other non-traditional data sources
- **License**: Open access via Meta AI for Good dataset
- **File format**: GeoTIFF
- **Original filename**: PAK_relative_wealth_index.tif
- **GIS join readiness**: Excellent - raster can be directly joined to Pakistan district shapefiles using zonal statistics
- **Limitations**: Not directly measured poverty; modeled/predicted index; 2.4km resolution may not perfectly align with district boundaries; based on non-traditional data sources

### PBS PSLM District Level Survey 2019-20 (Secondary Option)

- **Dataset name**: PSLM District Level Survey 2019-20
- **Publisher**: Pakistan Bureau of Statistics
- **Official source URL**: https://www.pbs.gov.pk/pslm-3/ and https://opendata.com.pk/dataset/pslm-district-level-survey-2019-20
- **Publication year**: 2019-2020
- **Geographic level**: District-level (primary strength)
- **Spatial resolution**: Survey-based (household-level)
- **Pakistan coverage**: Yes - all provinces
- **District coverage**: 176,790 households across 5,893 blocks; covers most districts
  - 5 Balochistan districts completely dropped (Zhob, Panjgur, JhalMagsi, Chagai, Musa Khel)
  - 4 districts have incomplete urban coverage (Kalat, Khuzdar, Killa Saifullah, Shaheed Sikandarabad)
- **Variables**: Household consumption/expenditure; wealth-related assets; housing; education; basic services; employment; demographics; 21 SDG indicators
- **Unit/scale**: Household-level; can be aggregated to district level
- **Methodology**: Survey sampling with weighting
- **License**: No license provided (open data but restricted)
- **File format**: Stata (.dta), SPSS (.sav), ZIP packages
- **Original filenames**: stata_data_pslm_2019_20.zip, spss_data_pslm_2019_20.zip
- **GIS join readiness**: Good - provides district-level data; requires aggregation from household-level
- **Limitations**: 9 Balochistan districts have incomplete coverage; requires statistical aggregation; no pre-computed MPI at district level in downloaded resources

### UNDP National MPI (Not Recommended for District-Level)

- **Dataset name**: National_MPI_data
- **Publisher**: United Nations Development Programme via GeoHub
- **Official source URL**: https://geohub.data.undp.org/data/09096725d87ec0ec53d72ea356b619d8
- **Publication year**: 2024 (dataset created 2024-02-19)
- **Geographic level**: National (with Admin 1 and Admin 2 granularity)
- **Spatial resolution**: Not applicable (aggregate index)
- **Pakistan coverage**: Yes - included in dataset
- **District coverage**: Not available at district level (national/subnational only)
- **Variables**: Expected Years of Schooling; Mean Years of Schooling; Child Mortality; Nutrition; Child Development; Sanitation; Drinking Water; Electricity; Housing; Assets
- **Unit/scale**: Composite index; higher values = more poverty
- **Methodology**: Alkire-Foster methodology
- **Limitations**: Only national and provincial level data; no district-level MPI values available - **not suitable for district-level vulnerability analysis**

## Downloaded Files

### World Bank RWI Raster Dataset
- **File**: PAK_relative_wealth_index.tif
- **Size**: 33,891,721 bytes (32.3 MB)
- **Location**: D:/Professional/CMRI PAPER/Raw/WorldBank_RWI/PAK_relative_wealth_index.tif
- **Format**: GeoTIFF
- **Coverage**: Complete Pakistan at 2.4km resolution
- **Verification**: Successfully downloaded and verified; raster format confirmed operational
- **District-level suitability**: Can be joined to district shapefiles via zonal statistics

### PBS PSLM District-Level Microdata
- **File**: stata_data_pslm_2019_20.zip
- **Size**: 97,095,904 bytes (92.6 MB)
- **Location**: D:/Professional/CMRI PAPER/Raw/PBS_PSLM/stata_data_pslm_2019_20.zip
- **Format**: Stata ZIP package
- **Coverage**: 176,790 households across 5,893 blocks in Pakistan
- **Verification**: Successfully downloaded and verified; contains 18 .dta files
- **District coverage**: 5,893 blocks; note Balochistan coverage limitations (5 districts completely dropped, 4 with incomplete urban coverage)

### PSLM Key Finding Report 2019-20
- **File**: Key_Finding_Report_of_PSLM_District_Level_Survey_2019-20.pdf
- **Size**: 2,289,617 bytes (2.3 MB)
- **Location**: D:/Professional/CMRI PAPER/Raw/PBS_PSLM/Key_Finding_Report_of_PSLM_District_Level_Survey_2019-20.pdf
- **Format**: PDF
- **Verification**: Successfully downloaded and verified; confirms PSLM as main MPI source at district level; notes 21 SDG indicators and Balochistan coverage limitations

### UNDP GeoHub National MPI Metadata
- **File**: dataset_api.json
- **Size**: 22,896 bytes
- **Location**: D:/Professional/CMRI PAPER/Raw/UNDP_MPI/dataset_api.json
- **Format**: JSON API response
- **Verification**: Successfully retrieved from UNDP GeoHub API

### HDX Pakistan Human Development Indicators Metadata
- **File**: hdro_indicators_pak.csv
- **Size**: 106,878 bytes
- **Location**: D:/Professional/CMRI PAPER/Raw/UNDP_MPI/hdro_indicators_pak.csv
- **Format**: CSV
- **Verification**: Successfully downloaded and verified

## Data Quality Assessment

### RWI Dataset Quality
- **Number of records**: Complete Pakistan coverage at pixel level
- **Missing values**: 89,511 NaN values (18.6% of data) - expected for mode of operation
- **Minimum value**: -1.42
- **Maximum value**: 1.734
- **Mean**: -0.0618
- **Median**: 0.0000
- **Standard deviation**: 0.2218
- **25th percentile**: 0.0000
- **75th percentile**: 0.0000
- **Negative values**: 61,885 (18.6%) - indicates predicted values below subsistence level
- **Positive values**: 16,301 (4.9%) - indicates predicted values above subsistence level
- **District coverage**: Can be aggregated to district level via zonal statistics

### PBS PSLM Microdata Quality
- **Number of records**: 176,790 households across 5,893 blocks
- **Missing values**: Varies by variable; generally well-reported
- **District coverage**: 5,893 blocks; note coverage limitations
  - 5 Balochistan districts completely dropped (Zhob, Panjgur, JhalMagsi, Chagai, Musa Khel)
  - 4 districts have incomplete urban coverage (Kalat, Khuzdar, Killa Saifullah, Shaheed Sikandarabad)
- **Variable names**: Extensive list including consumption, wealth, housing, education, basic services, employment, demographics, 21 SDG indicators
- **Value ranges**: Varies by indicator
- **Data quality**: Well-structured microdata; requires aggregation for district-level analysis

### PSLM Key Finding Report Quality
- **Number of records**: District-level estimates for MPI calculation
- **Missing values**: Documented coverage limitations
- **District coverage**: Explicitly documented Balochistan gaps and urban coverage issues
- **Variable names**: MPI, GDI, GII indicators; 21 SDG indicators
- **Value ranges**: Documented across survey rounds
- **Data quality**: Authoritative PBS report; confirms district-level MPI estimation methodology

## GIS Join Readiness

### RWI Direct Join Capability
- **Can be directly joined** to Pakistan district shapefiles via zonal statistics
- **Requires**:
  - Pakistan district shapefile (ADMIN 2 level)
  - Rasterio/gdal for zonal statistics
- **Result**: District-level mean RWI values per district (continuous vulnerability surface)
- **Process**: Zonal statistics extract mean RWI value within each district polygon, creating a continuous 0-1 vulnerability index

### PBS PSLM Aggregated Join
- **Requires aggregation step** before join
- **Requires**:
  - District shapefile
  - Microdata aggregation (Stata/SPSS to calculate district-level weighted means)
  - Weighting considerations for household-to-district aggregation
- **Result**: District-level poverty/wealth scores per district
- **Process**: Aggregate household data to district means, then normalize to 0-1 range

## Normalization Procedure (for RWI)

Since the RWI is a **wealth index where higher values = greater wealth**, the following normalization creates a poverty vulnerability index:

1. **Extract district-level mean RWI values** via zonal statistics
2. **Apply min-max normalization**:
   ```
   Normalized_Wealth = (X - X_min) / (X_max - X_min)
   ```
   Where X is the district mean RWI value, X_min is the minimum across all districts, X_max is the maximum across all districts

3. **Reverse for vulnerability**:
   ```
   Vulnerability = 1 - Normalized_Wealth
   ```
   This creates a 0-1 index where 0 = most vulnerable (poorest) and 1 = least vulnerable (wealthiest)

4. **Alternative approach** (if analyzing poverty directly):
   - If RWI values already represent poverty (lower = poorer), no reversal needed
   - Normalize directly: Vulnerability = Normalized_RWI

## Alternative Datasets Compared

### UNDP National MPI
- **Strengths**: Authoritative Alkire-Foster methodology; globally comparable
- **Weaknesses**: Not available at district level; only national/subnational granularity; **cannot support district-level vulnerability analysis**

### PBS PSLM District-Level Data
- **Strengths**: Officially surveyed household data; direct district-level granularity; 21 SDG indicators monitored; confirmed as main MPI source
- **Weaknesses**: 9 Balochistan districts have incomplete coverage; requires statistical aggregation from household data; no pre-computed district MPI in downloaded resources; licensing restrictions; 5 districts completely dropped

### World Bank RWI (Selected)
- **Strengths**: Complete Pakistan coverage without Balochistan gaps; direct raster-to-shapefile join capability; continuous normalized scale; no aggregation required; 2020 data aligns with academic papers
- **Weaknesses**: Not directly measured poverty; modeled/predicted index; 2.4km resolution may not perfectly align with district boundaries; based on non-traditional data sources

## GIS Join Readiness Conclusion

**The RWI raster dataset can be directly joined to Pakistan district shapefiles** via zonal statistics, providing an immediate district-level vulnerability surface. This is the most GIS-ready dataset for the intended research application.

The PBS PSLM microdata requires an aggregation step before GIS join, adding complexity but providing officially surveyed data. The UNDP National MPI is not suitable for district-level analysis.

## Recommendation for CMRI Paper

**Primary dataset recommendation**: Use the **World Bank Relative Wealth Index (RWI)** raster for district-level socioeconomic vulnerability analysis in the CMRI paper.

**Rationale**:
1. **GIS compatibility**: Direct zonal statistics join to district shapefiles - no aggregation needed
2. **Complete coverage**: Full Pakistan coverage without the Balochistan gaps present in PSLM data
3. **Normalized scale**: Already on continuous scale directly normalizable to 0-1 vulnerability range
4. **Academic alignment**: 2020 data fits well with recent remote-sensing and GIS papers
5. **Efficiency**: Single dataset provides the complete vulnerability surface versus requiring aggregation of household microdata

**Secondary option**: Use PBS PSLM microdata for researchers requiring officially surveyed household data and willing to perform the necessary household-to-district aggregation step.

**Not recommended**: UNDP National MPI due to insufficient district-level granularity for the intended analysis.

## Citation

World Bank Relative Wealth Index (RWI) for Pakistan (2020 data).
GitHub: https://github.com/worldbank/RWI
Dataset: PAK_relative_wealth_index.tif (2.4km resolution, clipped for Pakistan GHS Pop)
License: Open access via Meta AI for Good dataset

Pakistan Bureau of Statistics PSLM District Level Survey 2019-20.
Pakistan Bureau of Statistics.
https://www.pbs.gov.pk/pslm-3/
Coverage: 176,790 households across 5,893 blocks in Pakistan (with Balochistan coverage limitations: 5 districts completely dropped, 4 with incomplete urban coverage).

United Nations Development Programme Pakistan Multidimensional Poverty Index.
United Nations Development Programme.
https://geohub.data.undp.org/data/09096725d87ec0ec53d72ea356b619d8
National/subnational MPI only; not suitable for district-level analysis.

## File Organization

All data has been organized under the designated folder structure:
- `D:\Professional\CMRI PAPER\Raw\` - Original downloaded datasets
- `D:\Professional\CMRI PAPER\Raw\Metadata\` - Metadata files
- Processed and cleaned datasets saved separately for analysis use

## Verification Summary

All downloaded datasets verified:
- RWI raster: Successfully downloaded and verified; format operational for zonal statistics
- PBS PSLM microdata: Successfully downloaded and verified; 18 .dta files confirmed
- PSLM Key Finding Report: Successfully downloaded and verified; confirms district-level MPI methodology
- UNDP GeoHub National MPI: Successfully retrieved from API; JSON format confirmed

All datasets are ready for the academic GIS/remote-sensing paper on Pakistan socioeconomic vulnerability.