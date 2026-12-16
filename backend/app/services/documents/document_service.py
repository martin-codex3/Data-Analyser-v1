import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.documents.document_model import Document
from app.models.tenant_users.tenant_user import TenantUsers
from app.models.tenants.tenant_model import Tenant
from app.schemas.documents.document_schema import CreateDocumentSchema
from app.services.tenant_service import CurrentUser


class DocumentService:
    async def get_current_tenant(
        self, current_user: CurrentUser, session: AsyncSession
    ):
        """This will get the current tenant"""
        statement = await session.execute(
            select(Tenant)
            .join(TenantUsers, TenantUsers.tenant_id == Tenant.id)
            .where(TenantUsers.application_user_id == current_user.id)
        )

        tenant = statement.scalars().first()

        return tenant if not None else None

    async def get_all_documents(self, current_user: CurrentUser, session: AsyncSession):
        """This will get all the documents"""
        tenant = await self.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(Document).where(Document.tenant_id == tenant.id)
        )

        tenants = statement.scalars().all()

        return tenants

    async def get_document_details(
        self, current_user: CurrentUser, document_id: uuid.UUID, session: AsyncSession
    ):
        """This will get the document based on the ID"""
        tenant = await self.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(Document).where(
                Document.id == document_id, Document.tenant_id == tenant.id
            )
        )

        document = statement.scalars().first()

        return document if not None else None

    async def check_document_exists(
        self, current_user: CurrentUser, document_name: str, session: AsyncSession
    ):
        """This will check if the document already exists"""
        tenant = await self.get_current_tenant(
            current_user=current_user, session=session
        )

        statement = await session.execute(
            select(Document).where(
                func.lower(Document.document_name) == document_name.lower(),
                Document.tenant_id == tenant.id,
            )
        )

        document = statement.scalars().first()

        return bool(document)

    async def upload_new_document(
        self,
        current_user: CurrentUser,
        document_data: CreateDocumentSchema,
        session: AsyncSession,
    ):
        """This will create a new upload new document"""
