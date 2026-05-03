from src.features.loader import load_base_data
from src.features.preprocessing import preprocess
from src.features.temporal_features import add_temporal_features
from src.features.target import add_target
from src.features.feature_store import save_features
from logger import get_logger

logger = get_logger(__name__)

def run_pipeline():
    logger.info("===== FEATURE PIPELINE STARTED =====")

    df = load_base_data()

    df = preprocess(df)

    df = add_temporal_features(df)

    df = add_target(df)

    save_features(df)

    logger.info("===== FEATURE PIPELINE COMPLETED =====")


if __name__ == "__main__":
    run_pipeline()