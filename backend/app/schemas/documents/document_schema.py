from pydantic import BaseModel, ConfigDict, Field


class CreateDocumentSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    document_description: str = Field(min_length=5, max_length=200)
