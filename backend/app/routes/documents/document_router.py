import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession
from starlette.concurrency import run_in_threadpool

from app.config.database.app_database import app_session
from app.models.documents.document_model import Document
from app.models.tenant_users.tenant_user import TenantUsers
from app.models.tenants.tenant_model import Tenant
from app.schemas.documents.document_schema import (
    DocumentResponseSchema,
)
from app.services.tenant_service import CurrentUser
from app.utils.document_processing import upload_single_document
from app.utils.document_validator import DocumentValidator

document_router = APIRouter()
document_validator = DocumentValidator(max_size=25 * 1024 * 1024)


@document_router.post(
    "/upload/{user_id}",
    status_code=status.HTTP_201_CREATED,
    response_model=DocumentResponseSchema,
)
async def upload_file(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    file: UploadFile,
    document_description: Annotated[str, Form()],
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This route will be used to upload single file"""

    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized to upload files",
            headers={"WWW-Authenticate": "Bearer"},
        )

    statement = await session.execute(
        select(Tenant)
        .join(TenantUsers, Tenant.id == TenantUsers.tenant_id)
        .where(TenantUsers.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Failed to get the tenant"
        )

    # we will check if the document already exists here
    statement = await session.execute(
        select(Document).where(
            Document.document_name == file.filename, Document.tenant_id == tenant.id
        )
    )

    document = statement.scalars().first()

    if document:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Document already uploaded",
        )

    # we will get the tenant based on the logged in user

    # we will first check the document validations
    validations = await document_validator.validate_file(file=file)

    if not validations["valid"]:
        raise HTTPException(
            status_code=400,
            detail=" ".join(validations["errors"]),
        )

    # we will create the directory is it does not exists
    try:
        new_file = await run_in_threadpool(upload_single_document, file=file)

    finally:
        await file.close()

    if len(document_description) < 5:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Description should have atleast 5 characters",
        )

    new_document = Document(
        document_name=file.filename,
        document_size=str(file.size),
        document_version="version 1",
        document_status="active",
        document_description=document_description,
        processed_by=f"{current_user.first_name} {current_user.last_name}",
        document_path=new_file,
        document_type=file.content_type,
        tenant=tenant,
    )

    session.add(new_document)
    await session.commit()
    await session.refresh(new_document)
    return new_document


# we will fetch all the documents based on the logged in user and tenant
@document_router.get("/{user_id}", response_model=list[DocumentResponseSchema])
async def get_all_documents(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the documents"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized to upload files",
            headers={"WWW-Authenticate": "Bearer"},
        )

    statement = await session.execute(
        select(Tenant)
        .join(TenantUsers, Tenant.id == TenantUsers.tenant_id)
        .where(TenantUsers.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Failed to get the tenant"
        )

    # we will fetch all the documents
    statement = await session.execute(select(Document).where(Document.tenant == tenant))

    documents = statement.scalars().all()

    return documents


@document_router.get(
    "/{user_id}/document/{document_id}", response_model=DocumentResponseSchema
)
async def get_document_details(
    user_id: uuid.UUID,
    document_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get the document details"""
