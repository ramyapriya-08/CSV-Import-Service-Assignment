from fastapi import FastAPI

from app.core.database import Base, engine
from app.models import upload, employee  # noqa: F401  (ensures tables are registered)
from app.api.upload import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CSV Import Service")
app.include_router(router)


@app.get("/")
def root():
    return {"message": "CSV Import Service is running"}
