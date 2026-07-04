import csv
from sqlalchemy import insert

from app.workers.celery_worker import celery_app
from app.core.database import SessionLocal
from app.core.config import CSV_BATCH_SIZE
from app.models.upload import Upload
from app.models.employee import Employee


def _count_data_rows(file_path: str) -> int:
    """Counts data rows in the CSV file (excluding the header row)."""
    count = 0
    with open(file_path, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header
        for _ in reader:
            count += 1
    return count


@celery_app.task(name="process_csv_upload", bind=True)
def process_csv_upload(self, upload_id: int, file_path: str):
    db = SessionLocal()
    try:
        upload = db.query(Upload).filter(Upload.id == upload_id).first()
        if not upload:
            return

        upload.status = "PROCESSING"
        db.commit()

        # First pass: count rows so total_records / progress can be reported.
        total_records = _count_data_rows(file_path)
        upload.total_records = total_records
        db.commit()

        processed = 0
        batch = []

        # Second pass: stream the file and bulk-insert in batches.
        with open(file_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                batch.append({
                    "employee_id": row.get("employee_id"),
                    "name": row.get("name"),
                    "email": row.get("email"),
                    "department": row.get("department"),
                    "salary": row.get("salary") or None,
                })

                if len(batch) >= CSV_BATCH_SIZE:
                    db.execute(insert(Employee), batch)
                    processed += len(batch)
                    upload.processed_records = processed
                    db.commit()
                    batch = []

            if batch:
                db.execute(insert(Employee), batch)
                processed += len(batch)
                upload.processed_records = processed
                db.commit()

        upload.status = "COMPLETED"
        upload.processed_records = processed
        db.commit()

    except Exception:
        db.rollback()
        upload = db.query(Upload).filter(Upload.id == upload_id).first()
        if upload:
            upload.status = "FAILED"
            db.commit()
        raise

    finally:
        db.close()
