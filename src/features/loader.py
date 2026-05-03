import pandas as pd
import psycopg2
from src.utils.config import DB_CONFIG
from logger import get_logger

logger = get_logger(__name__)

def load_base_data():
    logger.info("Connecting to PostgreSQL...")

    conn = psycopg2.connect(**DB_CONFIG)

    query = """
    SELECT * FROM base_driver_race
    ORDER BY race_date
    """

    df = pd.read_sql(query, conn)
    conn.close()

    logger.info(f"Loaded data shape: {df.shape}")

    return df