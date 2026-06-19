import pandas as pd
import numpy as np
import gc
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def optimize_memory_usage(df: pd.DataFrame) -> pd.DataFrame:
    """
    Iterates through all columns of a dataframe and modifies the data type
    to reduce memory usage. Crucial for massive microdata workflows.
    """
    start_mem = df.memory_usage().sum() / 1024**2
    logging.info(f"Memory usage of dataframe is {start_mem:.2f} MB")
    
    for col in df.columns:
        col_type = df[col].dtype
        
        if col_type != object:
            c_min = df[col].min()
            c_max = df[col].max()
            if str(col_type)[:3] == 'int':
                if c_min > np.iinfo(np.int8).min and c_max < np.iinfo(np.int8).max:
                    df[col] = df[col].astype(np.int8)
                elif c_min > np.iinfo(np.int16).min and c_max < np.iinfo(np.int16).max:
                    df[col] = df[col].astype(np.int16)
                elif c_min > np.iinfo(np.int32).min and c_max < np.iinfo(np.int32).max:
                    df[col] = df[col].astype(np.int32)
            else:
                if c_min > np.finfo(np.float32).min and c_max < np.finfo(np.float32).max:
                    df[col] = df[col].astype(np.float32)
                    
    end_mem = df.memory_usage().sum() / 1024**2
    logging.info(f"Memory usage after optimization: {end_mem:.2f} MB")
    logging.info(f"Decreased by {100 * (start_mem - end_mem) / start_mem:.1f}%")
    
    return df

def force_garbage_collection():
    """
    Forces explicit garbage collection to clear unreferenced objects from RAM.
    """
    collected = gc.collect()
    logging.info(f"Garbage collector: collected {collected} objects.")