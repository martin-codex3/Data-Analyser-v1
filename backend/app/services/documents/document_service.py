from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.models.documents.document_model import Document
from app.models.tenant_users.tenant_user import TenantUsers
from app.models.tenants.tenant_model import Tenant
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
