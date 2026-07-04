from dotenv import load_dotenv
import os
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./csv_import.db")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
CSV_BATCH_SIZE = int(os.getenv("CSV_BATCH_SIZE", "5000"))
