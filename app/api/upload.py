from typing import List

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.upload import Upload
from app.schemas.upload_schema import (
    UploadCreateResponse,
    UploadStatusResponse,
    UploadListItem,
)
from app.services.upload_service import save_upload_and_trigger_processing

router = APIRouter()


@router.post("/uploads", status_code=202, response_model=UploadCreateResponse)
def upload_csv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    upload = save_upload_and_trigger_processing(db, file)

    return UploadCreateResponse(
        upload_id=upload.id,
        status=upload.status,
        message="Upload received. Processing started.",
    )


@router.get("/uploads/{upload_id}", response_model=UploadStatusResponse)
def upload_status(upload_id: int, db: Session = Depends(get_db)):
    upload = db.query(Upload).filter(Upload.id == upload_id).first()
    if not upload:
        raise HTTPException(status_code=404, detail="Upload not found")

    return UploadStatusResponse(
        upload_id=upload.id,
        status=upload.status,
        total_records=upload.total_records,
        processed_records=upload.processed_records,
    )


@router.get("/uploads", response_model=List[UploadListItem])
def list_uploads(db: Session = Depends(get_db)):
    uploads = db.query(Upload).order_by(Upload.id.desc()).all()
    return [
        UploadListItem(
            upload_id=u.id,
            file_name=u.file_name,
            status=u.status,
            total_records=u.total_records,
            processed_records=u.processed_records,
            uploaded_at=u.uploaded_at,
        )
        for u in uploads
    ]
