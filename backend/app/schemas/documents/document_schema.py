import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateDocumentSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    document_description: str = Field(min_length=5, max_length=200)


class DocumentResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    document_name: str
    document_size: str
    document_type: str
    document_version: str
    document_status: str
    document_description: str
    processed_by: str
    processing_starts_at: datetime | None
    processing_ends_at: datetime | None
    content_type: str
    document_path: str
    uploaded_date: datetime | None
    updated_date: datetime | None
