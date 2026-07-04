from datetime import datetime
from pydantic import BaseModel


class UploadCreateResponse(BaseModel):
    upload_id: int
    status: str
    message: str


class UploadStatusResponse(BaseModel):
    upload_id: int
    status: str
    total_records: int
    processed_records: int


class UploadListItem(BaseModel):
    upload_id: int
    file_name: str
    status: str
    total_records: int
    processed_records: int
    uploaded_at: datetime
