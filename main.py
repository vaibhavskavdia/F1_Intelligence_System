import argparse
from src.data.ingestion.ingest_race_data import DataIngestionPipeline

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=str, required=True)

    args = parser.parse_args()

    if args.mode == "ingest":
        pipeline = DataIngestionPipeline()
        pipeline.run()

    else:
        print("Invalid mode")

if __name__ == "__main__":
    main()