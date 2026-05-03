import os
import pandas as pd
from sqlalchemy import text

from src.data.loaders.postgres_loader import PostgresLoader
from logger import logger


class DataIngestionPipeline:
    def __init__(self):
        logger.info("Initializing Data Ingestion Pipeline")

        self.engine = PostgresLoader().get_engine()
        self.raw_path = os.path.join("data", "raw", "kaggle")

    def load_csv(self, filename: str) -> pd.DataFrame:
        path = os.path.join(self.raw_path, filename)

        if not os.path.exists(path):
            raise FileNotFoundError(f"{filename} not found in {self.raw_path}")

        logger.info(f"Loading file: {filename}")
        df = pd.read_csv(path)

        logger.info(f"{filename} loaded with shape: {df.shape}")
        return df

    def validate_columns(self, df: pd.DataFrame, required_cols: list, name: str):
        missing = [col for col in required_cols if col not in df.columns]

        if missing:
            raise ValueError(f"{name} missing columns: {missing}")

        logger.info(f"{name} validation passed")

    def transform_drivers(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, ["driverId", "forename", "surname", "nationality"], "drivers")

        df["name"] = df["forename"] + " " + df["surname"]
        df = df.rename(columns={"driverId": "driver_id"})

        df = df[["driver_id", "name", "nationality"]].drop_duplicates()

        return df

    def transform_constructors(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, ["constructorId", "name", "nationality"], "constructors")

        df = df.rename(columns={"constructorId": "constructor_id"})
        df = df[["constructor_id", "name", "nationality"]].drop_duplicates()

        return df

    def transform_races(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, ["raceId", "year", "round", "name", "date"], "races")

        df = df.rename(columns={
            "raceId": "race_id",
            "year": "season",
            "name": "circuit_name"
        })

        df["date"] = pd.to_datetime(df["date"], errors="coerce")

        df = df[["race_id", "season", "round", "circuit_name", "date"]].drop_duplicates()

        return df
    
    def transform_status(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, ["statusId", "status"], "status")

        df = df.rename(columns={
            "statusId": "status_id",
            "status": "status_text"
        })

        df = df.drop_duplicates(subset=["status_id"])

        return df
    
    def transform_constructor_results(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, [
            "constructorResultsId", "raceId", "constructorId", "points", "status"
        ], "constructor_results")

        df = df.rename(columns={
            "constructorResultsId": "constructor_results_id",
            "raceId": "race_id",
            "constructorId": "constructor_id"
        })

        df["points"] = pd.to_numeric(df["points"], errors="coerce")

        df = df[[
            "constructor_results_id",
            "race_id",
            "constructor_id",
            "points"
        ]]

        df = df.drop_duplicates(subset=["race_id", "constructor_id"])

        return df
    
    def transform_driver_standings(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, [
            "driverStandingsId", "raceId", "driverId",
            "points", "position", "wins"
        ], "driver_standings")

        df = df.rename(columns={
            "driverStandingsId": "driver_standings_id",
            "raceId": "race_id",
            "driverId": "driver_id"
        })

        df["points"] = pd.to_numeric(df["points"], errors="coerce")
        df["position"] = pd.to_numeric(df["position"], errors="coerce")
        df["wins"] = pd.to_numeric(df["wins"], errors="coerce")

        df = df[[
            "driver_standings_id",
            "race_id",
            "driver_id",
            "points",
            "position",
            "wins"
        ]]

        df = df.drop_duplicates(subset=["race_id", "driver_id"])

        return df
    def transform_results(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, [
            "raceId", "driverId", "constructorId",
            "grid", "position", "points", "laps", "statusId"
        ], "results")

        # Rename columns
        df = df.rename(columns={
            "raceId": "race_id",
            "driverId": "driver_id",
            "constructorId": "constructor_id",
            "grid": "grid_position",
            "position": "finishing_position",
            "laps": "laps_completed",
            "statusId": "status"
        })

        # Convert numeric fields safely
        df["finishing_position"] = pd.to_numeric(df["finishing_position"], errors="coerce")
        df["points"] = pd.to_numeric(df["points"], errors="coerce")
        df["grid_position"] = pd.to_numeric(df["grid_position"], errors="coerce")
        df["laps_completed"] = pd.to_numeric(df["laps_completed"], errors="coerce")

        # 🔥 IMPORTANT: explicitly drop any unwanted columns (like resultId if present)
        allowed_columns = [
            "race_id",
            "driver_id",
            "constructor_id",
            "grid_position",
            "finishing_position",
            "points",
            "laps_completed",
            "status"
        ]

        df = df[allowed_columns]

        # 🔁 Deduplicate using natural key
        df = df.drop_duplicates(subset=["race_id", "driver_id"])

        return df

    def transform_constructor_standings(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, [
            "constructorStandingsId", "raceId", "constructorId",
            "points", "position", "wins"
        ], "constructor_standings")

        df = df.rename(columns={
            "constructorStandingsId": "constructor_standings_id",
            "raceId": "race_id",
            "constructorId": "constructor_id"
        })

        df["points"] = pd.to_numeric(df["points"], errors="coerce")
        df["position"] = pd.to_numeric(df["position"], errors="coerce")
        df["wins"] = pd.to_numeric(df["wins"], errors="coerce")

        df = df[[
            "constructor_standings_id",
            "race_id",
            "constructor_id",
            "points",
            "position",
            "wins"
        ]]

        df = df.drop_duplicates(subset=["race_id", "constructor_id"])

        return df
    def transform_qualifying(self, df: pd.DataFrame) -> pd.DataFrame:
        self.validate_columns(df, [
            "qualifyId", "raceId", "driverId",
            "constructorId", "position", "q1", "q2", "q3"
        ], "qualifying")

        # Rename only required fields (NOT qualifyId)
        df = df.rename(columns={
            "raceId": "race_id",
            "driverId": "driver_id",
            "constructorId": "constructor_id",
            "position": "position"
        })

        # Convert position safely
        df["position"] = pd.to_numeric(df["position"], errors="coerce")

        # 🔥 IMPORTANT: select only allowed columns
        allowed_columns = [
            "race_id",
            "driver_id",
            "constructor_id",
            "position",
            "q1",
            "q2",
            "q3"
        ]

        df = df[allowed_columns]

        # 🔁 Deduplicate using natural key
        df = df.drop_duplicates(subset=["race_id", "driver_id"])

        return df

    def insert_data(self, df: pd.DataFrame, table_name: str, unique_cols: list):
        logger.info(f"Inserting into {table_name}")

        if df.empty:
            logger.warning(f"{table_name} dataframe is empty, skipping insert")
            return

        with self.engine.begin() as conn:
            temp_table = f"{table_name}_temp"

            df.to_sql(temp_table, conn, if_exists="replace", index=False)

            unique_condition = " AND ".join(
                [f"t.{col} = m.{col}" for col in unique_cols]
            )

            # 🔥 Explicit column selection (IMPORTANT FIX)
            columns = ", ".join(df.columns)

            insert_query = f"""
                INSERT INTO {table_name} ({columns})
                SELECT {columns} FROM {temp_table} t
                WHERE NOT EXISTS (
                    SELECT 1 FROM {table_name} m
                    WHERE {unique_condition}
                );
            """

            conn.execute(text(insert_query))
            conn.execute(text(f"DROP TABLE {temp_table}"))

        logger.info(f"Inserted data into {table_name} successfully")

    def run(self):
        try:
            logger.info("Starting Data Ingestion Pipeline")

            drivers = self.transform_drivers(self.load_csv("drivers.csv"))
            constructors = self.transform_constructors(self.load_csv("constructors.csv"))
            races = self.transform_races(self.load_csv("races.csv"))
            results = self.transform_results(self.load_csv("results.csv"))
            qualifying = self.transform_qualifying(self.load_csv("qualifying.csv"))
            constructor_results = self.transform_constructor_results(self.load_csv("constructor_results.csv"))
            constructor_standings = self.transform_constructor_standings(self.load_csv("constructor_standings.csv"))
            driver_standings = self.transform_driver_standings(self.load_csv("driver_standings.csv"))
            status = self.transform_status(self.load_csv("status.csv"))
            logger.info("Transformation completed")

            self.insert_data(drivers, "drivers", ["driver_id"])
            self.insert_data(constructors, "constructors", ["constructor_id"])
            self.insert_data(races, "races", ["race_id"])
            self.insert_data(results, "results", ["race_id", "driver_id"])
            self.insert_data(qualifying, "qualifying", ["race_id", "driver_id"])
            self.insert_data(status, "status", ["status_id"])
            self.insert_data(driver_standings, "driver_standings", ["race_id", "driver_id"])
            self.insert_data(constructor_standings, "constructor_standings", ["race_id", "constructor_id"])
            self.insert_data(constructor_results, "constructor_results", ["race_id", "constructor_id"])
            self.insert_data(status, "status", ["status_id"])
            logger.info("Data ingestion completed successfully")

        except Exception as e:
            logger.error(f"Ingestion failed: {str(e)}")
            raise