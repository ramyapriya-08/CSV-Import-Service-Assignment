import os
import shutil
import uuid
from sqlalchemy.orm import Session

from app.core.config import UPLOAD_DIR
from app.models.upload import Upload
from app.tasks.csv_task import process_csv_upload


def save_upload_and_trigger_processing(db: Session, file) -> Upload:
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    unique_name = f"{uuid.uuid4().hex}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, unique_name)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    upload = Upload(
        file_name=file.filename,
        status="PENDING",
        total_records=0,
        processed_records=0,
    )
    db.add(upload)
    db.commit()
    db.refresh(upload)

    process_csv_upload.delay(upload.id, file_path)

    return upload
