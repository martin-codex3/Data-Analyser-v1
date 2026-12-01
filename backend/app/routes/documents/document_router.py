import shutil
import uuid
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.services.tenant_service import CurrentUser
from app.utils.document_processing import upload_documents

document_router = APIRouter()

DOCUMENT_UPLOAD_DIR = Path("static/media/documents")


@document_router.post("/upload/${user_id}")
async def upload_file(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    file: UploadFile,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This route will be used to upload single file"""

    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized to upload files",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will create the directory is it does not exists
    DOCUMENT_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    # we will check if the filename from the passed file is empty
    if file.filename == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="No file selected"
        )

    # we will create a unique file path here
    filepath = DOCUMENT_UPLOAD_DIR / file.filename

    # we will ope the file here
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
