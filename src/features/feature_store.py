import pandas as pd
from logger import get_logger

logger = get_logger(__name__)

def save_features(df, path="feature_store.parquet"):
    logger.info(f"Saving feature store to {path}...")
    df.to_parquet(path, index=False)
    logger.info("Feature store saved successfully")


def load_features(path="feature_store.parquet"):
    logger.info(f"Loading feature store from {path}...")
    return pd.read_parquet(path)