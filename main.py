import argparse
#from src.data.ingestion.ingest_race_data import DataIngestionPipeline
from src.features.build_features import run_pipeline
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=str, required=True)

    args = parser.parse_args()

    if args.mode == "ingest":
        #pipeline = DataIngestionPipeline()
        #pipeline.run()
        print("Data ingestion mode selected - pipeline execution is currently commented out")
    elif args.mode == "features":
        run_pipeline()
        print("Feature engineering mode completed")
    else:
        print("Invalid mode")

if __name__ == "__main__":
    main()