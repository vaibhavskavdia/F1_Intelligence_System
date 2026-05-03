import pandas as pd
import numpy as np
from logger import get_logger

logger = get_logger(__name__)

def parse_time(t):
    if pd.isna(t) or t in ["\\N", ""]:
        return np.nan
    try:
        m, s = t.split(":")
        return int(m) * 60 + float(s)
    except:
        return np.nan


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Starting preprocessing...")

    # ---- QUALIFYING ----
    logger.info("Parsing qualifying times...")

    for col in ["q1", "q2", "q3"]:
        df[col + "_sec"] = df[col].apply(parse_time)

    df["best_quali_time"] = df[["q1_sec", "q2_sec", "q3_sec"]].min(axis=1)

    df["quali_rank"] = df.groupby("race_id")["best_quali_time"].rank()

    df["gap_to_pole"] = (
        df["best_quali_time"]
        - df.groupby("race_id")["best_quali_time"].transform("min")
    )

    # ---- DNF HANDLING ----
    logger.info("Handling DNF cases...")

    df["is_dnf"] = df["finishing_position"].isna().astype(int)

    max_pos = df.groupby("race_id")["finishing_position"].transform("max")

    df["final_position"] = df["finishing_position"]
    df.loc[df["is_dnf"] == 1, "final_position"] = max_pos + 1

    logger.info(f"DNF count: {df['is_dnf'].sum()}")

    return df