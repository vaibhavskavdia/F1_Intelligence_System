import pandas as pd
from logger import get_logger
from src.utils.config import ROLLING_WINDOW, MIN_RACES_FOR_EXPERIENCE

logger = get_logger(__name__)

def add_temporal_features(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Adding temporal features...")

    df = df.sort_values(["driver_id", "race_date"])

    # ---- DRIVER FEATURES ----
    logger.info("Computing driver rolling features...")

    df["avg_finish_last_5"] = (
        df.groupby("driver_id")["final_position"]
        .rolling(ROLLING_WINDOW).mean().shift(1)
        .reset_index(level=0, drop=True)
    )

    df["points_last_5"] = (
        df.groupby("driver_id")["points"]
        .rolling(ROLLING_WINDOW).sum().shift(1)
        .reset_index(level=0, drop=True)
    )

    df["dnf_rate_last_5"] = (
        df.groupby("driver_id")["is_dnf"]
        .rolling(ROLLING_WINDOW).mean().shift(1)
        .reset_index(level=0, drop=True)
    )

    # ---- CONSTRUCTOR FEATURES ----
    logger.info("Computing constructor features...")

    df["team_avg_finish_last_5"] = (
        df.groupby("constructor_id")["final_position"]
        .rolling(ROLLING_WINDOW).mean().shift(1)
        .reset_index(level=0, drop=True)
    )

    # ---- EXPERIENCE ----
    logger.info("Handling cold start drivers...")

    df["num_past_races"] = df.groupby("driver_id").cumcount()
    df["is_new_driver"] = (
        df["num_past_races"] < MIN_RACES_FOR_EXPERIENCE
    ).astype(int)

    # ---- HANDLE NaNs ----
    for col in [
        "avg_finish_last_5",
        "points_last_5",
        "dnf_rate_last_5",
        "team_avg_finish_last_5"
    ]:
        df[col] = df[col].fillna(df[col].mean())

    logger.info("Temporal features added")

    return df