# Microdata ETL Pipeline & Memory Optimization

An end-to-end Python pipeline engineered to process, clean, and consolidate large-scale socio-demographic survey data (1.2M+ records). Designed to handle complex longitudinal datasets while strictly managing memory footprint through columnar storage transition and explicit garbage collection.

##  Project Context
Processing annual integrated household surveys typically creates severe memory bottlenecks due to the massive volume of individual-level observations and inefficient legacy formats (e.g., CSV, SAV). 

This system automates the ingestion, transformation, and structural validation of raw microdata, outputting optimized analytical datasets ready for multidimensional querying and statistical modeling.

## Architecture & Technical Decisions
- **Storage Optimization:** Transitioned output data storage to **Parquet (Snappy compression)**, reducing disk footprint by >75% and enabling efficient columnar queries via DuckDB.
- **Memory Management:** Implemented explicit memory release algorithms (`gc.collect()`) and chunk-based processing to prevent RAM overflow during the merger of multidimensional subsets (e.g., Demographics, Labor, Education).
- **Type Casting Validation:** Enforced strict data type mappings (downcasting float64 to float32, optimizing categorical variables) to minimize DataFrame memory usage prior to analytical workflows.

##  Tech Stack
- **Language:** Python 3.x
- **Core Libraries:** `pandas`, `numpy`, `pyarrow`, `pyreadstat`, `gc`

##  Performance Impact
- Successfully stabilized the processing of **1.2M+ continuous records** per annual iteration without hardware upgrades.
- Reduced full pipeline execution time and stabilized memory consumption for downstream analytical environments.



