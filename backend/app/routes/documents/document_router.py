import uuid
from pathlib import UnsupportedOperation
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from sqlalchemy.ext.asyncio.session import AsyncSession
from starlette.concurrency import run_in_threadpool

from app.config.database.app_database import app_session
from app.services.tenant_service import CurrentUser
from app.utils.document_processing import upload_single_document

document_router = APIRouter()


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
    try:
        new_file = await run_in_threadpool(upload_single_document, file=file)
        return new_file
    except UnsupportedOperation:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail="The uploaded documents are not valid",
        )
    finally:
        await file.close()
