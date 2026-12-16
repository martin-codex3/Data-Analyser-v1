import uuid
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.base import Base

if TYPE_CHECKING:
    from app.models.tenants.tenant_model import Tenant


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, default=lambda: uuid.uuid4()
    )

    document_name: Mapped[str] = mapped_column(String(255), index=True)
    document_size: Mapped[str] = mapped_column(String(255))
    document_type: Mapped[str] = mapped_column(String(255))
    document_version: Mapped[str] = mapped_column(String(255))
    document_status: Mapped[str] = mapped_column(String(100))
    document_description: Mapped[str] = mapped_column(String(255), index=True)
    processed_by: Mapped[str] = mapped_column(String(100), nullable=True)
    processing_starts_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=None, nullable=True
    )
    processing_ends_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=None, nullable=True
    )

    document_path: Mapped[str] = mapped_column(String(255))
    uploaded_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        server_default=func.now(),
        nullable=False,
    )
    updated_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id"))
    tenant: Mapped["Tenant"] = relationship(back_populates="documents")

    # for the default document file
    @property
    def document_path_url(self):
        if self.document_path is None:
            return "/assets/media/documents/sample.pdf"
        return self.document_path
