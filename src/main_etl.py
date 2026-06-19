import argparse
import pandas as pd
import logging
from pathlib import Path
from memory_utils import optimize_memory_usage, force_garbage_collection

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_pipeline(year: int, input_dir: str, output_dir: str):
    logging.info(f"Starting ETL Pipeline for survey year: {year}")
    
    # Define paths
    input_path = Path(input_dir) / f"raw_microdata_{year}.csv"
    output_path = Path(output_dir) / f"geih_consolidated_{year}.parquet"
    
    # 1. Extraction (Simulated for GitHub showcase)
    logging.info("Extracting raw data...")
    try:
        # In production, this reads the actual heavy CSV/SAV file
        # df = pd.read_csv(input_path) 
        
        # For showcase purposes, creating a dummy dataframe
        df = pd.DataFrame({
            'id_person': range(1, 10001),
            'age': [25] * 10000,
            'income': [1500.50] * 10000,
            'employment_status': ['Employed'] * 10000
        })
        logging.info(f"Successfully loaded {len(df)} records.")
    except Exception as e:
        logging.error(f"Extraction failed: {e}")
        return

    # 2. Transformation & Memory Optimization
    logging.info("Applying memory optimization downcasting...")
    df = optimize_memory_usage(df)
    
    # Force RAM cleanup after heavy transformations
    force_garbage_collection()

    # 3. Load (Saving to Parquet with Snappy compression)
    logging.info(f"Writing optimized data to Parquet format at {output_path}...")
    # Ensuring output directory exists
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    df.to_parquet(output_path, engine='pyarrow', compression='snappy')
    logging.info("ETL Pipeline completed successfully.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Microdata ETL Pipeline")
    parser.add_argument("--year", type=int, required=True, help="Survey year to process")
    parser.add_argument("--input", type=str, default="data/raw", help="Raw data directory")
    parser.add_argument("--output", type=str, default="data/processed", help="Processed data directory")
    
    args = parser.parse_args()
    
    run_pipeline(year=args.year, input_dir=args.input, output_dir=args.output)