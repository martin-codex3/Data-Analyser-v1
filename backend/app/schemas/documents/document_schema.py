from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateDocumentSchema(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True, from_attributes=True)

    document_name: str = Field(min_length=5, max_length=255)
    document_size: int = Field(min_length=1)
    document_version: str = Field(min_length=1)
    document_status: str = Field(min_length=2)
    document_description: str = Field(min_length=5, max_length=200)
    processed_by: str = Field(min_length=3)
    content_type: str = Field(min_length=3)
    document_path: str = Field(min_length=3)
    uploaded_date: datetime = Field(default=datetime.now(UTC))
    updated_date: datetime = Field(default=datetime.now(UTC))
    procesing_starts_at: datetime = Field(default=datetime.now(UTC))
    procesing_ends_at: datetime = Field(default=datetime.now(UTC))
