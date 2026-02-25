from archipy.models.entities.sqlalchemy.base_entities import BaseEntity
from sqlalchemy import Column,UUID, text, String, Boolean, Date
from sqlalchemy.orm import Synonym


class UserEntity(BaseEntity):
    __tablename__ = "users"

    user_uuid = Column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        index=True,
        server_default=text("uuid_generate_v4()")
    )
    pk_uuid = Synonym("user_uuid")

    username = Column(String(225), nullable=False, unique=True)
    email = Column(String(225), nullable=False)

    is_deleted = Column(Boolean, nullable=False)

    created_at = Column(Date, nullable=False)
    created_by = Column(UUID(as_uuid=True), nullable=True)