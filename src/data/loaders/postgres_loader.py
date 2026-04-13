import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

class PostgresLoader:
    def __init__(self):
        self.db_url = (
            f"postgresql://{os.getenv('DB_USER')}:"
            f"{os.getenv('DB_PASSWORD')}@"
            f"{os.getenv('DB_HOST')}:"
            f"{os.getenv('DB_PORT')}/"
            f"{os.getenv('DB_NAME')}"
        )
        self.engine = create_engine(self.db_url)

    def get_engine(self):
        return self.engine