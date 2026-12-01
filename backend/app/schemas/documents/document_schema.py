from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field


class CreateDocumentSchema(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True, from_attributes=True)

    document_description: str = Field(min_length=5, max_length=200)
