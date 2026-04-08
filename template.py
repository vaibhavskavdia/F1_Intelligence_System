import logger
import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)

project_name = "F1_INTELLIGENCE_SYSTEM"

list_of_files = [

    # ---------------- DATA ---------------- #
    "data/raw/races/.gitkeep",
    "data/raw/drivers/.gitkeep",
    "data/raw/constructors/.gitkeep",
    "data/processed/.gitkeep",
    "data/db/.gitkeep",

    # ---------------- SRC ---------------- #
    "src/__init__.py",

    # DATA LAYER
    "src/data/ingestion/__init__.py",
    "src/data/ingestion/ingest_race_data.py",
    "src/data/loaders/__init__.py",
    "src/data/loaders/postgres_loader.py",
    "src/data/schema/schema.sql",

    # FEATURES
    "src/features/build_features.py",
    "src/features/feature_store.py",

    # MODELS
    "src/models/lstm/lstm_model.py",
    "src/models/boosting/xgboost_model.py",
    "src/models/ranking/lambdamart.py",

    # PIPELINES
    "src/pipelines/training_pipeline.py",
    "src/pipelines/inference_pipeline.py",

    # API
    "src/api/main.py",

    # ANALYTICS
    "src/analytics/shap_analysis.py",
    "src/analytics/simulation.py",

    # UTILS
    "src/utils/config.py",
    "src/utils/logger.py",

    # CONFIG
    "configs/config.yaml",

    # ROOT FILES
    "requirements.txt",
    "README.md",
    ".env",
    ".gitignore",
    "Dockerfile",
    "setup.py"
]


for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory:{filedir} for file {filename}")

    if (not os.path.exists(filepath) or (os.path.getsize(filepath) == 0)):
        with open(filepath, "w") as f:
            pass
        logging.info(f"creating empty file:{filepath}")

    else:
        logging.info(f"{filename}: already exists")