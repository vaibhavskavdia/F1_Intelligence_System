from logger import get_logger

logger = get_logger(__name__)

def add_target(df):
    logger.info("Creating target ranking...")

    df["target_rank"] = df.groupby("race_id")["final_position"].rank(method="first")
    df["group_id"] = df["race_id"]

    logger.info("Target created successfully")

    return df